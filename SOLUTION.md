# Solution

The current elapsed time since midnight is `t = (f*b + e)*a + d`.
A coincidence with all three fields equal to `k` occurs at
`k*(a*b + a + 1)`, where `0 <= k < min(a,b,c)`.

These times are increasing. Therefore the first candidate strictly after
the current time has `k = t/(a*b + a + 1) + 1`, using integer division.
If this candidate is valid, subtract the current time from its timestamp.
Otherwise the next coincidence is midnight, at timestamp `a*b*c`.
This also handles clocks with a unit base of one and already coincident
starting times.

The algorithm uses O(1) time and O(1) space. All arithmetic uses 64-bit integers.

Build with `cmake . && make`. Run the simulation comparison with
`python3 tests/test_solution.py ./code`.
The supplied test directory was not present in this environment.
