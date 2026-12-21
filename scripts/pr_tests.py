"""Smoke-test published paths on every PR. Include examples when touched."""
from pathlib import Path
import sys
import unittest


def targets(paths):
    def publication_only(path):
        return (
            path.startswith(("api/", "domains/"))
            or path == "protected-deliverables.txt"
            or ("/" not in path and path.endswith(".md"))
        )

    if paths and all(publication_only(path) for path in paths):
        return ["tests.test_examples.PublicExamples.test_protected_paths"]
    # Both checks live in test_examples. Include all tests on any unknown path.
    return ["discover", "-s", "tests"]


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    changed = Path(sys.argv[1]).read_bytes().decode(errors="surrogateescape")
    unittest.main(module=None, argv=[sys.argv[0], *targets(changed.rstrip("\0").split("\0"))])
