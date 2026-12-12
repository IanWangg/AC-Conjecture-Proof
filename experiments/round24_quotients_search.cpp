// Round 24 (quotients track): cyclic-product AC search in a one-relator quotient
//   Q = <x,y | R>  with  R = W^n,  W in {xyXY ([x,y]), ...}
// Only the periodic relator R = [x,y]^n (W = xyXY) is implemented natively here:
// Dehn reduction removes any cyclic subword that is a run of length > 2n of the
// periodic word (xyXY)^inf or (yxYX)^inf.  States are unordered pairs of
// canonical cyclic words (minimal rotation of the word or its inverse).
// A move replaces one coordinate A by the cyclic word of a*b^{+-1}, where a is a
// rotation of A and b a rotation of B (the other coordinate), followed by cyclic
// free reduction and cyclic Dehn reduction in Q.  Every such move is realized by
// explicit AC moves in Q (conjugations, one multiplication, Q-identities); the
// certificate builder round24_quotients_cert.py makes this explicit and the
// independent verifier round24_quotients_verify.py replays it.
//
// Target: a coordinate whose cyclic word is a primitive element of F(x,y)
// (Whitehead test).  Such a pair is AC-trivial already in F (Lemma in the report).
//
// Usage: round24_quotients_search n cap [start0 start1] [max_states]
// Output: the path of canonical states (one per line) or "NOHIT".
#include <bits/stdc++.h>
using namespace std;

static int NN;       // relator exponent n
static int CAP;      // total cyclic length cap
static int RUNSTAT = 0; // if >0: report states with a periodic run of at least this length

static inline char invc(char c) {
    switch (c) { case 'x': return 'X'; case 'X': return 'x'; case 'y': return 'Y'; default: return 'y'; }
}
static inline char fnext(char c) {  // (xyXY)^inf
    switch (c) { case 'x': return 'y'; case 'y': return 'X'; case 'X': return 'Y'; default: return 'x'; }
}
static inline char gnext(char c) { return invc(fnext(c)); }  // (yxYX)^inf

static string inv(const string& w) {
    string r(w.rbegin(), w.rend());
    for (auto& c : r) c = invc(c);
    return r;
}
static string free_reduce(const string& w) {
    string out;
    out.reserve(w.size());
    for (char c : w) {
        if (!out.empty() && out.back() == invc(c)) out.pop_back();
        else out.push_back(c);
    }
    return out;
}
static string cyc_reduce(const string& w0) {
    string w = free_reduce(w0);
    size_t i = 0, j = w.size();
    while (j - i >= 2 && w[i] == invc(w[j - 1])) { i++; j--; }
    return w.substr(i, j - i);
}
static string pattern_from(char start, bool f, int len) {
    string s;
    s.reserve(len);
    char c = start;
    for (int k = 0; k < len; k++) { s.push_back(c); c = f ? fnext(c) : gnext(c); }
    return s;
}
// cyclic Dehn reduction for [x,y]^n
static string dehn_cyclic(const string& w0) {
    string w = cyc_reduce(w0);
    const int R = 4 * NN;
    bool changed = true;
    while (changed && !w.empty()) {
        changed = false;
        int L = (int)w.size();
        for (int pass = 0; pass < 2 && !changed; pass++) {
            bool f = (pass == 0);
            vector<char> ok(L);
            bool all = true;
            for (int i = 0; i < L; i++) {
                char nx = f ? fnext(w[i]) : gnext(w[i]);
                ok[i] = (w[(i + 1) % L] == nx);
                if (!ok[i]) all = false;
            }
            if (all) {
                if (L % 4 == 0) {
                    int k = (L / 4) % NN;
                    if (k == 0) return string();
                    if (2 * k > NN) {
                        w = inv(w.substr(0, 4 * (NN - k)));
                        changed = true;
                    }
                }
                continue;
            }
            int s = 0;
            while (ok[((s - 1) % L + L) % L]) s = ((s - 1) % L + L) % L;
            string w2 = w.substr(s) + w.substr(0, s);
            vector<char> ok2(L);
            for (int i = 0; i < L; i++) ok2[i] = ok[(i + s) % L];
            int i = 0;
            while (i < L) {
                int j = i;
                while (j < L - 1 && ok2[j]) j++;
                int run = j - i + 1;
                if (run > 2 * NN) {
                    string seg = w2.substr(i, run);
                    string rep;
                    if (run >= R) rep = seg.substr(R);
                    else {
                        char st = f ? fnext(seg.back()) : gnext(seg.back());
                        rep = inv(pattern_from(st, f, R - run));
                    }
                    w = cyc_reduce(w2.substr(0, i) + rep + w2.substr(j + 1));
                    changed = true;
                    break;
                }
                i = j + 1;
            }
        }
    }
    return w;
}
static string canon(const string& w) {
    if (w.empty()) return w;
    string best;
    bool first = true;
    for (int t = 0; t < 2; t++) {
        string v = t ? inv(w) : w;
        int L = v.size();
        string vv = v + v;
        for (int i = 0; i < L; i++) {
            if (first || vv.compare(i, L, best) < 0) { best = vv.substr(i, L); first = false; }
        }
    }
    return best;
}
static string apply_map(const string& w, char a, const string& img) {
    // automorphism sending letter a to img (and invc(a) to inv(img)), others fixed
    string out;
    string iimg = inv(img);
    for (char c : w) {
        if (c == a) out += img;
        else if (c == invc(a)) out += iimg;
        else out.push_back(c);
    }
    return out;
}
static bool is_primitive(const string& w0) {
    string w = cyc_reduce(w0);
    if (w.empty()) return false;
    bool hx = false, hX = false, hy = false, hY = false;
    int ex = 0, ey = 0;
    for (char c : w) {
        if (c == 'x') { hx = true; ex++; }
        else if (c == 'X') { hX = true; ex--; }
        else if (c == 'y') { hy = true; ey++; }
        else { hY = true; ey--; }
    }
    if ((hx && hX) || (hy && hY)) return false;
    if (std::gcd(abs(ex), abs(ey)) != 1) return false;
    static const char* imgs[4] = {"xy", "xY", "yx", "yX"};
    static const char lets[4] = {'x', 'x', 'y', 'y'};
    bool improved = true;
    while (improved && w.size() > 1) {
        improved = false;
        for (int k = 0; k < 4; k++) {
            string v = cyc_reduce(apply_map(w, lets[k], imgs[k]));
            if (v.size() < w.size()) { w = v; improved = true; break; }
        }
    }
    return w.size() == 1;
}

// ---- compact state storage ----
struct Key { uint64_t a, b; bool operator==(const Key& o) const { return a == o.a && b == o.b; } };
static inline int code(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : 3; }
static const char LET[4] = {'x', 'X', 'y', 'Y'};
static Key pack(const string& A, const string& B) {
    // header (|A|,|B|, 6 bits each) in bits 116..127; letter t of A+B in bits 2t,2t+1
    __uint128_t v = 0;
    string AB = A + B;
    for (size_t t = 0; t < AB.size(); t++) v |= ((__uint128_t)code(AB[t])) << (2 * t);
    v |= ((__uint128_t)((A.size() << 6) | B.size())) << 116;
    Key k;
    k.a = (uint64_t)(v >> 64);
    k.b = (uint64_t)v;
    return k;
}
static pair<string, string> unpack(const Key& k) {
    __uint128_t v = ((__uint128_t)k.a << 64) | k.b;
    int hdr = (int)(v >> 116);
    int la = hdr >> 6, lb = hdr & 63;
    string A, B;
    for (int t = 0; t < la + lb; t++) {
        char c = LET[(int)((v >> (2 * t)) & 3)];
        if (t < la) A.push_back(c); else B.push_back(c);
    }
    return {A, B};
}
struct KeyHash { size_t operator()(const Key& k) const { return k.a * 0x9E3779B97F4A7C15ULL ^ (k.b + 0x632BE59BD9B4E019ULL + (k.a << 6)); } };

static pair<string, string> norm_state(const string& A, const string& B) {
    return (A <= B) ? make_pair(A, B) : make_pair(B, A);
}

template <class CB>
static void neighbours(const string& A, const string& B, CB cb) {
    for (int which = 0; which < 2; which++) {
        const string& P = which ? B : A;
        const string& Qw = which ? A : B;
        int LP = P.size();
        for (int sgn = 0; sgn < 2; sgn++) {
            string q0 = sgn ? inv(Qw) : Qw;
            int LQ = q0.size();
            for (int i = 0; i < LP; i++) {
                string p = P.substr(i) + P.substr(0, i);
                for (int j = 0; j < LQ; j++) {
                    string q = q0.substr(j) + q0.substr(0, j);
                    string nw = dehn_cyclic(p + q);
                    if (nw.empty()) continue;
                    if ((int)(nw.size() + Qw.size()) > CAP) continue;
                    string c = canon(nw);
                    cb(c, Qw, which, sgn, i, j);
                }
            }
        }
    }
}

// longest cyclic run of the periodic patterns (xyXY)^inf or (yxYX)^inf
static int maxrun(const string& w) {
    int L = w.size(), best = 0;
    if (L == 0) return 0;
    for (int pass = 0; pass < 2; pass++) {
        bool f = (pass == 0);
        int cur = 1, allok = 1;
        // linear scan over doubled word
        for (int i = 0; i < 2 * L - 1; i++) {
            char a = w[i % L], b = w[(i + 1) % L];
            char nx = f ? fnext(a) : gnext(a);
            if (b == nx) { cur++; if (cur > best) best = cur; }
            else { cur = 1; allok = 0; }
        }
        if (allok) best = max(best, 1000);
    }
    return min(best, L);
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: n cap [s0 s1] [max_states]\n"); return 1; }
    NN = atoi(argv[1]);
    CAP = atoi(argv[2]);
    if (getenv("RUNSTAT")) RUNSTAT = atoi(getenv("RUNSTAT"));
    string s0 = "xxxYYYY", s1 = "xyxYXY";
    if (argc >= 5) { s0 = argv[3]; s1 = argv[4]; }
    size_t max_states = (argc >= 6) ? strtoull(argv[5], 0, 10) : 60000000ULL;
    if (CAP > 58) { fprintf(stderr, "cap too large\n"); return 1; }
    string A0 = canon(dehn_cyclic(s0)), B0 = canon(dehn_cyclic(s1));
    auto st0 = norm_state(A0, B0);
    vector<Key> keys;
    vector<uint32_t> parent;
    unordered_map<Key, uint32_t, KeyHash> index;
    index.reserve(1 << 20);
    keys.push_back(pack(st0.first, st0.second));
    parent.push_back(UINT32_MAX);
    index[keys[0]] = 0;
    if (is_primitive(st0.first) || is_primitive(st0.second)) { printf("START_PRIMITIVE\n"); return 0; }
    size_t head = 0;
    int64_t hit = -1;
    size_t layer_end = 1;
    int depth = 0;
    auto t0 = chrono::steady_clock::now();
    while (head < keys.size() && hit < 0) {
        if (head == layer_end) {
            depth++;
            layer_end = keys.size();
            double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
            fprintf(stderr, "depth %d states %zu time %.1f\n", depth, keys.size(), el);
        }
        auto st = unpack(keys[head]);
        uint32_t me = head;
        head++;
        neighbours(st.first, st.second, [&](const string& c, const string& other, int, int, int, int) {
            if (hit >= 0) return;
            auto ns = norm_state(c, other);
            Key k = pack(ns.first, ns.second);
            auto it = index.find(k);
            if (it != index.end()) return;
            uint32_t id = keys.size();
            keys.push_back(k);
            parent.push_back(me);
            index[k] = id;
            if (RUNSTAT > 0) {
                int r = max(maxrun(c), maxrun(other));
                if (r >= RUNSTAT) printf("RUN %d depth %d len %zu : %s %s\n", r, depth + 1, c.size() + other.size(), ns.first.c_str(), ns.second.c_str());
            }
            if (is_primitive(c)) hit = id;
        });
        if (keys.size() > max_states) break;
    }
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    if (hit < 0) {
        printf("NOHIT n=%d cap=%d states=%zu exhausted=%d time=%.1f\n", NN, CAP, keys.size(), (int)(head >= keys.size()), el);
        return 0;
    }
    vector<uint32_t> path;
    for (int64_t v = hit; v != (int64_t)UINT32_MAX; v = parent[v]) { path.push_back(v); if (parent[v] == UINT32_MAX) break; }
    reverse(path.begin(), path.end());
    printf("HIT n=%d cap=%d states=%zu steps=%zu time=%.1f\n", NN, CAP, keys.size(), path.size() - 1, el);
    for (auto v : path) {
        auto st = unpack(keys[v]);
        printf("%s %s\n", st.first.c_str(), st.second.c_str());
    }
    return 0;
}
