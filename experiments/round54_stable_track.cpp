// Round 54 `stable`: replay a move path (stepK_KIND polyhedra, round33 path format) on an explicitly labelled start
// polyhedron and report which ORIGINAL vertices each move touches (removes or rewires), choosing at every step,
// among the moves of the given kind whose result is isomorphic to the next path polyhedron, one whose touched
// original vertices are as close as possible to the end of the chain (largest least original index).  Used to show
// that the 9-move path P_V -> P_{V+1} acts only on the end of the chain (locality).
//
//   track54 START_FILE START_NAME PATHFILE [TARGET_NAME ANCHOR SHIFT]
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o track54 experiments/round54_stable_track.cpp
#include <bits/stdc++.h>
namespace m35 {
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main
}  // namespace m35
using namespace std;
using m35::Poly;

// removed vertices of the move with callback index id (mirrors for_moves)
static vector<int> removed_of(const Poly& P, int kind, int id) {
    if (kind == m35::K_T) { int h = id; return {h >> 2, P.partner[h] >> 2}; }
    if (kind == m35::K_N || kind == m35::K_L) return {id / 8};
    const m35::MatchPlan& mp = kind == m35::K_TINV ? m35::MATCH_T : kind == m35::K_NINV ? m35::MATCH_N : m35::MATCH_L;
    const m35::ReplPlan& pl = kind == m35::K_TINV ? m35::PLAN_TINV : kind == m35::K_NINV ? m35::PLAN_NINV : m35::PLAN_LINV;
    vector<m35::Emb> embs;
    m35::match_conf(P, mp, embs);
    vector<int> r;
    for (int i = 0; i < pl.a; i++) r.push_back(embs[id].v[i]);
    return r;
}

int main(int argc, char** argv) {
    m35::init_perms();
    auto polys = m35::read_polys(argv[1]);
    Poly P = polys.at(argv[2]);
    int V0 = P.V;
    // read path in order
    vector<pair<string, Poly>> path;
    {
        ifstream in(argv[3]);
        string line;
        while (getline(in, line)) {
            istringstream ss(line);
            string nm; int V;
            if (!(ss >> nm >> V)) continue;
            Poly Q; Q.V = V; Q.partner.assign(4 * V, -1); Q.perm.assign(4 * V, array<int8_t, 4>{-1, -1, -1, -1});
            for (int h = 0; h < 4 * V; h++) {
                getline(in, line); istringstream s2(line);
                int a, b0, b1, b2, b3; s2 >> a >> b0 >> b1 >> b2 >> b3;
                Q.partner[h] = a; Q.perm[h] = {(int8_t)b0, (int8_t)b1, (int8_t)b2, (int8_t)b3};
            }
            path.push_back({nm, Q});
        }
    }
    if (m35::canon(P) != m35::canon(path[0].second)) { printf("start mismatch\n"); return 1; }
    vector<int> orig(P.V);
    iota(orig.begin(), orig.end(), 0);       // current vertex -> original vertex (or -1 if new)
    set<int> touched;
    int minTouched = INT_MAX;
    for (size_t st = 1; st < path.size(); st++) {
        string nm = path[st].first;
        string ks = nm.substr(nm.find('_') + 1);
        int kind = -1;
        for (int k = 0; k < 6; k++) if (ks == m35::KNAME[k]) kind = k;
        string target = m35::canon(path[st].second);
        // collect candidate moves
        int bestId = -1, bestScore = INT_MIN; Poly bestQ;
        vector<int> bestRem;
        m35::for_moves(P, kind, [&](const Poly& Q, int id) {
            if (m35::canon(Q) != target) return;
            vector<int> rem = removed_of(P, kind, id);
            // touched original vertices: removed ones (original ids) ; score = min original id touched (new = +inf)
            int sc = INT_MAX;
            for (int v : rem) if (orig[v] >= 0) sc = min(sc, orig[v]);
            if (sc > bestScore) { bestScore = sc; bestId = id; bestQ = Q; bestRem = rem; }
        });
        if (bestId < 0) { printf("step %zu: no matching move\n", st); return 1; }
        // update orig: kept vertices renumbered in increasing order, new ones appended
        set<int> rs(bestRem.begin(), bestRem.end());
        vector<int> norig;
        for (int v = 0; v < P.V; v++) if (!rs.count(v)) norig.push_back(orig[v]);
        while ((int)norig.size() < bestQ.V) norig.push_back(-1);
        printf("step %zu %s: removes", st, ks.c_str());
        for (int v : bestRem) { printf(" %d", orig[v]); if (orig[v] >= 0) { touched.insert(orig[v]); minTouched = min(minTouched, orig[v]); } }
        printf("  (V %d -> %d)\n", P.V, bestQ.V);
        orig = norig; P = bestQ;
    }
    printf("start V=%d: original vertices touched:", V0);
    for (int v : touched) printf(" %d", v);
    printf("  least = %d = V0 - %d\n", minTouched, V0 - minTouched);
    // untouched original vertices: check that their half-edges into other untouched vertices are unchanged is
    // implied by replace_conf; report final canonical equality with the path's end
    printf("end matches path end: %s\n", m35::canon(P) == m35::canon(path.back().second) ? "yes" : "NO");
    // optional: TARGET_NAME ANCHOR SHIFT -- check that an isomorphism final -> target exists which maps the current
    // vertex of original vertex ANCHOR to vertex ANCHOR + SHIFT with identity slot labels (forced propagation)
    if (argc >= 7) {
        Poly T = polys.at(argv[4]);
        int anchor = atoi(argv[5]), shift = atoi(argv[6]);
        int cur = -1;
        for (int v = 0; v < P.V; v++) if (orig[v] == anchor) cur = v;
        bool ok = (cur >= 0 && T.V == P.V);
        vector<int> img(P.V, -1);
        vector<array<int, 4>> lab(P.V);
        if (ok) {
            img[cur] = anchor + shift; lab[cur] = {0, 1, 2, 3};
            deque<int> q = {cur};
            vector<int> used(T.V, 0); used[anchor + shift] = 1;
            while (!q.empty() && ok) {
                int v = q.front(); q.pop_front();
                for (int s = 0; s < 4 && ok; s++) {
                    int h = 4 * v + s, h2 = P.partner[h], w = h2 >> 2, s2 = h2 & 3;
                    int th = 4 * img[v] + lab[v][s], th2 = T.partner[th], tw = th2 >> 2, ts2 = th2 & 3;
                    array<int, 4> lw = {-1, -1, -1, -1};
                    lw[s2] = ts2;
                    for (int t = 0; t < 4; t++) if (t != s) lw[P.perm[h][t]] = T.perm[th][lab[v][t]];
                    if (img[w] < 0) {
                        if (used[tw]) { ok = false; break; }
                        img[w] = tw; lab[w] = lw; used[tw] = 1; q.push_back(w);
                    } else if (img[w] != tw || lab[w] != lw) ok = false;
                }
            }
        }
        printf("isomorphism to %s extending original %d -> %d (identity labels): %s\n", argv[4], anchor,
               anchor + shift, ok ? "yes" : "NO");
        if (ok) {
            printf("untouched original vertices map to:");
            for (int v = 0; v < P.V; v++) if (orig[v] >= 0) printf(" %d->%d", orig[v], img[v]);
            printf("\n");
        }
    }
    return 0;
}
