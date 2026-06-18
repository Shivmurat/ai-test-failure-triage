import pytest

from src.models import FailureAnalysis


def test_valid_analysis():
    analysis = FailureAnalysis(
        failure_type="Infrastructure",
        severity="High",
        confidence=90,
        probable_cause="Host remediation timeout",
        suggested_owner="Platform Team"
    )

    assert analysis.confidence == 90


def test_invalid_confidence():
    with pytest.raises(Exception):
        FailureAnalysis(
            failure_type="Infrastructure",
            severity="High",
            confidence=200,
            probable_cause="Host remediation timeout",
            suggested_owner="Platform Team"
        )