import argparse
import json
from src.workflows.vendor_review_workflow import run_vendor_review


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--vendor-id', required=True)
    parser.add_argument('--query', required=True)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()

    result = run_vendor_review(args.vendor_id, args.query)

    if args.json:
        safe = {k: v for k, v in result.items() if k != 'report'}
        print(json.dumps(safe, indent=2))
    else:
        print(result['report'])
        print(f"\nReport saved to: {result['report_path']}")


if __name__ == '__main__':
    main()
