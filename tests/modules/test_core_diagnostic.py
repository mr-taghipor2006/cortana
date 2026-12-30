import unittest


from tests.diagnostics.diagnostic_test_result import DiagnosticTestResult
from tests.diagnostics.diagnostic_report import DiagnosticReport


class TestCortanaCoreDiagnostic(unittest.TestCase):

    MODULE_TESTS = {
        "Brain": "tests.modules.test_brain",
        "Request": "tests.modules.test_request",
        "RequestTracker": "tests.modules.test_request_tracker",
        "Orchestrator": "tests.modules.test_orchestrator",
    }

    def test_diagnostic_result_captures_failure(self):

        class SampleTest(unittest.TestCase):

            def runTest(self):
                self.fail("Simulated diagnostic failure.")

        result = DiagnosticTestResult()
        SampleTest().run(result)

        self.assertEqual(len(result.diagnostic_details), 1)

        issue = result.diagnostic_details[0]

        self.assertEqual(issue["type"], "FAILURE")
        self.assertEqual(issue["exception"], "AssertionError")
        self.assertEqual(
            issue["message"],
            "Simulated diagnostic failure."
        )

        self.assertIn(
            "AssertionError",
            issue["traceback"]
        )

        self.assertIn(
            "runTest",
            issue["traceback"]
        )
        
    def test_diagnostic_result_captures_error(self):

        class SampleTest(unittest.TestCase):

            def runTest(self):
                raise RuntimeError("Simulated runtime error.")

        result = DiagnosticTestResult()
        SampleTest().run(result)

        self.assertEqual(len(result.diagnostic_details), 1)

        issue = result.diagnostic_details[0]

        self.assertEqual(issue["type"], "ERROR")
        self.assertEqual(issue["exception"], "RuntimeError")
        self.assertEqual(
            issue["message"],
            "Simulated runtime error."
        )

        self.assertIn(
            "RuntimeError",
            issue["traceback"]
        )
        
    def run_diagnostic(self):

        loader = unittest.defaultTestLoader
        module_results = {}
        diagnostic_issues = []
        
        total_tests = 0
        total_correct = 0
        total_failed = 0
        total_skipped = 0

        print("\n========== CORTANA CORE DIAGNOSTIC ==========\n")

        print(
            f"{'Module':<18}"
            f"{'Status':<12}"
            f"{'Quantity':>12}"
            f"{'Correct':>12}"
            f"{'Failed':>10}"
            f"{'Accuracy':>12}"
        )

        print("-" * 76)

        for module_name, test_path in self.MODULE_TESTS.items():

            suite = loader.loadTestsFromName(test_path)

            result = DiagnosticTestResult()
            suite.run(result)

            quantity = result.testsRun
            failed = len(result.failures) + len(result.errors)
            skipped = len(result.skipped)
            correct = quantity - failed - skipped

            if quantity == 0:
                status = "NOT IMPLEMENTED"
            elif failed > 0:
                status = "FAIL"
            elif skipped > 0:
                status = "WARNING"
            else:
                status = "PASS"

            accuracy = (
                (correct / quantity) * 100
                if quantity > 0
                else 0
            )

            
            module_results[module_name] = DiagnosticReport(
                name=module_name,
                status=status,
                total_tests=quantity,
                passed_tests=correct,
                failed_tests=failed,
                skipped_tests=skipped,
                issues=result.diagnostic_details
            )

            diagnostic_issues.extend(result.diagnostic_details)

            total_tests += quantity
            total_correct += correct
            total_failed += failed
            total_skipped += skipped

            print(
                f"{module_name:<18}"
                f"{status:<12}"
                f"{quantity:>12}"
                f"{correct:>12}"
                f"{failed:>10}"
                f"{accuracy:>11.1f}%"
            )

            for test, error in result.errors:
                print(f"\nERROR: {test}\n{error}")

            for test, failure in result.failures:
                print(f"\nFAILURE: {test}\n{failure}")

        overall_accuracy = (
            (total_correct / total_tests) * 100
            if total_tests > 0
            else 0
        )

        if any(
            item.status == "FAIL"
            for item in module_results.values()
        ):
            core_status = "FAIL"

        elif any(
            item.status in ("WARNING", "NOT IMPLEMENTED")
            for item in module_results.values()
        ):
            core_status = "WARNING"

        else:
            core_status = "PASS"

        
        report = DiagnosticReport(
            name="Core",
            status=core_status,
            total_tests=total_tests,
            passed_tests=total_correct,
            failed_tests=total_failed,
            skipped_tests=total_skipped,
            issues=diagnostic_issues,
            children=module_results
        )

        print("\n" + "=" * 76)
        print("\n[CORE DIAGNOSTIC SUMMARY]\n")

        print(f"Total Tests:       {total_tests}")
        print(f"Correct Tests:     {total_correct}")
        print(f"Failed Tests:      {total_failed}")
        print(f"Skipped Tests:     {total_skipped}")
        print(f"Overall Accuracy:  {overall_accuracy:.1f}%")

        print("\nCORE STATUS:", core_status)
        print("\n========== CORE DIAGNOSTIC COMPLETE ==========\n")

        return report

    def test_core_diagnostic(self):

        report = self.run_diagnostic()

        self.assertNotEqual(
            report.status,
            "FAIL",
            "Core subsystem diagnostic failed."
        )


if __name__ == "__main__":
    unittest.main()
