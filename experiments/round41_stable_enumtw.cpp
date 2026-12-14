// Round 41 `stable` (research/round-41-stable.md, section 3): the all-twisted contractible special polyhedra with V
// vertices, by Round 40's orderly enumerator (round40_stable_enum.cpp, unchanged generation, canonicity test, face
// tracing, presentation, |det| and Tietze test) with one addition, a pruning of partial structures:
//   at every node of the search, every corner cycle whose half-edges are all paired is a face of every completion
//   (pairings and sheet bijections are never changed once set); if such a closed face is untwisted (side transport
//   as in process_complete), or if there are more than V + 1 closed faces, no completion is an all-twisted
//   polyhedron with chi = 1 (F = V + 1), and the node is cut.
// The cut removes only structures that cannot be all-twisted with F = V + 1, so the output is exactly the subset of
// Round 40's output with tw = V + 1 (checked at V <= 5 against the census of Round 40).  The --cut 0 option switches
// the cut off (then the program is Round 40's enumerator restricted to all-twisted output).
//
//   enumtw V OUTFILE [--cut 0|1] [--part R K Q]
//   --part R K Q: explore only the subtrees below the search nodes at position Q whose index (in the deterministic
//   order of the search) is R mod K; the outputs of R = 0, ..., K-1 partition the full output (every complete
//   structure has exactly one ancestor at position Q; the canonicity test and the cut depend only on the node).
//   The number of nodes at position Q is printed as split=...
//   output lines (chi = 1, |det| = 1, all cells twisted):  tw V status code   (status T: contractible by Tietze;
//   U: undecided, to GAP with round40_stable_census_gap.py)
// Build: as round40_stable_enum.cpp (needs round35_mm_lib.cpp).
#include "round35_mm_lib.cpp"

static int NV;                      // target number of vertices
static int partner_[64];            // half-edge partner or -1
static int8_t perm_[64][4];         // perm_[h][t], t != h%4
static int nd_;                     // discovered vertices
static long long nodes = 0, complete = 0, canonical = 0;
static long long byF[64];
static long long chi1 = 0, det1 = 0, trivT = 0, undec = 0;
static int HG = 0;                   // optional: genus of the handlebody whose special spines are listed
static long long hchi = 0, huntw = 0, hfree = 0, hnonor = 0;
static map<pair<int, int>, long long> byVtw;  // (V, tw) for contractible (T) classes
static map<pair<int, int>, long long> byVtwU; // undecided
static FILE* OUT;

// our code at position q (vertex q/4, slot q%4); requires partner known
static inline void our_code(int q, int* c) {
    int h = q, h2 = partner_[h];
    c[0] = h2 >> 2; c[1] = h2 & 3;
    int k = 2, l = q & 3;
    for (int l3 = 0; l3 < 4; l3++) if (l3 != l) c[k++] = perm_[h][l3];
}

// returns true if some alternative (start, labelling) BFS code is smaller than ours on a prefix of length < plen
// positions on which both are determined
static bool alt_smaller(int plen) {
    static int idx[16], order[16], lab[16][4];
    for (int v0 = 0; v0 < nd_; v0++) {
        for (int pi = 0; pi < 24; pi++) {
            if (v0 == 0 && pi == 0) continue;
            for (int v = 0; v < nd_; v++) idx[v] = -1;
            for (int s = 0; s < 4; s++) lab[v0][s] = PERMS4[pi][s];
            idx[v0] = 0; order[0] = v0;
            int no = 1;
            int q = 0;
            int res = 0;  // 0 undecided/equal, -1 alt smaller, 1 alt larger
            for (int i = 0; i < no && q < plen && res == 0; i++) {
                int v = order[i];
                int invl[4];
                for (int s = 0; s < 4; s++) invl[lab[v][s]] = s;
                for (int l = 0; l < 4 && q < plen; l++, q++) {
                    int s = invl[l], h = 4 * v + s, h2 = partner_[h];
                    if (h2 < 0) { res = 2; break; }  // undetermined: stop
                    int v2 = h2 >> 2, s2 = h2 & 3;
                    if (idx[v2] < 0) {
                        lab[v2][s2] = l;
                        for (int x = 0; x < 4; x++) if (x != s) lab[v2][perm_[h][x]] = lab[v][x];
                        idx[v2] = no; order[no++] = v2;
                    }
                    int a[5];
                    a[0] = idx[v2]; a[1] = lab[v2][s2];
                    int k = 2;
                    for (int l3 = 0; l3 < 4; l3++) if (l3 != l) a[k++] = lab[v2][perm_[h][invl[l3]]];
                    int b[5];
                    our_code(q, b);
                    for (int t = 0; t < 5; t++) {
                        if (a[t] < b[t]) { res = -1; break; }
                        if (a[t] > b[t]) { res = 1; break; }
                    }
                    if (res) break;
                }
            }
            if (res == -1) return true;
        }
    }
    return false;
}

// ---------------------------------------------------------------- presentation and Tietze test
typedef vector<int> Word;
static Word freered(const Word& w) {
    Word o;
    for (int x : w) { if (!o.empty() && o.back() == -x) o.pop_back(); else o.push_back(x); }
    return o;
}
static Word cycred(Word w) {
    w = freered(w);
    size_t a = 0, b = w.size();
    while (b - a >= 2 && w[a] == -w[b - 1]) { a++; b--; }
    return Word(w.begin() + a, w.begin() + b);
}
static long long absdet(vector<vector<long long>> M) {
    int n = M.size();
    long long prev = 1;
    int sign = 1;
    for (int k = 0; k < n; k++) {
        int piv = -1;
        for (int i = k; i < n; i++) if (M[i][k] != 0) { piv = i; break; }
        if (piv < 0) return 0;
        if (piv != k) { swap(M[piv], M[k]); sign = -sign; }
        for (int i = k + 1; i < n; i++) {
            for (int j = k + 1; j < n; j++) {
                __int128 v = (__int128)M[i][j] * M[k][k] - (__int128)M[i][k] * M[k][j];
                M[i][j] = (long long)(v / prev);
            }
            M[i][k] = 0;
        }
        prev = M[k][k];
    }
    long long d = M[n - 1][n - 1];
    return d < 0 ? -d : d;
}
// returns true if Tietze eliminations reduce the presentation to the empty one
static bool tietze_trivial(int g, vector<Word> rels) {
    vector<char> alive(g + 1, 1);
    int nal = g;
    for (auto& r : rels) r = cycred(r);
    while (true) {
        bool did = false;
        // drop empty relators
        vector<Word> nr;
        for (auto& r : rels) if (!r.empty()) nr.push_back(r);
        rels.swap(nr);
        if (nal == 0) return rels.empty();
        // shortest relator with a generator occurring once
        int bi = -1, bx = 0;
        size_t blen = SIZE_MAX;
        for (size_t i = 0; i < rels.size(); i++) {
            map<int, int> occ;
            for (int x : rels[i]) occ[abs(x)]++;
            for (auto& kv : occ)
                if (kv.second == 1 && rels[i].size() < blen) { blen = rels[i].size(); bi = i; bx = kv.first; }
        }
        if (bi < 0) return false;
        // r = u x^e v  (cyclically): rotate so that x^e is first: x^e w  => x = w^{-e}
        Word r = rels[bi];
        size_t pos = 0;
        while (abs(r[pos]) != bx) pos++;
        Word rot(r.begin() + pos, r.end());
        rot.insert(rot.end(), r.begin(), r.begin() + pos);
        int e = rot[0] > 0 ? 1 : -1;
        Word w(rot.begin() + 1, rot.end());
        Word val;  // value of x (positive letter)
        if (e == 1) { for (auto it = w.rbegin(); it != w.rend(); ++it) val.push_back(-*it); }
        else val = w;
        Word valinv;
        for (auto it = val.rbegin(); it != val.rend(); ++it) valinv.push_back(-*it);
        rels.erase(rels.begin() + bi);
        for (auto& s : rels) {
            Word t;
            for (int y : s) {
                if (y == bx) t.insert(t.end(), val.begin(), val.end());
                else if (y == -bx) t.insert(t.end(), valinv.begin(), valinv.end());
                else t.push_back(y);
            }
            s = cycred(t);
            if (s.size() > 4000) return false;
        }
        alive[bx] = 0; nal--;
        did = true;
        if (!did) return false;
    }
}

// Tietze eliminations only (a generator occurring exactly once in some relator is eliminated with that relator;
// empty relators are dropped): returns the number of generators left if every relator is eliminated, else -1.
// A return value G with no relator dropped means pi_1 is free of rank G.
static int tietze_free(int g, vector<Word> rels, bool& dropped) {
    int nal = g;
    dropped = false;
    for (auto& r : rels) r = cycred(r);
    while (true) {
        vector<Word> nr;
        for (auto& r : rels) if (!r.empty()) nr.push_back(r); else dropped = true;
        rels.swap(nr);
        if (rels.empty()) return nal;
        int bi = -1, bx = 0;
        size_t blen = SIZE_MAX;
        for (size_t i = 0; i < rels.size(); i++) {
            map<int, int> occ;
            for (int x : rels[i]) occ[abs(x)]++;
            for (auto& kv : occ)
                if (kv.second == 1 && rels[i].size() < blen) { blen = rels[i].size(); bi = i; bx = kv.first; }
        }
        if (bi < 0) return -1;
        Word r = rels[bi];
        size_t pos = 0;
        while (abs(r[pos]) != bx) pos++;
        Word rot(r.begin() + pos, r.end());
        rot.insert(rot.end(), r.begin(), r.begin() + pos);
        int e = rot[0] > 0 ? 1 : -1;
        Word w(rot.begin() + 1, rot.end());
        Word val;
        if (e == 1) { for (auto it = w.rbegin(); it != w.rend(); ++it) val.push_back(-*it); }
        else val = w;
        Word valinv;
        for (auto it = val.rbegin(); it != val.rend(); ++it) valinv.push_back(-*it);
        rels.erase(rels.begin() + bi);
        for (auto& s2 : rels) {
            Word t;
            for (int y : s2) {
                if (y == bx) t.insert(t.end(), val.begin(), val.end());
                else if (y == -bx) t.insert(t.end(), valinv.begin(), valinv.end());
                else t.push_back(y);
            }
            s2 = cycred(t);
            if (s2.size() > 4000) return -1;
        }
        nal--;
    }
}

static void process_complete() {
    complete++;
    Poly P;
    P.V = NV;
    P.partner.assign(4 * NV, -1);
    P.perm.assign(4 * NV, array<int8_t, 4>{-1, -1, -1, -1});
    for (int h = 0; h < 4 * NV; h++) {
        P.partner[h] = partner_[h];
        for (int t = 0; t < 4; t++) P.perm[h][t] = (t == (h & 3)) ? -1 : perm_[h][t];
    }
    if (!validate(P)) { fprintf(stderr, "invalid structure generated\n"); exit(2); }
    // faces
    int V = NV;
    vector<char> used(16 * V, 0);
    vector<vector<int>> faces;  // edge traversals: +-(edge index + 1)
    vector<int> twf;
    vector<int> eidx(4 * V, -1);
    int ne = 0;
    for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) eidx[h] = ne++;
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b) continue;
                if (used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                vector<int> cyc, word;
                int cv = v, ci = a, co = b;
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    cyc.push_back((cv * 4 + ci) * 4 + co);
                    int h = 4 * cv + co, h2 = P.partner[h];
                    word.push_back(h < h2 ? eidx[h] + 1 : -(eidx[h2] + 1));
                    int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                int lab = -1;
                for (int s = 0; s < 4; s++) if (s != a && s != b) { lab = s; break; }
                int lab0 = lab;
                for (int c : cyc) { int cv2 = c >> 4, co2 = c & 3; lab = P.perm[4 * cv2 + co2][lab]; }
                faces.push_back(word);
                twf.push_back(lab != lab0);
            }
    int F = faces.size();
    byF[min(F, 63)]++;
    if (HG > 0 && F == V + 1 - HG) {
        // optional (third argument G): untwisted classes with chi = 1 - G whose pi_1 is free of rank G by Tietze
        // eliminations: special spines of the genus-G handlebody (research/round-40-stable.md, Section 2.3)
        hchi++;
        int t0 = 0;
        for (int t : twf) t0 += t;
        if (t0 != 0) return;
        // orientability of the thickening: w(e) = 1 iff the slot permutation phi_e of the gluing along e (slot s -> s',
        // sheets by perm) is even; w = w_1(H(P)) by round-34-stable Lemma 1.1; a cell is twisted iff w(boundary) = 1
        // (checked against the side transport above); the thickening is orientable iff w is a coboundary on S(P)
        vector<int> we(ne, 0), ehalf(ne, -1);
        for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) {
            int pi[4], s0 = h & 3;
            for (int t = 0; t < 4; t++) pi[t] = (t == s0) ? (P.partner[h] & 3) : P.perm[h][t];
            int inv = 0;
            for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) inv += pi[a] > pi[b];
            we[eidx[h]] = (inv % 2 == 0);
            ehalf[eidx[h]] = h;
        }
        for (int f = 0; f < F; f++) {
            int sw = 0;
            for (int x : faces[f]) sw ^= we[abs(x) - 1];
            if (sw != twf[f]) { fprintf(stderr, "w/twist mismatch\n"); exit(5); }
        }
        {
            vector<int> col(V, -1);
            col[0] = 0;
            vector<int> stk = {0};
            bool ok = true;
            while (!stk.empty() && ok) {
                int v = stk.back(); stk.pop_back();
                for (int s = 0; s < 4; s++) {
                    int h = 4 * v + s, h2 = P.partner[h], u = h2 >> 2;
                    int c = col[v] ^ we[eidx[min(h, h2)]];
                    if (col[u] < 0) { col[u] = c; stk.push_back(u); }
                    else if (col[u] != c) { ok = false; break; }
                }
            }
            if (!ok) { hnonor++; return; }
        }
        huntw++;
        vector<char> intree(ne, 0), vis(V, 0);
        vector<int> st = {0};
        vis[0] = 1;
        for (size_t i = 0; i < st.size(); i++) {
            int v = st[i];
            for (int s = 0; s < 4; s++) {
                int h = 4 * v + s, h2 = P.partner[h], w = h2 >> 2;
                if (!vis[w]) { vis[w] = 1; st.push_back(w); intree[eidx[min(h, h2)]] = 1; }
            }
        }
        vector<int> gen(ne, 0);
        int g = 0;
        for (int e = 0; e < ne; e++) if (!intree[e]) gen[e] = ++g;
        vector<Word> rels;
        for (int f = 0; f < F; f++) {
            Word w;
            for (int x : faces[f]) { int e = abs(x) - 1; if (gen[e]) w.push_back(x > 0 ? gen[e] : -gen[e]); }
            rels.push_back(w);
        }
        bool dropped;
        int left = tietze_free(g, rels, dropped);
        if (left == HG && !dropped) {
            hfree++;
            fprintf(OUT, "H %d %d %s\n", HG, V, code_str(canon(P)).c_str());
        }
        return;
    }
    if (HG > 0) return;
    if (F != V + 1) return;
    chi1++;
    // spanning tree (BFS from 0), generator numbering of non-tree edges in edge order
    vector<char> intree(ne, 0), vis(V, 0);
    vector<int> st = {0};
    vis[0] = 1;
    for (size_t i = 0; i < st.size(); i++) {
        int v = st[i];
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, h2 = P.partner[h], w = h2 >> 2;
            if (!vis[w]) { vis[w] = 1; st.push_back(w); intree[eidx[min(h, h2)]] = 1; }
        }
    }
    vector<int> gen(ne, 0);
    int g = 0;
    for (int e = 0; e < ne; e++) if (!intree[e]) gen[e] = ++g;
    vector<Word> rels;
    vector<vector<long long>> M(F, vector<long long>(g, 0));
    for (int f = 0; f < F; f++) {
        Word w;
        for (int x : faces[f]) { int e = abs(x) - 1; if (gen[e]) w.push_back(x > 0 ? gen[e] : -gen[e]); }
        for (int x : w) M[f][abs(x) - 1] += x > 0 ? 1 : -1;
        rels.push_back(w);
    }
    if (g != F) { fprintf(stderr, "g != F\n"); exit(3); }
    if (absdet(M) != 1) return;
    det1++;
    int tw = 0;
    for (int t : twf) tw += t;
    bool triv = tietze_trivial(g, rels);
    int twc;
    string c = canon(P, &twc);
    if (twc != tw) { fprintf(stderr, "tw mismatch\n"); exit(4); }
    if (tw != V + 1) return;
    if (triv) { trivT++; byVtw[{V, tw}]++; } else { undec++; byVtwU[{V, tw}]++; }
    fprintf(OUT, "%d %d %c %s\n", tw, V, triv ? 'T' : 'U', code_str(c).c_str());
}

static long long cutnodes = 0;
static bool CUT = true;
// false if some closed corner cycle of the partial structure is untwisted, or more than NV + 1 are closed
static bool faces_ok() {
    static char used[16 * 16];
    memset(used, 0, sizeof(used));
    int nclosed = 0;
    for (int v = 0; v < nd_; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b) continue;
                if (used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                int cv = v, ci = a, co = b;
                bool closed = false;
                int len = 0;
                static int cyc[64];
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    cyc[len++] = (cv * 4 + ci) * 4 + co;
                    int h = 4 * cv + co, h2 = partner_[h];
                    if (h2 < 0) break;
                    int nv = h2 >> 2, ns = h2 & 3, no = perm_[h][ci];
                    if (nv == v && ns == a && no == b) { closed = true; break; }
                    if (used[(nv * 4 + ns) * 4 + no]) break;  // joins an open trace met before
                    cv = nv; ci = ns; co = no;
                    if (len >= 64) break;
                }
                if (!closed) continue;
                nclosed++;
                if (nclosed > NV + 1) return false;
                int lab = -1;
                for (int s = 0; s < 4; s++) if (s != a && s != b) { lab = s; break; }
                int lab0 = lab;
                for (int k = 0; k < len; k++) { int c = cyc[k]; int cv2 = c >> 4, co2 = c & 3; lab = perm_[4 * cv2 + co2][lab]; }
                if (lab == lab0) return false;  // untwisted closed face
            }
    return true;
}

static int PART_R = 0, PART_K = 1, PART_Q = -1;
static long long splitidx = 0, splitdone = 0;
static chrono::steady_clock::time_point T0;
static void gen(int q) {
    if (q == PART_Q) {
        long long id = splitidx++;
        if (id % PART_K != PART_R) return;
        if (++splitdone % 2000 == 0) {
            double secs = chrono::duration<double>(chrono::steady_clock::now() - T0).count();
            fprintf(stderr, "progress: split index %lld, in part %lld, nodes %lld, all-twisted classes %lld, %.0fs\n",
                    id, splitdone, nodes, trivT + undec, secs);
        }
    }
    nodes++;
    if (CUT && q > 0 && !faces_ok()) { cutnodes++; return; }
    if (q == 4 * NV) {
        if (nd_ != NV) return;
        if (alt_smaller(4 * NV)) return;
        canonical++;
        process_complete();
        return;
    }
    int i = q >> 2, l = q & 3;
    if (i >= nd_) return;  // disconnected
    if (l == 0 && q > 0) { if (alt_smaller(q)) return; }
    int h = q;
    if (partner_[h] >= 0) { gen(q + 1); return; }
    // (b) pair with an unpaired half-edge of a discovered vertex (smaller codes first: vertex index, slot)
    int oth[3], k = 0;
    for (int t = 0; t < 4; t++) if (t != l) oth[k++] = t;
    for (int j = i; j < nd_; j++)
        for (int l2 = 0; l2 < 4; l2++) {
            int h2 = 4 * j + l2;
            if (h2 <= h || partner_[h2] >= 0) continue;
            int tg[3], kk = 0;
            for (int t = 0; t < 4; t++) if (t != l2) tg[kk++] = t;
            int pm[3] = {0, 1, 2};
            do {
                partner_[h] = h2; partner_[h2] = h;
                for (int a = 0; a < 3; a++) { perm_[h][oth[a]] = tg[pm[a]]; perm_[h2][tg[pm[a]]] = oth[a]; }
                gen(q + 1);
                partner_[h] = -1; partner_[h2] = -1;
            } while (next_permutation(pm, pm + 3));
        }
    // (a) new vertex
    if (nd_ < NV) {
        int j = nd_++;
        int h2 = 4 * j + l;
        partner_[h] = h2; partner_[h2] = h;
        for (int t = 0; t < 4; t++) if (t != l) { perm_[h][t] = t; perm_[h2][t] = t; }
        gen(q + 1);
        partner_[h] = -1; partner_[h2] = -1;
        nd_--;
    }
}

int main(int argc, char** argv) {
    init_perms();
    if (argc < 3) { fprintf(stderr, "usage: enumtw V OUTFILE [--cut 0|1] [--part R K Q]\n"); return 1; }
    NV = atoi(argv[1]);
    HG = 0;
    for (int a = 3; a < argc; a++) {
        if (string(argv[a]) == "--cut" && a + 1 < argc) CUT = atoi(argv[++a]) != 0;
        else if (string(argv[a]) == "--part" && a + 3 < argc) {
            PART_R = atoi(argv[a + 1]); PART_K = atoi(argv[a + 2]); PART_Q = atoi(argv[a + 3]); a += 3;
        } else { fprintf(stderr, "unknown option %s\n", argv[a]); return 1; }
    }
    if (NV < 1 || NV > 16) return 1;
    OUT = fopen(argv[2], "w");
    setvbuf(OUT, NULL, _IOLBF, 0);  // line buffered: a run stopped by a time limit keeps every line found
    for (int h = 0; h < 64; h++) { partner_[h] = -1; for (int t = 0; t < 4; t++) perm_[h][t] = -1; }
    nd_ = 1;
    auto t0 = chrono::steady_clock::now();
    T0 = t0;
    gen(0);
    double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    fclose(OUT);
    printf("V=%d nodes=%lld cut=%lld complete=%lld canonical(classes)=%lld time=%.1fs (cut %s)\n", NV, nodes, cutnodes, complete, canonical, secs, CUT ? "on" : "off");
    if (PART_Q >= 0) printf("part %d of %d at position %d: split=%lld nodes at position %d, %lld in this part\n", PART_R, PART_K, PART_Q, splitidx, PART_Q, splitdone);
    printf("faces:");
    for (int f = 0; f < 64; f++) if (byF[f]) printf(" F%d:%lld", f, byF[f]);
    printf("\nchi=1: %lld  |det|=1: %lld  all-twisted: Tietze-trivial (contractible): %lld  undecided: %lld\n", chi1, det1, trivT, undec);
    printf("contractible by (V,tw):");
    for (auto& kv : byVtw) printf(" (%d,%d):%lld", kv.first.first, kv.first.second, kv.second);
    printf("\nundecided by (V,tw):");
    for (auto& kv : byVtwU) printf(" (%d,%d):%lld", kv.first.first, kv.first.second, kv.second);
    printf("\n");
    if (HG > 0) printf("handlebody G=%d: chi=1-G classes %lld, untwisted with orientable thickening %lld (untwisted, non-orientable %lld), pi_1 free of rank G by Tietze %lld\n", HG, hchi, huntw, hnonor, hfree);
    return 0;
}
