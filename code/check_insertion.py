"""Check signed insertion at every edge prefix on a complete 3-by-3 graph."""
from itertools import permutations


def check(edge_order):
    # Bits 0,1 are original red, bit 2 is the added red, bits 3,4,5 are blue.
    old = 0b111011
    new = 0b111111
    for edge in edge_order:
        if old & edge == edge:
            old ^= edge
        if new & edge == edge:
            new ^= edge
        diff = old ^ new
        assert bin(diff).count("1") == 1  # portable popcount
        assert (new if diff & 0b111 else old) & diff


edges = [(1 << r) | (1 << b) for r in range(3) for b in range(3, 6)]
count = 0
for order in permutations(edges):
    check(order)
    count += 1
print(f"edge_orders={count} nonempty_prefix_checks={count*len(edges)} failures=0")
