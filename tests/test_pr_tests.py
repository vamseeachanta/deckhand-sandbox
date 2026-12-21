import unittest

from scripts.pr_tests import targets


class PullRequestTests(unittest.TestCase):
    def test_publication_changes_still_check_protected_paths(self):
        paths = ["README.md", "domains/new/report.html", "api/index.html",
                 "protected-deliverables.txt"]
        self.assertEqual(targets(paths), ["tests.test_examples.PublicExamples.test_protected_paths"])

    def test_example_and_unmapped_changes_run_every_test(self):
        for paths in ([], [""], ["README.md", "examples/cantilever-beam/deflection.py"],
                      ["tests/test_examples.py"], ["scripts/pr_tests.py"], ["new file"]):
            with self.subTest(paths=paths):
                self.assertEqual(targets(paths), ["discover", "-s", "tests"])
