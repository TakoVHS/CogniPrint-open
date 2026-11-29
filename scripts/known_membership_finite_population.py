"""Exact one-sided finite-population acceptance bounds.

Candidate infrastructure for the known-membership replication redesign.
No confirmatory data are read here.

If a certificate sample of size n is drawn uniformly without replacement from
a finite evaluation frame of size N containing an unknown number K of accepted
items, then X follows Hypergeom(N, K, n).  These functions invert that model to
obtain conservative one-sided confidence bounds on K/N.

This is a candidate alternative to homogeneous-binomial Clopper--Pearson when
the confirmatory claim is explicitly restricted to a finite benchmark frame.
It is not active in preregistration v0.1 and must not be treated as frozen
before substantive human review.
"""

from __future__ import annotations

from dataclasses import dataclass


def _hypergeom():
    try:
        from scipy.stats import hypergeom
    except ImportError as exc:  # pragma: no cover - exercised by environment
        raise RuntimeError(
            "finite-population bounds require scipy; install the research "
            "environment before use"
        ) from exc
    return hypergeom


def _validate(N: int, n: int, x: int, alpha: float) -> None:
    if not isinstance(N, int) or not isinstance(n, int) or not isinstance(x, int):
        raise TypeError("N, n and x must be integers")
    if N <= 0:
        raise ValueError("N must be positive")
    if not 0 < n <= N:
        raise ValueError("n must satisfy 0 < n <= N")
    if not 0 <= x <= n:
        raise ValueError("x must satisfy 0 <= x <= n")
    if not 0 < alpha < 1:
        raise ValueError("alpha must be in (0, 1)")


def lower_success_count(N: int, n: int, x: int, alpha: float) -> int:
    """One-sided (1-alpha) lower confidence bound for finite successes K."""

    _validate(N, n, x, alpha)
    if x == 0:
        return 0

    hg = _hypergeom()
    lo = x
    hi = N - n + x

    # P_K[X >= x] is nondecreasing in K.  Invert the lower-tail test.
    while lo < hi:
        mid = (lo + hi) // 2
        tail = float(hg.sf(x - 1, N, mid, n))
        if tail > alpha:
            hi = mid
        else:
            lo = mid + 1
    return lo


def upper_success_count(N: int, n: int, x: int, alpha: float) -> int:
    """One-sided (1-alpha) upper confidence bound for finite successes K."""

    _validate(N, n, x, alpha)
    if x == n:
        return N

    hg = _hypergeom()
    lo = x
    hi = N - n + x

    # P_K[X <= x] is nonincreasing in K.  Keep the largest non-rejected K.
    while lo < hi:
        mid = (lo + hi + 1) // 2
        tail = float(hg.cdf(x, N, mid, n))
        if tail > alpha:
            lo = mid
        else:
            hi = mid - 1
    return lo


def lower_rate(N: int, n: int, x: int, alpha: float) -> float:
    return lower_success_count(N, n, x, alpha) / N


def upper_rate(N: int, n: int, x: int, alpha: float) -> float:
    return upper_success_count(N, n, x, alpha) / N


@dataclass(frozen=True)
class FinitePopulationBound:
    population_size: int
    sample_size: int
    accepted: int
    alpha: float
    lower_rate: float
    upper_rate: float


def two_sided_record(
    N: int,
    n: int,
    x: int,
    alpha_each_side: float,
) -> FinitePopulationBound:
    """Convenience record; each side has its own one-sided error budget."""

    return FinitePopulationBound(
        population_size=N,
        sample_size=n,
        accepted=x,
        alpha=alpha_each_side,
        lower_rate=lower_rate(N, n, x, alpha_each_side),
        upper_rate=upper_rate(N, n, x, alpha_each_side),
    )


def main() -> int:
    # RAID-matched candidate geometry: after a 1,536-row training role, the
    # finite evaluation frame has 864 certificate + 600 test rows.
    N = 1464
    n = 864
    alpha = 0.05 / 63
    examples = (0, 100, 432, 700, 864)
    print(f"N={N} n={n} alpha_per_bound={alpha:.10f}")
    for x in examples:
        print(
            x,
            f"lower={lower_rate(N, n, x, alpha):.6f}",
            f"upper={upper_rate(N, n, x, alpha):.6f}",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
