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
            passed_tests=18,
            failed_tests=2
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
     
    def test_invalid_children_types_are_rejected(self):

        invalid_children = [
            [],
            "invalid",
            123,
            None,
            True,
        ]

        for children in invalid_children:

            with self.subTest(children=children):

                with self.assertRaises(TypeError):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        children=children
                    )
                    
    def test_invalid_children_keys_are_rejected(self):

        invalid_keys = [
            "",
            "   ",
            123,
            None,
            True,
        ]

        for key in invalid_keys:

            with self.subTest(key=key):

                with self.assertRaises((TypeError, ValueError)):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        children={key: DiagnosticReport(
                            name="Memory",
                            status="PASS"
                        )}
                    )
                    
    def test_invalid_children_values_are_rejected(self):

        invalid_values = [
            {},
            [],
            "invalid",
            123,
            None,
            True,
        ]

        for value in invalid_values:

            with self.subTest(value=value):

                with self.assertRaises(TypeError):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        children={"Memory": value}
                    )
     
    def test_negative_counters_are_rejected(self):

        counters = {
            "total_tests": -1,
            "passed_tests": -1,
            "failed_tests": -1,
            "skipped_tests": -1,
        }

        for counter, value in counters.items():

            with self.subTest(counter=counter):

                with self.assertRaises(ValueError):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        **{counter: value}
                    )

    def test_invalid_counter_types_are_rejected(self):

        invalid_values = [1.5, "5", True, None]

        for value in invalid_values:

            with self.subTest(value=value):

                with self.assertRaises(TypeError):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        total_tests=value
                    )
    
    def test_inconsistent_counters_are_rejected(self):

        invalid_reports = [
            {
                "total_tests": 10,
                "passed_tests": 8,
                "failed_tests": 1,
                "skipped_tests": 0,
            },
            {
                "total_tests": 10,
                "passed_tests": 8,
                "failed_tests": 3,
                "skipped_tests": 0,
            },
        ]

        for counters in invalid_reports:

            with self.subTest(counters=counters):

                with self.assertRaises(ValueError):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        **counters
                    )                
    def test_invalid_names_are_rejected(self):

        invalid_names = [
            "",
            "   ",
            123,
            None,
            True,
        ]

        for name in invalid_names:

            with self.subTest(name=name):

                with self.assertRaises((TypeError, ValueError)):
                    DiagnosticReport(
                        name=name,
                        status="PASS"
                    )
                    
    def test_invalid_issues_types_are_rejected(self):

        invalid_issues = [
            {},
            "error",
            123,
            None,
            True,
        ]

        for issues in invalid_issues:

            with self.subTest(issues=issues):

                with self.assertRaises(TypeError):
                    DiagnosticReport(
                        name="Core",
                        status="PASS",
                        issues=issues
                    )
                    
    def test_invalid_issue_items_are_rejected(self):

        invalid_issues = [
            ["error"],
            [123],
            [None],
            [True],
            [{"error": "Something went wrong"}, "invalid"],
        ]

        for issues in invalid_issues:

            with self.subTest(issues=issues):

                with self.assertRaises(TypeError):
                    DiagnosticReport(
                        name="Core",
                        status="FAIL",
                        issues=issues
                    )
                    
    def test_invalid_issue_structures_are_rejected(self):

        invalid_issues = [
            {},
            {"test": "test_example"},
            {
                "test": "test_example",
                "type": "FAILURE",
                "exception": "AssertionError",
                "message": "Failed",
            },
            {
                "test": "test_example",
                "type": "FAILURE",
                "exception": "AssertionError",
                "message": "Failed",
                "traceback": "...",
                "extra": "invalid",
            },
        ]

        for issue in invalid_issues:

            with self.subTest(issue=issue):

                with self.assertRaises(ValueError):
                    DiagnosticReport(
                        name="Core",
                        status="FAIL",
                        issues=[issue]
                    )
                    
    def test_invalid_issue_value_types_are_rejected(self):

        valid_issue = {
            "test": "test_example",
            "type": "FAILURE",
            "exception": "AssertionError",
            "message": "Failed",
            "traceback": "...",
        }

        invalid_values = [
            ("test", 123),
            ("type", 123),
            ("exception", None),
            ("message", True),
            ("traceback", 123),
        ]

        for key, value in invalid_values:

            with self.subTest(key=key, value=value):

                issue = valid_issue.copy()
                issue[key] = value

                with self.assertRaises(TypeError):
                    DiagnosticReport(
                        name="Core",
                        status="FAIL",
                        issues=[issue]
                    )
                    
    def test_invalid_issue_types_are_rejected(self):

        valid_issue = {
            "test": "test_example",
            "type": "FAILURE",
            "exception": "AssertionError",
            "message": "Failed",
            "traceback": "...",
        }

        invalid_types = [
            "",
            "FAIL",
            "WARNING",
            "ERRORS",
            "failure",
        ]

        for issue_type in invalid_types:

            with self.subTest(issue_type=issue_type):

                issue = valid_issue.copy()
                issue["type"] = issue_type

                with self.assertRaises(ValueError):
                    DiagnosticReport(
                        name="Core",
                        status="FAIL",
                        issues=[issue]
                    )
    
    def test_self_reference_is_rejected(self):

        report = DiagnosticReport(
            name="Core",
            status="PASS"
        )

        report.children["Core"] = report

        with self.assertRaises(ValueError):
            report.__post_init__()
            
    def test_indirect_reference_cycle_is_rejected(self):

        core_report = DiagnosticReport(
            name="Core",
            status="PASS"
        )

        memory_report = DiagnosticReport(
            name="Memory",
            status="PASS"
        )

        core_report.children["Memory"] = memory_report
        memory_report.children["Core"] = core_report

        with self.assertRaises(ValueError):
            core_report.__post_init__()
                    
if __name__ == "__main__":
    unittest.main()
    