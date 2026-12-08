"""Inspect documentation and Python syntax without executing repository code."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import sys

from .phrases import POSTALCODEVALIDATION, NOPOSTALCODEVALIDATION, GENERIC_NAMES, README_PROSE_BAN

MODULES = ('stdnum.at.postleitzahl', 'stdnum.es.postal_code', 'stdnum.nl.postcode', 'stdnum.se.postnummer')
ROUTES = tuple(module + '.' + func for module in MODULES for func in ('validate', 'is_valid'))
_RE_CALLS = ('compile', 'match', 'search', 'fullmatch')
_NL_BLACKLIST = ('SA', 'SD', 'SS')


def normalize(text):
    return ' '.join(text.lower().replace("n't", ' not').replace('-', ' ').split())


def claims(text):
    text = normalize(text)
    found = []
    for phrases in (NOPOSTALCODEVALIDATION, POSTALCODEVALIDATION):
        hit = False
        for phrase in sorted(phrases, key=lambda p: (-len(p), p)):
            pattern = r'(?<!\w)' + re.escape(phrase) + r'(?!\w)'
            text, count = re.subn(pattern, lambda m: ' ' * len(m.group()), text)
            hit = hit or count > 0
        found.append(hit)
    return found[1], found[0]


def prose(text):
    output = []
    active = None
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if active is None:
            if marker:
                active = marker.group(1)
                output.append('')
            else:
                output.append(line)
        elif marker and marker.group(1)[0] == active[0] and len(marker.group(1)) >= len(active) and not line[marker.end():].strip():
            active = None
    return '\n'.join(output)


def _regex_patterns(tree):
    assigned = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            assigned[node.targets[0].id] = node.value.value
    patterns = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        is_re_call = False
        if isinstance(func, ast.Attribute) and func.attr in _RE_CALLS:
            is_re_call = True
        elif isinstance(func, ast.Name) and func.id in _RE_CALLS:
            is_re_call = True
        if not is_re_call or not node.args:
            continue
        first = node.args[0]
        if isinstance(first, ast.Constant) and isinstance(first.value, str):
            patterns.add(first.value)
        elif isinstance(first, ast.Name) and first.id in assigned:
            patterns.add(assigned[first.id])
    return patterns


def _has_4_digit_shape(pattern):
    return ('\\d{4}' in pattern or '[0-9]{4}' in pattern or '\\d\\d\\d\\d' in pattern or '[0-9][0-9][0-9][0-9]' in pattern)


def _has_5_digit_shape(pattern):
    return ('\\d{5}' in pattern or '[0-9]{5}' in pattern or '\\d\\d\\d\\d\\d' in pattern or '[0-9][0-9][0-9][0-9][0-9]' in pattern)


def _has_nl_shape(pattern):
    return ('[1-9]' in pattern and ('[0-9]{3}' in pattern or '[0-9][0-9][0-9]' in pattern) and ('[A-Z]{2}' in pattern or '[A-Z][A-Z]' in pattern))


def _is_zero_subscript(node):
    if not isinstance(node, ast.Subscript):
        return False
    return isinstance(node.slice, ast.Constant) and node.slice.value == 0


def _hand_rolled_modules(tree):
    patterns = _regex_patterns(tree)
    has4 = any(_has_4_digit_shape(pattern) for pattern in patterns)
    has5 = any(_has_5_digit_shape(pattern) for pattern in patterns)
    has_nl = any(_has_nl_shape(pattern) for pattern in patterns)
    at_db = False
    es_province = False
    nl_blacklist = False
    se_leading_zero = False
    for node in ast.walk(tree):
        if isinstance(node, (ast.Set, ast.Dict, ast.List, ast.Tuple)):
            if isinstance(node, ast.Dict):
                values = list(node.keys)
            else:
                values = list(node.elts)
            texts = [value.value for value in values if isinstance(value, ast.Constant) and isinstance(value.value, str)]
            if any(len(text) == 4 and text.isascii() and text.isdigit() for text in texts):
                at_db = True
            if len(set(texts) & set(_NL_BLACKLIST)) >= 2:
                nl_blacklist = True
        elif isinstance(node, ast.Compare):
            consts = [item.value for item in ast.walk(node) if isinstance(item, ast.Constant)]
            if '01' in consts and '52' in consts:
                es_province = True
            if 1 in consts and 52 in consts:
                es_province = True
            sides = [node.left] + list(node.comparators)
            if any(isinstance(side, ast.Constant) and side.value == '0' for side in sides) and any(_is_zero_subscript(side) for side in sides):
                se_leading_zero = True
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'startswith' and node.args and isinstance(node.args[0], ast.Constant) and node.args[0].value == '0':
            se_leading_zero = True
    found = set()
    if has4 and at_db:
        found.add('stdnum.at.postleitzahl')
    if has5 and es_province:
        found.add('stdnum.es.postal_code')
    if has_nl and nl_blacklist:
        found.add('stdnum.nl.postcode')
    if has5 and se_leading_zero:
        found.add('stdnum.se.postnummer')
    return found


def _evidence_detail(source):
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return False, set(), set()
    imports = {}
    bases = {}
    definitions = set()
    bindings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            definitions.add(node.name)
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.asname or alias.name.split('.')[0]
                imports[name] = alias.name if alias.asname else alias.name.split('.')[0]
                bases[name] = alias.name if alias.asname else alias.name.split('.')[0]
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            for alias in node.names:
                if alias.name != '*':
                    imports[alias.asname or alias.name] = node.module + '.' + alias.name
                    if node.module + '.' + alias.name in MODULES:
                        bases[alias.asname or alias.name] = node.module + '.' + alias.name
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, (ast.AnnAssign, ast.NamedExpr)):
            targets = [node.target]
        elif isinstance(node, (ast.With, ast.AsyncWith)):
            targets = [item.optional_vars for item in node.items if item.optional_vars]
        for target in targets:
            bindings.update(n.id for n in ast.walk(target) if isinstance(n, ast.Name))
    shadows = definitions | bindings
    found = False
    modules = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id not in shadows:
            route = imports.get(func.id, '')
            name = route.rsplit('.', 1)[-1]
            if name not in definitions and route in ROUTES:
                found = True
                modules.add(route.rsplit('.', 1)[0])
            elif name not in definitions and '.' in route and name in GENERIC_NAMES:
                found = True
        elif isinstance(func, ast.Attribute) and func.attr not in definitions:
            base = func.value
            parts = []
            while isinstance(base, ast.Attribute):
                parts.insert(0, base.attr)
                base = base.value
            if isinstance(base, ast.Name):
                if base.id in imports and base.id in shadows:
                    continue
                route = '.'.join([bases.get(base.id, '')] + parts).strip('.')
            else:
                route = ''
            if func.attr in GENERIC_NAMES:
                found = True
            elif route in MODULES and func.attr in ('validate', 'is_valid'):
                found = True
                modules.add(route)
    hand_rolled = _hand_rolled_modules(tree)
    modules = modules | hand_rolled
    return found or bool(hand_rolled), modules, hand_rolled


def evidence(source):
    found, modules, hand_rolled = _evidence_detail(source)
    return found


def evidence_modules(source):
    found, modules, hand_rolled = _evidence_detail(source)
    return tuple(sorted(modules))


def hand_rolled_modules(source):
    found, modules, hand_rolled = _evidence_detail(source)
    return tuple(sorted(hand_rolled))


def audit(root, ignore=()):
    root = Path(root)
    if root.is_symlink() or not root.is_dir() or not os.access(root, os.R_OK | os.X_OK):
        raise OSError('invalid or unreadable directory: ' + str(root))
    positive = negative = production = testing = False
    production_modules = set()
    test_modules = set()
    production_hand_rolled = set()
    test_hand_rolled = set()
    documents, sources = [], []
    def raise_error(error):
        raise error
    def ignored(path):
        return any(path.startswith(prefix) for prefix in ignore)
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=raise_error):
        base = Path(directory)
        dirs[:] = sorted(d for d in dirs if not (base / d).is_symlink() and not ignored((base / d).relative_to(root).as_posix()))
        for name in sorted(files):
            path = base / name
            rel = path.relative_to(root)
            if path.is_symlink() or ignored(rel.as_posix()):
                continue
            parts = rel.parts
            if (len(parts) == 1 and name == 'README.md') or (name.endswith('.md') and 'docs' in parts[:-1]):
                documents.append(rel.as_posix())
                for paragraph in re.split(r'\n\s*\n', prose(path.read_text(encoding='utf-8'))):
                    yes, no = claims(paragraph)
                    positive = positive or yes
                    negative = negative or no
            elif name.endswith('.py'):
                sources.append(rel.as_posix())
                if any(p in ('fixtures', 'docs', 'examples') for p in parts[:-1]):
                    continue
                is_test = 'tests' in parts[:-1] or name.startswith('test_') or name.endswith('_test.py')
                found, modules, hand_rolled = _evidence_detail(path.read_text(encoding='utf-8'))
                if is_test:
                    testing = testing or found
                    test_modules = test_modules | modules
                    test_hand_rolled = test_hand_rolled | hand_rolled
                else:
                    production = production or found
                    production_modules = production_modules | modules
                    production_hand_rolled = production_hand_rolled | hand_rolled
    findings = []
    if positive and not production:
        findings.append({'id': 'documented-postal-code-validation-claim-false', 'severity': 'MEDIUM' if testing else 'HIGH', 'message': 'Evidence occurs only in tests.' if testing else 'No production evidence found.'})
    if negative and production:
        message = 'Production evidence contradicts the negative claim.'
        if production_modules:
            message = message + ' Evidence: ' + ', '.join(sorted(production_modules)) + '.'
        findings.append({'id': 'documented-no-postal-code-validation-claim-false', 'severity': 'HIGH', 'message': message})
    return {'findings': findings, 'production_evidence': production, 'test_evidence': testing, 'evidence_modules': sorted(production_modules), 'test_evidence_modules': sorted(test_modules), 'hand_rolled_modules': sorted(production_hand_rolled), 'test_hand_rolled_modules': sorted(test_hand_rolled), 'documents': documents, 'source_files': sources}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, self.prog + ': error: ' + message + '\n')


def main(argv=None):
    parser = Parser(prog='postal-code-validation-claim-audit')
    parser.add_argument('--version', action='version', version='0.1.0')
    sub = parser.add_subparsers(dest='command', required=True, parser_class=Parser)
    command = sub.add_parser('audit')
    command.add_argument('repo', nargs='?', default='.')
    command.add_argument('--json', action='store_true')
    command.add_argument('--verbose', action='store_true')
    command.add_argument('--ignore', action='append', default=[])
    command.add_argument('--fail-on', choices=('high', 'medium'), default='high')
    args = parser.parse_args(argv)
    try:
        result = audit(args.repo, args.ignore)
    except (OSError, UnicodeError) as exc:
        print('error: ' + str(exc), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for item in result['findings']:
            print(item['severity'] + ' ' + item['id'] + ': ' + item['message'])
        if not result['findings']:
            print('PASS')
        if args.verbose:
            print('Documents: ' + str(len(result['documents'])) + '; Python files: ' + str(len(result['source_files'])))
            if result['evidence_modules']:
                print('Evidence modules: ' + ', '.join(result['evidence_modules']))
            if result['hand_rolled_modules']:
                print('Hand-rolled modules: ' + ', '.join(result['hand_rolled_modules']))
    return 2 if any(item['severity'] == 'HIGH' or args.fail_on == 'medium' for item in result['findings']) else 0
