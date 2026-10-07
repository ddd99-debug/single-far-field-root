# Exact hostile tests of the new implication

These are auxiliary algebra/PDE tests, not claimed original same-data pairs.

## 1. Resultant zero does not mean a unit-circle root

For any positive integer q and exact t=1/10, take the Laurent polynomial

    f(z)=1+t(z^q+z^-q).

Its conjugate-reciprocal Laurent polynomial is identical. After clearing denominators, both ordinary polynomials are t z^(2q)+z^q+t. Their resultant vanishes and their gcd has degree2q. Yet for z=exp(i phi), f(z)=1+2t cos(q phi)>=4/5, so there is NO unit-circle root. The roots escape toward zero and infinity as t decreases. Thus the tempting line 'the analytically continued resultant stays zero, hence a physical zero angle exists at infinity' is FALSE. It is explicitly rejected.

The actual proof instead follows ALL common complex roots and forces exceptional outgoing phases. For the same extremes with eta=i, the pair is

    F=z^q+i t(z^(2q)+1), H=z^q-i t(z^(2q)+1).

A common root would satisfy z^q=0 by adding the equations, whereas the nonzero constants prevent z=0. The gcd is1. This is an exact test of phase locking versus the available physical radial phase; it is not a field realization.

`exact_polynomial_tests.py` executed these tests for q=1,2,3,4 using Gaussian rationals, and six unequal/one-sided extreme-degree cases. All14 exact assertions passed. The actual JSON is `EXACT_POLYNOMIAL_TESTS.json`. Sympy was unavailable; no installation or alternate interpreter was attempted. The test uses only the installed Python standard library.

## 2. Whole nonrotational zero walls do exist if physical incidence/radiation is removed

Fix the SAME k>0, choose e perpendicular to the original d, write r=|x| and omega=x/r, and set

    W_epsilon(x)=j_0(kr)+epsilon j_1(kr)(omega dot e),
    j_0(s)=sin(s)/s,
    j_1(s)=sin(s)/s^2-cos(s)/s.

The removable values at r=0 make W_epsilon an entire real Helmholtz solution. About the axis d it contains only azimuthal orders0,+1,-1. For n=1,2, j_0(n pi)=0 and partial_r j_0(kr)|_(r=n pi/k)=k(-1)^n/(n pi)!=0. The analytic implicit function theorem on the compact sphere therefore gives, for every sufficiently small real epsilon, complete analytic radial zero walls

    r=r_(n,epsilon)(omega),
    r_(n,epsilon)=n pi/k+(epsilon/k)(omega dot e)+O(epsilon^2),

uniformly with derivatives. They are disjoint nested embedded spheres for small epsilon, and their bounded interiors are legal smooth one-sided obstacles with connected exteriors. For epsilon!=0 they fail rotation symmetry about d: the radii in directions +e and -e cannot agree, since their two equations would force both j0 and j1 to vanish near n pi, where j1(n pi)!=0.

Thus Helmholtz plus an exact finite azimuthal spectrum plus two whole legal zero walls does NOT itself imply the new rigidity. This does not refute it: W_epsilon is not the actual original-plane response of either obstacle. Its decomposition W_epsilon=p+(W_epsilon-p) has a remainder of nondecaying magnitude along many rays, since W_epsilon=O(r^-1) while |p|=1. That remainder is not outgoing. No original far-field equality is claimed.

The new proof retains precisely the missing hypothesis through eta(r)=exp(ikr)/p(o+r theta), which ranges through every unit phase on a nonforward ray. The auxiliary example cannot pass that step.

## 3. Other hostile obligations discharged in the proof

- Actual extreme azimuthal degrees, not padded zero coefficients, define the resultant.
- Leading and constant coefficients are nonzero on the selected far ray, so neither zero nor infinity is an artificial algebraic root there.
- Roots approaching0 and infinity are both tested; unequal and one-sided extremes are included.
- The resultant is a globally defined Cartesian expression and is invariant under the local flow. No circle must be wholly contained in the physical domain.
- A transverse boundary patch sweeps an actual open fluid collar; no analytic boundary or nonzero normal derivative is assumed.
- Compact boundary tangency yields full obstacle symmetry, component by component, without a finite wall-intersection hypothesis.
- All common C sources remain. No differentiated field is assigned homogeneous Dirichlet data on C or zero-extended without its double layer.
