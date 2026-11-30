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

    # Diagnostics that mean the fixture app never got going or never let go, not that a screen behaved wrongly.
    environment = (
        re.compile(
            r" : Failed to terminate org\.folio\.tests\.inboxfixture:\d+: "
            r"Failed to terminate org\.folio\.tests\.inboxfixture:\d+$"
        ),
        re.compile(r" : Application 'org\.folio\.tests\.inboxfixture' does not have a process ID$"),
    )

    def explains_every_failure():
        return bool(diagnostics) and all(
            any(signature.search(diagnostic) for signature in environment) for diagnostic in diagnostics
        )

    # A simulator stall leaves one test past its execution-time allowance: the test never asserts and the rest of
    # the suite passes. It runs in seconds on the same runtime elsewhere, so retry it on a fresh simulator; a real
    # hang repeats and still fails.
    timeouts = re.findall(
        r"^Test Case '([^'\n]+)' exceeded execution time allowance of .+$", log, re.MULTILINE
    )
    if timeouts:
        return len(timeouts) == 1 and (not diagnostics or explains_every_failure())

    # The fixture app can fail to launch or outlive its teardown after a long Duo run. Only those diagnostics count,
    # the summary must account for exactly the failed cases, and an assertion never matches.
    return (
        bool(failed)
        and len(failed) == len(diagnostics)
        and totals == {len(failed)}
        and explains_every_failure()
    )


if __name__ == "__main__":
    log = Path(sys.argv[1]).read_text(errors="replace")
    raise SystemExit(0 if should_retry(log) else 1)
