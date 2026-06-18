import argparse

from src.agent import FailureTriageAgent


def parse_args():
    parser = argparse.ArgumentParser(
        description="AI Test Failure Triage Assistant"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze failure file"
    )

    analyze_parser.add_argument(
        "failure_file",
        help="Path to failure file"
    )

    return parser.parse_args()


def print_analysis(result):
    analysis = result.analysis
    print(f"Failure Type   : {analysis.failure_type}")
    print(f"Severity       : {analysis.severity}")
    print(f"Confidence     : {analysis.confidence}%")
    print(f"Probable Cause : {analysis.probable_cause}")
    print(f"Suggested Owner: {result.suggested_owner}")
    print(f"Runbook        : {result.runbook}")

    if result.known_issue:
        print(f"Known Issue    : {result.known_issue}")

    if result.knowledge:
        print("\nKnowledge:")
        print(result.knowledge)


def main():
    args = parse_args()

    agent = FailureTriageAgent()

    result = agent.analyze(args.failure_file)

    if result.knowledge:
        print("\nKnowledge:")
        print(result.knowledge)

    print_analysis(result)


if __name__ == "__main__":
    main()