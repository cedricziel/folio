import re
import sys
from pathlib import Path


def should_retry(log):
    if "** TEST EXECUTE FAILED **" not in log:
        return False

    diagnostics = re.findall(r"^.*:\d+(?::\d+)?: error: (.+)$", log, re.MULTILINE)
    failed = re.findall(r"^Test Case '([^'\n]+)' failed \(", log, re.MULTILINE)
    runner_errors = re.findall(r"^\s*NavigationTests-Runner .* encountered an error (.+)$", log, re.MULTILINE)
    if runner_errors:
        return (
            len(runner_errors) == 1
            and "operation never finished bootstrapping" in runner_errors[0]
            and "XCTWaiter(StallHandling) handleStalledWait" in runner_errors[0]
            and not diagnostics
            and not re.search(r"^Test Case '.*' (started|passed|failed|skipped)", log, re.MULTILINE)
        )

    totals = {int(count) for count in re.findall(r"\b(\d+) failures? \(\d+ unexpected\)", log)}

    # The fixture app can fail to launch or outlive its teardown after a long Duo run. Neither says anything about
    # how a screen behaved, so both may be retried; an assertion diagnostic never matches either.
    termination = re.compile(
        r" : Failed to terminate org\.folio\.tests\.inboxfixture:\d+: "
        r"Failed to terminate org\.folio\.tests\.inboxfixture:\d+$"
    )
    launch_failure = re.compile(r" : Application 'org\.folio\.tests\.inboxfixture' does not have a process ID$")

    def unexplained_failures():
        """True when a failure the log reports has no environment diagnostic explaining it."""
        if len(failed) > len(diagnostics):
            return True
        if any(
            not any(diagnostic.startswith(f"{case} :") for diagnostic in diagnostics)
            for case in failed
        ):
            return True
        return not all(
            termination.search(diagnostic) or launch_failure.search(diagnostic)
            for diagnostic in diagnostics
        )

    # A simulator stall leaves one test past its execution-time allowance: the test never asserts and the rest of
    # the suite passes. It runs in seconds on the same runtime elsewhere, so retry it on a fresh simulator; a real
    # hang repeats and still fails. The log must explain every failure it reports, whether or not it prints a stall.
    timeouts = re.findall(
        r"^Test Case '([^'\n]+)' exceeded execution time allowance of .+$", log, re.MULTILINE
    )
    if timeouts:
        return (
            len(timeouts) == 1
            and not unexplained_failures()
            and (not totals or totals == {len(failed)})
        )

    # Without a stall only fixture teardown retries: a launch failure always runs into the stall path first.
    return (
        bool(failed)
        and len(failed) == len(diagnostics)
        and totals == {len(failed)}
        and all(termination.search(diagnostic) for diagnostic in diagnostics)
    )


if __name__ == "__main__":
    log = Path(sys.argv[1]).read_text(errors="replace")
    raise SystemExit(0 if should_retry(log) else 1)
