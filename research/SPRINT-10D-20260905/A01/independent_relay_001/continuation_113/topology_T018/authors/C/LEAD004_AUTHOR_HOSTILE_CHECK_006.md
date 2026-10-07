# Author C check of the rotated conormal difference and physical gauge

AUTHOR_RESEARCH only. This is a bounded hostile check of lead004 and
004a, not independent review or acceptance. The actual read hashes are
in READ_EVENTS and SOURCE_READ_BINDINGS. Same U002, actual C111 S*,
original sources, H_g=Hinf-eta and H_c=Hinf-4eta throughout.

## 1. Exact scope of the assertion checked

The assertion is CONDITIONAL on the old rotated anchor data on their
proved domain, the physical pullback condition of 004a, and the explicit
tests q<1 and Mstar*d_form<1. It concerns the OUTER reference-area
conormal. It is not an inverse of the joint real correction operator.
The input polynomial orders are p=1/4 and p=17/4; outputs have order p-1.
At fixed Q, this supplies an explicit symbolic expression for B003(K7)'s
outer-conormal term. Changing Q and the entire joint certificate remain
separate obligations. No untested value on all U002 is inferred.

## 2. Bilinear outgoing identity and its sign

Let S f solve the whole pulled-back exterior Dirichlet problem and let
V consist of functions with zero inner trace. With material normal nu,
the outward normal of the truncated fluid annulus at the inner boundary
is -nu. Green's formula and the exact outgoing outer T_R therefore give

    a(S f,E h) = -<j_X T_X f,h>.

Thus Lambda=-a(S.,E.) has the claimed material-outward sign. The outer
form contribution is -<T_R u,v>; it cancels from a-a* because the cutoff
is the identity near the SAME enclosing sphere.

The outgoing T_R is complex symmetric in the BILINEAR pairing: in a
real orthonormal spherical-harmonic basis it has the same scalar on
every m of each degree. It need not be Hermitian. Replacing the second
argument of the usual sesquilinear form by its conjugate is a norm-
preserving identification of test spaces, not conjugation of a physical
outgoing solution. No incoming radiation condition has been introduced.

For u=S f and v*=S* h, E h-v* is in V, so

    <(Lambda-Lambda*)f,h>
       =-a(u,v*)+a*(S* f,v*)
       =-(a-a*)(u,v*)-a*(u-S* f,v*)
       =-(a-a*)(u,v*).

The last term is zero by symmetry and the old equation tested against
u-S* f in V. This proves V5, including its minus sign, without taking
the complex conjugate of either solution. It also proves V6 from the
two solution norms. All angular degrees and azimuthal components stay
in those solution operators.

## 3. Matrix bound and actual physical reconstruction

Write F=(I+H)F*, B=(I+H)^-1 and ||H||<=q<1. The transpose is a
complex transpose, not an adjoint. With spectral matrix norms,

    ||B|| <= (1-q)^-1,
    ||BB^T-I|| <= (1-q)^-2-1,
    |det(I+H)-1| <= (1+q)^3-1.

The ordered formula is

    A-A* = det(F*) F*^-1
              [det(I+H) BB^T-I] F*^-T.

Splitting its bracket first into the determinant difference and then
BB^T-I gives exactly

    ||A-A*|| <= Dstar*kappa^2*((1+q)^3/(1-q)^2-1).

The determinant bound and the mass-term difference give d_form in V2.
The Neumann inverse is on V with its declared old norm; the difference
of Poisson maps has zero boundary trace, as required by V4. In
particular V2 is a coefficient estimate BEFORE the new inverse test.

Invertible pointwise Jacobians alone are not a global real pullback
theorem. 004a correctly adds this domain condition. Its sufficient
global construction is valid: extend the deformation through a common
interior collar and let K=Psi_X composed Psi_*^-1 on all real space.
If K=Id+d with Lip(d)<1, then

    |K(x)-K(y)| >= (1-Lip(d))|x-y|,

and solving x=y-d(x) by contraction proves surjectivity. With its
nonsingular derivative this is a global diffeomorphism. The actual
inner boundary, outer identity and orientation then identify the
physical exterior. The derivative test and old inverse-Jacobian norm
must cover the interior extension too. Alternatively the physical
pullback can be established directly. Changing cutoff or reference
norm does not inherit Mstar by notation.

For complex rotations this is an analytic coefficient family on the
fixed real annulus, not an exterior of a complex material. The old
complex domain must contain the declared closed substrip plus the
Cauchy reserve. Real uniqueness alone would not establish this.

## 4. Rotation norm and complete derivative input orders

Put a=(1-exp(-4tau))/2 with tau=H_c>0. The Laplace representation is

    P_l(cosh(2tau)) = exp(2tau*l)/pi
           * integral_0^pi [1-a(1-cos(theta))]^l dtheta.

For theta<=1/sqrt(l+1), a(1-cos(theta))<=1/[4(l+1)], so Bernoulli
gives the factor >=3/4. This gives the stated lower constant 3/(4pi).
For l>=1 the upper Gaussian integral gives

    P_l(cosh(2tau))
      <= exp(2tau*l)*sqrt(pi)/(2sqrt(2a*l))
      <= exp(2tau*l)*sqrt(pi)/(2sqrt(a*(l+1))).

The separate l=0 term explains max(1,...) in C_tau. Thus V7 is valid.
Applied with the full Sobolev weights (l+1) and (l+1)^-1, it gives
exactly A_tau^(1/4) to A_tau^(-3/4), not a same-order conormal map.

For the fourth derivative, the extremal generator weight is the
coefficient of exp(2tau*l) in P_l(cosh(2tau)), namely
q_l=binom(2l,l)/4^l. Its ratio (2l+1)/(2l+2) proves
q_l>=1/(2sqrt(l)) for l>=1, starting at l=1. Hence

    l^8*q_l >= (l+1)^(15/2)/512.

After multiplication by the H^(-1/2) weight (l+1)^-1, this is the
output square weight (l+1)^(13/2), i.e. A_tau^(13/4). On the input
side EVERY Leibniz term with 4-j derivatives obeys

    ||D_z^(4-j)(f composed R_z)||_(H^1/2)
        <= sqrt(C_tau) ||f||_(A_tau^(17/4)).

This uses |m|<=l and the upper V7 weight; it does not bound those
derivatives using only the undifferentiated input norm. Cauchy's
j! r_rot^-j bound for the operator derivatives and the complete
Leibniz sum give V9's S4. The constant degree is supplied by the
undifferentiated estimate. No positive degree or low row is dropped.
Finite output projections commute with rotations degree by degree;
Fatou completes the norm bound without assuming analytic output.

V1's Chebyshev description includes both signs of every Laurent mode
and their removable values at both poles. Its spare ellipse pays the
first mu derivative, and a second derivative requires the recorded
2/d_mu^2 reserve. This concerns X_1 only. Applying the same H_c strip
to X_Q without its additional radial budget would be an invalid use.

## 5. Physical area and the gauge V10

At the outer wall r=1, let ell=sqrt(J_1). The reference-area Jacobian
is j_X=M_1*ell; the physical material-normal derivative is
partial_nu=ell^-1 partial_s. For w physical and
y=exp(s/2)*sqrt(M)*w, exact differentiation at s=0 gives

    partial_s y
      = [1/2+M_s/(2M)]y + sqrt(M)*ell*T_X w
      = alpha_g*y + M^(-1/2)*Lambda_X*M^(-1/2)*y.

Thus B=alpha_g+U_g Lambda U_g retains BOTH area and normal factors.
The ordered difference in V10 telescopes exactly to B-B*. The right
multiplier acts on A^p; the left multiplier acts on A^(p-1). To bound
the alpha difference as a map into A^(p-1), its A^p multiplier bound
can be followed by the norm-one inclusion. These orders must be kept
also at p=17/4.

For the selected analytic branch, |Delta M/M*|<=q_M<1 gives

    |Delta U_g| <= sup(|M*|^-1/2)*[(1-q_M)^-1/2-1].

The complete Laurent sums and a spare ellipse then give the stated
multiplier bounds. These are tests for the actual branch and geometry,
not consequences of a new real joint inverse. V10 therefore has the
correct physical gauge, conditional on these paid multiplier inputs.

## 6. Result, limitation and reproducibility

No algebraic sign, derivative-order or gauge error was found in V2-V10
at the precise domain of lead004 plus 004a. The domain qualification is
essential. Lead004 supplies a legitimate explicit OLD-anchor expression
for the previously isolated outer conormal difference. The earlier C
report's wording that this term had no such expression is superseded.
It remains false to treat this as an evaluated new-U joint inverse.

The full conformal scheme, its exact remainder and the current first
open arrow are specified in SCHEME_QUALIFICATION_007 and RESULT. The
critical estimates must still include changing Q, actual source and
normal products, transport, both compatibility rows and all feedback.
No source-specific gain, positive beta reserve or enlarged coverage
value is supplied by the conormal identity alone.

Reproduction requires the full lead004/004a and this sequence of Green,
matrix, rotation and gauge calculations. No numerical computation,
public retrieval, model call or verification request was made. This
check remains author-side evidence only.
