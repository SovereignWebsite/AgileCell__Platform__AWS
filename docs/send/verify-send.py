"""Reproduce the SG/Send source comparison offline with Python 3.10+.

python3 verify-send.py /path/to/SGraph-AI__App__Send [--candidate candidate.json]

Exit 0 means the ten reviewed files and any requested candidate match.
Exit 1 indicates drift. Exit 2 means the inputs cannot be checked.
It cannot attest a complete checkout, running service, release ZIP, signer, or
deployment authorisation. Never import the upstream deploy tests here.
"""
import argparse
import ast
import hashlib
import json
import sys
from pathlib import Path

from candidate import render

REFERENCE = '522192cdb262551bd495452b4503869ce306690c'
SHA256 = {
    "sgraph_ai_app_send/lambda__user/user__config.py": "d4c928182e27b83f73dc9eb405cafec6116f8ef1fcbcc1d25af3ea986ffeba9d",
    "sgraph_ai_app_send/lambda__admin/admin__config.py": "e494d9fb1613fae3c24dff39afdb3e2b4bfef85498e2ed996bf6d99c19b2f05d",
    "sgraph_ai_app_send/lambda__user/fast_api/routes/Routes__Vault__Append.py": "d7f2709126f669db677db6f87ec8b0e6f9a1ff1d0463be720f1b2326b8f1f245",
    "sgraph_ai_app_send/lambda__user/fast_api/Fast_API__SGraph__App__Send__User.py": "3d05449ba2b475484849af18b27b02113cc3f3dd410029dca5eaf4bf69ddc536",
    "sgraph_ai_app_send/lambda__user/lambda_function/lambda_handler__user.py": "857c1255833b29b5e7d53d7474371d8885a28643c9537185e45b7e1ef09c643c",
    "sgraph_ai_app_send/lambda__admin/lambda_function/lambda_handler__admin.py": "4edd013aedadcb34c79aedb58b66434cb219f7e708c5633abf05513cab4ca970",
    "sgraph_ai_app_send/_for_osbot_aws/Lambda__Dependencies__Builder.py": "4ec24f4a2f0560ab66bed7c197cdd5266f8804e8fce16dce0c218499fd9b10a8",
    "sgraph_ai_app_send/_for_osbot_aws/Lambda__Dependencies__Loader.py": "6296c3ceaa54a68ef8586e9c876dc72b9f665168d744d887d8274b2f93b0e88c",
    "tests/deploy/User__Lambda/deploy_aws/test_Deploy__User__Service__base.py": "e8e1e46b00fefcaf4d74cdc5a3f2518d91ba6e7c0c8544113f21f64cad03062c",
    "tests/deploy/Admin__Lambda/deploy_aws/test_Deploy__Admin__Service__base.py": "72d5e947637aa361b2800055747830d8ad630e5d18daa8585d45898cad11e9bb"
}

def literal(tree, key):
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == key for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError('missing literal')


def compare(root):
    root = root.resolve(strict=True)
    trees, changed = {}, []
    for relative, expected in SHA256.items():
        path = (root / relative).resolve(strict=True)
        if not path.is_relative_to(root) or not path.is_file() or path.stat().st_size > 1_000_000:
            raise ValueError('unexpected source')
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            changed.append(relative)
        trees[Path(relative).name] = ast.parse(data)

    packages = [literal(trees[f'{app}__config.py'], f'APP__SEND__{app.upper()}__LAMBDA_DEPENDENCIES')
                for app in ['user', 'admin']]
    if any(not isinstance(p, list) or not all(isinstance(name, str) for name in p) for p in packages):
        raise ValueError('unexpected package list')
    fingerprint = hashlib.sha256('|'.join(sorted(packages[0])).encode()).hexdigest()[:12]
    routes = {node.args[0].attr for node in ast.walk(trees['Routes__Vault__Append.py'])
              if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
              and node.func.attr in {'add_route_get', 'add_route_post'}
              and len(node.args) == 1 and isinstance(node.args[0], ast.Attribute)}
    builder = trees['Lambda__Dependencies__Builder.py']
    report = dict(reference=REFERENCE, scope='reviewed source files only',
                files_checked=len(SHA256), changed=changed, matches=not changed,
                append_handlers=len(routes), has_limits='limits' in routes,
                top_level_dependencies_match=sorted(packages[0]) == sorted(packages[1]),
                user_requirement_hash12=fingerprint,
                wheel_target_matches=(literal(builder, 'LAMBDA_PLATFORM') == 'manylinux2014_x86_64'
                                      and literal(builder, 'LAMBDA_ABI') == 'cp313'
                                      and literal(builder, 'LAMBDA_PYTHON') == '3.13'))
    # Never render unreviewed strings into a candidate or a diagnostic.
    manifest = None
    if report['matches']:
        manifest = render(report, SHA256, packages[0], literal(builder, 'LAMBDA_RUNTIME_PACKAGES'))
    return report, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--emit-candidate', action='store_true', help='Write a review-only manifest to stdout')
    mode.add_argument('--candidate', type=Path, help='Compare exact bytes with the regenerated review manifest')
    args = parser.parse_args()
    try:
        report, manifest = compare(args.checkout)
        if args.emit_candidate and manifest is not None:
            sys.stdout.buffer.write(manifest)
            return 0
        if args.candidate:
            path = args.candidate
            if path.is_symlink() or not path.is_file() or path.stat().st_size > 32_768:
                raise ValueError('unexpected candidate')
            report['source_matches'] = report['matches']
            report['candidate_matches'] = manifest is not None and path.read_bytes() == manifest
            report['matches'] = report['source_matches'] and report['candidate_matches']
            report['deployable'] = False
    except (OSError, ValueError, SyntaxError, KeyError, RuntimeError, TypeError):
        print(json.dumps(dict(matches=False, error='Source or candidate unavailable or incompatible')), file=sys.stderr)
        return 2
    print(json.dumps(report, sort_keys=True, indent=2), file=sys.stderr if args.emit_candidate else sys.stdout)
    return 0 if report['matches'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
