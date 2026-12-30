import unittest

from tests.diagnostics.diagnostic_test_result import DiagnosticTestResult
from tests.diagnostics.diagnostic_report import DiagnosticReport


class CoreRequestFlowDiagnostic:

    def run_diagnostic(self):

        loader = unittest.defaultTestLoader

        suite = loader.loadTestsFromName(
            "tests.integration.test_core_request_flow"
        )

        result = DiagnosticTestResult()
        suite.run(result)

        total_tests = result.testsRun
        failed_tests = len(result.failures) + len(result.errors)
        skipped_tests = len(result.skipped)
        passed_tests = total_tests - failed_tests - skipped_tests

        if total_tests == 0:
            status = "NOT IMPLEMENTED"
        elif failed_tests > 0:
            status = "FAIL"
        elif skipped_tests > 0:
            status = "WARNING"
        else:
            status = "PASS"

        report = DiagnosticReport(
            name="Core Request Flow",
            status=status,
            total_tests=total_tests,
            passed_tests=passed_tests,
            failed_tests=failed_tests,
            skipped_tests=skipped_tests,
            issues=result.diagnostic_details
        )

        return report