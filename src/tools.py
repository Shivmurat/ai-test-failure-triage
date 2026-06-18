from pathlib import Path

def load_failure(path: str) -> str:
    return Path(path).read_text()


OWNER_MAPPING = {
    "Infrastructure": "Platform Team",
    "Network": "Networking Team",
    "Application": "Application Team",
    "Unknown": "QE Team"
}

def lookup_owner(category: str) -> str:
    return OWNER_MAPPING.get(category, "QE Team")


RUNBOOKS = {
    "Infrastructure":
        "Review host remediation logs and cluster health",

    "Network":
        "Check connectivity, DNS and firewall rules",

    "Application":
        "Review application logs and service startup sequence"
}

def lookup_runbook(category: str) -> str:
    return RUNBOOKS.get(category, "No runbook available")



KNOWN_ISSUES = {
    "Host remediation timed out":
        "Known VCF upgrade issue VCF-1234",

    "Connection refused":
        "Known NSX connectivity issue NSX-5678"
}

def lookup_known_issue(failure_text: str) -> str:

    for issue, details in KNOWN_ISSUES.items():
        if issue.lower() in failure_text.lower():
            return details

    return "No known issue found"


def lookup_knowledge(category: str) -> str:
    file_map = {
        "Infrastructure": "knowledge/infrastructure.txt",
        "Network": "knowledge/network.txt",
        "Application": "knowledge/application.txt"
    }

    file_path = file_map.get(category)

    if not file_path:
        return "No knowledge available"

    return Path(file_path).read_text()


TOOLS = {
    "lookup_owner": lookup_owner,
    "lookup_runbook": lookup_runbook,
    "lookup_known_issue": lookup_known_issue,
    "lookup_knowledge": lookup_knowledge
}