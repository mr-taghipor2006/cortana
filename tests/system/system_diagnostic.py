from tests.diagnostics.diagnostic_report import DiagnosticReport


class CortanaSystemDiagnostic:
    """
    مسئول بررسی وضعیت کلی زیرسیستم‌های Cortana
    """

    SUBSYSTEMS = [
        "Core",
        "Memory",
        "Perception",
        "Planning",
        "Action",
        "Device",
        "Interface",
        "Security",
    ]

    def run_diagnostic(
        self,
        subsystem_reports: dict[str, DiagnosticReport]
    ):

        unknown_subsystems = (
            set(subsystem_reports) - set(self.SUBSYSTEMS)
        )

        if unknown_subsystems:
            raise ValueError(
                f"Unknown subsystems: {', '.join(sorted(unknown_subsystems))}"
            )

        subsystem_reports = subsystem_reports.copy()

        print("\n========== CORTANA SYSTEM DIAGNOSTIC ==========\n")

        
        for subsystem in self.SUBSYSTEMS:

            if subsystem not in subsystem_reports:
                subsystem_reports[subsystem] = DiagnosticReport(
                    name=subsystem,
                    status="NOT IMPLEMENTED"
                )

        subsystem_results = {
            name: report.status
            for name, report in subsystem_reports.items()
        }

        print("\n[SYSTEM SUBSYSTEM STATUS]\n")

        for subsystem, status in subsystem_results.items():
            print(f"{subsystem:<15} {status}")

        if any(
            status == "FAIL"
            for status in subsystem_results.values()
        ):
            system_status = "FAIL"

        elif any(
            status in ("WARNING", "NOT IMPLEMENTED")
            for status in subsystem_results.values()
        ):
            system_status = "WARNING"

        else:
            system_status = "PASS"

        total_tests = sum(
            item.total_tests
            for item in subsystem_reports.values()
        )

        passed_tests = sum(
            item.passed_tests
            for item in subsystem_reports.values()
        )

        failed_tests = sum(
            item.failed_tests
            for item in subsystem_reports.values()
        )

        skipped_tests = sum(
            item.skipped_tests
            for item in subsystem_reports.values()
        )

        diagnostic_issues = []

        for item in subsystem_reports.values():
            diagnostic_issues.extend(item.issues)

        report = DiagnosticReport(
            name="System",
            status=system_status,
            total_tests=total_tests,
            passed_tests=passed_tests,
            failed_tests=failed_tests,
            skipped_tests=skipped_tests,
            issues=diagnostic_issues,
            children=subsystem_reports
        )

        print("\nSYSTEM STATUS:", system_status)
        print("\n========== CORTANA SYSTEM DIAGNOSTIC COMPLETE ==========\n")

        return report