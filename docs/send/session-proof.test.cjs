// Offline contract exercise for the verifier. All keys, grants and AWS answers are fixtures.
// Run with node --test session-proof.test.cjs. No external libraries, network or key files.
const {test} = require('node:test')
const assert = require('node:assert/strict')
const {webcrypto: {subtle}, createHash, randomUUID} = require('node:crypto')

const algorithm = Object.freeze({name: 'ECDSA', hash: 'SHA-256'})
const keyPair = () => subtle.generateKey({name: 'ECDSA', namedCurve: 'P-256'}, false, ['sign', 'verify'])
const digest = bytes => createHash('sha256').update(bytes).digest('hex')
const fingerprint = async key => digest(Buffer.from(await subtle.exportKey('spki', key)))
// Ordered string tuples eliminate object-key ordering and optional-field ambiguities in this toy protocol.
const encode = (...fields) => Buffer.from(JSON.stringify(fields))
const sign = (key, bytes) => subtle.sign(algorithm, key.privateKey, bytes)
const check = (key, sig, bytes) => subtle.verify(algorithm, key, sig, bytes)
const grantBytes = grant => encode('test.grant.v1', grant.id, grant.subject, grant.requestHash,
    grant.sessionKey, grant.from, grant.until, grant.audience)
const proofBytes = (grant, call, nonce) => encode('test.proof.v1', digest(grantBytes(grant)), call, nonce)
const read = 'verifyAlias'
const target = 'sg-send-user--dev'
const version = '7'
const request = Object.freeze({
    agent: 'fixture.aws.verifier', session: 'fixture-session', task: 'smoke-7',
    account: 'twin', region: 'eu-west-2', target, alias: 'candidate', version, operation: read
})
const approved = JSON.stringify(request)
const fixture = async () => {
    const [issuer, session] = await Promise.all([keyPair(), keyPair()])
    const state = {now: 1000, licensed: true, revoked: false, used: false}
    const nonce = randomUUID()
    const grant = {
        id: randomUUID(), subject: request.session, requestHash: digest(approved),
        sessionKey: await fingerprint(session.publicKey), from: state.now, until: state.now + 900,
        audience: 'offline-verifier'
    }
    const envelope = {
        grant, call: approved, nonce,
        issuerProof: await sign(issuer, grantBytes(grant)),
        sessionProof: await sign(session, proofBytes(grant, approved, nonce))
    }
    // The verifier knows the expected keys, target, nonce and unique grant id through a trusted registry.
    // The requester can never select the issuer or verifier public key.
    const trusted = {issuer: issuer.publicKey, session: session.publicKey, grantId: grant.id}
    async function consume(input) {
        const {grant: g, call, nonce: n, issuerProof, sessionProof} = structuredClone(input)
        assert.equal(g.audience, 'offline-verifier', 'audience')
        assert.equal(g.id, trusted.grantId, 'grant id')
        assert.equal(g.subject, request.session, 'wrong session')
        assert.equal(g.sessionKey, await fingerprint(trusted.session), 'key mismatch')
        assert(await check(trusted.issuer, issuerProof, grantBytes(g)), 'issuer')
        assert.equal(n, nonce, 'challenge')
        assert(await check(trusted.session, sessionProof, proofBytes(g, call, n)), 'session proof')
        assert.equal(digest(call), g.requestHash, 'request changed')
        assert.equal(call, approved, 'operation outside profile')
        assert(state.licensed && !state.revoked, 'halted')
        assert(state.now >= g.from && state.now < g.until, 'outside time window')
        // Synchronous in this single-process twin. Production needs a durable conditional transaction.
        assert(!state.used, 'already consumed')
        state.used = true
        const answer = {FunctionName: target, Version: version, Runtime: 'python3.13',
            Environment: {Variables: {FIXTURE: 'do not return'}}, Description: 'arbitrary text'}
        return {name: answer.FunctionName, version: answer.Version, runtime: answer.Runtime}
    }
    return {state, envelope, consume, session, issuer}
}

test('only the projected fields cross the boundary, even with a sensitive-looking fixture', async () => {
    const {consume, envelope} = await fixture()
    assert.deepEqual(await consume(envelope), {name: target, version, runtime: 'python3.13'})
})

test('another session cannot redeem the same approved request', async () => {
    const {consume, envelope} = await fixture()
    envelope.sessionProof = await sign(await keyPair(), proofBytes(envelope.grant, envelope.call, envelope.nonce))
    await assert.rejects(consume(envelope), /session proof/)
})

test('a different issuer or a modified expiry cannot extend a grant', async () => {
    const {consume, envelope} = await fixture()
    envelope.grant.until += 1
    await assert.rejects(consume(envelope), /issuer/)
    envelope.issuerProof = await sign(await keyPair(), grantBytes(envelope.grant))
    await assert.rejects(consume(envelope), /issuer/)
})

test('incorrect audience, challenge and session are refused', async () => {
    const {consume, envelope} = await fixture()
    await assert.rejects(consume({...envelope, nonce: randomUUID()}), /challenge/)
    for (const [field, reason] of [['audience', /audience/], ['subject', /wrong session/]]) {
        await assert.rejects(consume({...envelope, grant: {...envelope.grant, [field]: 'other'}}), reason)
    }
})

test('even the licensed session cannot amend the approved call', async () => {
    const {consume, envelope, session} = await fixture()
    for (const field of Object.keys(request).concat('extra')) {
        const call = JSON.stringify({...request, [field]: 'other'})
        const sessionProof = await sign(session, proofBytes(envelope.grant, call, envelope.nonce))
        await assert.rejects(consume({...envelope, call, sessionProof}), /request changed/)
    }
})

test('the verifier refuses a broader call even if both signers endorse it', async () => {
    const {consume, envelope, issuer, session} = await fixture()
    const call = JSON.stringify({...request, operation: 'listAll'})
    const grant = {...envelope.grant, requestHash: digest(call)}
    const issuerProof = await sign(issuer, grantBytes(grant))
    const sessionProof = await sign(session, proofBytes(grant, call, envelope.nonce))
    await assert.rejects(consume({...envelope, call, grant, issuerProof, sessionProof}), /outside profile/)
})

test('halt, revocation, early use and expiry at the exact deadline fail closed', async () => {
    for (const patch of [{licensed: false}, {revoked: true}, {now: 999}, {now: 1900}]) {
        const {consume, envelope, state} = await fixture()
        Object.assign(state, patch)
        await assert.rejects(consume(envelope), /halted|outside time window/)
        assert.equal(state.used, false)
    }
})

test('concurrent replay consumes only once in this process', async () => {
    const {consume, envelope} = await fixture()
    const results = await Promise.allSettled([consume(envelope), consume(envelope)])
    assert.equal(results.filter(r => r.status === 'fulfilled').length, 1)
    assert.match(results.find(r => r.status === 'rejected').reason.message, /already consumed/)
})
