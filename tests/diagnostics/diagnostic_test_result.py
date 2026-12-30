import unittest
import traceback


class DiagnosticTestResult(unittest.TestResult):

    def __init__(self):
        super().__init__()
        self.diagnostic_details = []

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._record_issue(test, err, "FAILURE")

    def addError(self, test, err):
        super().addError(test, err)
        self._record_issue(test, err, "ERROR")

    def _record_issue(self, test, err, issue_type):

        self.diagnostic_details.append({
            "test": test.id(),
            "type": issue_type,
            "exception": err[0].__name__,
            "message": str(err[1]),
            "traceback": "".join(
                traceback.format_exception(*err)
            ),
        })