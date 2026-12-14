// Round 39 `stable`: the freeness prover's greedy residual as a search energy (research/round-39-stable.md).
//
// residual(P): start from the presentation of Gamma(P) = < non-tree edges | untwisted face words u_j, W_i^2 >
// (round-35-stable Lemma 1.1) built exactly as round38_stable_freeproof.presentation() builds it (same face order,
// BFS tree from vertex 0, generators = non-tree edges in edge order; computed on the canonical representative of
// the class, so residual is a class function) and run the greedy phase of the Round 38 prover in
// H_I = < alive | x_i^2, i in I >:
//   E (Tietze elimination of a generator occurring once in an untwisted relator; shortest relator first),
//   A (absorb a one-letter twisted root: x_j^2 = 1, j joins I),
//   R (relator shortening: X = Y^{-1} for a rotation XY of an untwisted relator, |X| > |Y|, largest gain),
//   then repeatedly the Whitehead automorphism (A, a) of H_I (involution generators fixed or conjugated) that
//   decreases the total relator length most, followed by E/A/R, until no automorphism decreases it.
// residual = 0 iff the greedy phase ends with no relator and every alive generator an involution (then
// Gamma = (Z/2)^{*k}: P is free; the certificate is produced by the Python prover and checked by
// round38_stable_freecheck.py); otherwise total relator length + #(alive generators that are not involutions).
//
// The best Whitehead automorphism is found exactly (not by applying all of them): for a fixed multiplier a, the
// length of phi(w) for a cyclically reduced w is  #(non-a letters) + sum over the gaps between consecutive non-a
// letters z, z' of  |delta(z) + r - eps(z')|  (a free; r = exponent sum of the a-run in the gap) or
// (delta(z) + r + eps(z')) mod 2  (a an involution), with delta(z) = [z in A], eps(z') = [z'^{-1} in A]
// (research/round-39-stable.md §1.1, Lemma 1.1); the minimum over A is found by a Gray-code walk over all subsets
// of the free letters (exhaustive when there are at most GRAYMAX = 14 of them (option --graymax), else subsets of size <= 3 plus
// one-flip descent).  Every applied move is re-applied explicitly and the predicted length compared (counter
// "formula mismatches", must stay 0).
//
// Modes:
//   resid  LTFILE [--out OUT]          residual of every line "tw V code"; OUT lines "tw V resid alive len code"
//   anneal FILE NAME CAP MOVES [--start LTFILE] [--temp t --lam l --mu m --seed s --timelimit S --twmax T
//          --twmin T --v0 V --restart N --dumptw D --dump OUT --zero OUT --report SECONDS]
//          Metropolis walk on E = resid + mu*tw + lam*max(0, V - V0), moves T^{+-1}, N^{+-1}, L~^{+-1};
//          every class with tw <= D is written to OUT ("tw V resid code"); residual-0 classes to the zero file;
//          --vmin V: statistics and dumps only for classes with at least V vertices, and below V only growing moves.
//          --dumptop 1: also dump every all-twisted class (tw = V + 1). --energy s: Round 37's index-2 score S replaces
//          the residual in E (Round 37's anneal, same proposal/acceptance sequence for the same seed); --lazy 1 (with
//          --energy s): residual only for dumped classes; --maxsteps N: stop after N proposals.
//   descent FILE NAME CAP MOVES [--start LTFILE] [--maxexp N --timelimit S --twmax T --mu m --lam l --v0 V ...]
//          best-first search on E (priority queue), same dumps.
//
// Build (Round 37's engine is included with its main() renamed, as for round38_stable_low.cpp):
//   sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' \
//       experiments/round37_stable_exact.cpp > $S/round37_exact_lib.cpp
//   g++ -O2 -march=native -std=c++17 -I $S -I experiments -o resid39 experiments/round39_stable_resid.cpp
#include "round37_exact_lib.cpp"

typedef vector<int> Word;
static const int MAXG = 160;
static long FORMULA_MISMATCH = 0, WH_APPLIED = 0;
static int GRAYMAX = 14;

struct RState {
    vector<char> alive, inv;  // per generator id (1..MAXG-1)
    vector<Word> U, W;
    RState() : alive(MAXG, 0), inv(MAXG, 0) {}
    long length() const {
        long s = 0;
        for (auto& u : U) s += u.size();
        for (auto& w : W) s += w.size();
        return s;
    }
    int nalive_nonI() const {
        int c = 0;
        for (int i = 1; i < MAXG; i++) c += alive[i] && !inv[i];
        return c;
    }
    bool done() const {
        if (!U.empty() || !W.empty()) return false;
        for (int i = 1; i < MAXG; i++) if (alive[i] && !inv[i]) return false;
        return true;
    }
};

static Word winv(const Word& w) {
    Word o(w.rbegin(), w.rend());
    for (int& x : o) x = -x;
    return o;
}
static Word hred(const Word& w, const vector<char>& I) {
    Word out;
    out.reserve(w.size());
    for (int x : w) {
        if (I[abs(x)]) x = abs(x);
        if (!out.empty() && (out.back() == -x || (x > 0 && I[x] && out.back() == x))) out.pop_back();
        else out.push_back(x);
    }
    return out;
}
static Word hcyc(const Word& w0, const vector<char>& I) {
    Word w = hred(w0, I);
    size_t i = 0, j = w.size();
    while (j - i >= 2 && (w[i] == -w[j - 1] || (I[abs(w[i])] && w[i] > 0 && w[i] == w[j - 1]))) { i++; j--; }
    return Word(w.begin() + i, w.begin() + j);
}
static void normalise(RState& st) {
    for (auto& u : st.U) u = hcyc(u, st.inv);
    for (auto& w : st.W) w = hcyc(w, st.inv);
}
static void subst(RState& st, int x, const Word& img) {
    Word iimg = winv(img);
    auto s = [&](const Word& w) {
        Word o;
        for (int y : w) {
            if (y == x) o.insert(o.end(), img.begin(), img.end());
            else if (y == -x) o.insert(o.end(), iimg.begin(), iimg.end());
            else o.push_back(y);
        }
        return o;
    };
    for (auto& u : st.U) u = s(u);
    for (auto& w : st.W) w = s(w);
    normalise(st);
}

// R move (relator shortening), port of round38_stable_freeproof.State.shorten
static bool shorten(RState& st) {
    if (st.U.empty()) return false;
    struct T { int t, b; const Word* w; };
    vector<T> tg;
    for (size_t b = 0; b < st.U.size(); b++) if (!st.U[b].empty()) tg.push_back({0, (int)b, &st.U[b]});
    for (size_t b = 0; b < st.W.size(); b++) if (!st.W[b].empty()) tg.push_back({1, (int)b, &st.W[b]});
    int bestgain = -1, ba = -1, bt = -1, bb = -1;
    Word bX, bY;
    // cyclic occurrence of X in target w (first position p < |w|)
    auto find_cyc = [](const Word& w, const Word& X) -> int {
        int nt = w.size(), m = X.size();
        if (nt < m) return -1;
        for (int p = 0; p < nt; p++) {
            int q = 0;
            while (q < m && w[(p + q) % nt] == X[q]) q++;
            if (q == m) return p;
        }
        return -1;
    };
    for (size_t a = 0; a < st.U.size(); a++) {
        const Word& u = st.U[a];
        int n = u.size();
        if (n < 2) continue;
        bool found = false;
        for (int m = n; m > n / 2 && !found; m--) {
            if (bestgain >= 0 && 2 * m - n <= bestgain) break;
            Word ui = winv(u);
            for (int si = 0; si < 2 && !found; si++) {
                const Word& s = si == 0 ? u : ui;
                for (int rot = 0; rot < n && !found; rot++) {
                    Word r(n);
                    for (int i = 0; i < n; i++) r[i] = s[(rot + i) % n];
                    Word X(r.begin(), r.begin() + m);
                    for (auto& t : tg) {
                        if ((t.t == 0 && t.b == (int)a) || (int)t.w->size() < m) continue;
                        if (find_cyc(*t.w, X) >= 0) {
                            bestgain = 2 * m - n; ba = a; bt = t.t; bb = t.b;
                            bX = X; bY = Word(r.begin() + m, r.end());
                            found = true;
                            break;
                        }
                    }
                }
            }
        }
    }
    if (bestgain < 0) return false;
    vector<Word>& lst = bt == 0 ? st.U : st.W;
    Word w = lst[bb];
    int nt = w.size(), m = bX.size();
    int p = find_cyc(w, bX);
    Word nw = winv(bY);
    for (int i = 0; i < nt - m; i++) nw.push_back(w[(p + m + i) % nt]);
    nw = hcyc(nw, st.inv);
    if (!nw.empty()) lst[bb] = nw;
    else lst.erase(lst.begin() + bb);
    (void)ba;
    return true;
}

static void simple_moves(RState& st) {
    while (true) {
        // E: shortest untwisted relator with a non-involution generator occurring exactly once
        int bl = INT_MAX, bri = -1, bx = -1, bpos = -1;
        for (size_t ri = 0; ri < st.U.size(); ri++) {
            const Word& u = st.U[ri];
            if ((int)u.size() >= bl) continue;
            map<int, pair<int, int>> occ;  // gen -> (count, pos)
            for (size_t i = 0; i < u.size(); i++) {
                auto& o = occ[abs(u[i])];
                if (o.first == 0) o.second = i;
                o.first++;
            }
            for (auto& [x, o] : occ)
                if (!st.inv[x] && o.first == 1) { bl = u.size(); bri = ri; bx = x; bpos = o.second; break; }
        }
        if (bri >= 0) {
            Word u = st.U[bri];
            int n = u.size();
            Word rot(n);
            for (int i = 0; i < n; i++) rot[i] = u[(bpos + i) % n];
            Word rest(rot.begin() + 1, rot.end());
            Word img = rot[0] > 0 ? winv(rest) : rest;
            st.U.erase(st.U.begin() + bri);
            st.alive[bx] = 0;
            subst(st, bx, img);
            continue;
        }
        int hit = -1;
        for (size_t wi = 0; wi < st.W.size(); wi++)
            if (st.W[wi].size() == 1 && !st.inv[abs(st.W[wi][0])]) { hit = wi; break; }
        if (hit >= 0) {
            int j = abs(st.W[hit][0]);
            st.W.erase(st.W.begin() + hit);
            st.inv[j] = 1;
            normalise(st);
            continue;
        }
        if (shorten(st)) continue;
        return;
    }
}

// ---- Whitehead automorphisms of H_I via the gap formula ----
// vertex ids: free generator x: 2x (letter x), 2x+1 (letter x^{-1}); involution t: 2t (single vertex)
static inline int vtx_of_letter(int y, const vector<char>& I) {
    int x = abs(y);
    if (I[x]) return 2 * x;
    return y > 0 ? 2 * x : 2 * x + 1;
}
static inline int vtx_inv(int v, const vector<char>& I) {
    int x = v >> 1;
    if (I[x]) return v;
    return v ^ 1;
}
struct WHMove { int a = 0; vector<int> Avtx; long newlen = 0; };

// apply (A, a): a = letter (generator id with sign; involution a given as +t); inA[v] for vertex v
static Word wh_apply_word(const Word& w, int a, const vector<char>& inA, const vector<char>& I) {
    Word o;
    for (int y : w) {
        int x = abs(y);
        if (x == abs(a)) { o.push_back(y); continue; }
        int vz = vtx_of_letter(y, I), vzi = vtx_inv(vz, I);
        if (inA[vzi]) o.push_back(-a);
        o.push_back(y);
        if (inA[vz]) o.push_back(a);
    }
    return hcyc(o, I);
}

static bool best_whitehead(const RState& st, WHMove& best) {
    const vector<char>& I = st.inv;
    long L = st.length();
    vector<int> gens;
    for (int i = 1; i < MAXG; i++) if (st.alive[i]) gens.push_back(i);
    if (gens.size() < 2) return false;
    vector<const Word*> words;
    for (auto& u : st.U) words.push_back(&u);
    for (auto& w : st.W) words.push_back(&w);
    long bestlen = L;
    bool have = false;
    vector<int> alets;  // multipliers
    for (int x : gens) { alets.push_back(x); if (!I[x]) alets.push_back(-x); }
    for (int a : alets) {
        bool ainv = I[abs(a)];
        // choice vertices: all vertices of alive generators except a's
        vector<int> C;
        vector<int> cidx(2 * MAXG, -1);
        for (int x : gens) {
            if (x == abs(a)) continue;
            if (I[x]) { cidx[2 * x] = C.size(); C.push_back(2 * x); }
            else { cidx[2 * x] = C.size(); C.push_back(2 * x); cidx[2 * x + 1] = C.size(); C.push_back(2 * x + 1); }
        }
        int c = C.size();
        // gaps: (u, v, r) with u = vertex of z, v = vertex of z'^{-1}
        map<tuple<int, int, int>, long> trip;
        long base = 0;
        for (const Word* wp : words) {
            const Word& w = *wp;
            int n = w.size();
            vector<int> pos;
            for (int i = 0; i < n; i++) if (abs(w[i]) != abs(a)) pos.push_back(i);
            if (pos.empty()) { base += n; continue; }
            int q = pos.size();
            base += q;
            for (int j = 0; j < q; j++) {
                int i0 = pos[j], i1 = pos[(j + 1) % q];
                int r = 0;
                for (int i = (i0 + 1) % n; i != i1; i = (i + 1) % n) r += ainv ? 1 : (w[i] > 0 ? 1 : -1);
                if (q == 1) { r = 0; for (int i = 0; i < n; i++) if (i != i0) r += ainv ? 1 : (w[i] > 0 ? 1 : -1); }
                int u = cidx[vtx_of_letter(w[i0], I)];
                int v = cidx[vtx_inv(vtx_of_letter(w[i1], I), I)];
                trip[{u, v, r}]++;
            }
        }
        struct Tr { int u, v, r; long cnt; };
        vector<Tr> tr;
        for (auto& [k, cnt] : trip) tr.push_back({get<0>(k), get<1>(k), get<2>(k), cnt});
        auto cost = [&](const Tr& t, int bu, int bv) -> long {
            long e = ainv ? ((bu + t.r + bv) & 1) : labs((long)bu + t.r - bv);
            return t.cnt * e;
        };
        // per vertex: incident triples with a 2x2 cost table (self-loops u == v listed once)
        struct Inc { int other; bool self, isu; long tab[2][2]; };
        vector<vector<Inc>> adj(c);
        for (size_t i = 0; i < tr.size(); i++) {
            Inc in;
            for (int bu = 0; bu < 2; bu++) for (int bv = 0; bv < 2; bv++) in.tab[bu][bv] = cost(tr[i], bu, bv);
            in.self = tr[i].u == tr[i].v;
            in.isu = true; in.other = tr[i].v;
            adj[tr[i].u].push_back(in);
            if (!in.self) { in.isu = false; in.other = tr[i].u; adj[tr[i].v].push_back(in); }
        }
        vector<char> bit(c, 0);
        long cur = base;
        for (auto& t : tr) cur += cost(t, 0, 0);
        if (cur != L) { fprintf(stderr, "gap formula: identity length %ld != %ld\n", cur, L); exit(4); }
        auto flip = [&](int x) {
            int b0 = bit[x], b1 = b0 ^ 1;
            long d = 0;
            for (const Inc& in : adj[x]) {
                if (in.self) d += in.tab[b1][b1] - in.tab[b0][b0];
                else if (in.isu) { int o = bit[in.other]; d += in.tab[b1][o] - in.tab[b0][o]; }
                else { int o = bit[in.other]; d += in.tab[o][b1] - in.tab[o][b0]; }
            }
            bit[x] = b1;
            cur += d;
        };
        long bl = LONG_MAX;
        vector<char> bmask;
        if (c <= GRAYMAX) {
            unsigned long N = 1UL << c;
            for (unsigned long i = 1; i < N; i++) {
                flip(__builtin_ctzl(i));
                if (cur < bl) { bl = cur; bmask = bit; }
            }
        } else {
            // subsets of size <= 3, then one-flip descent from the best
            for (int i = 0; i < c; i++) {
                flip(i);
                if (cur < bl) { bl = cur; bmask = bit; }
                for (int j = i + 1; j < c; j++) {
                    flip(j);
                    if (cur < bl) { bl = cur; bmask = bit; }
                    for (int k = j + 1; k < c; k++) {
                        flip(k);
                        if (cur < bl) { bl = cur; bmask = bit; }
                        flip(k);
                    }
                    flip(j);
                }
                flip(i);
            }
            if (!bmask.empty()) {
                for (int i = 0; i < c; i++) if (bit[i] != bmask[i]) flip(i);
                bool imp = true;
                while (imp) {
                    imp = false;
                    for (int i = 0; i < c; i++) {
                        flip(i);
                        if (cur < bl) { bl = cur; bmask = bit; imp = true; }
                        else flip(i);
                    }
                }
            }
        }
        if (bl < bestlen) {
            bestlen = bl;
            have = true;
            best.a = ainv ? abs(a) : a;
            best.newlen = bl;
            best.Avtx.clear();
            for (int i = 0; i < c; i++) if (bmask[i]) best.Avtx.push_back(C[i]);
        }
    }
    return have;
}

static void apply_whitehead(RState& st, const WHMove& mv) {
    vector<char> inA(2 * MAXG, 0);
    for (int v : mv.Avtx) inA[v] = 1;
    for (auto& u : st.U) u = wh_apply_word(u, mv.a, inA, st.inv);
    for (auto& w : st.W) w = wh_apply_word(w, mv.a, inA, st.inv);
    WH_APPLIED++;
    if (st.length() != mv.newlen) FORMULA_MISMATCH++;
}

struct ResidInfo { int resid = 0, alive = 0, len = 0, wh = 0; };
static ResidInfo residual_of(const Poly& Pc) {
    GPres G = make_pres(Pc);
    RState st;
    for (int i = 1; i <= G.g; i++) st.alive[i] = 1;
    for (size_t f = 0; f < G.words.size(); f++) (G.twf[f] ? st.W : st.U).push_back(G.words[f]);
    normalise(st);
    simple_moves(st);
    ResidInfo R;
    int guard = 0;
    while (!st.done() && guard++ < 400) {
        WHMove mv;
        if (!best_whitehead(st, mv)) break;
        apply_whitehead(st, mv);
        R.wh++;
        simple_moves(st);
    }
    int na = 0;
    for (int i = 1; i < MAXG; i++) na += st.alive[i];
    R.alive = na;
    R.len = st.length();
    R.resid = st.done() ? 0 : (int)(st.length() + st.nalive_nonI());
    return R;
}

// ------------------------------------------------------------------------------------------------
int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1];
    vector<string> pos;
    map<string, string> opt;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i];
        else pos.push_back(a);
    }
    if (opt.count("--graymax")) GRAYMAX = atoi(opt["--graymax"].c_str());
    if (mode == "resid") {
        vector<Poly> polys;
        auto items = read_lt(pos.at(0), polys);
        FILE* out = opt.count("--out") ? fopen(opt["--out"].c_str(), "w") : stdout;
        auto t0 = chrono::steady_clock::now();
        map<int, vector<int>> by;
        for (size_t i = 0; i < items.size(); i++) {
            Poly Pc = decode(items[i].second);
            ResidInfo R = residual_of(Pc);
            by[items[i].first].push_back(R.resid);
            fprintf(out, "%d %d %d %d %d %s\n", items[i].first, Pc.V, R.resid, R.alive, R.len, code_str(items[i].second).c_str());
        }
        fflush(out);
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        fprintf(stderr, "%zu classes in %.1fs; WH applied %ld, formula mismatches %ld\n", items.size(), secs, WH_APPLIED,
                FORMULA_MISMATCH);
        for (auto& [t, v] : by) {
            sort(v.begin(), v.end());
            long z = count(v.begin(), v.end(), 0);
            fprintf(stderr, "  tw=%d n=%zu zero=%ld min=%d median=%d max=%d\n", t, v.size(), z, v[0], v[v.size() / 2], v.back());
        }
        if (out != stdout) fclose(out);
        return 0;
    }
    if (mode == "bfs") {
        // bfs FILE NAME CAP MOVES [--dumplo T --dumphi T --dump OUT --zero OUT --timelimit S]
        // exhaustive BFS of the component (V <= CAP); residual of every twisted class; table by (V, tw):
        // classes, residual 0; classes with dumplo <= tw <= dumphi written to OUT ("tw V resid code")
        string file = pos.at(0), name = pos.at(1);
        int cap = atoi(pos.at(2).c_str());
        auto kinds = parse_kinds(pos.at(3));
        int dlo = opt.count("--dumplo") ? atoi(opt["--dumplo"].c_str()) : 1 << 30;
        int dhi = opt.count("--dumphi") ? atoi(opt["--dumphi"].c_str()) : -1;
        double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 5400;
        FILE* dumpf = opt.count("--dump") ? fopen(opt["--dump"].c_str(), "w") : nullptr;
        FILE* zerof = opt.count("--zero") ? fopen(opt["--zero"].c_str(), "w") : nullptr;
        auto polys = read_polys(file);
        if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
        auto t0 = chrono::steady_clock::now();
        unordered_set<string> seen;
        deque<string> q;
        string c0 = canon(polys[name]);
        seen.insert(c0);
        q.push_back(c0);
        map<pair<int, int>, array<long, 3>> tab;  // (V, tw) -> classes, resid 0, sum resid
        vector<int> vin;
        long nexp = 0;
        bool timed_out = false;
        while (!q.empty()) {
            string c = q.front();
            q.pop_front();
            Poly P = decode(c);
            int tw;
            faces_info(P, vin, nullptr, &tw);
            ResidInfo R;
            if (tw > 0) R = residual_of(P);
            auto& t = tab[{P.V, tw}];
            t[0]++;
            t[1] += R.resid == 0;
            t[2] += R.resid;
            if (dumpf && tw >= dlo && tw <= dhi) fprintf(dumpf, "%d %d %d %s\n", tw, P.V, R.resid, code_str(c).c_str());
            if (zerof && tw > 0 && R.resid == 0 && tw >= dlo && tw <= dhi) fprintf(zerof, "%d %d %s\n", tw, P.V, code_str(c).c_str());
            nexp++;
            if ((nexp & 65535) == 0) {
                double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
                fprintf(stderr, "   expanded %ld seen %zu (%.0fs)\n", nexp, seen.size(), el);
                if (el > tl) { timed_out = true; break; }
            }
            for (int k : kinds) {
                if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
                for_moves(P, k, [&](const Poly& Q, int) {
                    string cq = canon(Q);
                    if (seen.insert(cq).second) q.push_back(cq);
                });
            }
        }
        printf("bfs %s cap=%d moves=%s: %s, classes=%zu expanded=%ld secs=%.0f WH=%ld mismatches=%ld\n", name.c_str(), cap,
               pos.at(3).c_str(), timed_out ? "TIME LIMIT" : "exhausted", seen.size(), nexp,
               chrono::duration<double>(chrono::steady_clock::now() - t0).count(), WH_APPLIED, FORMULA_MISMATCH);
        printf("V tw classes resid0 mean_resid\n");
        for (auto& [k, t] : tab) printf("%d %d %ld %ld %.2f\n", k.first, k.second, t[0], t[1], t[0] ? (double)t[2] / t[0] : 0.0);
        if (dumpf) fclose(dumpf);
        if (zerof) fclose(zerof);
        return 0;
    }
    if (mode != "anneal" && mode != "descent") { fprintf(stderr, "unknown mode\n"); return 1; }
    string file = pos.at(0), name = pos.at(1);
    int cap = atoi(pos.at(2).c_str());
    auto kinds = parse_kinds(pos.at(3));
    double temp = opt.count("--temp") ? atof(opt["--temp"].c_str()) : 2.0;
    double lam = opt.count("--lam") ? atof(opt["--lam"].c_str()) : 0.5;
    double mu = opt.count("--mu") ? atof(opt["--mu"].c_str()) : 2.0;
    unsigned seed = opt.count("--seed") ? atoi(opt["--seed"].c_str()) : 39;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 600;
    int twmax = opt.count("--twmax") ? atoi(opt["--twmax"].c_str()) : 8;
    int twmin = opt.count("--twmin") ? atoi(opt["--twmin"].c_str()) : 1;
    // --vmin: statistics and dumps only for classes with V >= vmin; the walk never moves below vmin once there
    int vmin = opt.count("--vmin") ? atoi(opt["--vmin"].c_str()) : 0;
    int dumptw = opt.count("--dumptw") ? atoi(opt["--dumptw"].c_str()) : -1;
    bool dumptop = opt.count("--dumptop") && opt["--dumptop"] == "1";  // also dump every all-twisted class (tw = V + 1)
    long restart = opt.count("--restart") ? atol(opt["--restart"].c_str()) : 0;
    double report = opt.count("--report") ? atof(opt["--report"].c_str()) : 1e18;
    FILE* dumpf = opt.count("--dump") ? fopen(opt["--dump"].c_str(), "w") : nullptr;
    FILE* zerof = opt.count("--zero") ? fopen(opt["--zero"].c_str(), "w") : nullptr;
    vector<Poly> starts;
    if (opt.count("--start")) {
        vector<Poly> ps;
        read_lt(opt["--start"], ps);
        starts = ps;
    } else {
        auto polys = read_polys(file);
        if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
        starts.push_back(polys[name]);
    }
    int V0 = opt.count("--v0") ? atoi(opt["--v0"].c_str()) : starts[0].V;
    printf("%s: %s cap=%d moves=%s temp=%.2f lam=%.2f mu=%.2f seed=%u tw in [%d,%d] starts=%zu V0=%d graymax=%d\n",
           name.c_str(), mode.c_str(), cap, pos.at(3).c_str(), temp, lam, mu, seed, twmin, twmax, starts.size(), V0, GRAYMAX);
    fflush(stdout);
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    // --energy s: Round 37's index-2 score S(P) = sum_J sum_p h_J(p), p in {3,5,7,11,13}, replaces the residual in the
    // energy (the residual is still computed, reported and dumped); used to regenerate V22's tw = 2 members
    bool use_s = opt.count("--energy") && opt["--energy"] == "s";
    bool lazy = opt.count("--lazy") && opt["--lazy"] == "1";
    long maxsteps = opt.count("--maxsteps") ? atol(opt["--maxsteps"].c_str()) : -1;  // stop after this many steps
    if (use_s) SCOREP = {3, 5, 7, 11, 13};
    struct Rec { int resid, tw, V, s; };
    unordered_map<string, Rec> cache;
    map<int, long> classes_by_tw;
    map<int, int> min_by_tw;
    map<int, double> min_time_by_tw;
    map<pair<int, int>, long> hist;  // (tw, resid bucket of 4)
    long zeros = 0;
    auto evaluate = [&](const Poly& Q, int twq, string* cout_ = nullptr) -> Rec& {
        string c = canon(Q);
        if (cout_) *cout_ = c;
        auto it = cache.find(c);
        if (it != cache.end()) return it->second;
        Poly Pc = decode(c);
        // --lazy 1 (with --energy s): the residual is computed only for the classes that are dumped
        bool skip = lazy && use_s && !(twq <= dumptw || (dumptop && twq == Q.V + 1));
        ResidInfo RI;
        if (skip) RI.resid = -1; else RI = residual_of(Pc);
        Rec R{RI.resid, twq, Q.V, 0};
        if (use_s) { GPres G = make_pres(Pc); R.s = score_of(G); }
        if (Q.V < vmin) return cache.emplace(c, R).first->second;
        classes_by_tw[twq]++;
        if (skip) return cache.emplace(c, R).first->second;
        hist[{twq, min(RI.resid / 4, 25)}]++;
        if (!min_by_tw.count(twq) || RI.resid < min_by_tw[twq]) { min_by_tw[twq] = RI.resid; min_time_by_tw[twq] = elapsed(); }
        if (dumpf && (twq <= dumptw || (dumptop && twq == Q.V + 1))) { fprintf(dumpf, "%d %d %d %s\n", twq, Q.V, RI.resid, code_str(c).c_str()); fflush(dumpf); }
        if (RI.resid == 0) {
            zeros++;
            fprintf(stderr, "   RESIDUAL 0: tw=%d V=%d (%.0fs)\n", twq, Q.V, elapsed());
            if (zerof) { fprintf(zerof, "%d %d %s\n", twq, Q.V, code_str(c).c_str()); fflush(zerof); }
        }
        return cache.emplace(c, R).first->second;
    };
    auto energy = [&](const Rec& R) { return (use_s ? R.s : R.resid) + mu * R.tw + lam * max(0, R.V - V0); };
    auto summary = [&]() {
        printf("[%.0fs] classes=%zu zeros=%ld WH=%ld mismatches=%ld\n  classes by tw: ", elapsed(), cache.size(), zeros,
               WH_APPLIED, FORMULA_MISMATCH);
        for (auto& kv : classes_by_tw) printf("%d:%ld ", kv.first, kv.second);
        printf("\n  min resid by tw (time found): ");
        for (auto& kv : min_by_tw) printf("%d:%d(%.0fs) ", kv.first, kv.second, min_time_by_tw[kv.first]);
        printf("\n");
        fflush(stdout);
    };
    if (mode == "anneal") {
        mt19937_64 rng(seed);
        uniform_real_distribution<double> U01(0, 1);
        size_t si = 0;
        Poly P = starts[0];
        vector<int> vin;
        int tw;
        for (auto& S : starts) { faces_info(S, vin, nullptr, &tw); evaluate(S, tw); }
        faces_info(P, vin, nullptr, &tw);
        double E = energy(evaluate(P, tw));
        long steps = 0, acc = 0, last_acc = 0;
        double bestE = E, next_report = report;
        vector<Poly> cand;
        map<int, long> visits;
        long untw_met = 0;
        while (true) {
            if (maxsteps >= 0 && steps >= maxsteps) break;
            if ((steps & 31) == 0) {
                double el = elapsed();
                if (el > tl) break;
                if (el > next_report) { summary(); next_report += report; }
            }
            steps++;
            if (restart > 0 && starts.size() > 1 && ((acc > 0 && acc % restart == 0) || steps - last_acc > 100000)) {
                last_acc = steps;
                si = (si + 1) % starts.size();
                P = starts[si];
                faces_info(P, vin, nullptr, &tw);
                E = energy(evaluate(P, tw));
                acc++;
            }
            int k = kinds[rng() % kinds.size()];
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            cand.clear();
            for_moves(P, k, [&](const Poly& Q, int) { cand.push_back(Q); });
            if (cand.empty()) continue;
            const Poly& Q = cand[rng() % cand.size()];
            int twq;
            faces_info(Q, vin, nullptr, &twq);
            if (twq == 0) {
                if (untw_met++ < 3) { printf("untwisted class met (rejected): V=%d code=%s\n", Q.V, code_str(canon(Q)).c_str()); fflush(stdout); }
                continue;
            }
            if (twq > twmax || twq < twmin) continue;
            if (Q.V < vmin && Q.V < P.V) continue;
            Rec& R = evaluate(Q, twq);
            double Eq = energy(R);
            if (Eq <= E || U01(rng) < exp(-(Eq - E) / temp)) {
                P = Q; E = Eq; tw = twq; acc++; last_acc = steps;
                visits[tw]++;
                if (E < bestE) { bestE = E; fprintf(stderr, "   new best E=%.1f (resid=%d tw=%d V=%d) (%.0fs)\n", E, R.resid, R.tw, R.V, elapsed()); }
            }
        }
        printf("anneal: steps=%ld accepted=%ld best E=%.1f untwisted proposals=%ld\n  accepted visits by tw: ", steps, acc, bestE, untw_met);
        for (auto& kv : visits) printf("%d:%ld ", kv.first, kv.second);
        printf("\n");
    } else {
        // best-first descent on E
        long maxexp = opt.count("--maxexp") ? atol(opt["--maxexp"].c_str()) : 1000000L;
        typedef pair<double, string> QE;
        priority_queue<QE, vector<QE>, greater<QE>> pq;
        unordered_set<string> expanded;
        vector<int> vin;
        for (auto& S : starts) {
            int tw;
            faces_info(S, vin, nullptr, &tw);
            string c;
            Rec& R = evaluate(S, tw, &c);
            pq.push({energy(R), c});
        }
        long nexp = 0;
        double next_report = report;
        while (!pq.empty() && nexp < maxexp) {
            double el = elapsed();
            if (el > tl) break;
            if (el > next_report) { summary(); next_report += report; }
            auto [e, c] = pq.top();
            pq.pop();
            if (!expanded.insert(c).second) continue;
            nexp++;
            Poly P = decode(c);
            for (int k : kinds) {
                if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
                for_moves(P, k, [&](const Poly& Q, int) {
                    int twq;
                    faces_info(Q, vin, nullptr, &twq);
                    if (twq == 0 || twq > twmax || twq < twmin) return;
                    string cq;
                    Rec& R = evaluate(Q, twq, &cq);
                    if (!expanded.count(cq)) pq.push({energy(R), cq});
                });
            }
        }
        printf("descent: expanded=%ld queue=%zu\n", nexp, pq.size());
    }
    summary();
    printf("  residual histogram (tw: bucket*4 -> count):\n");
    int lt = -1;
    for (auto& kv : hist) {
        if (kv.first.first != lt) { if (lt >= 0) printf("\n"); lt = kv.first.first; printf("   tw=%d:", lt); }
        printf(" %d:%ld", kv.first.second * 4, kv.second);
    }
    printf("\n");
    if (dumpf) fclose(dumpf);
    if (zerof) fclose(zerof);
    return 0;
}
