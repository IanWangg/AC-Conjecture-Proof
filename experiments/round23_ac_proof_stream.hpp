// Stream one prefix shard, including all shorter words in shard "-".
#pragma once
#include <algorithm>
#include <string>
template <class Consumer>
void visit_roots(int radius, const std::string &prefix, Consumer consume) {
  const std::string alphabet = "abAB";
  auto inverse = [](std::string w) {
    std::reverse(w.begin(), w.end());
    for (char &c : w)
      c ^= 32;
    return w;
  };
  auto emit = [&](std::string const &w) {
    for (int split = 0; split < (int)w.size(); split++) {
      auto s = w.substr(0, split), v = w.substr(split);
      if (v.front() == (v.back() ^ 32) || v > inverse(v))
        continue;
      if (!s.empty() && s.back() == v.back())
        continue;
      if ((w.front() | 32) != 'a' || (s.empty() && (w.back() | 32) != 'a'))
        continue;
      int count = 0;
      for (char t : s)
        count += 2 * ((t | 32) == 'a');
      for (char t : v)
        count += ((t | 32) == 'a');
      if (count >= 2)
        consume(s, v);
    }
  };
  std::string w = prefix == "-" ? "" : prefix;
  int end = prefix == "-" ? std::min(radius, 3) : radius;
  auto visit = [&](auto &&visit) -> void {
    if (w.size() > (size_t)end)
      return;
    if (!w.empty())
      emit(w);
    if (w.size() == (size_t)end)
      return;
    for (char c : alphabet)
      if ((!w.empty() && w.back() != (c ^ 32)) ||
          (w.empty() && (c | 32) == 'a')) {
        w += c;
        visit(visit);
        w.pop_back();
      }
  };
  visit(visit);
}
