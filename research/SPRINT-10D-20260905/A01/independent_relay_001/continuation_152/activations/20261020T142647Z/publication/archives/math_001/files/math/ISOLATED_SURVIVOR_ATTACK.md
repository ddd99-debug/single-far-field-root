# Actual trace derivatives, and what they do not exclude

AUTHOR_RESEARCH after freezing review_001. This file is OUTSIDE that
frozen review. It attacks the SAME complete surviving block and original
physical data; it changes neither geometry nor incident wave.

## 1. Fix the exact remaining full block

For fixed original (k,delta), let R_k and I(rho) be the complete ordered
event list in RESONANCE_LEDGER. Remove every rho<=rho_0 and every event
whose full H representation fails

    mult_sigma(E_rho,k)>=2 dim(sigma^Stab(delta)) for some sigma.

Call the resulting finite set S(k,delta). The stated low-frequency
exclusions may of course make it empty. If nonempty set

    rho_*=min S(k,delta),
    I_*={n:lambda_n(Omega_rho*)=k^2},
    E_*=ker(-Delta^D_Omega_rho*-k^2), including ALL indices in I_*.

No existence of such a high-multiplicity event is asserted. The still
unpaid proposition PT* is g_K not in T_*E_*, or, if it fails, an exact
complete matching with the original physical gluing. This selection
supersedes the weaker one-copy survivor in the initial ledger.

For all rho define the actual test field and complete mismatch

    f(rho,k)=U_(rho K)(.;k,delta)|partial K,
    R(rho,k)=rho A_K(.;rho k,delta)-A_K(.;k,delta).

The membership datum remains g_K. The function f is used only as a
test of it. Real fixed-obstacle scaling and the combined-field formula
make these actual maps smooth/analytic on compact positive parameter
sets, with values in smooth boundary functions and complete far fields.

## 2. Strict immersion of the actual physical response in radius

At fixed k and delta, a=partial_rho U_(rho K) satisfies homogeneous
Helmholtz in the exterior and is outgoing: the incident plane is
independent of rho. On the actual moving wall,

    a|partial(rho K)=-h_rho gamma_rho,
    h_rho(x)=x.nu_D/rho>0,
    gamma_rho=partial_nuD U_(rho K).                    (I1)

This follows by differentiating U_(rho K)(rho y)=0 for y in partial K;
the tangential gradient of a zero boundary trace vanishes.
Equivalently it follows by differentiating the exact scaled physical
solution U_K(x/rho;rho k,delta). No approximate shape derivative is used.

If partial_rho A_(rho K)=0 as a COMPLETE far field, Rellich gives a=0
outside the obstacle. Equation(I1) then makes gamma_rho=0. Together
with the original zero trace, boundary UCP would give U_(rho K)=0
outside, contradicting the nonzero unit incident plane at infinity.
Thus

    partial_rho A_(rho K) != 0 in L^2(S^2) for EVERY rho,k,delta.

In particular the actual full physical curve in radius is an immersion.
This is local information and does not rule out a return of the curve
to an earlier value.

## 3. Exact signed derivative at a hypothetical collision

Assume temporarily that the complete block at (rho_*,k) DOES match.
Write w=U_D|Omega in E and gamma=partial_nuD w. For every z in the
FULL E, apply Green's identity to a=partial_rho U_D and conjugate(z).
The outer shell normal is nu_K and the inner shell normal is -nu_D.
Since a is homogeneous and z has zero value on both walls, (I1) gives

    int_partialK (partial_rho f) conjugate(Tz)
       = -Q(w,z),                                      (I2)
    Q(w,z)=int_partial D h_rho gamma conjugate(partial_nuD z).

Q is the positive definite full Hadamard form. For z=w,

    Re int_partialK (partial_rho f) conjugate(g_K)
       =-int_partial D h_rho |gamma|^2<0.               (I3)

Every term here is actual physical Cauchy data. Positivity is strict by
the real support function and Cauchy UCP, not a spectral simplicity
assumption. At this hypothetical point the actual complete trace has
a nonzero first derivative in rho, with an explicit signed pairing.

Let b=partial_k U_D at fixed rho. Its equation and boundary are

    (Delta+k^2)b=-2k U_D, b|partial D=0.

The same Green calculation now gives

    int_partialK (partial_k f) conjugate(Tz)
       =2k int_Omega w conjugate(z).                  (I4)

Thus along a differentiable parameter curve k=k(rho), if the first
derivative of the COMPLETE physical mismatch vanishes at this collision,
then

    Q(w,z)=2k k' <z,w>_L2 for every z in E.             (I5)

The actual physical eigenfunction w must belong to the full eigenspace
of the Hadamard operator on E with eigenvalue 2k k'>0. The same is true
for every H translate and conjugate of w if the original complete
derivative vanishes: covariance and real coefficients preserve the
zero derivative. Hence that Hadamard eigenspace must contain the
entire doubled physical orbit module, not just w.

To compare f with R here, in the K exterior V=U_D-U_K is outgoing and
has trace f and far field R. At a collision V=0. Its parameter derivative
then solves homogeneous Helmholtz outside K (the differentiated forcing
-2k k' V is zero there) and is outgoing; differentiating its expansion
adds no nondecaying term because R=0. Exterior uniqueness and Rellich
therefore show that df=0 iff dR=0 at that point. Thus(I5) is a condition
on the actual full far-field derivative as well.

This strengthens the local analysis of a hypothetical isolated match.
It does NOT turn a derivative condition into a contradiction to the
zeroth-order equality. A simple isolated collision is fully consistent
with(I2)--(I4); vanishing of its derivative was an extra temporary premise.

## 4. Exact annihilator energy and the failed global inference

For every rho the functional ell_rho(h)=int conjugate(f)h annihilates
ALL TE and satisfies

    Im ell_rho(g_K)=-k||R(rho,k)||^2<=0.               (I6)

At a collision ell=0, and(I3) gives the negative real rho derivative.
It is tempting to infer that a lower-half-plane curve with a negative
real derivative at each zero cannot return to zero. That implication
is FALSE even for real analytic scalar curves:

    z(t)=-sin(t) exp(i t),
    Im z(t)=-sin^2(t)<=0,
    z(n pi)=0, z'(n pi)=-1 for every integer n.

This is an algebraic countermodel to the proposed inference only.
It is NOT a physical counterexample, an alternative geometry, a loading
choice, or evidence that P152 is false. It demonstrates exactly why
the signed physical derivative and nonnegative radiation identity do
not pay strict nonzero pairing at rho_*.

## 5. Shape-energy comparison on the same complete shell

The ordinary Rellich dilation identity for any Dirichlet Helmholtz
eigenfunction in this real shell gives, with the above normals,

    int_partialK (x.nu_K)|Tw|^2
       -int_partial D (x.nu_D)|partial_nuD w|^2
          =2k^2 int_Omega |w|^2.                      (I7)

It follows by multiplying the equation by x.grad(conjugate w), taking
real parts, integrating by parts, and using int|grad w|^2=k^2 int|w|^2
and the zero value trace. At a hypothetical physical collision Tw=g_K.
Equation(I7) yields exactly

    int_partialK (x.nu_K)|g_K|^2
        =rho Q(w,w)+2k^2||w||^2>0.

All terms have their correct signs, and the identity is consistent.
Equal far fields at ONE frequency do not prescribe the frequency
derivatives or the two separate weighted boundary energies. Thus
replacing the left side by a guessed monotone physical quantity would
be an additional unproved arrow, not a consequence of radiation.

## First unpaid main arrow after these tests

Prove Im ell_rho*(g_K)<0 (equivalently R(rho_*,k)!=0) independently at
the complete remaining block, or construct exact physical matching.
The derivative and energy results above have been derived but do not
supply this strict zeroth-order value.
