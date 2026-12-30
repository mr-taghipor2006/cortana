import unittest

from tests.diagnostics.diagnostic_report import DiagnosticReport
from tests.modules import test_core_diagnostic
from tests.system.system_diagnostic import CortanaSystemDiagnostic

class TestCortanaSystemDiagnostic(unittest.TestCase):

    def test_system_diagnostic_rejects_unknown_subsystem(self):

        unknown_report = DiagnosticReport(
            name="Unknown",
            status="PASS"
        )

        system_diagnostic = CortanaSystemDiagnostic()

        with self.assertRaises(ValueError):
            system_diagnostic.run_diagnostic({
                "Unknown": unknown_report
            })

    def test_system_diagnostic_does_not_modify_input(self):

        core_report = DiagnosticReport(
            name="Core",
            status="PASS"
        )

        subsystem_reports = {
            "Core": core_report
        }

        system_diagnostic = CortanaSystemDiagnostic()
        system_diagnostic.run_diagnostic(subsystem_reports)

        self.assertEqual(
            list(subsystem_reports.keys()),
            ["Core"]
        )

    def test_system_status_is_fail_when_subsystem_fails(self):

        core_report = DiagnosticReport(
            name="Core",
            status="PASS"
        )

        memory_report = DiagnosticReport(
            name="Memory",
            status="FAIL"
        )

        system_diagnostic = CortanaSystemDiagnostic()

        report = system_diagnostic.run_diagnostic({
            "Core": core_report,
            "Memory": memory_report
        })

        self.assertEqual(report.status, "FAIL")

    def test_system_report_aggregates_multiple_subsystems(self):

        core_report = DiagnosticReport(
            name="Core",
            status="PASS",
            total_tests=10,
            passed_tests=9,
            failed_tests=1
        )

        memory_report = DiagnosticReport(
            name="Memory",
            status="WARNING",
            total_tests=5,
            passed_tests=3,
            failed_tests=1,
            skipped_tests=1
        )

        system_diagnostic = CortanaSystemDiagnostic()

        report = system_diagnostic.run_diagnostic({
            "Core": core_report,
            "Memory": memory_report
        })

        self.assertEqual(report.total_tests, 15)
        self.assertEqual(report.passed_tests, 12)
        self.assertEqual(report.failed_tests, 2)
        self.assertEqual(report.skipped_tests, 1)

    def test_system_report_aggregates_statistics(self):

        core_report = DiagnosticReport(
            name="Core",
            status="WARNING",
            total_tests=10,
            passed_tests=7,
            failed_tests=2,
            skipped_tests=1
        )

        system_diagnostic = CortanaSystemDiagnostic()
        report = system_diagnostic.run_diagnostic({"Core": core_report})

        self.assertEqual(report.total_tests, 10)
        self.assertEqual(report.passed_tests, 7)
        self.assertEqual(report.failed_tests, 2)
        self.assertEqual(report.skipped_tests, 1)

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        core_diagnostic = test_core_diagnostic.TestCortanaCoreDiagnostic()
        core_report = core_diagnostic.run_diagnostic()

        system_diagnostic = CortanaSystemDiagnostic()
        cls.report = system_diagnostic.run_diagnostic({"Core": core_report})

    def test_system_report_structure(self):

        report = self.report

        self.assertEqual(report.name, "System")
        self.assertEqual(report.status, "WARNING")

        self.assertEqual(len(report.children), 8)

        self.assertIn("Core", report.children)
        self.assertIn("Memory", report.children)

        self.assertEqual(
            report.children["Core"].status,
            "PASS"
        )

        self.assertEqual(
            report.children["Memory"].status,
            "NOT IMPLEMENTED"
        )

    def test_system_report_contains_core_details(self):

        core_report = self.report.children["Core"]

        self.assertEqual(core_report.total_tests, 22)
        self.assertEqual(core_report.passed_tests, 22)
        self.assertEqual(core_report.failed_tests, 0)

        self.assertIn("Brain", core_report.children)

        brain_report = core_report.children["Brain"]

        self.assertEqual(brain_report.status, "PASS")
        self.assertEqual(brain_report.total_tests, 5)

    def test_system_diagnostic(self):

        self.assertNotEqual(
            self.report.status,
            "FAIL",
            "Cortana system diagnostic failed."
        )


if __name__ == "__main__":
    unittest.main()