#include <algorithm>
#include <iostream>

int main() {
    long long a, b, c, d, e, f;
    if (!(std::cin >> a >> b >> c >> d >> e >> f)) {
        return 0;
    }

    const long long now = (f * b + e) * a + d;
    const long long day = a * b * c;
    const long long interval = a * b + a + 1;
    const long long next_value = now / interval + 1;

    // A time (k, k, k) is valid exactly when k < min(a, b, c).
    const long long next = next_value < std::min({a, b, c})
                              ? next_value * interval
                              : day;
    std::cout << next - now << '\n';
}
