import unittest

from duo_navigation_retry import should_retry


BOOTSTRAP_FAILURE = """NavigationTests-Runner (38368) encountered an error (Early unexpected exit, operation never finished bootstrapping - no restart will be attempted. (Underlying Error: The test runner crashed while preparing to run tests: NavigationTests-Runner at -[XCTWaiter(StallHandling) handleStalledWait:]))
** TEST EXECUTE FAILED **
"""
LAUNCH_FAILURE = """/fixture/NavigationTests.swift:70: error: -[NavigationTests.NavigationTests testInboxOpensAnotherDocumentAfterReturning] : Failed to terminate org.folio.tests.inboxfixture:39833: Failed to terminate org.folio.tests.inboxfixture:0
Test Case '-[NavigationTests.NavigationTests testInboxOpensAnotherDocumentAfterReturning]' failed (134.722 seconds).
Executed 13 tests, with 3 tests skipped and 1 failure (0 unexpected)
** TEST EXECUTE FAILED **
"""
ASSERTION_FAILURE = """/fixture/NavigationTests.swift:74: error: -[NavigationTests.NavigationTests testInboxOpensAnotherDocumentAfterReturning] : XCTAssertTrue failed
Test Case '-[NavigationTests.NavigationTests testInboxOpensAnotherDocumentAfterReturning]' failed (12.000 seconds).
** TEST EXECUTE FAILED **
"""
STALLED_TEST = """Test Case '-[NavigationTests.CustomMetadataWorkflowUITests testChoosesMetadataTriggerAndExactValueCondition]' exceeded execution time allowance of 3 minutes. The test may have hung; check Xcode's test report for additional diagnostics. If the test requires additional time, use -[XCTestCase executionTimeAllowance] or one of xcodebuild's command-line overrides.
** TEST EXECUTE FAILED **
"""
MIXED_FAILURE = """\
/fixture/NavigationTests.swift:70: error: -[NavigationTests.NavigationTests testDocumentNotes] : Failed to terminate org.folio.tests.inboxfixture:39833: Failed to terminate org.folio.tests.inboxfixture:0
Test Case '-[NavigationTests.NavigationTests testDocumentNotes]' failed (134.722 seconds).
/fixture/NavigationTests.swift:196: error: -[NavigationTests.NavigationTests testCompactHandoff] : XCTAssertTrue failed
Test Case '-[NavigationTests.NavigationTests testCompactHandoff]' failed (12.000 seconds).
Executed 24 tests, with 3 tests skipped and 2 failures (0 unexpected)
** TEST EXECUTE FAILED **
"""
STALLED_LAUNCH = """Test Case '-[NavigationTests.NavigationTests testALateSavedViewResponseDoesNotOverrideALaterChoice]' exceeded execution time allowance of 3 minutes. The test may have hung; check Xcode's test report for additional diagnostics. If the test requires additional time, use -[XCTestCase executionTimeAllowance] or one of xcodebuild's command-line overrides.
/fixture/NavigationTests.swift:188: error: -[NavigationTests.NavigationTests testALateSavedViewResponseDoesNotOverrideALaterChoice] : Application 'org.folio.tests.inboxfixture' does not have a process ID
** TEST EXECUTE FAILED **
"""


class DuoNavigationRetryTests(unittest.TestCase):
    def test_bootstrap_crash_before_tests_qualifies(self):
        self.assertTrue(should_retry(BOOTSTRAP_FAILURE))

    def test_bootstrap_diagnostic_after_a_test_started_does_not_qualify(self):
        started = "Test Case '-[NavigationTests.NavigationTests testInbox]' started.\n"
        self.assertFalse(should_retry(started + BOOTSTRAP_FAILURE))

    def test_fixture_termination_as_sole_failure_qualifies(self):
        self.assertTrue(should_retry(LAUNCH_FAILURE))

    def test_assertion_failure_does_not_qualify(self):
        self.assertFalse(should_retry(ASSERTION_FAILURE))

    def test_fixture_termination_with_an_assertion_failure_does_not_qualify(self):
        self.assertFalse(should_retry(MIXED_FAILURE))

    def test_a_multi_failure_summary_does_not_qualify(self):
        self.assertFalse(should_retry(LAUNCH_FAILURE.replace("1 failure", "2 failures")))

    def test_incomplete_failure_log_does_not_qualify(self):
        self.assertFalse(should_retry(BOOTSTRAP_FAILURE.replace("** TEST EXECUTE FAILED **", "")))

    def test_two_fixture_terminations_qualify(self):
        log = """\
/fixture/NavigationTests.swift:70: error: -[NavigationTests.NavigationTests testDocumentNotes] : Failed to terminate org.folio.tests.inboxfixture:39833: Failed to terminate org.folio.tests.inboxfixture:0
Test Case '-[NavigationTests.NavigationTests testDocumentNotes]' failed (134.722 seconds).
/fixture/NavigationTests.swift:196: error: -[NavigationTests.NavigationTests testCompactHandoff] : Failed to terminate org.folio.tests.inboxfixture:4141: Failed to terminate org.folio.tests.inboxfixture:0
Test Case '-[NavigationTests.NavigationTests testCompactHandoff]' failed (134.722 seconds).
Executed 24 tests, with 3 tests skipped and 2 failures (0 unexpected)
** TEST EXECUTE FAILED **
"""
        self.assertTrue(should_retry(log))

    def test_a_single_stalled_test_qualifies(self):
        self.assertTrue(should_retry(STALLED_TEST))

    def test_a_stalled_test_whose_fixture_never_launched_qualifies(self):
        self.assertTrue(should_retry(STALLED_LAUNCH))

    def test_a_bare_fixture_launch_failure_does_not_qualify(self):
        log = """\
/fixture/NavigationTests.swift:188: error: -[NavigationTests.NavigationTests testX] : Application 'org.folio.tests.inboxfixture' does not have a process ID
Test Case '-[NavigationTests.NavigationTests testX]' failed (12.000 seconds).
Executed 24 tests, with 3 tests skipped and 1 failure (0 unexpected)
** TEST EXECUTE FAILED **
"""
        self.assertFalse(should_retry(log))

    def test_a_stall_with_an_unexplained_failure_does_not_qualify(self):
        log = STALLED_TEST.replace(
            "** TEST EXECUTE FAILED **",
            "Executed 24 tests, with 3 tests skipped and 2 failures (0 unexpected)\n** TEST EXECUTE FAILED **",
        )
        self.assertFalse(should_retry(log))

    def test_a_failed_test_without_its_own_diagnostic_does_not_qualify(self):
        log = """\
Test Case '-[NavigationTests.NavigationTests testStall]' exceeded execution time allowance of 3 minutes.
/fixture/NavigationTests.swift:188: error: -[NavigationTests.NavigationTests testStall] : Application 'org.folio.tests.inboxfixture' does not have a process ID
Test Case '-[NavigationTests.NavigationTests testOther]' failed (12.000 seconds).
Executed 24 tests, with 1 failure (0 unexpected)
** TEST EXECUTE FAILED **
"""
        self.assertFalse(should_retry(log))

    def test_a_stall_next_to_an_assertion_failure_does_not_qualify(self):
        self.assertFalse(should_retry(STALLED_TEST + ASSERTION_FAILURE))

    def test_two_stalled_tests_do_not_qualify(self):
        other = STALLED_TEST.replace("testChoosesMetadataTriggerAndExactValueCondition", "testOpensTheEditor")
        self.assertFalse(should_retry(STALLED_TEST + other))


if __name__ == "__main__":
    unittest.main()
