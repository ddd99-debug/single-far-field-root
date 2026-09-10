# Exploration recorded before the final proof

AUTHOR draft, not a theorem declaration. The bounded question is whether
agreement through every inverse-power coefficient suffices to control a
negative-axis signed sum. No active endpoint_residual/M100 output is used.

The first candidate suggested by root is
A_n=[1+(-1)^n exp(-sqrt(n))]/(n!)^3, W_n=-1/[n(n!)^3].
Their ratio has the expansion -1/n with an error smaller than every fixed
inverse power. The extra term in A(-r) is a positive sum. A single degree
n near r^(1/3) should give exp(3r^(1/3)-O(r^(1/6))), whereas the complete
unperturbed negative-axis Phi and its 1/n integral have exponent at most
(3/2)r^(1/3). These bounds appear sufficient for the counterexample.

For the final construction I will use instead a positive Laplace moment
mu_n=integral_0^1 exp(-n s) k(s)ds, where
k(s)=exp(-1/s-1/(1-s)) on (0,1) and is zero outside. This makes the smooth
versus analytic kernel boundary explicit without importing a special
Laplace-transform identity for exp(-sqrt(n)). The expected estimates are
mu_n=O_N(n^-N) for every N but mu_n>=n^-1/2 exp(-C sqrt(n)) for large n.

The perturbation (-1)^n mu_n corresponds to a negative Mellin endpoint.
It is not automatically a positive-interval smooth or analytic symbol.
The final proof must establish the relevant distinctions rather than call
an arbitrary formal expansion a complete Mellin representation. A possible
elementary test uses the ordinary generating function: positive moments
mu_n with root limit1 have a nonanalytic point at +1, hence their alternating
version at -1. Positive-interval Laplace symbols with an exponentially small
remainder are holomorphic near -1. This needs a complete proof.

This is one signed-sum counterexample mechanism, not an actual forced-source
construction. All earlier frozen packages will remain unchanged. No numerical
fit, new mathematical model call, verifier, external API, or physical claim
is planned or required.
