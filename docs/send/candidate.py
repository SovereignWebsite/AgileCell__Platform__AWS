"""Reconstruct a non-executable SG/Send source candidate from pinned inputs."""
import json


def render(report, digests, requirements, excluded):
    if not (report['matches'] and report['wheel_target_matches'] and report['has_limits']
            and report['append_handlers'] == 12 and report['user_requirement_hash12'] == '015942c095af'):
        raise ValueError('unreviewed inputs')
    # Admin is a comparator in the historical survey only. Include solely the
    # User sources, shared packaging code and User deployment sequence here.
    inputs = {path: digest for path, digest in digests.items()
              if path.startswith(('sgraph_ai_app_send/lambda__user/',
                                  'sgraph_ai_app_send/_for_osbot_aws/',
                                  'tests/deploy/User__Lambda/'))}
    account = 'twin-new'
    region = 'us-east-1'
    fingerprint = report['user_requirement_hash12']
    document = {
        'schema': 'sg-send/user-source-review/0.1',
        'deployable': False,
        'source': {
            'repository': 'the-cyber-boardroom/SGraph-AI__App__Send',
            'reference': report['reference'],
            'version': 'v0.34.6',
            'reviewedFilesSha256': dict(sorted(inputs.items())),
            'appendHandlers': report['append_handlers']
        },
        'upstreamBuild': {
            'entryPoint': 'sgraph_ai_app_send.lambda__user.lambda_function.lambda_handler__user.run',
            'platform': 'manylinux2014_x86_64',
            'abi': 'cp313',
            'requirements': sorted(requirements),
            'excludedRuntimePackages': sorted(excluded),
            'dependencyBucketPattern': '{account}--osbot-lambdas--{region}',
            'dependencyKey': f'lambdas-dependencies-combined/sgraph-send-user-{fingerprint}.zip',
            'requirementListHash12': fingerprint
        },
        'pilot': {
            'functions': ['User'],
            'regionOrder': 'US first',
            'approvedAccount': None,
            'approvedRegion': None,
            'storage': 'one retained private data bucket per account and region',
            'initialRouteChecks': ['GET /api/info/health', 'GET /api/vault/append/limits'],
            'ownerMutations': 'blocked pending independent application authorisation tests'
        },
        'exampleOnly': {
            'simulated': True,
            'account': account,
            'region': region,
            'bucket': f'sws-send-{account}-{region}',
            'name': 'sg-send-user--dev',
            'runtime': 'python3.13',
            'architecture': 'x86_64',
            'urlAuth': 'AWS_IAM'
        },
        'missingReleaseEvidence': [
            'reviewed full source tree and immutable builder',
            'transitive dependency lock and wheel digests including mcp<2 compatibility',
            'runtime dependency integrity and cold-start import tests',
            'raw SHA-256, compressed and expanded sizes of every release artefact',
            'trusted signatures, immutable regional versions and template digest',
            'User-only route allowlist and application authorisation tests',
            'verified account, region, bucket owner, data root and retention',
            'independent readback and rollback evidence'
        ]
    }
    return (json.dumps(document, indent=2, ensure_ascii=True, allow_nan=False) + '\n').encode('ascii')
