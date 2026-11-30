"""Build a reproducibility lock for the known-membership replication.

No dataset is read.  The output records software versions, selected environment
variables, scientific configuration, and SHA-256 hashes of the scripts/files
that would be frozen at Research Lock.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import platform
import sys
from pathlib import Path


PACKAGES = ("numpy", "scipy", "scikit-learn")
ENV_KEYS = (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
    "PYTHONHASHSEED",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build(files: list[Path]) -> dict:
    versions = {}
    for package in PACKAGES:
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None

    return {
        "schema": "known-membership-environment-lock-v0.1",
        "python": {
            "implementation": platform.python_implementation(),
            "version": platform.python_version(),
            "executable_basename": Path(sys.executable).name,
        },
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
        },
        "packages": versions,
        "thread_environment": {key: os.environ.get(key) for key in ENV_KEYS},
        "scientific_config": {
            "tfidf": {
                "ngram_range": [1, 2],
                "min_df": 2,
                "max_features": 200000,
                "sublinear_tf": True,
                "lowercase": True,
                "norm": "l2",
                "token_pattern": "(?u)\\b\\w\\w+\\b",
            },
            "logistic_regression": {
                "C": 4.0,
                "max_iter": 2000,
                "solver": "lbfgs",
                "penalty": "l2",
                "tol": 0.0001,
                "class_weight": None,
                "random_state": None
            },
            "thresholds": [0.0,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95,0.99],
            "delta": 0.10,
            "global_alpha": 0.05,
            "matched_geometry": {
                "source_classes": 7,
                "machine_families": 6,
                "human_classes": 1,
                "per_family_total": 3000,
                "train": 1536,
                "evaluation_frame": 1464,
                "certificate": 864,
                "test": 600,
                "nonzero_thresholds": 9,
                "bounds_per_fold": 63
            }
        },
        "files": {
            path.as_posix(): sha256(path)
            for path in sorted(files, key=lambda p: p.as_posix())
        },
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args(argv)
    for path in args.files:
        if not path.is_file():
            raise SystemExit(f"not a file: {path}")

    payload = build(args.files)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
