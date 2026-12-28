# Problem 904: the graphs with the lightest heaviest r-clique, and the loss below the Turán number

The question of Bollobás and Erdős was answered (yes) by Bollobás and Nikiforov (2005), after Edwards and Faudree: for `n ≥ r` and `m ≥ t_r(n)` there is an `r`-clique with degree sum at least `2rm/n`. The exact value of the guaranteed degree sum `Δ_r(n,m)` for all `m ≥ t_r(n)` was published on 26 December 2026 by ToskElCalcetin ([submission jjv5nd](https://erdosproblemaday.com/submission/jjv5nd), with a [Lean proof](https://github.com/ToskElCalcetin/erdos-lean/tree/HEAD/problems/Erdos904/ExactValue)). It is not a result of this folder.

Added here: all extremal graphs for the largest `m` with a given value of `Δ_r(n,m)`, with the exact condition for the Turán graph to be the only one with `t_r(n)` edges; and, for `r ≥ 4`, an upper bound of order `δ²n` for the loss against `2rm/n` at `m = t_r(n) - δn²`. That this order is attained is computed here from a known construction of Erdős and Faudree. Faudree 1992 was not opened.

* `PROOF.md`: statements, what was known, full proofs.
* `body.md`: short description.
* `code/extremal.c`: Theorem 1 and part (a) of Theorem 2 on all graphs with at most 8 vertices, and Theorem 1 and the Corollary on graphs given by their complements.
* `code/constructions.py`: explicit graphs of the four types and the graphs of Erdős and Faudree used in the proof of Theorem 2(b).
* `run_all.sh`: runs everything (Python 3 without packages and a C compiler, about half a minute); logs in `logs/`. The runs in `logs/geng.log` need the program `geng` of nauty and are repeated only if it is found.

The programs are tests, not part of the proofs. Wrong versions are rejected as controls. Each program exits non-zero on failure and has a time limit.

The proofs, programs and text were written by an AI model (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked them.
