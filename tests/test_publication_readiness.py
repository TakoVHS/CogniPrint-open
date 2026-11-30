from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "scripts" / "check_publication_readiness.py"
SPEC = importlib.util.spec_from_file_location("publication_readiness", PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class PublicationReadinessTests(unittest.TestCase):
    def test_orcid_checksum(self) -> None:
        self.assertTrue(MODULE.valid_orcid_checksum("0009-0009-6337-1806"))
        self.assertFalse(MODULE.valid_orcid_checksum("0009-0009-6337-1807"))

    def test_repository_publication_infrastructure_is_consistent(self) -> None:
        self.assertEqual(MODULE.check(ROOT), [])

    def test_cli_passes_but_keeps_scientific_gates_closed(self) -> None:
        self.assertEqual(MODULE.main(["--root", str(ROOT)]), 0)


if __name__ == "__main__":
    unittest.main()
