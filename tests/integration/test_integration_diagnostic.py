import unittest

from tests.diagnostics.diagnostic_report import DiagnosticReport

from tests.integration.integration_diagnostic import (
    CortanaIntegrationDiagnostic
)

from tests.integration.core_request_flow_diagnostic import (
    CoreRequestFlowDiagnostic
)


class TestCortanaIntegrationDiagnostic(unittest.TestCase):

    def setUp(self):
        self.diagnostic = CortanaIntegrationDiagnostic()
        
    def test_integration_diagnostic_rejects_unknown_integration(self):

        unknown_report = DiagnosticReport(
            name="Unknown Integration",
            status="PASS"
        )

        with self.assertRaises(ValueError):
            self.diagnostic.run_diagnostic({
                "Unknown Integration": unknown_report
            })
             
    def test_integration_diagnostic_does_not_modify_input(self):

        integration_reports = {}

        original_reports = integration_reports.copy()

        self.diagnostic.run_diagnostic(integration_reports)

        self.assertEqual(
            integration_reports,
            original_reports
        )
         
    def test_integration_status_is_fail_when_integration_fails(self):

        failed_report = DiagnosticReport(
            name="Core Request Flow",
            status="FAIL",
            total_tests=5,
            passed_tests=3,
            failed_tests=2
        )

        report = self.diagnostic.run_diagnostic({
            "Core Request Flow": failed_report
        })

        self.assertEqual(report.status, "FAIL")
         
    def test_integration_report_aggregates_statistics(self):

        integration_report = DiagnosticReport(
            name="Core Request Flow",
            status="PASS",
            total_tests=10,
            passed_tests=8,
            failed_tests=1,
            skipped_tests=1
        )

        report = self.diagnostic.run_diagnostic({
            "Core Request Flow": integration_report
        })

        self.assertEqual(report.total_tests, 10)
        self.assertEqual(report.passed_tests, 8)
        self.assertEqual(report.failed_tests, 1)
        self.assertEqual(report.skipped_tests, 1)
         
    def test_integration_status_is_warning_when_integration_warns(self):

        warning_report = DiagnosticReport(
            name="Core Request Flow",
            status="WARNING",
            total_tests=5,
            passed_tests=4,
            failed_tests=0,
            skipped_tests=1
        )

        report = self.diagnostic.run_diagnostic({
            "Core Request Flow": warning_report
        })

        self.assertEqual(report.status, "WARNING")
         
    def test_integration_status_is_warning_when_not_implemented(self):

        report = self.diagnostic.run_diagnostic({})

        self.assertEqual(report.status, "WARNING")

        self.assertEqual(
            report.children["Core Request Flow"].status,
            "NOT IMPLEMENTED"
        )
         
    def test_integration_report_aggregates_issues(self):

        integration_issue = {
            "test": "Core Request Flow",
            "type": "ERROR",
            "exception": "IntegrationError",
            "message": "Core Request Flow failed.",
            "traceback": "Simulated integration failure."
        }

        integration_report = DiagnosticReport(
            name="Core Request Flow",
            status="FAIL",
            issues=[integration_issue]
        )

        report = self.diagnostic.run_diagnostic({
            "Core Request Flow": integration_report
        })

        self.assertEqual(
            report.issues,
            [integration_issue]
        )
         
    def test_integration_report_contains_children(self):

        integration_report = DiagnosticReport(
            name="Core Request Flow",
            status="PASS"
        )

        report = self.diagnostic.run_diagnostic({
            "Core Request Flow": integration_report
        })

        self.assertIn(
            "Core Request Flow",
            report.children
        )

        self.assertIs(
            report.children["Core Request Flow"],
            integration_report
        )
         
    def test_integration_diagnostic_runs_real_core_request_flow(self):

        core_flow_diagnostic = CoreRequestFlowDiagnostic()

        core_flow_report = core_flow_diagnostic.run_diagnostic()

        integration_report = self.diagnostic.run_diagnostic({
            "Core Request Flow": core_flow_report
        })

        self.assertEqual(
            core_flow_report.total_tests,
            3
        )

        self.assertEqual(
            core_flow_report.passed_tests,
            3
        )

        self.assertEqual(
            core_flow_report.failed_tests,
            0
        )

        self.assertEqual(
            core_flow_report.status,
            "PASS"
        )

        self.assertEqual(
            integration_report.status,
            "PASS"
        )

        self.assertIs(
            integration_report.children["Core Request Flow"],
            core_flow_report
        )