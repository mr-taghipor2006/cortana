import unittest

from tests.diagnostics.diagnostic_report import DiagnosticReport


class TestDiagnosticReport(unittest.TestCase):

    def test_default_values(self):

        report = DiagnosticReport(
            name="Core",
            status="PASS"
        )

        self.assertEqual(report.name, "Core")
        self.assertEqual(report.status, "PASS")
        self.assertEqual(report.total_tests, 0)
        self.assertEqual(report.passed_tests, 0)
        self.assertEqual(report.failed_tests, 0)
        self.assertEqual(report.skipped_tests, 0)
        self.assertEqual(report.accuracy, 0.0)

    def test_accuracy_calculation(self):

        report = DiagnosticReport(
            name="Core",
            status="PASS",
            total_tests=20,
            passed_tests=18
        )

        self.assertEqual(report.accuracy, 90.0)

    def test_accuracy_with_zero_tests(self):

        report = DiagnosticReport(
            name="Memory",
            status="NOT IMPLEMENTED"
        )

        self.assertEqual(report.accuracy, 0.0)

    def test_children_are_independent(self):

        core_report = DiagnosticReport(
            name="Core",
            status="PASS"
        )

        memory_report = DiagnosticReport(
            name="Memory",
            status="PASS"
        )

        core_report.children["Memory"] = memory_report

        self.assertIn("Memory", core_report.children)
        self.assertEqual(memory_report.name, "Memory")
        self.assertEqual(len(memory_report.children), 0)


if __name__ == "__main__":
    unittest.main()