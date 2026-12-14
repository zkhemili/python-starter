"""Existing minimal connector. Extend this during the interview exercises."""
import argparse
import json
import os
from pathlib import Path
import requests


def fetch_issues(base_url, token):
    response = requests.get(
        f'{base_url.rstrip("/")}/v1/issues',
        headers={'Authorization': f'Bearer {token}'}, timeout=10,
    )
    response.raise_for_status()
    return response.json()['items']


def export_issues(issues, output):
    Path(output).write_text(json.dumps(issues, indent=2), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default='http://127.0.0.1:8765')
    parser.add_argument('--output', default='issues.json')
    args = parser.parse_args()
    token = os.getenv('ISSUE_API_TOKEN')
    if not token:
        parser.error('Set ISSUE_API_TOKEN in your environment.')
    issues = fetch_issues(args.base_url, token)
    export_issues(issues, args.output)
    print(f'Exported {len(issues)} issues')

if __name__=='__main__': main()
