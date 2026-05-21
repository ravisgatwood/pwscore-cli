'''Command line entry point for pwscore.'''
from __future__ import annotations

import argparse
import json
import sys

from .scoring import Score, score_password


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='pwscore',
        description='Score a password read from stdin. The input is never stored.',
    )
    parser.add_argument(
        '--stdin',
        action='store_true',
        help='read one password from standard input',
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='print a JSON object instead of text',
    )
    parser.add_argument(
        '--min-score',
        type=int,
        default=0,
        metavar='N',
        help='exit with status 3 when the score is below N',
    )
    return parser


def read_password(stream) -> str:
    data = stream.read()
    return data.rstrip('\r\n')


def format_text(result: Score) -> str:
    classes = ', '.join(result.classes) if result.classes else 'none'
    lines = [
        f'score: {result.score}/100 ({result.strength})',
        f'length: {result.length}',
        f'classes: {classes}',
        'suggestions:',
    ]
    lines.extend(f'- {item}' for item in result.suggestions)
    return '\n'.join(lines) + '\n'


def format_json(result: Score) -> str:
    payload = {
        'score': result.score,
        'strength': result.strength,
        'length': result.length,
        'classes': list(result.classes),
        'suggestions': list(result.suggestions),
    }
    return json.dumps(payload, sort_keys=True) + '\n'


def main(argv=None, stdin=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.stdin:
        parser.error('--stdin is required')
    stream = stdin if stdin is not None else sys.stdin
    password = read_password(stream)
    if password == '':
        print('pwscore: empty input', file=sys.stderr)
        return 1
    result = score_password(password)
    output = format_json(result) if args.json else format_text(result)
    print(output, end='')
    if result.score < args.min_score:
        return 3
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
