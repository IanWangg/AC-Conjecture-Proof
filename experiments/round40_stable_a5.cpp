// Round 40 `stable`: the A_5 stage of the battery without the count cap, with Lemma 1.1 (Kurosh prediction) at
// degree 5 for every k, and a profile of the degree-5 representations (research/round-40-stable.md, Section 4).
//
// The battery of round37_stable_exact.cpp stops its A_5 enumeration as soon as |Hom(Gamma, A_5)| exceeds 16^k
// (a "countA5" verdict, no line certificate) and applies Lemma 1.1 at degree 5 only for k <= 3.  Here every
// homomorphism Gamma -> A_5 is enumerated (same enumerator, HomEnum), every transitive one is reduced to a
// canonical representative of its A_5-conjugacy class, and Lemma 1.1 is tested at the primes PR34 on each class;
// the first deviation is written as an idx5 line certificate in the battery's format (accepted by
// round37_stable_certcheck.py, which recomputes everything from the code).  With --profile every transitive class
// is tested and described: the order of the image (5, 10 or 60), the number of twisted cells whose boundary maps to
// a double transposition, and the defects dim H_1(H; F_p) - prediction at p = 2, 3, 5.
//
//   a5 LTFILE [--cert OUT] [--profile OUT] [--maxcount N] [--countonly 1] [--tietze 1]
// --tietze 1: enumerate through a Tietze-reduced presentation (struct TietzeEnum; same homomorphisms, much faster).
// --countonly 1: only |Hom(Gamma, A_5)| and the numbers of transitive A_5-classes by image order (60, 10, 5).
// Output per line: "tw V idx5 n=5 p=.. dim=.. pred=.. classes=C count=N" (first deviation; count = homs enumerated
// so far) or "tw V NODEV classes=C count=N" (no transitive class deviates; N = |Hom(Gamma, A_5)|, complete unless
// it says "count>=N" because --maxcount stopped it).
// Build: g++ -O2 -march=native -std=c++17 -I <scratch with round37_exact_lib.cpp> -I <experiments> -o a5_40 round40_stable_a5.cpp
#include "round37_exact_lib.cpp"

static int group_order(const vector<int>& gens) {
    // closure in A5T of the given element indices
    vector<char> in(A5T.N, 0);
    vector<int> el = {0};
    in[0] = 1;
    for (size_t i = 0; i < el.size(); i++)
        for (int g : gens) {
            int x = A5T.mul[el[i] * A5T.N + g];
            if (!in[x]) { in[x] = 1; el.push_back(x); }
        }
    return el.size();
}

// Enumeration of Hom(Gamma, S) through a Tietze-reduced presentation (--tietze 1): a generator occurring exactly once
// in an untwisted relator is eliminated (x = word in the other generators), repeatedly; the remaining generators are
// enumerated depth-first with every remaining relator checked as soon as its letters are assigned; the eliminated
// generators are then evaluated in reverse elimination order. This is a bijection onto Hom(Gamma, S) (each
// elimination is a Tietze transformation), and every homomorphism is re-checked on all relators of the original
// presentation before the callback (a failure aborts).
struct TietzeEnum {
    const GPres* G;
    const Sym* S;
    vector<int> elim_x;               // eliminated generators (0-based), in order
    vector<vector<int>> elim_val;     // their values (letters +-(i+1)), in generators alive at that time
    vector<int> rem;                  // remaining generators
    vector<vector<int>> rw;           // remaining relators (words) and whether twisted
    vector<char> rtw;
    vector<vector<int>> check_at;     // relators checked when rem position i is assigned
    vector<int> img;
    ll count = 0, cap = -1;
    bool stop = false;
    function<bool(const vector<int>&)> cb;
    static vector<int> freered(const vector<int>& w) {
        vector<int> o;
        for (int x : w) { if (!o.empty() && o.back() == -x) o.pop_back(); else o.push_back(x); }
        return o;
    }
    int eval(const vector<int>& w) const {
        int h = 0;
        for (int x : w) { int y = img[abs(x) - 1]; h = S->mul[h * S->N + (x > 0 ? y : S->inv[y])]; }
        return h;
    }
    void setup() {
        int g = G->g;
        vector<vector<int>> cw = G->words;
        vector<char> tw(G->twf.begin(), G->twf.end()), dead(cw.size(), 0), alive(g, 1);
        while (true) {
            int bf = -1, bx = -1;
            size_t blen = SIZE_MAX;
            for (size_t f = 0; f < cw.size(); f++) {
                if (dead[f] || tw[f] || cw[f].empty()) continue;
                map<int, int> occ;
                for (int x : cw[f]) occ[abs(x) - 1]++;
                for (auto& kv : occ) if (kv.second == 1 && cw[f].size() < blen) { blen = cw[f].size(); bf = f; bx = kv.first; }
            }
            if (bf < 0) break;
            const vector<int>& r = cw[bf];
            size_t pos = 0;
            while (abs(r[pos]) - 1 != bx) pos++;
            vector<int> rot(r.begin() + pos, r.end());
            rot.insert(rot.end(), r.begin(), r.begin() + pos);
            int e = rot[0] > 0 ? 1 : -1;
            vector<int> w(rot.begin() + 1, rot.end()), val;
            if (e == 1) { for (auto it = w.rbegin(); it != w.rend(); ++it) val.push_back(-*it); }
            else val = w;
            vector<int> valinv;
            for (auto it = val.rbegin(); it != val.rend(); ++it) valinv.push_back(-*it);
            bool toolong = false;
            vector<vector<int>> ncw = cw;
            for (size_t f = 0; f < ncw.size(); f++) {
                if (dead[f] || (int)f == bf) continue;
                vector<int> t;
                for (int y : ncw[f]) {
                    if (abs(y) - 1 == bx) { const vector<int>& v = y > 0 ? val : valinv; t.insert(t.end(), v.begin(), v.end()); }
                    else t.push_back(y);
                }
                ncw[f] = freered(t);
                if (ncw[f].size() > 20000) toolong = true;
            }
            if (toolong) break;
            cw.swap(ncw);
            dead[bf] = 1;
            alive[bx] = 0;
            elim_x.push_back(bx);
            elim_val.push_back(val);
        }
        for (int i = 0; i < g; i++) if (alive[i]) rem.push_back(i);
        vector<int> pos(g, -1);
        for (size_t i = 0; i < rem.size(); i++) pos[rem[i]] = i;
        check_at.assign(max<size_t>(rem.size(), 1), {});
        for (size_t f = 0; f < cw.size(); f++) {
            if (dead[f]) continue;
            int last = -1;
            for (int x : cw[f]) last = max(last, pos[abs(x) - 1]);
            if (last < 0) {
                // a relator without remaining letters: constant; checked once at the root
                rw.push_back(cw[f]); rtw.push_back(tw[f]); check_at[0].push_back(rw.size() - 1);
                continue;
            }
            rw.push_back(cw[f]); rtw.push_back(tw[f]); check_at[last].push_back(rw.size() - 1);
        }
        img.assign(g, -1);
    }
    bool ok_rel(int j) const { int h = eval(rw[j]); return rtw[j] ? S->sq1[h] : h == 0; }
    void finish() {
        for (int i = (int)elim_x.size() - 1; i >= 0; i--) img[elim_x[i]] = eval(elim_val[i]);
        for (size_t f = 0; f < G->words.size(); f++) {
            int h = eval(G->words[f]);
            if (G->twf[f] ? !S->sq1[h] : h != 0) { fprintf(stderr, "TietzeEnum: reconstructed hom fails a relator\n"); exit(7); }
        }
        count++;
        if (cap >= 0 && count > cap) { stop = true; return; }
        if (cb && !cb(img)) stop = true;
    }
    void rec(size_t i) {
        if (stop) return;
        if (i == rem.size()) { finish(); return; }
        for (int x = 0; x < S->N && !stop; x++) {
            img[rem[i]] = x;
            bool good = true;
            for (int j : check_at[i]) if (!ok_rel(j)) { good = false; break; }
            if (good) rec(i + 1);
        }
        img[rem[i]] = -1;
    }
    void run() {
        if (rem.empty()) {  // no free generator: the unique assignment (all relators constant)
            for (int j : check_at[0]) { (void)j; }
            finish();
            return;
        }
        rec(0);
    }
};

int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    if (argc < 3) { fprintf(stderr, "usage: a5 LTFILE [--cert OUT] [--profile OUT] [--maxcount N]\n"); return 1; }
    string mode = argv[1];
    vector<string> pos;
    map<string, string> opt;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i];
        else pos.push_back(a);
    }
    if (mode != "a5") { fprintf(stderr, "unknown mode\n"); return 1; }
    if (opt.count("--cert")) CERTF = fopen(opt["--cert"].c_str(), "w");
    FILE* PROF = opt.count("--profile") ? fopen(opt["--profile"].c_str(), "w") : nullptr;
    ll maxcount = opt.count("--maxcount") ? atoll(opt["--maxcount"].c_str()) : -1;
    bool COUNTONLY = opt.count("--countonly") > 0;
    bool TIETZE = opt.count("--tietze") > 0 && opt["--tietze"] != "0";
    vector<Poly> polys;
    auto items = read_lt(pos.at(0), polys);
    auto t0 = chrono::steady_clock::now();
    map<pair<int, string>, long> hist;
    vector<ll> PRP = {2, 3, 5};
    for (size_t li = 0; li < items.size(); li++) {
        const Poly& P = polys[li];
        int tw;
        vector<int> vin;
        faces_info(P, vin, nullptr, &tw);
        if (tw != items[li].first) { fprintf(stderr, "tw mismatch line %zu\n", li + 1); return 2; }
        GPres G = make_pres(P);
        const string& code = items[li].second;
        HomEnum H;
        H.G = &G; H.S = &A5T;
        H.setup();
        H.cap = maxcount;
        unordered_set<string> seen;
        Verdict Vd;
        bool dev = false;
        long ncls = 0, nA5 = 0, nD5 = 0, nC5 = 0;
        string prof;
        H.cb = [&](const vector<int>& im) {
            vector<array<int8_t, 8>> img(G.g);
            for (int i = 0; i < G.g; i++) img[i] = A5T.el[im[i]];
            if (!transitive(G, 5, img)) return true;
            string best;
            for (int s = 0; s < A5T.N; s++) {
                string c(G.g, 0);
                int si = A5T.inv[s];
                for (int i = 0; i < G.g; i++) c[i] = (char)A5T.mul[A5T.mul[si * A5T.N + im[i]] * A5T.N + s];
                if (best.empty() || c < best) best = c;
            }
            if (!seen.insert(best).second) return true;
            ncls++;
            if (COUNTONLY) { int o = group_order(im); (o == 60 ? nA5 : o == 10 ? nD5 : nC5)++; return true; }
            if (PROF) {
                // describe this class: image order, number of twisted cells mapped to double transpositions, defects
                auto [r, a] = predict(G, 5, img);
                int ndt = 0;
                for (int f : G.twface) {
                    int h = 0;
                    for (int x : G.words[f]) { int y = im[abs(x) - 1]; h = A5T.mul[h * A5T.N + (x > 0 ? y : A5T.inv[y])]; }
                    if (h != 0) ndt++;
                }
                char buf[160];
                int d2 = h1dim_perm(G, 5, img, 2) - r - a, d3 = h1dim_perm(G, 5, img, 3) - r,
                    d5 = h1dim_perm(G, 5, img, 5) - r;
                snprintf(buf, sizeof buf, " [o=%d dt=%d r=%d a=%d def2=%d def3=%d def5=%d]", group_order(im), ndt, r, a, d2, d3, d5);
                prof += buf;
                // record the first deviation (any prime of PR34) as a certificate (same test as the battery)
                if (!dev && test_rho(G, code, "idx5", 5, img, PR34, Vd)) dev = true;
                return true;
            }
            if (test_rho(G, code, "idx5", 5, img, PR34, Vd)) { dev = true; return false; }
            return true;
        };
        if (TIETZE) {
            TietzeEnum TE;
            TE.G = &G; TE.S = &A5T;
            TE.setup();
            TE.cap = maxcount;
            TE.cb = H.cb;
            TE.run();
            H.count = TE.count;
        } else {
            H.rec(0);
        }
        bool capped = (maxcount >= 0 && H.count > maxcount);
        if (COUNTONLY) {
            printf("%d %d count%s%lld free_count=%lld transitive_classes=%ld image60=%ld image10=%ld image5=%ld\n", tw, P.V,
                   capped ? ">=" : "=", H.count, ipow(16, G.k), ncls, nA5, nD5, nC5);
            hist[{tw, "count=" + to_string(H.count) + " A5classes=" + to_string(nA5)}]++;
            continue;
        }
        if (dev) {
            printf("%d %d idx5 %s classes=%ld count%s%lld\n", tw, P.V, Vd.detail.c_str(), ncls, PROF ? "=" : ">=", H.count);
            hist[{tw, "idx5"}]++;
        } else {
            printf("%d %d NODEV classes=%ld count%s%lld free_count=%lld\n", tw, P.V, ncls, capped ? ">=" : "=", H.count,
                   ipow(16, G.k));
            hist[{tw, H.count == ipow(16, G.k) ? "NODEV_count_free" : "NODEV_count_not_free"}]++;
        }
        if (PROF) fprintf(PROF, "%d %d count=%lld classes=%ld%s\n", tw, P.V, H.count, ncls, prof.c_str());
        fflush(stdout);
    }
    fprintf(stderr, "tested %zu in %.1fs\n", items.size(), chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    for (auto& kv : hist) fprintf(stderr, "  tw=%d %s: %ld\n", kv.first.first, kv.first.second.c_str(), kv.second);
    if (CERTF) fclose(CERTF);
    if (PROF) fclose(PROF);
    return 0;
}
