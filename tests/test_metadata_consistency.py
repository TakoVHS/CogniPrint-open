from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = ROOT / "scripts" / "check_metadata_consistency.py"
SPEC = importlib.util.spec_from_file_location("check_metadata_consistency", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class MetadataConsistencyTests(unittest.TestCase):
    def test_normalize_author_variants(self) -> None:
        self.assertEqual(MODULE.normalize_author("Adriashkin, Roman"), "Roman Adriashkin")
        self.assertEqual(MODULE.normalize_author("Adriashkin Roman"), "Roman Adriashkin")
        self.assertEqual(MODULE.normalize_author("Roman Adriashkin"), "Roman Adriashkin")

    def test_normalize_orcid_variants(self) -> None:
        self.assertEqual(
            MODULE.normalize_orcid("https://orcid.org/0009-0009-6337-1806"),
            "0009-0009-6337-1806",
        )
        self.assertEqual(
            MODULE.normalize_orcid("0009-0009-6337-1806"),
            "0009-0009-6337-1806",
        )

    def test_script_passes_for_repo_state(self) -> None:
        result = MODULE.main(["--root", str(ROOT)])
        self.assertEqual(result, 0)

    def test_script_fails_on_identity_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "CITATION.cff").write_text(
                "\n".join(
                    [
                        "cff-version: 1.2.0",
                        "type: software",
                        'title: "Wrong title"',
                        "authors:",
                        '  - family-names: "Adriashkin"',
                        '    given-names: "Roman"',
                        '    orcid: "https://orcid.org/0009-0009-6337-1806"',
                        '    affiliation: "Independent Researcher"',
                        'version: "0.1.2"',
                        'date-released: 2026-06-18',
                        'url: "https://cogniprint.org"',
                        'repository-code: "https://github.com/TakoVHS/CogniPrint-open"',
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            (root / "codemeta.json").write_text(
                json.dumps(
                    {
                        "name": "CogniPrint",
                        "version": "0.1.2",
                        "url": "https://cogniprint.org",
                        "codeRepository": "https://github.com/TakoVHS/CogniPrint-open",
                        "author": [{
                            "givenName": "Roman",
                            "familyName": "Adriashkin",
                            "@id": "https://orcid.org/0009-0009-6337-1806",
                            "email": "roman@cogniprint.org",
                            "affiliation": {"name": "Independent Researcher"},
                        }],
                    }
                ),
                encoding="utf-8",
            )
            (root / "pyproject.toml").write_text(
                "\n".join(
                    [
                        "[project]",
                        'name = "cogniprint"',
                        'version = "0.1.2"',
                        'authors = [{name = "Roman Adriashkin", email = "roman@cogniprint.org"}]',
                        "[project.urls]",
                        'Homepage = "https://cogniprint.org"',
                        'Repository = "https://github.com/TakoVHS/CogniPrint-open"',
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            self.assertEqual(MODULE.main(["--root", str(root)]), 1)


if __name__ == "__main__":
    unittest.main()
