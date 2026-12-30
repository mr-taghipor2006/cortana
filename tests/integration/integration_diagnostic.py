from tests.diagnostics.diagnostic_report import DiagnosticReport


class CortanaIntegrationDiagnostic:
    """
    مسئول بررسی ارتباط و همکاری بین زیرسیستم‌های Cortana
    """

    INTEGRATIONS = [
        "Core Request Flow",
    ]

    def run_diagnostic(
        self,
        integration_reports: dict[str, DiagnosticReport]
    ):

        unknown_integrations = (
            set(integration_reports) - set(self.INTEGRATIONS)
        )

        if unknown_integrations:
            raise ValueError(
                f"Unknown integrations: "
                f"{', '.join(sorted(unknown_integrations))}"
            )
        integration_reports = integration_reports.copy()
        
        for integration in self.INTEGRATIONS:

            if integration not in integration_reports:
                integration_reports[integration] = DiagnosticReport(
                    name=integration,
                    status="NOT IMPLEMENTED"
                )

        integration_results = {
            name: report.status
            for name, report in integration_reports.items()
        }

        if any(
            status == "FAIL"
            for status in integration_results.values()
        ):
            integration_status = "FAIL"

        elif any(
            status in ("WARNING", "NOT IMPLEMENTED")
            for status in integration_results.values()
        ):
            integration_status = "WARNING"

        else:
            integration_status = "PASS"               
         
        total_tests = sum(
            item.total_tests
            for item in integration_reports.values()
        )

        passed_tests = sum(
            item.passed_tests
            for item in integration_reports.values()
        )

        failed_tests = sum(
            item.failed_tests
            for item in integration_reports.values()
        )

        skipped_tests = sum(
            item.skipped_tests
            for item in integration_reports.values()
        )
         
        diagnostic_issues = []

        for item in integration_reports.values():
            diagnostic_issues.extend(item.issues)
         
        report = DiagnosticReport(
            name="Integration",
            status=integration_status,
            total_tests=total_tests,
            passed_tests=passed_tests,
            failed_tests=failed_tests,
            skipped_tests=skipped_tests,
            issues=diagnostic_issues,
            children=integration_reports
        )

        return report