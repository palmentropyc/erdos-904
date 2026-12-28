The question (does every graph with `n ≥ r` vertices and `m ≥ t_r(n)` edges contain an `r`-clique with degree sum at least `2rm/n`?) was answered, yes, by [Bollobás and Nikiforov (2005)](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1n21), after partial results of Edwards and Faudree. Here `t_r(n)` is the number of edges of the `r`-partite Turán graph. Let `Δ_r(G)` be the largest degree sum of an `r`-clique of `G` (0 if there is none), and `Δ_r(n,m)` its minimum over the graphs with `n` vertices and `m` edges. The exact value of `Δ_r(n,m)` for `m ≥ t_r(n)` was published on 26 December 2026 by ToskElCalcetin ([submission jjv5nd](https://erdosproblemaday.com/submission/jjv5nd), [Lean proof](https://github.com/ToskElCalcetin/erdos-lean/tree/HEAD/problems/Erdos904/ExactValue)).
**Added here: all extremal graphs for the largest `m` with a given value, with the exact condition for uniqueness at `m = t_r(n)`; and, for `r ≥ 4`, an upper bound of order `δ²n` for the loss against `2rm/n` at `m = t_r(n) - δn²`. That this order is attained is computed here from a known construction of Erdős and Faudree.**

## Known

* The value: `Δ_r(n,m)` is the least `N = rq+s ≥ (r-1)n` (`0 ≤ s < r`) with `F(N) = qn+s(n-q-1) ≥ 2m`, for `t_r(n) ≤ m < C(n,2)`; for the complete graph it is `r(n-1)`.
* The inequality `n²-2m ≥ Σb_i² - Yb_r` used below is in the proof of Theorem 2 of Bollobás and Nikiforov, and is (4.9) of [Khadzhiivanov and Nenov (2005)](https://www.fmi.uni-sofia.bg/sites/default/files/biblio/fulltext/97-081-095.pdf), who also give the degree structure of the extremal graphs at `t_r(n)`.
* [Bojilov and Nenov](https://arxiv.org/abs/1111.5598) remark, in other terms, that the extremal graph need not be unique when `r` divides `n`.
* Below `t_r(n)`, Bollobás and Nikiforov show a loss of at most `ε·2rm/n` for `m > t_r(n) - (ε²/32)n²`, `ε` small, `n` large. The published version describes a construction of Erdős and Faudree (Faudree 1992, Theorem 2) with a loss for every `r ≥ 3`: `r-2` independent sets of equal size and a last class containing a regular bipartite graph. These are the graphs we use.
* For `r = 3`, Fan (1988) has bounds at least as strong as ours. We know them only from notes that quote them.
* We could not open Edwards (1977, 1978) or Faudree (1992). An overlap with Theorem 2 is not excluded; in particular, Faudree's Theorem 2 may contain a bound like our lower bound for the loss.

## Result

**Theorem 1.** Let `n ≥ r ≥ 2`, `N = rq+s ≥ (r-1)n`, `0 ≤ s < r`, `k = n-q-1 ≥ 1`, `m = ⌊F(N)/2⌋` and `Δ_r(n,m) = N`. Call an independent set of `k` vertices full if it is completely joined to the rest of the graph. The graphs with `m` edges and `Δ_r(G) = N` are exactly these.

* `F(N)` even: `s` disjoint full sets; all other vertices have degree `q`.
* `F(N)` odd, one of three types:
  1. `s` disjoint full sets; the others have degree `q`, except one of degree `q-1`.
  2. `s ≥ 1`: `s-1` disjoint full sets and an independent set `C` of `k-1` vertices, each adjacent to all vertices outside `C` except one, which is not in a full set; the others have degree `q`.
  3. `k = 3`, `s ≥ 2`: `s-2` disjoint full sets and an induced 5-cycle completely joined to the rest; the others have degree `q`.

**Corollary.** Let `n ≥ r ≥ 2`. Up to isomorphism, the Turán graph is the only graph with `n` vertices, `t_r(n)` edges and no `r`-clique of degree sum above `(r-1)n` if and only if `n ≤ 2r` or `n ≡ 1 (mod r)`.

**Theorem 2.** Let `n ≥ r ≥ 3`, `(r-2)n²/(2(r-1)) < m ≤ t_r(n)` and `x = (r-1)n - 2rm/n`. Then `(r-2)x²/(8n) - 3r² ≤ 2rm/n - Δ_r(n,m) ≤ (r-1)x²/n`.

So for fixed `r ≥ 3`, as `δ → 0` with `δ²n → ∞`, the loss at `m = t_r(n) - δn²` is of order `δ²n`. For `r = 3` this is not new.

## Method

The clique is the greedy one of Faudree. With `b_i = n-d(v_i)` and `Y = Σb_i-n`, the difference `F(N)-2m`, for a greedy clique of degree sum `N`, is a sum of three non-negative integers: a degree defect, an overlap term, and a term in the `b_i` that is 0 or at least 2. In Theorem 1 the sum is 0 or 1 for every run of the algorithm, and this gives the four types; the 5-cycle is the only triangle-free graph on `2k-1` vertices that is regular of degree `k-1`, for `k ≥ 2`. Theorem 2 uses the same inequality with `Y > 0`, and the graphs of Erdős and Faudree.

## Files

`PROOF.md` has the full proofs. `sh run_all.sh` tests Theorem 1 on all graphs with `n ≤ 8`, and both theorems on explicit graphs; wrong versions are rejected. `logs/geng.log` has runs for `n ≤ 13` with few missing edges. The proofs do not depend on the programs.

## Use of AI

The proofs, programs and text were written by an AI model (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked them.
