/*
 * The rank-six support roster's counts, computed from the paper's definitions.
 *
 * Part 1 (no input file). Build the rank-six hive model from Section 2 of the
 * paper: the triangle T_6 of 28 height points, its 45 elementary rhombi (two
 * unit triangles sharing an edge; obtuse corners minus acute corners), the ten
 * interior coordinates, the interior normal of every rhombus row, the distinct
 * directions among them, and the six barycentric coordinate permutations.
 * Then, for q = 1..9, count exactly the independent q-subsets of the
 * directions and their orbits under the six permutations.  Independence is
 * decided by a basis of the rational kernel of the chosen directions, kept as
 * integer vectors and updated by fraction-free elimination (see visit()).
 * Arithmetic: the kernel update, every inner product, the height slacks and
 * the rank of the rhombus forms check each product, sum and difference for
 * 64-bit overflow.  The rest is bounded by construction: rhombus coefficients
 * have magnitude at most 2, an identity side sums at most 64 rows, input
 * values are at most 1,000,000 in magnitude, and the counters stay below
 * 6 * C(42,9) < 2^32 in unsigned 64-bit words.
 *
 * Part 2 (only with --closure FILE).  FILE is a plain transcription, written
 * by verify.py, of the repository's CLOSURE-CERTIFICATE.json: its points, its
 * 45 rows, its feasible heights and its positive identities.  This program
 * checks that every height satisfies all 45 rhombus inequalities and that
 * every identity is an exact equality of disjoint unit-coefficient sums of
 * rows.  Then, for every nine-normal orbit representative and every physical
 * branch over it, it evaluates the retention condition
 *     rank{ n_r : r in cl(S) } = 9
 * with the closure bounded above by the feasible heights (V) and below by the
 * Horn closure of the identities (R).  Since R(S) <= cl(S) <= V(S), retention
 * under V implies retention under cl, which implies retention under R; when
 * the two agree on every branch, both equal retention under the exact closure.
 *
 * Output: one JSON object on standard output.  The program states what it
 * computed; it compares nothing with recorded numbers (verify.py does that).
 * It exits 2 with "REFUSED: ..." on malformed input, overflow, or a broken
 * internal invariant.
 *
 * Usage: roster_count [--closure FILE] [--perturb-row R]
 * --perturb-row is a control only: it adds one to the coefficient of h(2,2)
 * in rhombus row R after the rows are built, so that the geometry is wrong.
 */
#include <errno.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define N 6                  /* the rank */
#define NPTS 28              /* (N+1)(N+2)/2 points of T_6 */
#define MAXROWS 64           /* row masks are 64-bit words */
#define NINT 10              /* (N-1)(N-2)/2 interior coordinates */
#define MAXDIR 64
#define NG 6                 /* permutations of three barycentric coordinates */
#define MAXQ 9
#define MAXHEIGHTS 192       /* three 64-bit words */
#define MAXCLAUSES 4096

typedef long long ll;

static void refuse(const char *message) {
    fprintf(stderr, "REFUSED: %s\n", message);
    exit(2);
}

/* ---------- checked integer arithmetic ---------- */

static ll checked_mul(ll a, ll b) {
    if (a == 0 || b == 0) return 0;
    if ((a > 0 && b > 0 && a > LLONG_MAX / b) || (a < 0 && b < 0 && a < LLONG_MAX / b) ||
        (a > 0 && b < 0 && b < LLONG_MIN / a) || (a < 0 && b > 0 && a < LLONG_MIN / b))
        refuse("integer overflow in a product");
    return a * b;
}

static ll checked_sub(ll a, ll b) {
    if ((b < 0 && a > LLONG_MAX + b) || (b > 0 && a < LLONG_MIN + b))
        refuse("integer overflow in a difference");
    return a - b;
}

static ll checked_add(ll a, ll b) {
    if ((b > 0 && a > LLONG_MAX - b) || (b < 0 && a < LLONG_MIN - b))
        refuse("integer overflow in a sum");
    return a + b;
}

static ll absll(ll a) {
    if (a == LLONG_MIN) refuse("integer overflow in an absolute value");
    return a < 0 ? -a : a;
}

static ll gcdll(ll a, ll b) {
    a = absll(a);
    b = absll(b);
    while (b) {
        ll t = a % b;
        a = b;
        b = t;
    }
    return a;
}

/* ---------- the hive model (paper, Section 2) ---------- */

static int PI[NPTS], PJ[NPTS];          /* point k is (PI[k], PJ[k]) */
static int ptindex[N + 1][N + 1];       /* -1 outside T_6 */
static int nrows;
static int ROW[MAXROWS][NPTS];          /* rhombus forms on all 28 heights */
static int INTERIOR[NINT];              /* point index of interior coordinate c */
static int ndir;
static int DIR[MAXDIR][NINT];           /* distinct interior normals, sorted */
static int ROWDIR[MAXROWS];
static int dirrows[MAXDIR][2], ndirrows[MAXDIR];
static int unit_triangles;

static int group_ok = 1;                /* do the six permutations act on the rows? */
static int group_closed = 1, group_isometric = 1, group_distinct = 1;
static int PM[NG][NPTS];                /* point maps */
static int RM[NG][MAXROWS];             /* row maps */
static int DMAP[NG][MAXDIR];            /* direction maps */

static int point_at(int i, int j) {
    if (i < 0 || i > N || j < 0 || j > N - i) return -1;
    return ptindex[i][j];
}

/* Adjacent lattice points of the triangle: the difference is a unit step along
   one of its three side directions (1,0), (0,1), (1,-1), or their negatives. */
static int adjacent(int p, int q) {
    int di = PI[q] - PI[p], dj = PJ[q] - PJ[p];
    return (di == 1 && dj == 0) || (di == -1 && dj == 0) || (di == 0 && dj == 1) ||
           (di == 0 && dj == -1) || (di == 1 && dj == -1) || (di == -1 && dj == 1);
}

static int same_form(const int *a, const int *b) {
    return memcmp(a, b, sizeof(int) * NPTS) == 0;
}

static int find_row(const int *form) {
    for (int r = 0; r < nrows; r++)
        if (same_form(ROW[r], form)) return r;
    return -1;
}

static int cmp_dir(const int *a, const int *b) {
    for (int c = 0; c < NINT; c++)
        if (a[c] != b[c]) return a[c] < b[c] ? -1 : 1;
    return 0;
}

/* Rank over Q of an integer matrix, by fraction-free (Bareiss) elimination. */
static int integer_rank(int rows, int cols, const int src[][NPTS]) {
    ll a[MAXROWS][NPTS];
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) a[r][c] = src[r][c];
    int rank = 0;
    ll previous = 1;
    for (int c = 0; c < cols && rank < rows; c++) {
        int pivot = -1;
        for (int r = rank; r < rows; r++)
            if (a[r][c]) { pivot = r; break; }
        if (pivot < 0) continue;
        if (pivot != rank)
            for (int k = 0; k < cols; k++) { ll t = a[pivot][k]; a[pivot][k] = a[rank][k]; a[rank][k] = t; }
        for (int r = rank + 1; r < rows; r++) {
            for (int k = c + 1; k < cols; k++) {
                ll v = checked_sub(checked_mul(a[r][k], a[rank][c]), checked_mul(a[r][c], a[rank][k]));
                if (v % previous) refuse("inexact Bareiss division");
                a[r][k] = v / previous;
            }
            a[r][c] = 0;
        }
        previous = a[rank][c];
        rank++;
    }
    return rank;
}

static int rows_match_paper_formulas;   /* the A, B, C rhombi of the paper */
static int interior_order_matches_paper;
static int zero_interior_normals;
static int directions_primitive;
static int shared_directions, max_rows_per_direction;
static int row_form_rank;
static int perturbed_row = -1;

static void build_model(void) {
    int k = 0;
    for (int i = 0; i <= N; i++)
        for (int j = 0; j <= N; j++) ptindex[i][j] = -1;
    for (int i = 0; i <= N; i++)
        for (int j = 0; i + j <= N; j++) {
            PI[k] = i;
            PJ[k] = j;
            ptindex[i][j] = k++;
        }
    if (k != NPTS) refuse("point count");

    /* Unit triangles: three mutually adjacent points. */
    int tri[64][3], ntri = 0;
    for (int a = 0; a < NPTS; a++)
        for (int b = a + 1; b < NPTS; b++)
            for (int c = b + 1; c < NPTS; c++)
                if (adjacent(a, b) && adjacent(a, c) && adjacent(b, c)) {
                    if (ntri == 64) refuse("too many unit triangles");
                    tri[ntri][0] = a; tri[ntri][1] = b; tri[ntri][2] = c;
                    ntri++;
                }
    unit_triangles = ntri;

    /* Elementary rhombi: two unit triangles sharing an edge.  The shared
       corners are obtuse, the other two acute; the form is obtuse minus acute. */
    nrows = 0;
    for (int x = 0; x < ntri; x++)
        for (int y = x + 1; y < ntri; y++) {
            int shared = 0;
            for (int u = 0; u < 3; u++)
                for (int v = 0; v < 3; v++) shared += tri[x][u] == tri[y][v];
            if (shared != 2) continue;
            if (nrows == MAXROWS) refuse("too many rhombi");
            int *form = ROW[nrows];
            memset(form, 0, sizeof(int) * NPTS);
            for (int u = 0; u < 3; u++) {
                int in_y = 0;
                for (int v = 0; v < 3; v++) in_y |= tri[x][u] == tri[y][v];
                form[tri[x][u]] += in_y ? 1 : -1;
            }
            for (int v = 0; v < 3; v++) {
                int in_x = 0;
                for (int u = 0; u < 3; u++) in_x |= tri[y][v] == tri[x][u];
                if (!in_x) form[tri[y][v]] -= 1;
            }
            nrows++;
        }

    if (perturbed_row >= 0) {
        if (perturbed_row >= nrows) refuse("perturbed row out of range");
        ROW[perturbed_row][point_at(2, 2)] += 1;
    }

    /* Cross-check against the paper's explicit rhombi (geometry-strengthening.tex):
       A_{i,j} = -h(i,j)+h(i+1,j)+h(i,j+1)-h(i+1,j+1),
       B_{i,j} = -h(i,j)+h(i,j+1)+h(i-1,j+1)-h(i-1,j+2),
       C_{i,j} = -h(i,j)+h(i-1,j+1)+h(i-1,j)-h(i-2,j+1), where all four points exist. */
    {
        int listed = 0, found = 0, used[MAXROWS] = {0};
        static const int corner[3][4][2] = {
            {{0, 0}, {1, 0}, {0, 1}, {1, 1}},
            {{0, 0}, {0, 1}, {-1, 1}, {-1, 2}},
            {{0, 0}, {-1, 1}, {-1, 0}, {-2, 1}}};
        static const int sign[4] = {-1, 1, 1, -1};
        for (int t = 0; t < 3; t++)
            for (int i = 0; i <= N + 2; i++)
                for (int j = 0; j <= N + 2; j++) {
                    int pts[4], ok = 1;
                    for (int c = 0; c < 4; c++) {
                        pts[c] = point_at(i + corner[t][c][0], j + corner[t][c][1]);
                        ok &= pts[c] >= 0;
                    }
                    if (!ok) continue;
                    int form[NPTS] = {0};
                    for (int c = 0; c < 4; c++) form[pts[c]] += sign[c];
                    listed++;
                    int r = find_row(form);
                    if (r >= 0 && !used[r]) { used[r] = 1; found++; }
                }
        rows_match_paper_formulas = listed == nrows && found == nrows;
    }

    /* Interior coordinates: the points off the boundary i = 0, j = 0, i + j = 6,
       in the paper's order (1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(3,1),(3,2),(4,1). */
    {
        static const int paper[NINT][2] = {{1, 1}, {1, 2}, {1, 3}, {1, 4}, {2, 1},
                                           {2, 2}, {2, 3}, {3, 1}, {3, 2}, {4, 1}};
        int c = 0;
        interior_order_matches_paper = 1;
        for (int p = 0; p < NPTS; p++) {
            if (PI[p] == 0 || PJ[p] == 0 || PI[p] + PJ[p] == N) continue;
            if (c == NINT) refuse("interior count");
            INTERIOR[c] = p;
            interior_order_matches_paper &= PI[p] == paper[c][0] && PJ[p] == paper[c][1];
            c++;
        }
        if (c != NINT) refuse("interior count");
    }

    row_form_rank = integer_rank(nrows, NPTS, (const int(*)[NPTS])ROW);

    /* Interior normals and their distinct directions. */
    int normal[MAXROWS][NINT];
    zero_interior_normals = 0;
    for (int r = 0; r < nrows; r++) {
        int nonzero = 0;
        for (int c = 0; c < NINT; c++) {
            normal[r][c] = ROW[r][INTERIOR[c]];
            nonzero |= normal[r][c] != 0;
        }
        zero_interior_normals += !nonzero;
    }
    if (zero_interior_normals) refuse("a rhombus row has a zero interior normal");
    ndir = 0;
    for (int r = 0; r < nrows; r++) {
        int seen = 0;
        for (int d = 0; d < ndir; d++) seen |= cmp_dir(DIR[d], normal[r]) == 0;
        if (seen) continue;
        if (ndir == MAXDIR) refuse("too many directions");
        memcpy(DIR[ndir++], normal[r], sizeof(int) * NINT);
    }
    for (int a = 1; a < ndir; a++)       /* sort the directions lexicographically */
        for (int b = a; b > 0 && cmp_dir(DIR[b - 1], DIR[b]) > 0; b--) {
            int t[NINT];
            memcpy(t, DIR[b], sizeof t);
            memcpy(DIR[b], DIR[b - 1], sizeof t);
            memcpy(DIR[b - 1], t, sizeof t);
        }
    directions_primitive = 1;
    for (int d = 0; d < ndir; d++) {
        ll g = 0;
        for (int c = 0; c < NINT; c++) g = gcdll(g, DIR[d][c]);
        directions_primitive &= g == 1;
        ndirrows[d] = 0;
    }
    for (int r = 0; r < nrows; r++) {
        int d = 0;
        while (cmp_dir(DIR[d], normal[r]) != 0) d++;
        ROWDIR[r] = d;
        if (ndirrows[d] == 2) refuse("a direction has more than two rows");
        dirrows[d][ndirrows[d]++] = r;
    }
    shared_directions = 0;
    max_rows_per_direction = 0;
    for (int d = 0; d < ndir; d++) {
        shared_directions += ndirrows[d] == 2;
        if (ndirrows[d] > max_rows_per_direction) max_rows_per_direction = ndirrows[d];
    }
}

/* The six permutations of the barycentric coordinates (i, j, 6-i-j). */
static void build_group(void) {
    static const int perm[NG][3] = {{0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}};
    for (int g = 0; g < NG; g++) {
        for (int p = 0; p < NPTS; p++) {
            int b[3] = {PI[p], PJ[p], N - PI[p] - PJ[p]};
            int q = point_at(b[perm[g][0]], b[perm[g][1]]);
            if (q < 0) refuse("a permutation leaves the triangle");
            PM[g][p] = q;
        }
        for (int r = 0; r < nrows; r++) {
            int image[NPTS] = {0};
            for (int p = 0; p < NPTS; p++) image[PM[g][p]] += ROW[r][p];
            RM[g][r] = find_row(image);
            if (RM[g][r] < 0) group_ok = 0;
        }
    }
    for (int g = 0; g < NG; g++)
        for (int h = g + 1; h < NG; h++)
            if (memcmp(PM[g], PM[h], sizeof PM[g]) == 0) group_distinct = 0;
    for (int g = 0; g < NG; g++)
        for (int h = 0; h < NG; h++) {
            int matches = 0;
            for (int t = 0; t < NG; t++) {
                int ok = 1;
                for (int p = 0; p < NPTS; p++) ok &= PM[t][p] == PM[g][PM[h][p]];
                matches += ok;
            }
            group_closed &= matches == 1;
        }
    if (!group_ok) return;
    /* The induced action on directions, with both rows of a shared direction
       going to the two rows of one direction, and the interior coordinates
       permuted (an isometry of Z^10 with its standard metric). */
    for (int g = 0; g < NG; g++) {
        int IM[NINT];
        for (int c = 0; c < NINT; c++) {
            IM[c] = -1;
            for (int e = 0; e < NINT; e++)
                if (INTERIOR[e] == PM[g][INTERIOR[c]]) IM[c] = e;
            if (IM[c] < 0) { group_isometric = 0; group_ok = 0; return; }
        }
        for (int d = 0; d < ndir; d++) DMAP[g][d] = ROWDIR[RM[g][dirrows[d][0]]];
        for (int r = 0; r < nrows; r++)
            if (ROWDIR[RM[g][r]] != DMAP[g][ROWDIR[r]]) group_ok = 0;
        for (int d = 0; d < ndir; d++)
            for (int c = 0; c < NINT; c++)
                if (DIR[DMAP[g][d]][IM[c]] != DIR[d][c]) group_isometric = 0;
        int hit[MAXDIR] = {0};
        for (int d = 0; d < ndir; d++) hit[DMAP[g][d]]++;
        for (int d = 0; d < ndir; d++)
            if (hit[d] != 1) group_ok = 0;
    }
    if (!group_isometric || !group_closed || !group_distinct) group_ok = 0;
}

/* ---------- the closure certificate (part 2) ---------- */

static int closure_loaded;
static int nheights, height_words;
static uint64_t TIGHT[MAXROWS][3];       /* heights on which row r is tight */
static int nclauses;
static uint64_t CPREM[MAXCLAUSES];       /* premise row masks */
static int CCONC[MAXCLAUSES];            /* conclusion row */
static long long slacks_checked, identity_coordinate_checks;
static int nidentities, identities_2_2, identities_3_3, identities_other;

/* The closure input is read as whole tokens: maximal runs of non-separator
   bytes, separated by space, tab, carriage return or newline.  A token longer
   than TOKEN_MAX bytes, a NUL byte or any other control byte refuses, so a
   token can neither be split in two nor carry a hidden suffix.  Integers are
   converted with range checks, against INT_MIN and INT_MAX before narrowing
   and then against [-INPUT_BOUND, INPUT_BOUND], so later products start from
   small values. */
#define TOKEN_MAX 63
#define INPUT_BOUND 1000000L

static int separator(int c) { return c == ' ' || c == '\t' || c == '\r' || c == '\n'; }

/* Reads the next token into token[0..TOKEN_MAX]; returns 0 at end of input. */
static int read_token(FILE *f, char *token) {
    int c, n = 0;
    while ((c = getc(f)) != EOF && separator(c)) {}
    while (c != EOF && !separator(c)) {
        if (c < 32 || c == 127) refuse("closure input holds a NUL or control byte");
        if (n == TOKEN_MAX) refuse("closure input token too long");
        token[n++] = (char)c;
        c = getc(f);
    }
    if (ferror(f)) refuse("closure input read error");
    token[n] = 0;
    return n > 0;
}

static void read_int(FILE *f, int *value, const char *what) {
    char token[TOKEN_MAX + 1], *end;
    if (!read_token(f, token)) refuse(what);
    errno = 0;
    long v = strtol(token, &end, 10);
    if (end == token || *end || errno == ERANGE) refuse(what);
    if (v < INT_MIN || v > INT_MAX) refuse(what);
    if (v < -INPUT_BOUND || v > INPUT_BOUND) refuse(what);
    *value = (int)v;
}

static void read_count(FILE *f, int *value, int low, int high, const char *what) {
    read_int(f, value, what);
    if (*value < low || *value > high) refuse(what);
}

static void expect_word(FILE *f, const char *word) {
    char token[TOKEN_MAX + 1];
    if (!read_token(f, token) || strcmp(token, word) != 0) refuse("closure input layout");
}

static void load_closure(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) refuse("cannot open the closure input");
    int count;
    expect_word(f, "ROSTER_COUNT_CLOSURE_V1");

    /* Points: the certificate's order, mapped onto this program's points. */
    expect_word(f, "points");
    read_count(f, &count, 0, NPTS, "point count");
    if (count != NPTS) refuse("the certificate does not list 28 points");
    int to_mine[NPTS], hit[NPTS] = {0};
    for (int k = 0; k < NPTS; k++) {
        int i, j;
        read_int(f, &i, "point");
        read_int(f, &j, "point");
        int p = point_at(i, j);
        if (p < 0 || hit[p]++) refuse("the certificate's points are not T_6");
        to_mine[k] = p;
    }

    /* Rows: each must be one of this program's rhombus forms, bijectively. */
    expect_word(f, "rows");
    read_count(f, &count, 0, MAXROWS, "row count");
    if (count != nrows) refuse("the certificate's row count differs from the model's");
    int row_to_mine[MAXROWS], row_hit[MAXROWS] = {0};
    for (int r = 0; r < count; r++) {
        int form[NPTS] = {0};
        for (int k = 0; k < NPTS; k++) {
            int v;
            read_int(f, &v, "row coefficient");
            form[to_mine[k]] = v;
        }
        int mine = find_row(form);
        if (mine < 0 || row_hit[mine]++) refuse("a certificate row is not a rhombus form of the model");
        row_to_mine[r] = mine;
    }

    /* Heights: every one must satisfy all rhombus inequalities. */
    expect_word(f, "heights");
    read_count(f, &nheights, 1, MAXHEIGHTS, "height count");
    if (nheights < 1 || nheights > MAXHEIGHTS) refuse("height count out of range");
    height_words = (nheights + 63) / 64;
    memset(TIGHT, 0, sizeof TIGHT);
    for (int h = 0; h < nheights; h++) {
        ll height[NPTS];
        for (int k = 0; k < NPTS; k++) {
            int v;
            read_int(f, &v, "height coordinate");
            height[to_mine[k]] = v;
        }
        for (int r = 0; r < nrows; r++) {
            ll slack = 0;
            for (int p = 0; p < NPTS; p++) slack = checked_add(slack, checked_mul(ROW[r][p], height[p]));
            slacks_checked++;
            if (slack < 0) refuse("a supplied height violates a rhombus inequality");
            if (slack == 0) TIGHT[r][h / 64] |= 1ULL << (h % 64);
        }
    }

    /* Identities: disjoint unit-coefficient sides with equal sums on all 28 heights. */
    expect_word(f, "identities");
    read_count(f, &nidentities, 0, MAXCLAUSES, "identity count");
    nclauses = 0;
    for (int t = 0; t < nidentities; t++) {
        int size[2], members[2][MAXROWS];
        uint64_t mask[2] = {0, 0};
        int sum[2][NPTS];
        memset(sum, 0, sizeof sum);
        for (int side = 0; side < 2; side++) {
            read_count(f, &size[side], 1, MAXROWS, "identity side size");
            if (size[side] < 1 || size[side] > nrows) refuse("identity side size");
            for (int m = 0; m < size[side]; m++) {
                int r, coefficient;
                read_int(f, &r, "identity row");
                read_int(f, &coefficient, "identity coefficient");
                if (r < 0 || r >= nrows) refuse("identity row out of range");
                if (coefficient != 1) refuse("an identity coefficient is not one");
                r = row_to_mine[r];
                if (mask[side] >> r & 1) refuse("a row repeats within an identity side");
                mask[side] |= 1ULL << r;
                members[side][m] = r;
                for (int p = 0; p < NPTS; p++) sum[side][p] += ROW[r][p];
            }
        }
        if (mask[0] & mask[1]) refuse("an identity's two sides share a row");
        for (int p = 0; p < NPTS; p++) {
            identity_coordinate_checks++;
            if (sum[0][p] != sum[1][p]) refuse("an identity is not an exact equality of forms");
        }
        if (size[0] == 2 && size[1] == 2) identities_2_2++;
        else if (size[0] == 3 && size[1] == 3) identities_3_3++;
        else identities_other++;
        /* If every row of one side vanishes, every row of the other side does. */
        for (int side = 0; side < 2; side++)
            for (int m = 0; m < size[1 - side]; m++) {
                int conclusion = members[1 - side][m], duplicate = 0;
                for (int c = 0; c < nclauses; c++)
                    duplicate |= CPREM[c] == mask[side] && CCONC[c] == conclusion;
                if (duplicate) continue;
                if (nclauses == MAXCLAUSES) refuse("too many Horn clauses");
                CPREM[nclauses] = mask[side];
                CCONC[nclauses++] = conclusion;
            }
    }
    expect_word(f, "end");
    {
        char extra[TOKEN_MAX + 1];
        if (read_token(f, extra)) refuse("closure input continues after its end marker");
    }
    fclose(f);
    closure_loaded = 1;
}

/* ---------- the enumeration ---------- */

static int s[MAXQ + 1];
static int img[MAXQ + 1][NG][MAXQ + 1];  /* sorted images of s[0..q-1] */
static unsigned long long literal[MAXQ + 1], orbits[MAXQ + 1];
static unsigned long long orbit_size_sum[MAXQ + 1], stabilizer_sum[MAXQ + 1];
static ll max_kernel_entry;

static unsigned long long branches, retained_V, retained_R, retained_V_originals, retained_R_originals;
static unsigned long long branch_disagreements, orbit_disagreements, retained_branches_V;
static unsigned long long representative_index;
static int first_disagreement_set, first_disagreement[MAXQ], first_disagreement_branch[MAXQ];
static int first_disagreement_V, first_disagreement_R;
static unsigned long long first_disagreement_representative;

static void retention(const ll *w, int stab) {
    int dot_zero[MAXDIR];
    for (int d = 0; d < ndir; d++) {
        ll dot = 0;
        for (int c = 0; c < NINT; c++) dot = checked_add(dot, checked_mul(DIR[d][c], w[c]));
        dot_zero[d] = dot == 0;
    }
    for (int k = 0; k < MAXQ; k++)
        if (!dot_zero[s[k]]) refuse("the kernel vector does not annihilate the support");
    uint64_t span = 0;                   /* rows whose normal is orthogonal to w */
    for (int r = 0; r < nrows; r++)
        if (dot_zero[ROWDIR[r]]) span |= 1ULL << r;
    int twin[MAXQ], ntwin = 0;
    for (int k = 0; k < MAXQ; k++)
        if (ndirrows[s[k]] == 2) twin[ntwin++] = k;
    int anyV = 0, anyR = 0;
    for (int b = 0; b < (1 << ntwin); b++) {
        branches++;
        uint64_t S = 0;
        int choice[MAXQ] = {0};
        for (int t = 0; t < ntwin; t++) choice[twin[t]] = (b >> t) & 1;
        for (int k = 0; k < MAXQ; k++) S |= 1ULL << dirrows[s[k]][choice[k]];
        /* Upper bound V(S): rows tight on every supplied height on which all of S is tight. */
        uint64_t surviving[3] = {0, 0, 0};
        for (int z = 0; z < height_words; z++) {
            int bits = nheights - 64 * z;
            surviving[z] = bits >= 64 ? ~0ULL : ((1ULL << bits) - 1);
        }
        for (int r = 0; r < nrows; r++)
            if (S >> r & 1)
                for (int z = 0; z < height_words; z++) surviving[z] &= TIGHT[r][z];
        uint64_t V = 0;
        for (int r = 0; r < nrows; r++) {
            int contained = 1;
            for (int z = 0; z < height_words; z++) contained &= (surviving[z] & ~TIGHT[r][z]) == 0;
            if (contained) V |= 1ULL << r;
        }
        if (S & ~V) refuse("a selected row lies outside its upper closure");
        int okV = (V & ~span) == 0;
        int okR = 1;
        if (!okV) {
            /* Lower bound R(S): Horn closure under the identities, stopped as
               soon as it reaches a row outside the span (retention fails). */
            uint64_t M = S;
            int changed = 1;
            while (changed && okR) {
                changed = 0;
                for (int c = 0; c < nclauses; c++)
                    if (!(M >> CCONC[c] & 1) && (CPREM[c] & ~M) == 0) {
                        M |= 1ULL << CCONC[c];
                        changed = 1;
                        if (!(span >> CCONC[c] & 1)) { okR = 0; break; }
                    }
            }
            if (M & ~V) refuse("the lower closure exceeds the upper closure");
        }
        /* Where V retains, R retains too: R(S) <= V(S) and both are sound. */
        retained_branches_V += okV;
        if (okV != okR) {
            branch_disagreements++;
            if (!first_disagreement_set) {
                first_disagreement_set = 1;
                memcpy(first_disagreement, s, sizeof first_disagreement);
                memcpy(first_disagreement_branch, choice, sizeof first_disagreement_branch);
                first_disagreement_V = okV;
                first_disagreement_R = okR;
                first_disagreement_representative = representative_index;
            }
        }
        anyV |= okV;
        anyR |= okR;
    }
    if (anyV) { retained_V++; retained_V_originals += NG / stab; }
    if (anyR) { retained_R++; retained_R_originals += NG / stab; }
    orbit_disagreements += anyV != anyR;
}

static int lex_compare(const int *a, const int *b, int q) {
    for (int k = 0; k < q; k++)
        if (a[k] != b[k]) return a[k] < b[k] ? -1 : 1;
    return 0;
}

/* s[0..q-1] is independent, and K[0..dim-1], dim = 10 - q, is a basis of the
   rational kernel {x in Q^10 : <n_s, x> = 0 for every s in s[0..q-1]}, stored as
   integer vectors.  (This is a basis over Q, not a basis of the saturated
   integer kernel; only rank is decided here.)
   Adding direction j: put t_i = <n_j, K_i>.  If every t_i is zero, n_j is
   orthogonal to the whole kernel, hence in the span of s, and s + {j} is
   dependent.  Otherwise take the first i = p with t_p != 0 and form, for
   every i != p, K'_i = t_p K_i - t_i K_p.  Each K'_i is orthogonal to n_j
   (t_p t_i - t_i t_p = 0) and to every n_s (as K_i and K_p are).  The dim - 1
   vectors are linearly independent: a relation sum c_i K'_i = 0 reads
   sum c_i t_p K_i - (sum c_i t_i) K_p = 0, and since the K_i are independent
   and t_p != 0, every c_i = 0.  The kernel of s + {j} has dimension dim - 1,
   so the K'_i are a basis of it.  Dividing a vector by the gcd of its
   coordinates rescales it by a nonzero rational and changes neither its
   orthogonality nor the span. */
static void visit(int q, ll K[][NINT], int dim) {
    if (q > 0) {
        literal[q]++;
        if (group_ok) {
            int canonical = 1, stab = 0;
            for (int g = 0; g < NG; g++) {
                int c = lex_compare(img[q][g], s, q);
                if (c < 0) canonical = 0;
                if (c == 0) stab++;
            }
            if (stab < 1 || NG % stab) refuse("stabilizer order");
            stabilizer_sum[q] += stab;
            if (canonical) {
                orbits[q]++;
                orbit_size_sum[q] += NG / stab;
                if (q == MAXQ && closure_loaded) {
                    retention(K[0], stab);
                    representative_index++;
                }
            }
        }
        if (q == MAXQ) return;
    }
    ll NK[NINT][NINT];
    for (int j = q ? s[q - 1] + 1 : 0; j < ndir; j++) {
        ll t[NINT];
        int p = -1;
        for (int i = 0; i < dim; i++) {
            ll v = 0;
            for (int c = 0; c < NINT; c++) v = checked_add(v, checked_mul(DIR[j][c], K[i][c]));
            t[i] = v;
            if (v && p < 0) p = i;
        }
        if (p < 0) continue;             /* direction j is in the span of s */
        int nd = 0;
        for (int i = 0; i < dim; i++) {
            if (i == p) continue;
            ll g = 0;
            for (int c = 0; c < NINT; c++) {
                NK[nd][c] = checked_sub(checked_mul(t[p], K[i][c]), checked_mul(t[i], K[p][c]));
                g = gcdll(g, NK[nd][c]);
            }
            if (g == 0) refuse("a kernel vector vanished");
            for (int c = 0; c < NINT; c++) {
                NK[nd][c] /= g;
                if (absll(NK[nd][c]) > max_kernel_entry) max_kernel_entry = absll(NK[nd][c]);
            }
            nd++;
        }
        s[q] = j;
        for (int g = 0; g < NG && group_ok; g++) {
            int v = DMAP[g][j], k = 0, m = 0;
            while (k < q && img[q][g][k] < v) img[q + 1][g][m++] = img[q][g][k++];
            img[q + 1][g][m++] = v;
            while (k < q) img[q + 1][g][m++] = img[q][g][k++];
        }
        visit(q + 1, NK, nd);
    }
}

/* ---------- output ---------- */

static void print_array(const char *name, const unsigned long long *a, int last) {
    printf("\"%s\":[", name);
    for (int q = 1; q <= MAXQ; q++) printf("%s%llu", q > 1 ? "," : "", a[q]);
    printf("]%s", last ? "" : ",");
}

int main(int argc, char **argv) {
    const char *closure_path = NULL;
    for (int a = 1; a < argc; a++) {
        if (!strcmp(argv[a], "--closure") && a + 1 < argc) closure_path = argv[++a];
        else if (!strcmp(argv[a], "--perturb-row") && a + 1 < argc) {
            char *end;
            const char *text = argv[++a];
            errno = 0;
            long r = strtol(text, &end, 10);
            if (end == text || *end || errno == ERANGE || r < 0 || r >= MAXROWS) refuse("--perturb-row needs a row number");
            perturbed_row = (int)r;
        } else refuse("usage: roster_count [--closure FILE] [--perturb-row R]");
    }
    build_model();
    build_group();
    if (closure_path) {
        if (!group_ok) refuse("the retained total needs the six-element group to act on the rows");
        load_closure(closure_path);
    }

    ll K[NINT][NINT];
    memset(K, 0, sizeof K);
    for (int c = 0; c < NINT; c++) K[c][c] = 1;
    visit(0, K, NINT);

    printf("{\"schema\":\"rank-six-roster-count-v1\",\"geometry\":{");
    printf("\"points\":%d,\"unit_triangles\":%d,\"rows\":%d,\"rows_match_paper_formulas\":%s,",
           NPTS, unit_triangles, nrows, rows_match_paper_formulas ? "true" : "false");
    printf("\"interior_coordinates\":%d,\"interior_order_matches_paper\":%s,\"row_form_rank\":%d,",
           NINT, interior_order_matches_paper ? "true" : "false", row_form_rank);
    printf("\"directions\":%d,\"directions_primitive\":%s,\"shared_directions\":%d,\"max_rows_per_direction\":%d,",
           ndir, directions_primitive ? "true" : "false", shared_directions, max_rows_per_direction);
    printf("\"group_order\":%d,\"group_closed\":%s,\"group_distinct\":%s,\"group_isometric\":%s,\"group_acts_on_rows\":%s,",
           NG, group_closed ? "true" : "false", group_distinct ? "true" : "false",
           group_isometric ? "true" : "false", group_ok ? "true" : "false");
    printf("\"perturbed_row\":%d},", perturbed_row);
    printf("\"counts\":{");
    print_array("literal", literal, 0);
    if (group_ok) {
        print_array("orbits", orbits, 0);
        print_array("orbit_size_sums", orbit_size_sum, 0);
        print_array("stabilizer_sums", stabilizer_sum, 0);
    } else {
        printf("\"orbits\":null,\"orbit_size_sums\":null,\"stabilizer_sums\":null,");
    }
    printf("\"max_kernel_entry\":%lld},", max_kernel_entry);
    if (!closure_loaded) {
        printf("\"closure\":null}\n");
        return 0;
    }
    printf("\"closure\":{\"heights\":%d,\"slacks_checked\":%lld,\"identities\":%d,", nheights, slacks_checked, nidentities);
    printf("\"identities_2_2\":%d,\"identities_3_3\":%d,\"identities_other\":%d,", identities_2_2, identities_3_3, identities_other);
    printf("\"identity_coordinate_checks\":%lld,\"horn_clauses\":%d,", identity_coordinate_checks, nclauses);
    printf("\"representatives\":%llu,\"branches\":%llu,\"retained_branches_upper\":%llu,", representative_index, branches, retained_branches_V);
    printf("\"retained_upper\":%llu,\"retained_lower\":%llu,", retained_V, retained_R);
    printf("\"retained_originals_upper\":%llu,\"retained_originals_lower\":%llu,", retained_V_originals, retained_R_originals);
    printf("\"branch_disagreements\":%llu,\"orbit_disagreements\":%llu,", branch_disagreements, orbit_disagreements);
    if (first_disagreement_set) {
        printf("\"first_disagreement\":{\"representative\":%llu,\"directions\":[", first_disagreement_representative);
        for (int k = 0; k < MAXQ; k++) printf("%s%d", k ? "," : "", first_disagreement[k]);
        printf("],\"branch_choices\":[");
        for (int k = 0; k < MAXQ; k++) printf("%s%d", k ? "," : "", first_disagreement_branch[k]);
        printf("],\"retained_upper\":%s,\"retained_lower\":%s}}}\n",
               first_disagreement_V ? "true" : "false", first_disagreement_R ? "true" : "false");
    } else {
        printf("\"first_disagreement\":null}}\n");
    }
    return 0;
}
