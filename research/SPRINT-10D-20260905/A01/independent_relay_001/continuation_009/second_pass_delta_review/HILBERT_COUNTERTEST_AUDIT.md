# Independent audit of the compact-injective-derivative countertest

This note checks exactly Lemma 3 in the timed native snapshot identified
in INITIAL_SNAPSHOT.json. It is an auxiliary functional-analytic result,
not a physical obstacle or scattering construction.

## Exact statement

Let X=l2(N;R), Y=l2(N;R2), and a_n=2^(-n^2). Define

    F(x)_n=a_n (sin(n x_n),1-cos(n x_n)).

Then F is C-infinity in the Frechet sense. For every x its derivative
DF(x):X->Y is compact and injective. The fiber F^(-1)(0) is uncountable,
is not discrete at zero, and contains a compact uncountable subset.
Every continuous map from a connected interval into this fiber is constant.

## All Frechet derivatives

The Euclidean length of (sin t,1-cos t) is at most 2, so
sum_n |F(x)_n|^2 <=4 sum_n a_n^2<infinity.

For m>=1 let V_m(t) be the m-th derivative of (sin t,1-cos t).
It is a sine/cosine vector of Euclidean norm one; its derivative V_(m+1)
also has norm one. The proposed m-linear derivative is

    T_m(x)[h1,...,hm]_n=a_n n^m V_m(n x_n) product_j h_j,n.

For l2 sequences,

    ||product_j h_j||_2 <= product_j ||h_j||_2,

because all but one factor may be bounded in l-infinity by their l2
norms. Therefore

    ||T_m(x)|| <= sup_n a_n n^m <infinity.

The Euclidean Lipschitz bound on V_m gives

    ||T_m(x)-T_m(y)||
       <=sup_n a_n n^(m+1) ||x-y||_2.

These estimates already prove continuity in the multilinear-operator norm.
To verify that the displayed operators are actual Frechet derivatives,
the scalar Taylor formula with remainder in each coordinate yields

    ||F(x+h)-F(x)-T_1(x)h||_Y
       <= (1/2) sup_n a_n n^2 ||h||_2^2.

Similarly, the first-order Taylor remainder for V_m gives

    ||T_m(x+h)-T_m(x)-T_(m+1)(x)[h, .,...,.]||
       <= (1/2) sup_n a_n n^(m+2) ||h||_2^2.

The latter is an operator-norm estimate on m-linear maps, using the same
coordinate product inequality. This proves inductively F in C-infinity
and D^mF=T_m, without relying on merely coordinatewise smoothness.

## Derivative, compactness, and failure of an inverse bound

The first derivative is

    (DF(x)h)_n=a_n n h_n (cos(n x_n),sin(n x_n)),

so exactly

    ||DF(x)h||_Y^2=sum_n a_n^2 n^2 h_n^2.

All weights are strictly positive; hence DF(x) is injective at every x.
Projection of its output onto the first N coordinate planes gives a
finite-rank operator, and the norm of the discarded tail is

    sup_(n>N) a_n n ->0.

Thus DF(x) is compact. The same formula shows why there is no bounded
inverse on its range:

    ||e_n||_X=1,  ||DF(x)e_n||_Y=n 2^(-n^2)->0.

This is consistent with the failure of local injectivity below. No Banach
inverse-function theorem has the needed isomorphism hypothesis here.

## Exact zero fiber and its topology

Both coordinates of F(x)_n vanish exactly when n x_n belongs to 2 pi Z.
Consequently

    F^(-1)(0)={x in l2 : x_n in (2 pi/n) Z for every n}.

For each n, x^(n)=(2 pi/n)e_n is nonzero, belongs to this fiber, and
converges in l2 to zero. Therefore the fiber is not locally discrete at
zero and F is not locally injective there.

The subset

    K={x : x_n in {0,2 pi/n} for every n}

lies in l2 since sum 4 pi^2/n^2 is finite. It is uncountable by its
bijection with all binary sequences. It is closed: each coordinate
condition is closed under l2 convergence. It is totally bounded:
for any positive tolerance choose N so that

    4 pi^2 sum_(n>N) n^(-2)

is less than its squared value, uniformly controlling every tail, while
the first N coordinates have only finitely many possibilities. Closedness
and total boundedness in the complete Hilbert space imply compactness.

If t maps to x(t) is a continuous fiber-valued path on an interval, each
coordinate x_n(t) is continuous and belongs to the discrete set
(2 pi/n)Z. It is constant on that connected interval. All coordinates are
therefore constant, so the path itself is constant.

## Exact comparison boundary

The old c005 polynomial immersion t maps to
(t^2-1,t(t^2-1)) has injective derivative, actual local injectivity,
properness and finite fibers, yet is not globally injective. It addresses
a later logical implication and does not show nondiscrete fibers.

The c008 Lambert/Frechet model has an identity right inverse at its base
but lacks a global holomorphic solution despite all finite jets. It
addresses a different nonlinear inverse problem and a different space.

The present Hilbert example tests the earlier attempted inference

    compact injective derivative everywhere
       => locally discrete or countable fibers.

It also shows that absence of nonconstant continuous paths does not force
countability or discreteness in an abstract infinite-dimensional fiber.

Nothing here contradicts the retained physical local-uniqueness theorem,
which uses an independent nonlinear spectral argument. There is no claim
that this map is realizable as an obstacle-scattering map, no new numerical
test, and no native verification claim.

