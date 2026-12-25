"""The repository Objective section (#37) appears word for word in AGENTS.md and README.md."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

OBJECTIVE = """## Objective

The open tier where anyone tries Deckhand: the on-ramp from outreach to paid support.

- Serves: Reach
- Measure: Sandbox users who become support conversations.
- Ecosystem objective: watch real-world work, help with the Deckhand MCP, reach people, do the work, offer paid support, and improve every cycle.
- Seamless rule: each repository states what it hands to the next layer and one measure. Work that moves neither this repository's measure nor an ecosystem objective's measure waits.
"""


class RepositoryObjectiveTest(unittest.TestCase):
    def test_objective_section_is_verbatim_and_first(self):
        for name in ("AGENTS.md", "README.md"):
            with self.subTest(file=name):
                text = (ROOT / name).read_text(encoding="utf-8")
                self.assertIn(OBJECTIVE, text)
                self.assertEqual(text.count("## Objective"), 1)
                # Near the top: it is the first level-2 section.
                self.assertNotIn("\n## ", text[: text.index(OBJECTIVE)])


if __name__ == "__main__":
    unittest.main()
