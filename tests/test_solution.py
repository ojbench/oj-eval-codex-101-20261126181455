"""Compare the executable with second-by-second simulation on small clocks."""
import itertools
import subprocess
import sys


def check(a, b, c, d, e, f):
    now = (f * b + e) * a + d
    day = a * b * c
    for delay in range(1, day + 1):
        time = (now + delay) % day
        second = time % a
        minute = time // a % b
        hour = time // (a * b)
        if second == minute == hour:
            break
    data = f"{a} {b} {c} {d} {e} {f}\n"
    result = subprocess.run(
        [sys.argv[1]], input=data, text=True, capture_output=True, check=True
    )
    assert int(result.stdout) == delay, (data, delay, result.stdout)


count = 0
for a, b, c in itertools.product(range(1, 5), repeat=3):
    for d, e, f in itertools.product(range(a), range(b), range(c)):
        check(a, b, c, d, e, f)
        count += 1
check(2, 2, 2, 0, 1, 1)
check(1000, 1000, 1000, 999, 999, 999)
print(f"Passed {count} exhaustive small-clock cases and 2 regression cases.")
