from dataclasses import dataclass, field
from typing import Any


@dataclass
class DiagnosticReport:
    """
    ساختار استاندارد گزارش تشخیصی Cortana
    """

    name: str
    status: str

    total_tests: int = 0
    passed_tests: int = 0
    failed_tests: int = 0
    skipped_tests: int = 0

    issues: list[dict[str, Any]] = field(default_factory=list)

    children: dict[str, "DiagnosticReport"] = field(
        default_factory=dict
    )

    @property
    def accuracy(self):

        if self.total_tests == 0:
            return 0.0

        return (
            self.passed_tests / self.total_tests
        ) * 100