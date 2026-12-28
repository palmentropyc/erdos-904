# 904: READY-FINAL (28 December 2026, second rework)

## Review before publication

Second referee report, 05:40 on 28 December 2026 (new referee, rederivation by hand and own programs): Theorem 1, the Corollary and Theorem 2 (a), (b) CORRECT, no gap in PROOF.md; the credit for the graphs of part (b) and for inequality (3) was wrong. Changed after it:

* Published version of Bollobas-Nikiforov (EJC 12 (2005) N21) read in full. Page 2 describes the graphs of our part (b) for every r and credits them to Erdos and Faudree (Faudree 1992, Theorem 2). The arXiv version, which the first text used, says only "an explicit construction due to Erdos". Inequality (3) is in part (a) of the proof of their Theorem 2. body.md, PROOF.md (introduction, sections 2 and 5) and README.md now say so. The claim rests on Theorem 1 and the Corollary; Theorem 2(a) for r >= 4 is second; part (b) is a computation for known graphs.
* Bojilov-Nenov arXiv:1111.5598 read (pages 1 and 2) and cited for the case r | n of the Corollary.
* extremal.c: the loop for Theorem 2(a) starts at r = 3 (before, r = 2 was counted too); pair counts for n = 3 to 8 are now 0, 0, 1, 2, 4, 6. The control "1.6 for 2" runs at n = 7 and is rejected because of r = 3, m = 14, value 12.
* constructions.py: new part 3, the final inequality (b) for 3690 triples (n,m,r), exact arithmetic, with a control.
* All other wording items of the report.

**Open point for a human:** Faudree, *Complete subgraphs with large degree sums*, J. Graph Theory 1992, DOI 10.1002/jgt.3190160406 (from the report; not opened by us). If its Theorem 2 has an estimate of the loss, part (b) has to be credited to it, and part (a) has to be compared with it, before Theorem 2 is claimed. Theorem 1 and the Corollary do not depend on this.

Printed question answered: Edwards 1977/1978 (partial), Faudree 1992 (partial), Bollobas and Nikiforov 2005 (all n >= r, arXiv math/0410218; Lean formalization in plby/lean-proofs).

## Submissions on the site (ops/COUNTED.md: one)

jjv5nd, ToskElCalcetin, 26 December 2026, VERIFIED, repository ToskElCalcetin/erdos-lean, folder problems/Erdos904/ExactValue (README and theorem list read). It proves, in Lean, for 1 <= r <= n, t_r(n) <= m < C(n,2), 2m = nk+s, 0 <= s < n: Delta_r(n,m) = rk + min(r, ceil(s/(n-1-k))). This is the exact value that our first version had as Theorem 1. That version called it new; this was wrong, because the page of the problem had not been read. The value is now credited to the submission and only used.
Why the rest is not contained in it: the theorem gives the value only. It does not say which graphs attain it (Theorem 1 and the Corollary here), and "Any value for m below the Turan number" is in its list of what is not proved (Theorem 2 here). The working report of the site for 904 does not exist ("Not found").

## New, by statement

* Theorem 1, F(N) even: s = 0 is known (equality in 2rm/n only for regular graphs, Bollobas-Nikiforov). At m = t_r(n) the degree structure is in Khadzhiivanov-Nenov 2005, Theorem 3.4 (opened, pages 86 to 93). For s >= 1 no earlier statement found.
* Theorem 1, F(N) odd: three types, one of them with a 5-cycle. No earlier statement found.
* Corollary (the Turan graph is the only extremal graph at m = t_r(n) iff n <= 2r or n = 1 mod r): no earlier statement found, except the remark of Bojilov-Nenov (2011) that the graph is not unique in a case that corresponds to r | n.
* Theorem 2: NOT new for r = 3 (Fan 1988 is at least as strong on both sides). For r >= 4 no earlier statement of (a) found, with the reservation that Faudree 1992, which has partial results below t_r(n), was not opened. The graphs of (b) are published: the published version of Bollobas-Nikiforov (page 2) describes them for every r and credits them to Erdos and Faudree (Faudree 1992, Theorem 2). Only the explicit estimate in (b) is computed here, and it may be in Faudree's paper.
* For r = 2 Theorem 2 is not stated (4m/n is known there).

## Sources

Read: Bollobas-Nikiforov, published version (EJC 12 (2005) N21) and math/0410218, in full; Bojilov-Nenov 1111.5598, pages 1 and 2; Khadzhiivanov-Nenov 2005 in the parts cited. Not opened: Edwards 1977/1978, Faudree 1992, Fan 1988, Bollobas-Erdos 1975 (no open copy found). Fan is cited from the notes in plasma-ai/erdos, which quote the theorems. Balsa (davidbp87-droid/erdos-904-delta3-below-turan): r = 3, 6 <= n <= 10, below t_3(n), a GitHub repository and not a submission on the site.

Searches (28 December 2026): about 45 DataCite queries, 4 web searches, GitHub names, code and trees (lefttosolve2, dotcsv, plby, plasma-ai, davidbp87-droid, ToskElCalcetin), titles with 904; repeated at 05:00 for the new statements (degrees in cliques, heavy cliques, clique degree sum, uniqueness, stability), nothing relevant.

## Checks

run_all.sh, about 30 seconds on the Mac without geng, 45 to 90 seconds on a rented machine with geng (logs/geng.log comes from there). All graphs with n <= 8; all graphs with 9 to 13 vertices and few missing edges (about 10 million): no exception to Theorem 1 or the Corollary. n = 11, r = 3, m = 41: 8 extremal graphs (1 + 5 + 2), also counted by hand.
