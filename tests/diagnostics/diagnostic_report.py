from dataclasses import dataclass, field
from typing import Any, ClassVar

@dataclass
class DiagnosticReport:
    """
    ساختار استاندارد گزارش تشخیصی Cortana
    """

    VALID_STATUSES: ClassVar[frozenset[str]] = frozenset({
        "PASS",
        "FAIL",
        "WARNING",
        "NOT IMPLEMENTED",
    })
    
    VALID_ISSUE_TYPES: ClassVar[frozenset[str]] = frozenset({
        "FAILURE",
        "ERROR",
    })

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
         
    def __post_init__(self):
        
        if not isinstance(self.name, str):
            raise TypeError("Diagnostic name must be a string.")

        if not self.name.strip():
            raise ValueError("Diagnostic name cannot be empty.")
         
        if not isinstance(self.status, str):
            raise TypeError("Diagnostic status must be a string.")

        if self.status not in self.VALID_STATUSES:
            raise ValueError(
                f"Invalid diagnostic status: {self.status}"
            )
            
        if not isinstance(self.issues, list):
            raise TypeError(
                "Diagnostic issues must be a list."
            )
 
        for index, issue in enumerate(self.issues):

            if not isinstance(issue, dict):
                raise TypeError(
                    f"Diagnostic issue at index {index} must be a dictionary."
                )

        required_issue_keys = {
            "test",
            "type",
            "exception",
            "message",
            "traceback",
        }

        for index, issue in enumerate(self.issues):

            if set(issue.keys()) != required_issue_keys:
                raise ValueError(
                    f"Diagnostic issue at index {index} "
                    "has an invalid structure."
                ) 
                
        issue_string_fields = {
            "test",
            "type",
            "exception",
            "message",
            "traceback",
        }

        for index, issue in enumerate(self.issues):

            for key in issue_string_fields:

                if not isinstance(issue[key], str):
                    raise TypeError(
                        f"Diagnostic issue field '{key}' "
                        f"at index {index} must be a string."
                    )
                    
                if key == "type" and issue[key] not in self.VALID_ISSUE_TYPES:
                    raise ValueError(
                        f"Invalid diagnostic issue type: {issue[key]}"
                    )
                    
        if not isinstance(self.children, dict):
            raise TypeError(
                "Diagnostic children must be a dictionary."
            )
            
        for key in self.children:

            if not isinstance(key, str):
                raise TypeError(
                    "Diagnostic child keys must be strings."
                )

            if not key.strip():
                raise ValueError(
                    "Diagnostic child keys cannot be empty."
                )

        for key, child in self.children.items():

            if not isinstance(child, DiagnosticReport):
                raise TypeError(
                    f"Diagnostic child '{key}' must be a DiagnosticReport."
                )

            if child is self:
                raise ValueError(
                    f"Diagnostic report '{self.name}' cannot reference itself."
                )
                
        visited = set()
        active = set()

        def has_cycle(report):

            report_id = id(report)

            if report_id in active:
                return True

            if report_id in visited:
                return False

            visited.add(report_id)
            active.add(report_id)

            for child in report.children.values():

                if has_cycle(child):
                    return True

            active.remove(report_id)

            return False

        if has_cycle(self):
            raise ValueError(
                "Circular references detected in diagnostic reports."
            )
        
        counters = {
            "total_tests": self.total_tests,
            "passed_tests": self.passed_tests,
            "failed_tests": self.failed_tests,
            "skipped_tests": self.skipped_tests,
        }

        for name, value in counters.items():

            if type(value) is not int:
                raise TypeError(
                    f"{name} must be an integer."
                )

            if value < 0:
                raise ValueError(
                    f"{name} cannot be negative."
                )
                
        classified_tests = (
            self.passed_tests
            + self.failed_tests
            + self.skipped_tests
        )

        if classified_tests != self.total_tests:
            raise ValueError(
                "The sum of passed, failed, and skipped tests "
                "must equal total_tests."
            )