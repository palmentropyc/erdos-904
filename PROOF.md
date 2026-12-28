# Problem 904: the graphs with the lightest heaviest r-clique, and the loss below the Turán number

The question of Bollobás and Erdős (every graph with `n ≥ r` vertices and `m ≥ t_r(n)` edges has an `r`-clique with degree sum at least `2rm/n`) was answered, yes, by Bollobás and Nikiforov (2005), after partial results of Edwards (1977, 1978) and Faudree (1992). The exact value of the largest degree sum that is guaranteed, for all `m ≥ t_r(n)`, was published by ToskElCalcetin on 26 December 2026, with a proof in Lean. It is not a result of this note. The inequality behind the proofs is in the proof of Theorem 2 of Bollobás and Nikiforov and in Khadzhiivanov and Nenov (2005), who describe the degree structure of the extremal graphs at `m = t_r(n)`. Added here: all extremal graphs for the largest `m` with a given value of the guaranteed degree sum (Theorem 1), with the exact condition for uniqueness at `m = t_r(n)` (Corollary); and, for `r ≥ 4`, an upper bound of order `δ²n` for the loss against `2rm/n` at `m = t_r(n) - δn²` (Theorem 2(a)). That this order is attained (Theorem 2(b)) is computed here from a known construction of Erdős and Faudree.

## 1. Statements

Graphs are finite and simple. `t_r(n)` is the number of edges of the `r`-partite Turán graph. `Δ_r(G)` is the largest degree sum of an `r`-clique of `G` (0 if there is none), and `Δ_r(n,m)` is the minimum of `Δ_r(G)` over the graphs with `n` vertices and `m` edges. It is non-decreasing in `m`, because deleting an edge does not increase `Δ_r(G)`. For integers `q` and `0 ≤ s < r` put

    F(rq+s) = qn + s(n-q-1).

**Known value** (ToskElCalcetin). Let `n ≥ r ≥ 2`, `t_r(n) ≤ m < C(n,2)` and `q = ⌊2m/n⌋`. Then `Δ_r(n,m) = rq + min{r, ⌈(2m-qn)/(n-q-1)⌉}`. In other words, `Δ_r(n,m)` is the least integer `N ≥ (r-1)n` with `F(N) ≥ 2m`. (For the complete graph the value is `r(n-1)`.)

So, for `(r-1)n ≤ N ≤ r(n-1)`, `m = ⌊F(N)/2⌋` is the largest number of edges with `Δ_r(n,m) ≤ N`.

**Theorem 1.** Let `n ≥ r ≥ 2`, `N = rq+s ≥ (r-1)n`, `0 ≤ s < r`, `q ≤ n-2` and `k = n-q-1`. Let `m = ⌊F(N)/2⌋` and `Δ_r(n,m) = N`. Call an independent set of `k` vertices *full* if each of its vertices is adjacent to all vertices outside the set. The graphs with `n` vertices, `m` edges and `Δ_r(G) = N` are exactly the following.

If `F(N)` is even:

* **(E)** `s` disjoint full sets; all other vertices have degree `q`.

If `F(N)` is odd:

* **(O1)** `s` disjoint full sets; all other vertices have degree `q`, except one, which has degree `q-1`.
* **(O2)** `s-1` disjoint full sets and an independent set `C` of `k-1` vertices, disjoint from them; each vertex of `C` is adjacent to all vertices outside `C` except one, which is not in a full set; all vertices outside `C` and the full sets have degree `q`. (Only for `s ≥ 1`.)
* **(O3)** `k = 3`, `s ≥ 2`: `s-2` disjoint full sets and a set of five vertices, disjoint from them, that induces a cycle of length 5 and is completely joined to all other vertices; all vertices outside these sets have degree `q`.

The vertices of a full set have degree `n-k = q+1`. If `F(N)` is even, `Δ_r(n,m) = N` holds automatically. If `F(N)` is odd, it holds if and only if `F(N) - F(N-1) ≥ 2`.

**Corollary.** Let `n ≥ r ≥ 2`. The Turán graph is the only graph (up to isomorphism) with `n` vertices, `t_r(n)` edges and no `r`-clique of degree sum greater than `(r-1)n` if and only if `n ≤ 2r` or `n ≡ 1 (mod r)`.

**Theorem 2.** Let `r ≥ 3`, `n ≥ r`, `(r-2)n²/(2(r-1)) < m ≤ t_r(n)` and `x = (r-1)n - 2rm/n`. Then `0 ≤ x < n/(r-1)` and

    (r-2)x²/(8n) - 3r²  ≤  2rm/n - Δ_r(n,m)  ≤  (r-1)Z²/(4n)  ≤  (r-1)x²/n,

where `Z = (2n/(r-1))(1 - √(1-(r-1)x/n))`. We call the upper bounds part (a) and the lower bound part (b).

If `m = t_r(n) - δn²` and `ρ = n mod r`, then `x = 2rδn + ρ(r-ρ)/n`. So for fixed `r ≥ 3`, as `δ → 0` with `δ²n → ∞`, the loss `2rm/n - Δ_r(n,m)` lies between `(1+o(1))(r-2)r²δ²n/2` and `(1+o(1))(r-1)r²δ²n`.

## 2. What was known, and what is new

Read in full: Bollobás and Nikiforov, *The sum of degrees in cliques*, [Electron. J. Combin. 12 (2005), N21](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1n21), and the earlier version [arXiv:math/0410218](https://arxiv.org/abs/math/0410218); the two differ in what they say about the construction below `t_r(n)`, and we cite the published one. Read in the parts cited: Khadzhiivanov and Nenov, *Balanced vertex sets in graphs*, Ann. Univ. Sofia 97 (2005), 81-95; Bojilov and Nenov, *An inequality for generalized chromatic graphs*, [arXiv:1111.5598](https://arxiv.org/abs/1111.5598). **We could not open the papers of Edwards (1977, 1978), Faudree (1992) and Fan (1988).** Fan's theorems are cited from the notes on his paper in the public repository `plasma-ai/erdos`, which quote them. Bollobás and Nikiforov cite Faudree for partial results below `t_r(n)`, so an overlap of his paper with Theorem 2 is not excluded; in particular, his Theorem 2 may contain a bound like our part (b).

* **ToskElCalcetin** (submission jjv5nd at erdosproblemaday.com, 26 December 2026; repository `ToskElCalcetin/erdos-lean`, folder `problems/Erdos904/ExactValue`). The exact value above, proved in Lean. The theorem is about the value only: it does not describe the extremal graphs, and it does not treat `m < t_r(n)`. According to its README the upper bound uses disjoint blocks in the complement and degrees that differ by at most 1 on the other vertices; for `m = ⌊F(N)/2⌋` such graphs have the types (E) and (O1).
* **Bollobás and Nikiforov.** For `m ≥ t_r(n)`: `2rm/n ≤ Δ_r(n,m) < 2rm/n + r`, with strict lower bound for each non-regular graph. The greedy clique has degree sum at least `(r-1)n` (their Theorem 1). Inequality (3) below is in part (a) of the proof of their Theorem 2. For small `ε`, `δ = ε²/32`, `n` large and `m > t_r(n) - δn²` they prove `Δ_r(n,m) > (1-ε)2rm/n`, so they allow a loss of order `√δ n`. In the other direction they write (p. 2; [7] is Faudree 1992): "A construction due to Erdős and Faudree (see [7], Theorem 2) shows that, for every `ε > 0`, there exists `δ > 0` such that if `t_{r-1}(n) < m < t_r(n) - δn²` then `Δ_r(n,m) ≤ (1-ε)2rm/n`. The construction is determined by two appropriately chosen parameters `a` and `d` and represents a complete `(r-1)`-partite graph with `(r-2)` chromatic classes of size `a` and a `d`-regular bipartite graph inserted in the last chromatic class." These are the graphs `G_w` of section 5. So graphs with a loss were known for all `r ≥ 3`. (The arXiv version says only "an explicit construction due to Erdős (see [7])".)
* **Khadzhiivanov and Nenov.** Their (4.9) is inequality (3) below. Their Theorem 3.4 describes the degree structure of the graphs with `m = t_r(n)` edges in which the greedy clique has degree sum at most `(r-1)n`; this is the degree sequence in Theorem 1 for `N = (r-1)n`.
* **Bojilov and Nenov (2011).** They remark (p. 2) that in the equality case of an inequality `e(G) ≤ n²(φ-1)/(2φ)`, with a parameter `φ = φ(G)` that is at most the clique number, the graph is not unique, in contrast to Turán's theorem. Equality needs `φ | n`. This corresponds to the case `r | n` of the Corollary; they do not say for which `n` it is unique.
* **Fan (1988), `r = 3`.** If `m > n²/4`, then `Δ_3(n,m) ≥ 2n + 4(√(m(4m-n²)) - m)/n`. If `n²/4 < m < n²/3`, then `Δ_3(n,m) < 4√(3m) - 2n + 5`; Fan credits the construction to Erdős and Laskar (1985).
* **Balsa** (GitHub, 2026), `r = 3`: exact values for `6 ≤ n ≤ 10` and `t_2(n) < m < t_3(n)`, by computer.

*Theorem 1.* If `s = 0` and `F(N)` is even, it says that `2rm/n` is attained only by regular graphs, which is known. For `s ≥ 1`, and for odd `F(N)`, we found no earlier statement, except the degree structure at `m = t_r(n)` just mentioned. We found no earlier statement of the Corollary, except the remark of Bojilov and Nenov for `r | n`.

*Theorem 2.* For `r = 3` nothing is new. Fan's lower bound for `Δ_3(n,m)` is at least as strong as ours: with `y = √(4m/n²-1)` the two bounds are `n(1-y²+2y√(1+y²))` and `n(1+√3y)`, and the first is at least the second because `(√3y-1)² ≥ 0`. His upper bound for `Δ_3(n,m)` is at least as strong as (b): `4√(3m) = 4n√(1-x/(2n)) ≤ 4n - x - x²/(8n)`, so `4√(3m) - 2n + 5 ≤ 6m/n - x²/(8n) + 5`. For `r ≥ 4` we found no earlier statement of (a). The graphs in (b) are the graphs of Erdős and Faudree described by Bollobás and Nikiforov (p. 2); for `r = 3` Fan credits them to Erdős and Laskar. We found no published estimate of their loss for `r ≥ 4`, but we could not open Faudree's paper, and the reservation about it applies to all of Theorem 2.

## 3. The inequality behind both theorems

Let `G` have `n` vertices and `m` edges. Choose `v_1` of maximum degree and then `v_i` of maximum degree among the common neighbours of `v_1,…,v_{i-1}`, as long as there are any and `i ≤ r`. This is the greedy algorithm of Faudree. Bollobás and Nikiforov (Theorem 1) prove: *if `m ≥ t_r(n)`, there are `r` vertices, and `Σ d(v_i) ≥ (r-1)n`.* The process also gives `r` vertices if only `m > t_{r-1}(n)`: if it stops after `j < r` vertices, the sets `A_i` below (with `r` replaced by `j`) have `|A_i| ≤ n-d(v_i)`, so `n²-2m = Σ_v (n-d(v)) ≥ Σ|A_i|² ≥ n²-2t_j(n)`.

Let `D_i = d(v_i)`, `b_i = n-D_i`, so `b_1 ≤ … ≤ b_r`. For `i < r` let `A_i` be the set of common neighbours of `v_1,…,v_{i-1}` that are not adjacent to `v_i` (so `v_i ∈ A_i`), and let `A_r` be the set of all common neighbours of `v_1,…,v_{r-1}`. These sets partition the vertices. With `a_i = |A_i|` we have `a_i ≤ b_i` for `i < r`, and the vertices of `A_i` have degree at most `D_i`. Put

    e₁ = Σ_{i≤r} Σ_{v∈A_i} (D_i - d(v)) ≥ 0,    e₂ = Σ_{i<r} (b_i-a_i)(b_r-b_i) ≥ 0,    Y = Σ b_i - n.

As `a_r = n - Σ_{i<r} a_i`,

    n² - 2m = Σ_v (n-d(v)) = Σ_{i≤r} a_i b_i + e₁,                         (1)
    Σ_{i≤r} a_i b_i = Σ_{i≤r} b_i² - Y b_r + e₂,                           (2)
    n² - 2m ≥ Σ_{i≤r} b_i² - Y b_r.                                        (3)

Now let `S = Σ D_i = rq+s` with `0 ≤ s < r`, `q ≤ n-2`, and `S ≥ (r-1)n`. Let `p = n-q = k+1`. Then `Σ b_i = rp-s` and `-Y = n-rp+s ≥ 0`. The mean of the `b_i` is `p-s/r > p-1`, so `b_r = p+t` with an integer `t ≥ 0`. As `b² = (2p-1)b - p(p-1) + (b-p)(b-p+1)`,

    Σ b_i² - Y b_r = np - s(p-1) + e₃,
    e₃ = Σ_{i<r} (b_i-p)(b_i-p+1) + t(n-rp+s+t+1).

By definition `n² - F(S) = np - s(p-1)`. Together:

    F(S) - 2m = e₁ + e₂ + e₃,    e₁, e₂, e₃ ≥ 0 integers.                  (4)

The function `F` is strictly increasing on `(r-1)n ≤ N ≤ r(n-1)`: `F(N+1)-F(N)` is `p-1 ≥ 1` if `s < r-1`, and `n-(r-1)(p-1) > 0` if `s = r-1`, because then `rp ≤ n+r-1`. At `N = (r-1)n` we have `n = rp-s`, so the Turán graph has `s` classes of size `p-1` and `r-s` of size `p`, and `n²-F(N) = (r-s)p²+s(p-1)² = n²-2t_r(n)`; so `F((r-1)n) = 2t_r(n)`.

## 4. Proof of Theorem 1

**The graphs listed are extremal.** Let `T` be the set of vertices of degree `q+1`. In all four types it consists of the full sets, `C`, and the five vertices of the cycle, and all other vertices have degree at most `q`. The number of edges is `F(N)/2` for (E): the degree sum is `qn+sk`. For (O1), (O2), (O3) the degree sum is `qn+sk-1`; note `|T| = (s-1)k+(k-1)` in (O2) and `|T| = 3(s-2)+5` in (O3). A clique has at most one vertex in each full set and in `C`, and at most two in the cycle, so it has at most `s` vertices in `T`. As `s < r`, each `r`-clique has degree sum at most `s(q+1)+(r-s)q = N`. So `Δ_r(G) ≤ N`, and `Δ_r(G) ≥ Δ_r(n,m) = N`.

**Conversely**, let `G` have `m = ⌊F(N)/2⌋` edges and `Δ_r(G) = N = Δ_r(n,m)`. Consider any run of the greedy algorithm. Then `(r-1)n ≤ S ≤ N` and `F(S) ≥ 2m` by (4). If `S < N`, then `F(N-1) ≥ 2m`, against `Δ_r(n,m) = N`. So `S = N`, and (4) says

    e₁ + e₂ + e₃ = F(N) - 2m ∈ {0,1}.

The products `(b_i-p)(b_i-p+1)` are even, and the last term of `e₃` is at least 2 if `t ≥ 1`. So `e₃ = 0`. This means `t = 0` and all `b_i ∈ {p-1,p}`; by `Σ b_i = rp-s`, exactly `b_1,…,b_s` are `p-1 = k`. So `D_i = q+1` for `i ≤ s`, `D_i = q` for `i > s`, and `e₂ = Σ_{i≤s} (k-a_i)`. All degrees are at most `q+1`, and with `T = {v : d(v) = q+1}` we have `T ⊆ A_1 ∪ … ∪ A_s`. For `v ∈ T` let `M(v)` be the set of vertices not adjacent to `v`, with `v` itself; `|M(v)| = k`. We use that every `v ∈ T` can be taken as `v_1`, and then every neighbour of `v` in `T` as `v_2`, and so on. In such a run `A_1 = M(v_1)`, and `A_i = M(v_i)` minus the earlier `M(v_j)`.

*Claim.* Suppose that in every run `A_1,…,A_s ⊆ T` and `e₂ = 0`. Then `T` is the union of `s` disjoint full sets. Proof: `a_i = k` for `i ≤ s`, so `|T| = sk`, and `M(v) = A_1 ⊆ T` for each `v ∈ T`. If `v, w ∈ T` are adjacent, take `v_1 = v`, `v_2 = w` (here `s ≥ 2`, because `|T| > k`); `a_2 = k` means `M(v) ∩ M(w) = ∅`. So two vertices of `T` with a common element in `M(v)` and `M(w)` are not adjacent. Hence "equal or not adjacent" is an equivalence relation on `T`, its classes are the sets `M(v)`, and they are full. ∎

*`F(N)` even.* Then `e₁ = e₂ = 0`: all vertices of `A_i` have degree `D_i`. The claim applies, and all vertices outside `T` have degree `q`. This is (E).

*`F(N)` odd.* Then `e₁+e₂ = 1`, and the degree sum is `qn+sk-1`.

(a) *There is a vertex `z` of degree at most `q-1`.* In every run `z` contributes to `e₁`. So `e₁ = 1`, `e₂ = 0`, `z ∈ A_i` with `i > s`, `d(z) = q-1`, and all other vertices of `A_j` have degree `D_j`, for all `j`. The claim applies, and we get (O1).

(b) *All degrees are `q` or `q+1`.* Then `|T| = sk-1`, so `s ≥ 1`. Also `k ≥ 2`: for `k = 1` and `s ≥ 1` we would have `F(N-1) = F(N)-1 = 2m`, against `Δ_r(n,m) = N`. In every run either `e₁ = 1` and exactly one vertex of `A_1 ∪ … ∪ A_s` is not in `T`, or `e₂ = 1` and `A_1 ∪ … ∪ A_s = T`.

(b1) *For some `v ∈ T`, `M(v) ⊄ T`.* In every run with `v_1 = v` we have `e₁ = 1`, `e₂ = 0`. So `M(v)` has exactly one element outside `T`, and `a_i = k` for all `i ≤ s`. Let `C = M(v) ∩ T`, `|C| = k-1`. Let `w ∈ T∖C`. Then `w` is adjacent to `v`, and the run `v, w, …` gives `M(w) ∩ M(v) = ∅` and `M(w) = A_2 ⊆ T`. If `w, w' ∈ T∖C` are adjacent, the run `v, w, w', …` gives `M(w) ∩ M(w') = ∅`. As in the claim, `T∖C` is a union of disjoint full sets; there are `(sk-1-(k-1))/k = s-1` of them. Now let `u ∈ C`. No `w ∈ T∖C` lies in `M(u)`, so `M(u) ∩ T ⊆ C`. Every `M(u)` has at most one element outside `T` (take `v_1 = u`), and `|M(u)| = k`. So `M(u) ∩ T = C`, and `u` has exactly one non-neighbour outside `C`, which is not in `T`. This is (O2).

(b2) *`M(v) ⊆ T` for all `v ∈ T`.* If the sets `M(v)`, `M(w)` were disjoint for all adjacent `v, w ∈ T`, then `T` would be a union of disjoint sets of size `k`, but `|T| = sk-1` and `k ≥ 2`. So there are adjacent `v, w ∈ T` with `M(v) ∩ M(w) ≠ ∅`. The run `v, w, …` has `e₂ ≥ |M(v) ∩ M(w)|`, so this intersection has exactly one element, `e₁ = 0`, and `a_i = k` for `3 ≤ i ≤ s`. Let `P = M(v) ∪ M(w)`, `|P| = 2k-1`. Every `x ∈ T∖P` is adjacent to `v` and `w`; the run `v, w, x, …` gives `M(x) ∩ P = ∅`. So all vertices of `P` are adjacent to all of `T∖P`, and as before `T∖P` is a union of disjoint full sets, `(sk-1-(2k-1))/k = s-2` of them. Moreover `M(y) ⊆ P` for `y ∈ P`.

Let `H` be the graph induced by `P`. It has `2k-1` vertices and is regular of degree `(2k-1)-k = k-1`. For adjacent `y, y' ∈ P` the run `y, y', …` gives `|M(y) ∩ M(y')| ≤ 1`, and `|M(y) ∩ M(y')| ≥ 2k-(2k-1) = 1`. So the intersection has exactly one element and the union is `P`; that is, `y` and `y'` have no common neighbour in `P`. So `H` has no triangle.

Fix `y ∈ P`, let `B` be its set of neighbours in `P` and `B' = M(y)∖{y}`; both have `k-1` elements, and `B` is independent. Each `b ∈ B` has exactly one non-neighbour in `B'`, namely the element of `M(b) ∩ M(y)`. So there are `k-1` non-adjacent pairs between `B` and `B'`, and the sum over `z ∈ B'` of the number of neighbours of `z` in `B'` is `(k-1)² - ((k-1)²-(k-1)) = k-1 > 0`. Let `z, z' ∈ B'` be adjacent. They have no common neighbour, so each `b ∈ B` is non-adjacent to `z` or `z'`; this accounts for all `k-1` non-adjacent pairs, and each `b` misses exactly one of `z, z'`. So all other elements of `B'` are adjacent to all of `B`, have already `k-1` neighbours, and are not adjacent to `z` or `z'`. Hence `z` and `z'` have `k-2` neighbours each in `B`, and these sets are disjoint: `2(k-2) ≤ k-1`, so `k ≤ 3`. As `H` is regular of degree `k-1` with an odd number `2k-1` of vertices, `k-1` is even, so `k = 3`. A graph with five vertices that is regular of degree 2 is a cycle of length 5. This is (O3). ∎

**The condition for odd `F(N)`.** By the known value, `Δ_r(n,m) = N` for `2m = F(N)-1` if and only if `N = (r-1)n` or `F(N-1) < F(N)-1`. In the first case `F(N) = 2t_r(n)` is even.

**Proof of the Corollary.** For `n = r` the only graph is complete. Let `n > r`, `N = (r-1)n = rq+s`; then `p = ⌈n/r⌉ ≥ 2`, `n = rp-s` and `2t_r(n) = F(N)`. By Theorem 1 the extremal graphs consist of `s` full sets of `p-1` vertices, joined to a graph on `(r-s)p` vertices whose complement is regular of degree `p-1`. The Turán graph is the case in which this complement is `r-s` disjoint complete graphs `K_p`. It is the only possibility if `r-s = 1` (that is, `n ≡ 1 (mod r)`) or `p = 2` (then the complement is a perfect matching). If `p ≥ 3` and `r-s ≥ 2`, there is also a connected regular graph of degree `p-1` on `(r-s)p` vertices: take the vertices modulo `(r-s)p`, join `i` to `i±1,…,i±⌊(p-1)/2⌋`, and, if `p-1` is odd, also to the opposite vertex `i+(r-s)p/2`. ∎

## 5. Proof of Theorem 2

**The range of `x`.** `2m ≤ 2t_r(n) ≤ (r-1)n²/r` gives `x ≥ 0`, and `2m > (r-2)n²/(r-1)` gives `x < (r-1)n - r(r-2)n/(r-1) = n/(r-1)`. With `ρ = n mod r` one has `2r·t_r(n)/n = (r-1)n - ρ(r-ρ)/n`, which gives the formula for `x` when `m = t_r(n) - δn²`.

**Part (a), upper bound for the loss.** As `2m > (r-2)n²/(r-1) ≥ 2t_{r-1}(n)`, the greedy process gives `r` vertices, and (3) holds. Here `Y = (r-1)n - S`. If `Y ≤ 0`, then `S ≥ (r-1)n ≥ 2rm/n`. Let `Y > 0`.

Suppose `b_r ≤ Y`, that is, `Σ_{i<r} b_i ≥ n`. In `Σ a_i b_i` we can move the weight `a_r` to indices `i < r` with `a_i < b_i` without increasing the sum, because `b_r` is the largest `b_i`. We get integers `0 ≤ a'_i ≤ b_i` with `Σ_{i<r} a'_i = n`, and `n²-2m ≥ Σ_{i<r} a'_i² ≥ n²/(r-1)`, against the hypothesis. So `b_r = Y+u` with `u > 0`. As `Σ_{i<r} b_i = n-u`, (3) gives

    n²/(r-1) > n² - 2m ≥ (n-u)²/(r-1) + u(u+Y),

so `(r-1)(u+Y) < 2n-u` and `Y < 2n/(r-1)`. On the other hand the right side of (3) is `Σ_{i<r} b_i² + (b_r-Y/2)² - Y²/4`, and the `r` numbers squared have sum `n+Y/2`. So `n²-2m ≥ (n+Y/2)²/r - Y²/4`. Multiplied by `r/n` this is

    x ≥ Y - (r-1)Y²/(4n).                                                  (5)

The right side is increasing for `0 ≤ Y ≤ 2n/(r-1)` and equals `x` for `Y = Z`. So `Y ≤ Z`, and `Z ≤ 2x` because `1-√(1-y) ≤ y` for `0 ≤ y ≤ 1`. By (5), `2rm/n - S = Y-x ≤ (r-1)Y²/(4n) ≤ (r-1)Z²/(4n) ≤ (r-1)x²/n`, and `Δ_r(G) ≥ S`.

**Part (b), lower bound for the loss.** Let `0 ≤ w ≤ w₁ = 2/(3r-2)`, `l₀ = (1+w)/r`, `k₀ = (2-(r-2)w)/r`, `d₀ = k₀/2-w`. Then `(r-2)l₀+k₀ = 1`, and `d₀ ≥ 0` because of `w ≤ w₁`. Take `l = ⌊l₀n⌋`, `κ = n-(r-2)l`, `h = ⌊κ/2⌋`, `d = ⌊κ/2-wn⌋`. Then `0 ≤ κ-k₀n ≤ r-2` and `0 ≤ d ≤ h`. The following graph `G_w` is the construction of Erdős and Faudree, as described by Bollobás and Nikiforov (p. 2), with a choice of the two parameters `l` and `d`. It has `r-2` independent sets of `l` vertices and a set `W` of `κ` vertices, all joined completely to each other; `W` contains a `d`-regular bipartite graph with `h` vertices on each side (and one more vertex if `κ` is odd).

An `r`-clique has one vertex in each independent set and two vertices in `W`. So its degree sum is at most

    (r-2)(n-l) + 2(n-κ+d) ≤ (r-2)((1-l₀)n+1) + 2(1-k₀)n + 2d₀n + (r-2) = (r-1-2w)n + 2(r-2).

The number `m'` of edges satisfies `2m' = (r-2)l(n-l) + κ(n-κ) + 2hd`. Here `l(n-l) ≥ l₀(1-l₀)n² - n`, `κ(n-κ) ≥ k₀(1-k₀)n² - (r-2)n`, and `2hd ≥ (κ-1)d ≥ k₀n(d₀n-1) - n ≥ k₀d₀n² - 2n`. By a direct calculation

    r[(r-2)l₀(1-l₀) + k₀(1-k₀+d₀)] = r-1 - g(w),    g(w) = 2w - (r-2)w²/2,

so `2rm' ≥ (r-1-g(w))n² - cn` with `c = 2r(r-1)`.

If `x ≤ c`, then `Δ_r(n,m) ≤ Δ_r(n,t_r(n)) = (r-1)n = 2rm/n + x`, and `x + (r-2)x²/(8n) ≤ c + c/8 < 3r²` by `x < n/(r-1)`. Let `x > c`. The function `g` is increasing on `[0,w₁]`, and `g(w₁) = (10r-4)/(3r-2)² ≥ 1/(r-1) > x/n`, because `(10r-4)(r-1) - (3r-2)² = r(r-2) ≥ 0`. So there is `w ∈ [0,w₁]` with `g(w) = (x-c)/n`. For it `2rm' ≥ (r-1)n² - xn = 2rm`. Also `2w ≥ g(w)`, so `w ≥ (x-c)/(2n)`. Hence

    Δ_r(n,m) ≤ (r-1-2w)n + 2(r-2)
             = (r-1)n - (x-c) - (r-2)w²n/2 + 2(r-2)
             ≤ 2rm/n + c + 2(r-2) - (r-2)(x-c)²/(8n)
             ≤ 2rm/n - (r-2)x²/(8n) + c + 2(r-2) + (r-2)cx/(4n).

The last term is at most `c/4`, and `5c/4 + 2(r-2) ≤ 3r²`. ∎

## 6. Checks by computer

`code/extremal.c` goes through all graphs with `n ≤ 8` vertices and non-increasing degree sequence (every isomorphism type occurs). For every `r ≥ 2` and every `m` as in Theorem 1 it compares "`Δ_r(G) = N`" with the four types. There is no exception; the types (E), (O1), (O2) occur, the type (O3) does not (its smallest case is `n = 11`, `r = 3`, `m = 41`). It also finds the known value for `t_r(n) ≤ m < C(n,2)`, and part (a) of Theorem 2 for all pairs `(r,m)` in its range with `m < t_r(n)`; there are only 13 of them for `n ≤ 8` (1, 2, 4, 6 for `n = 5, 6, 7, 8`).

With the generator `geng` of nauty the same program was run on all graphs with 9, 10, 11, 12, 13 vertices whose complement has at most 16, 20, 17, 15, 14 edges. There is no exception (`logs/geng.log`). For `n = 11`, `r = 3`, `m = 41` it finds 8 extremal graphs: one of type (O1), five of type (O2), two of type (O3). A count by hand gives the same numbers. The runs also test the Corollary, for 4 to 13 vertices and all `r < n` for which the graphs with `t_r(n)` edges are among those generated.

`code/constructions.py` builds graphs of all four types with up to 40 vertices and checks their number of edges and their value; it also builds the graphs `G_w` with up to 240 vertices and checks the two displayed bounds for `G_w` and part (a). For 3690 triples `(n,m,r)` with `n ≤ 10⁶` and `r ≤ 12` it checks in exact arithmetic that the graph chosen in the proof of (b) has at least `m` edges and gives the stated inequality.

Controls that must fail, and do: type (O2) left out, type (O3) with six vertices instead of five, the formula plus 1, the constant 1.6 for 2 in `Z` (rejected at `n = 7`, `r = 3`, `m = 14`), `n ≤ 2r+2` for `n ≤ 2r` in the Corollary, `7n` for `8n` in (b), and graphs of type (E) with one edge moved.

The proofs do not depend on the programs.

## Use of AI

The proofs, programs and text were written by an AI model (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked them.
