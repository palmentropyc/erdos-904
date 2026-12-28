/* extremal N [SHIFT]        all graphs with N <= 8 vertices and non-increasing degrees d(0) >= d(1) >= ... (every isomorphism type occurs)
   extremal - [SHIFT]        reads graphs in graph6 format from standard input and takes the COMPLEMENT of each (at most 15 vertices)
   Test of Theorem 1: for every r >= 2 and every graph with t_r(n) <= m < C(n,2) edges such that m is the largest number of edges for
   which the value N = D_r(n,m) occurs, "largest degree sum of an r-clique = N" holds if and only if the graph has one of the types
   (E), (O1), (O2), (O3). Also: no graph is below the formula for D_r(n,m) (m >= t_r(n)). In the first mode also Theorem 2(a)
   (upper bound for the loss below t_r(n)). SHIFT = 1 replaces 5 by 6 in type (O3), SHIFT = 2 drops type (O2): controls that must fail
   if such graphs occur; SHIFT = 3 adds 1 to the formula, SHIFT = 4 puts 1.6 for 2 in the bound of Theorem 2(a)
   (use N = 7; for N <= 6 no value is close enough to the bound). In the
   second mode the input should have one graph of each isomorphism type (geng); then the Corollary is tested for every r such that
   graphs with t_r(n) edges occur; SHIFT = 5 replaces n <= 2r by n <= 2r+2 there. Exit code 1 on failure, 2 on wrong use; time limit 3000 seconds. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <math.h>
static int n, adj[16], deg[16], best[17], shift;
static long graphs, type[4], wrong, low, D[17][128], turangraphs[17];
static void rec(int cand, int size, int sum) {
    if (sum > best[size]) best[size] = sum;
    while (cand) { int v = __builtin_ctz(cand); cand &= cand - 1; rec(cand & adj[v], size + 1, sum + deg[v]); }
}
static int turan(int r) { int rho = n % r; return ((r - 1) * (n * n - rho * rho) / r + rho * (rho - 1)) / 2; }
static int value(int r, int m) {
    if (2 * m == n * (n - 1)) return r * (n - 1);
    int q = 2 * m / n, s = (2 * m - q * n + n - q - 2) / (n - q - 1);
    return r * q + (s < r ? s : r);
}
static int F(int r, int N) { int q = N / r, s = N % r; return q * n + s * (n - q - 1); }
/* the vertices of X form disjoint independent sets of k vertices, each vertex adjacent to everything outside its set */
static int full(int X, int k) {
    int all = (1 << n) - 1;
    for (int v = 0; v < n; v++) if (X >> v & 1) {
        int M = all & ~adj[v];
        if ((M & ~X) || __builtin_popcount(M) != k) return 0;
        for (int w = 0; w < n; w++) if ((M >> w & 1) && (all & ~adj[w]) != M) return 0;
    }
    return 1;
}
/* type of the graph for N = rq+s: 0 none, 1 (E), 2 (O1), 3 (O2), 4 (O3) */
static int structure(int q, int s, int odd) {
    int T = 0, lowdeg = 0, k = n - q - 1, all = (1 << n) - 1;
    for (int v = 0; v < n; v++) { if (deg[v] == q + 1) T |= 1 << v; else if (deg[v] == q - 1) lowdeg++; else if (deg[v] != q) return 0; }
    int t = __builtin_popcount(T);
    if (!odd) return lowdeg == 0 && t == s * k && full(T, k);
    if (lowdeg == 1) return t == s * k && full(T, k) ? 2 : 0;
    if (lowdeg || t != s * k - 1) return 0;
    int C = 0, P = 0;
    for (int v = 0; v < n; v++) if (T >> v & 1) { int M = all & ~adj[v]; if (M & ~T) C |= 1 << v; }
    if (C) {
        if (shift == 2 || __builtin_popcount(C) != k - 1) return 0;
        for (int v = 0; v < n; v++) if (C >> v & 1) { int M = all & ~adj[v]; if ((M & T) != C) return 0; }
        return full(T & ~C, k) ? 3 : 0;
    }
    if (k != 3 || s < 2) return 0;
    for (int v = 0; v < n; v++) if (T >> v & 1) { int M = all & ~adj[v];
        for (int w = 0; w < n; w++) if ((M >> w & 1) && (all & ~adj[w]) != M) P |= 1 << v; }
    if (__builtin_popcount(P) != (shift == 1 ? 6 : 5)) return 0;
    for (int v = 0; v < n; v++) if (P >> v & 1) if ((all & ~adj[v]) & ~P) return 0;
    return full(T & ~P, 3) ? 4 : 0;       /* five vertices, complement regular of degree 2: a cycle of length 5 */
}
static void graph(void) {
    int m = 0; for (int v = 0; v < n; v++) { deg[v] = __builtin_popcount(adj[v]); m += deg[v]; }
    m /= 2; graphs++; memset(best, 0, sizeof best); rec((1 << n) - 1, 0, 0);
    for (int r = 2; r <= n; r++) {
        if (best[r] < D[r][m]) D[r][m] = best[r];
        if (m < turan(r) || 2 * m == n * (n - 1)) continue;
        if (m == turan(r) && best[r] <= (r - 1) * n) turangraphs[r]++;
        int N = value(r, m) + (shift == 3); if (best[r] < N) low++;
        N = value(r, m); if (2 * (m + 1) <= F(r, N)) continue;
        int odd = F(r, N) - 2 * m, k = structure(N / r, N % r, odd);
        if (k) type[k - 1]++;
        if ((best[r] == N) != (k > 0)) wrong++;
    }
}
int main(int c, char **a) {
    if (c < 2) return 2;
    shift = c > 2 ? atoi(a[2]) : 0; alarm(3000);
    for (int r = 0; r < 17; r++) for (int m = 0; m < 128; m++) D[r][m] = 1 << 20;
    int bad = 0, below = 0;
    if (a[1][0] == '-') {
        char line[256];
        while (fgets(line, sizeof line, stdin)) {
            if (line[0] == '>') continue;
            n = line[0] - 63; if (n < 2 || n > 15) return 2;
            for (int v = 0; v < n; v++) adj[v] = ((1 << n) - 1) & ~(1 << v);
            int bit = 0;
            for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, bit++)
                if ((line[1 + bit / 6] - 63) >> (5 - bit % 6) & 1) { adj[i] &= ~(1 << j); adj[j] &= ~(1 << i); }
            graph();
        }
        for (int r = 2; r < n; r++) if (turangraphs[r]) {
            int unique = n <= 2 * r + (shift == 5 ? 2 : 0) || n % r == 1;
            printf("n=%d r=%d: %ld graphs with t_r(n) = %d edges and value (r-1)n\n", n, r, turangraphs[r], turan(r));
            if ((turangraphs[r] == 1) != unique) { puts("the Corollary fails"); bad++; }
        }
    } else {
        n = atoi(a[1]); if (n < 2 || n > 8) return 2;
        int E = n * (n - 1) / 2;
        for (long g = 0; g < (1L << E); g++) {
            long rest = g; int ok = 1, prev = n; memset(adj, 0, sizeof adj);
            for (int i = 0; i < n && ok; i++) {
                int row = rest & ((1 << (n - 1 - i)) - 1); rest >>= n - 1 - i; adj[i] |= row << (i + 1);
                int d = __builtin_popcount(adj[i]); if (d > prev) ok = 0; prev = d;
                for (int j = i + 1; j < n; j++) if (adj[i] >> j & 1) adj[j] |= 1 << i;
            }
            if (ok) graph();
        }
        for (int r = 2; r <= n; r++) for (int m = 1; m < E; m++) {
            if (m >= turan(r)) { if (D[r][m] != value(r, m) + (shift == 3)) bad++; continue; }
            if (r == 2 || 2 * (r - 1) * m <= (r - 2) * n * n) continue;   /* Theorem 2 is about r >= 3 */
            below++; double x = (r - 1) * n - 2.0 * r * m / n, Z = (shift == 4 ? 1.6 : 2.0) * n / (r - 1) * (1 - sqrt(1 - (r - 1) * x / n));
            if ((r - 1) * n - D[r][m] > Z + 1e-9) bad++;   /* equivalent to 2rm/n - D <= (r-1)Z^2/(4n) */
        }
    }
    printf("%s n=%d: %ld graphs; types (E) %ld, (O1) %ld, (O2) %ld, (O3) %ld; %ld exceptions to Theorem 1, %ld graphs below the formula", a[1][0] == '-' ? "complements," : "all graphs,", n, graphs, type[0], type[1], type[2], type[3], wrong, low);
    if (a[1][0] != '-') printf("; %d pairs (r,m) for Theorem 2(a), %d wrong values", below, bad);
    puts("");
    return wrong || low || bad;
}
