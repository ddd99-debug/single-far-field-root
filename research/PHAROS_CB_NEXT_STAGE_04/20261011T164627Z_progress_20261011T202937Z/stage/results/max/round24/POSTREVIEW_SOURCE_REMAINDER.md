# Same-round source scrutiny after the accepted amplitude balance

Author calculation, UNVERIFIED, max round24. No further fact submission is
allocated or made. This is a diagnostic expansion of accepted fact
`a47c11bc04d476f2`, not a second result claimed as verified, not a new reverse
estimate, and not progress on the original-pair contradiction. It records the
complete remainder in the one source comparison attempted after acceptance.

## Fixed setting and every source term

Keep exactly the original pair, frequency k, direction d, unit plane p,
complete shell Omega, common field U, walls Gamma_-/Gamma_+, normals and
actual densities q/r of fact `a47c11bc04d476f2`. In particular U vanishes on
both complete walls. No component, source, mode, radius or incident field is
selected or replaced. Put L=Delta+k^2. Let V be U on Omega and zero elsewhere,
and let rho=|V|. The accepted amplitude measure is

    nu=L rho=nu_I+nu_R+nu_B,
    nu_I=1_(Omega minus Z) w dx,    w=|J|^2/rho^3,
    J=Im(conjugate(U) grad U),      Z={U=0} in Omega,
    nu_R=2|partial_nR U| H^2 restricted to R,
    nu_B=|q| dS restricted to Gamma_-+|r| dS restricted to Gamma_+.

Here R is the accepted regular real nodal-sheet set, possibly empty; w is
assigned zero on Z. The full exceptional and wall-critical sets have no
additional mass, by the accepted fact. All three measures are nonnegative,
finite and supported in the original closed shell. The accepted strictness
gives integral w>0. This does not assert any hypothetical pair exists.

The complete physical complex source of V is

    S=L V=q dS restricted to Gamma_- - r dS restricted to Gamma_+.

To check the signs, for a test v use Green's formula with U=0 on the walls:
integral_Omega U L v=-integral_boundary(Omega) v partial_n U. The shell
outward normal is -nu_- at the inner wall and nu_+ at the outer wall. Thus
the inner sign is positive and the outer sign negative. There is no interior
sheet source for the smooth complex field U. This does not remove nu_R
from its modulus. Define a boundary phase sigma by q/|q| on {q!=0} in
Gamma_- and -r/|r| on {r!=0} in Gamma_+. Its value on the respective zero
sets is immaterial; set it to zero there. Then

    S=sigma nu_B,    |S|=nu_B.

This is the actual inward phase on each wall, not an independently assigned
boundary density. In particular the full incident contribution remains in

    r(x)=ik(d.nu_+(x))p(x)
           -integral_Gamma- partial_nu+(x) Phi_k(x-y)q(y)dS_y.

No imaginary incident term can be removed from |r| or sigma.

## Exact real and imaginary potentials

Write Phi_k=C_k+i H_k, with

    C_k(z)=cos(k|z|)/(4pi|z|),  H_k(z)=sin(k|z|)/(4pi|z|).

The conventions are those of the accepted fact: L Phi_k=-delta_0. This
also follows by differentiating the radial function away from zero and
using its small-sphere normal flux -1. Since rho and V are compactly
supported distributions, convolution commutes with L, giving exactly

    Phi_k*nu=-rho,             Phi_k*S=-V.                 (A)

There is no added entire solution or use of an inverse at a shell eigenvalue
in this calculation. The compact factor makes the distributional convolution
and the commutation well defined.

These equalities have pointwise continuous meanings. For completeness the
accepted Lipschitz zero extension gives the following direct bound, using a
nonnegative cutoff eta which equals one on B_t(x), is supported in B_(2t)(x),
and has |grad eta|<=C/t:

    nu(B_t(x))<=-integral grad rho.grad eta+k^2 integral rho eta
               <=C ||grad rho||_infinity t^2
                    +C k^2 ||rho||_infinity t^3.

The distribution and positivity formula used here is accepted; hence the
bound is uniform for x and 0<t<=1. The smooth wall measure nu_B obeys the
same bound. Dyadic shells then give, for either positive measure m=nu or
nu_B,

    integral_(|x-y|<t) |x-y|^-1 dm(y)<=C t.

This proves finiteness and uniform continuity after removing a uniformly
small diagonal contribution from the continuous truncated kernels. It
also justifies all double integrals below by absolute integrability.

For the Fourier convention in the accepted fact, (L rho)^hat and (L V)^hat
give

    nu_hat(k theta)=0,         S_hat(k theta)=0
                       for every theta in the unit sphere.       (B)

No division by k^2-|xi|^2 is involved. Direct spherical integration gives

    H_k(z)=k/(16pi^2) integral_S2 exp(ik theta.z)dS_theta.

Using (B) in this finite integral yields H_k*nu=0 and H_k*S=0 everywhere.
Consequently (A) becomes the full real-kernel representation

    C_k*nu=-rho,               C_k*S=-V.                 (C)

For clarity about the physical cancellation, set

    Q_-(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y,
    Q_+(theta)=integral_Gamma+ exp(-ik theta.y)r(y)dS_y.

The second equation of (B) is Q_-=Q_+. Thus the imaginary-kernel quadratic
pairing of S is k/(16pi^2)||Q_- - Q_+||_2^2=0. When expanded it contains
both self terms and their cross term. In particular it does not license
keeping the positive inner-wall self-radiation while discarding the outer
wall or the cross-radiation cancellation. This is the combined original
source; neither Q_- nor Q_+ is being asserted zero.

## The full phase-sensitive remainder

For x in Omega minus Z define the local value psi(x)=U(x)/rho(x), with
|psi(x)|=1. No global argument or derivative of psi is needed here. From
the physical identity in (C),

    rho(x)=-integral C_k(x-y) Re(conjugate(psi(x))sigma(y)) dnu_B(y).

Subtract the amplitude identity in (C). Every term left over is

    (C_k*(nu_I+nu_R))(x)
       +integral C_k(x-y)
          [1-Re(conjugate(psi(x))sigma(y))] dnu_B(y)=0.      (D)

This retains the full interior phase-energy density, every sheet with its
factor two, and both wall phases and absolute densities. The multiplier
1-Re(conjugate(psi)sigma) lies in [0,2]. The kernel C_k changes sign as
separation varies; no estimate from the original-pair hypotheses has been
established here that confines the relevant separations to a positive
interval of the cosine or controls their negative contribution.
Equation (D) therefore does not by itself give a positive lower bound.
It is not an independent reverse inequality: it was obtained by inserting
the same complete source into the already accepted amplitude equation.

An independent source constraint capable of excluding the pair would have
to control the negative part of this actual phase-weighted cosine pairing,
or otherwise force the left side of (D) to be strictly positive. No such
constraint has been proved in this scrutiny. Merely noting the positivity
of nu and of the square-bracket multiplier does not control C_k.

## Quadratic checks on the sign and the retained phase cancellation

For finite measures among nu and S define

    E_C(alpha,beta)=double integral C_k(x-y)
                                      dconjugate(alpha)(x) dbeta(y).

The integrals are absolutely convergent by the preceding bound. Applying
(C) under the integral gives

    E_C(nu,nu)=-integral rho dnu
               =-integral_(Omega minus Z) |J|^2/rho^2 dx < 0,      (E)
    E_C(S,S)=0,                   E_C(nu,S)=0.                     (F)

For (E), rho vanishes on both walls and all nodal sheets. Its volume
pairing is finite because rho is bounded and nu_I is finite. Strictness
follows from the accepted integral w>0 and rho>0 wherever w is nonzero; equivalently
the accepted nonzero phase period forces J!=0 somewhere in Omega minus Z.
For the first identity in (F), integrate C_k*S=-V against conjugate(S)
and use V=0 on both walls. For the second, first integrate C_k*nu=-rho
against conjugate(S), again obtaining zero, and conjugate the result using
the real symmetric kernel. Integrating instead against nu displays the
remaining volume cancellation explicitly:

    integral_(Omega minus Z) w U dx=0.                            (G)

Equivalently, with the finite positive volume measure
dm=1_(Omega minus Z)(|J|^2/rho^2)dx, (G) says integral psi dm=0.
It retains the phase; it is not the assertion integral dm=0. A positive
weight times a unit complex phase is not a positive real integrand.

These conditional identities do not construct a physical counterpair or
prove a positivity-preserving property of the cosine kernel. They check
why the positive imaginary-kernel radiation form, the positive amplitude
measure, and the complete original wall source do not supply the desired
reverse sign through this direct comparison. The negative value in (E)
is another consequence of the same hypothetical pair and accepted balance,
not an independent estimate against which that balance can be contradicted.

## Assessment

No reverse estimate was found. General N/X/CB/SC uniqueness remains open.
This particular automatic positivity/radiation comparison is not worth
repeating. A new restriction on the actual coupled phases and source,
strong enough to control the signed cosine remainder in (D), would be
needed before this direction merits another proof attempt. The exact
formal cancellations above are recorded for audit and are not graded as
new progress toward such a restriction. No additional native review,
new round, helper, numerical probe, or physical replacement was used.
