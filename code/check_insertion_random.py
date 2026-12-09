"""Randomised check of the insertion lemma (Lemma 3.1 of main.tex).

For random bipartite graphs with unequal colour counts, random edge sets and
random edge orders, insert one vertex of either colour (its edges are placed at
random positions in the order) and compare the greedy free sets after every
prefix of the merged order.  The lemma asserts that after every prefix exactly
one of the following holds:
  red insertion:  F'_R = F_R + {p}, F'_B = F_B          (extra free red p), or
                  F'_R = F_R,       F'_B = F_B - {w}    (missing free blue w);
  blue insertion: the same with the colours exchanged.
In signed form: xi' - xi = +delta (red insertion) or -delta (blue insertion).
Usage: python3 code/check_insertion_random.py [trials] [seed]
"""
import random
import sys


def one_trial(rng):
    n_red, n_blue = rng.randint(0, 6), rng.randint(0, 6)
    dens = rng.uniform(0.2, 1.0)
    edges = [(a, b) for a in range(n_red) for b in range(n_blue) if rng.random() < dens]
    rng.shuffle(edges)
    colour = rng.choice("RB")
    if colour == "R":            # new red vertex has index n_red
        new_edges = [(n_red, b) for b in range(n_blue) if rng.random() < dens]
    else:                        # new blue vertex has index n_blue
        new_edges = [(a, n_blue) for a in range(n_red) if rng.random() < dens]
    merged = list(edges)
    for e in new_edges:
        merged.insert(rng.randint(0, len(merged)), e)
    # Original system: the new vertex exists but is never free (its edges are
    # rejected).  This is the same as running greedy on the merged order with
    # the new vertex absent from the free sets.
    nr1 = n_red + (colour == "R")
    nb1 = n_blue + (colour == "B")
    old_free_r, old_free_b = set(range(n_red)), set(range(n_blue))
    new_free_r, new_free_b = set(range(nr1)), set(range(nb1))
    checks = 0
    for (a, b) in merged:
        if a in old_free_r and b in old_free_b:
            old_free_r.discard(a); old_free_b.discard(b)
        if a in new_free_r and b in new_free_b:
            new_free_r.discard(a); new_free_b.discard(b)
        if colour == "R":
            extra_r = new_free_r - old_free_r
            missing_b = old_free_b - new_free_b
            ok = ((len(extra_r) == 1 and old_free_r <= new_free_r and new_free_b == old_free_b)
                  or (len(missing_b) == 1 and new_free_r == old_free_r and new_free_b <= old_free_b))
        else:
            extra_b = new_free_b - old_free_b
            missing_r = old_free_r - new_free_r
            ok = ((len(extra_b) == 1 and old_free_b <= new_free_b and new_free_r == old_free_r)
                  or (len(missing_r) == 1 and new_free_b == old_free_b and new_free_r <= old_free_r))
        if not ok:
            raise AssertionError((n_red, n_blue, colour, merged))
        checks += 1
    return checks


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261209
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        total += one_trial(rng)
    print(f"trials={trials} seed={seed} prefix_checks={total} failures=0")


if __name__ == "__main__":
    main()
