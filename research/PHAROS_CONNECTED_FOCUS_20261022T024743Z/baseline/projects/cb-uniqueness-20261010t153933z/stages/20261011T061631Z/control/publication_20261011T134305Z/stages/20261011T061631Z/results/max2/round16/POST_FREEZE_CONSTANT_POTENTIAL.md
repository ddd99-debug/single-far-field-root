# Post-freeze constant-potential preconditioning of the exact trace

Author max2, controlled round16. UNVERIFIED author continuation.
This file is OUTSIDE the frozen candidate and changes none of its bytes.
No physical parameter, wall, seed or kernel convention is changed.
The calculation below is proved internally, without an external theorem.

## 1. Exact Bessel triangular transform and its inverse

Let k,kappa>0, alpha in {pi/3,2pi/3},
omega=exp(-2i alpha), and
L=kappa^2(partial_theta^2+1/4), with theta periodic of period2pi.
Set the constant angular differential operator

  t0=-omega(k^2+L)/4.

For a positive integer p let (x)_j=x(x+1)...(x+j-1), with(x)_0=1.
Define on positive formal transverse series

  G(v(theta)z^p)
    =sum_(j>=0) t0^j v(theta) z^(p+2j)/
                       [j!(p+1)_j],                    (B1)
  H(v(theta)z^p)
    =sum_(j>=0) (-t0)^j v(theta) z^(p+2j)/
                       [j!(p+j)_j].                    (B2)

The term j=0 in(B2) is v z^p. These formulas act in the written
angular order; t0 is constant in theta and preserves Fourier frequency.

CLAIM. G H=H G=I as exact formal triangular operators. Both G and H
are bounded between analytic coefficient spaces after a fixed strip
loss; on degree-linear frequency cones a fixed radius loss suffices.

Here is a complete algebraic proof of the inverse formula. At total
gap2n, composing G after H on z^p gives t0^n times

  sum_(j=0)^n
    (-1)^j (p+j-1)!(p+2j)/
             [j!(n-j)!(p+n+j)!].                        (B3)

For n=0 this equals1. For n>=1 use the beta-integral identity

  (p+j-1)!/(p+n+j)!
       =(1/n!) integral_0^1 u^(p+j-1)(1-u)^n du.

This identity follows by n integrations by parts starting from
integral_0^1 u^(p+j-1)du=1/(p+j).
The finite binomial sums give

  sum_(j=0)^n (-1)^j binom(n,j)(p+2j)u^j
       =p(1-u)^n-2nu(1-u)^(n-1).

Thus(B3) equals

  (1/(n!)^2) integral_0^1
       d/du [u^p(1-u)^(2n)] du=0.

Both endpoint values vanish because p>=1,n>=1. Hence G H=I.
At each finite cutoff, G and H are square triangular matrices with
identity diagonal, so a right inverse is also a left inverse.
Taking each coefficient proves H G=I as well. No infinite sum was
interchanged in the algebraic proof.

## 2. Explicit analytic bounds, including strip width zero on cones

For rho>0,tau>=0 define

  ||h||_(rho,tau)
    =sum_(p>=1) sum_(ell in Z)
         |h_hat(p,ell)| rho^p exp(tau|ell|).              (B4)

On Fourier frequency ell,
|t0(ell)|<= (k^2+kappa^2/4+kappa^2 ell^2)/4.
For p>=1,j>=1 the denominator(p+j)_j in H is at least
(p+1)_j, which in turn is at least j!. Therefore the total absolute
coefficient weight created by either transform on z^p e^(i ell theta)
is bounded by

  sum_(j>=0) |t0(ell)|^j rho^(2j)/(j!)^2
       <=exp(2rho sqrt(|t0(ell)|))
       <=exp(rho(k+kappa/2+kappa|ell|)).                 (B5)

The middle inequality follows from
(2j)!/(j!)^2<=4^j and the exponential series; no Bessel theorem
is required. Hence whenever tau>=tau'+kappa rho,

  ||G h||_(rho,tau'), ||H h||_(rho,tau')
       <=exp(rho(k+kappa/2)) ||h||_(rho,tau).             (B6)

This is a bound at the same transverse radius with a stated strip
loss, not a same-strip bound on arbitrary analytic functions.

For the alternative cone bound suppose every input coefficient
has |ell|<=M(p+1), with a fixed M>=0. Put

  A_M=(k^2+kappa^2/4+kappa^2 M^2)/4.

Since(p+1)_j>=(p+1)^j and(p+j)_j>=(p+1)^j,
the same absolute sum is at most

  exp(|t0(ell)|rho^2/(p+1))
       <=exp(A_M rho^2(p+1)).

Consequently, at every tau>=0,

  ||G h||_(rho,tau), ||H h||_(rho,tau)
       <=exp(A_M rho^2)
              ||h||_(rho exp(A_M rho^2),tau).             (B7)

The output still satisfies |ell|<=M(d+1) at its degree d because
d>=p and the transform preserves ell. Formula(B7) includes tau=0.
Given any positive input radius, one can choose rho small enough
that rho exp(A_M rho^2) does not exceed it. Thus G and H are
mutually inverse analytic-germ operators on these spaces.
Their boundedness involves fixed losses, independent of cutoff,
origin and the sign of a chosen Fourier frequency.

## 3. Constant-potential part of the complete first-wall trace

Retain the actual quartic/fifth-cosine model, without setting any of
its parameters to zero. Define

  Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
  cpot=Phi_+'(x)Phi_-'(y)
       [k^2+(1-kappa(Phi_+(x)+Phi_-(y))/2)^(-2)L],
  c0=k^2+L,
  R F=(1/4) integral_y^x ds integral_0^y dt F(s,t),
  S h=sum_(j>=0)(-R cpot)^j[h(x)-h(y)],
  S0 h=sum_(j>=0)(-R c0)^j[h(x)-h(y)].

The original full trace is E h=(S h)(theta,z,beta(theta,z)), where
beta=ups2 o xi2^-1 is formed from the EXISTING second wall as in the
frozen candidate, and
beta=omega z-2i eta D omega z^4-2i g(theta)z^5+O(z^7),
D=a2-eta a<0, eta=cos3alpha, g=epsilon cos(r theta).

The auxiliary S0 is merely an exact algebraic splitting of S.
It is not a replacement physical PDE or a new source family.

Let R0 h=h(theta,omega z), and A0=I-R0.
The constant-potential trace E0 h=(S0 h)(theta,z,omega z) satisfies

  E0=G A0.                                               (B8)

To prove(B8), integration of an antisymmetric monomial gives

  R(x^u y^v-x^v y^u)
    =(x^(u+1)y^(v+1)-x^(v+1)y^(u+1))/
                                  [4(u+1)(v+1)].

The moving-lower-limit pure terms cancel exactly. Induction yields

  S0(vz^p)=sum_(j>=0)(-c0/4)^j v
       [x^(p+j)y^j-x^j y^(p+j)]/[j!(p+1)_j].

Its y=omega x trace has factor omega^j(1-omega^p).
This is precisely(B1) applied after A0, proving(B8) for every
positive p and every angular coefficient v.

## 4. An analytically invertible preprocessing with no degree-two remainder

Define the preconditioned ENTIRE trace

  Esharp=H E,     fsharp=H f.                            (B9)

Then E h=f is equivalent, formally and as analytic germs whenever
the displayed norms apply, to Esharp h=fsharp. The unknown h and
both its kernel signs are unchanged; no angular derivative is moved
across the theta-dependent wall evaluation.

Moreover

  Esharp=A0+H(E-E0),                                    (B10)

and E-E0 raises transverse degree by at least3. We verify this last
claim directly. The potential difference cpot-c0 has degree at
least1. The exact resolvent identity, checked by multiplication, is

  S-S0=-(I+R cpot)^(-1) R(cpot-c0) S0.                   (B11)

Its right side raises degree by at least3 relative to the input
pure datum, because R raises by2. Evaluation at a wall tangent
to omega z cannot decrease degree. Also beta-omega z starts at
degree4; replacing omega z by beta in any bivariate monomial
therefore increases total degree by at least3 when it changes it.
Splitting E-E0 into this evaluation difference for S0 plus the
evaluation of S-S0 proves the claim. Since H has identity diagonal
and all its other terms raise degree by at least2, the remainder
in(B10) still raises degree by at least3.

This removes the WHOLE constant-potential degree-two branch,
including all its repeated higher iterates. It is not deletion of
the mass k^2, the constant part of L, or any old forcing.
All of them now occur exactly inside G,H and H(E-E0).

The joint indicial coefficient on a resonant input p in3N is unchanged:

  [z^(p+3)]Esharp(vz^p)
      =-i eta kappa zeta p/[4(p+1)(p+2)] T_p v,          (B12)
  T_p=L+kappa^2 b(p+1)(p+2), b=-8D/(kappa^3 zeta).

Indeed E(vz^p) has no nonzero coefficient below p+3.
At gap2, the constant-potential trace vanishes through1-omega^p.
The gap3 coefficient is the sum of the quartic wall displacement
2i eta D p v and the negative integral trace
-i eta kappa zeta p Lv/[4(p+1)(p+2)].
Multiplication by H cannot alter this first nonzero coefficient.

The two nonresonant character equations for Esharp retain all forcing.
Writing P for resonant degrees,Q=I-P, and Fsharp=A0-Esharp,
their formal Neumann perturbation
Aperp^(-1)Q Fsharp Q raises degree by at least3, not just2.
The inverse is still only formal unless separately bounded.
Equations(B6)--(B7) pay for H, not for that remaining inverse.

## 5. Why this does not yet give the canonical bound

The new preprocessing is bounded with explicit fixed losses.
It separates one formerly entangled all-order factor, but does not
supply a small norm for the full nonresonant inverse or Schur
reconstruction. Its leading joint symbol still contains L.

At fixed gap and fixed ell the off-diagonal coefficients of H have
an extra O(1/p) for every nonzero indexj, while costing degree2j.
Therefore the same finite-word grading, performed directly on
Esharp and its full character elimination, leaves the highest
geometric term unchanged. Explicitly, for h>=1 and fixed ell,
the normalized raw Schur matrix Bsharp satisfies

  [same ell]Bsharp_(p+3h,p)
     =-4(-2i eta D)^(h+1) p^(h+2)/
          [i eta kappa zeta(h+1)!]+O_(h,ell)(p^(h+1)).    (B13)

Here is the complete leading-order check. In a fixed total gap
3s every nonzero H correction costs at least2 and loses at least
one power of p. Every first-wall integration has the same property
at fixed ell. A nonconstant wall-unit selection costs at least3 and
contributes at most one p. Pure quartic selections preserve the
three characters, so a feedback path through a different character
must contain an integral, an H correction, a cosine-dependent
selection or a higher-degree unit coefficient, each of which loses
at least one p power at fixed total gap. The only order p^s term is
the direct -binom(p,s)(-2i eta D)^s. Normalization by
-gind_(p+3(s-1))^-1 and the definition T-Bsharp give(B13).
No estimate is transferred through an unbounded Schur map.

Thus constant-potential preconditioning alone cannot make the
quadratic raw-row majorant true. Its useful output is the exact
analytic factorization(B10), with every residual transformed and
a perturbation starting at degree3. The complete signed canonical
column and its nonresonant reconstruction remain the unpaid object.
A Gevrey improvement, an analytic bound for a further complete
normalization, or actual column divergence is NOT claimed here.

