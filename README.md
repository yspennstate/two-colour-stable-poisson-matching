# Two-colour stable Poisson matching: P*(X > r) <= C_d r^(-d/2)

Zenodo: [doi:10.5281/zenodo.25026652](https://doi.org/10.5281/zenodo.25026652) (all versions).

Yitzchak Shmalo

Let red and blue points form independent Poisson processes of unit intensity in R^d, and let X be the distance from a typical red point to its partner in the stable (Gale-Shapley) matching. We prove that for every d >= 1 and r > 0, P*(X > r) <= min(1, sqrt(2^(d-1)/v_d) r^(-d/2)), where v_d is the volume of the unit ball. Consequently E*X^alpha <= (2^(d-1)/v_d)^(alpha/d) d/(d - 2 alpha) for 0 < alpha < d/2. Holroyd, Pemantle, Peres and Schramm proved the bound C r^(-s(d)) with s(2) = 0.496..., s(3) = 0.449... and s(d) of order 1/log d, and conjectured that E*X^alpha is finite if and only if alpha < d/2. Our bound gives the "if" direction in every dimension. Combined with their theorem that E*X^(d/2) is infinite in dimensions one and two, it proves the conjecture in the plane. In dimensions d >= 3 the divergence of E*X^(d/2) remains open, and so does a pointwise lower bound of order r^(-d/2) in any dimension d >= 2. The proof works on a torus with the greedy matching truncated at length r. Adding one point changes the signed measure of unmatched points by a single unit atom. With the Poisson Poincare inequality, this bounds the variance of the signed count in a ball by twice its volume. A ball of diameter r contains unmatched points of only one colour, which turns the variance bound into the tail bound.

`main.tex` and [`main.pdf`](main.pdf) are the paper. The scripts in `code/` check the insertion lemma, compute the constants and simulate the truncated greedy matching on tori (`torus.cpp` needs a C++17 compiler); their outputs are in `data/`. See `code/README.md` for the commands.
