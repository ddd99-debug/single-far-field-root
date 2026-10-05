# Explicit real forward and finite flux bounds on U002

AUTHOR theorem candidate, not accepted by a reviewer or service. The
object is the shared U002, with H_g=H_infinity-eta, H_c=H_infinity-4eta,
the unchanged actual C111 positive-phase S*=S(t0), t0=tau/4, and the
literal source and meridian. All formulas below use normalized k=1.
They concern full REAL physical fields. They do not claim a complex
critical-ellipse inverse or an exact state outside the old section.

## 1. Statement, precise hypotheses, and constants

Let S be any real point of the shared candidate U002. Work before
centering. A and B are its actual inner and outer materials, with
strict nesting and smooth radial boundaries about the source origin.
For either Sigma=boundary A or boundary B define directly from its
physical geometry

    m_Sigma=min_Sigma y.nu>0, R_Sigma=max_Sigma |y|,
    A_Sigma=area(Sigma),
    dG_Sigma=2 R_Sigma/m_Sigma+sqrt(R_Sigma/m_Sigma),
    dF_Sigma=2 sqrt(1+R_Sigma^2)/m_Sigma,
    D_Sigma=dG_Sigma+dF_Sigma, C_Sigma=1+D_Sigma.

The positive radial-Jacobian condition supplies m_Sigma>0 at each
actual real point. A UNIFORM lower bound over chosen radii is not
inferred from pointwise positivity; section 6 gives a direct test.
Let g=dist(boundary A,boundary B)>0 and, for j=0,1,2, put

    G0(g)=1/(4 pi g),
    G1(g)=(g^-1+g^-2)/(4 pi),
    G2(g)=(g^-1+3g^-2+3g^-3)/(4 pi).

Use a_seed,b_seed for the frozen source radii to avoid confusion with
actual conormals. With the exact nonzero source denominators

    Delta_j=j_j(b_seed)-E_j j_j(a_seed),
    K_j=|gamma/(alpha v Delta_j)|, K=sqrt(K_1^2+K_2^2),
    M0=|H0(a_seed)|, M3=|H3(a_seed)|,
    Z=sqrt(181)/100 >= |u+iv|, v=1/10,

define

    S_I=(1-t)(M0+|zeta|M3)+t+|zeta|sum_j |c_j|K_j,
    Smax=max(1,M0+Z M3)+Z rho_c K.                    (F1)

These are explicit finite scalar expressions in the FROZEN source,
not norms of an unknown response. The actual whole inner field
U=I+P_A[-I|A], its conormals a=partial_nA U and b=partial_nB U,
and its outer trace obey

    ||a||_L2(A)<=sqrt(A_A) C_A S_I,
    ||U||_C0(B)<=C_U S_I,
    ||b||_C0(B)<=C_b S_I,                             (F2)

where

    C_U=1+A_A(G1+G0 D_A),
    C_b=1+A_A(G2+G1 D_A).

Every mode, full source coefficient and actual surface is included.
The own B-field satisfies separately

    ||partial_nB U_B[I]||_L2(B)<=sqrt(A_B) C_B S_I.     (F3)

Furthermore the WHOLE outgoing Poisson operator has separated bounds
for smooth boundary data f, with no unknown forward inverse constant,

    |P_A[f](x)|<=sqrt(A_A)[(1+dG_A)G1+dF_A G0]||f||_L2,
    |e.grad_x P_A[f](x)|
       <=sqrt(A_A)[(1+dG_A)G2+dF_A G1]||f||_L2,       (F4)

whenever dist(x,A)>=g and e is any real unit vector. This is a
real-domain smoothing estimate; it does not assert a bounded
boundary DtN on L2, or an analytic-width upgrade.

## 2. Proof of the conormal estimate without a shape inverse

For a smooth outgoing Helmholtz solution w=P_Sigma[f] in the complete
exterior, set r=|y| and

    P=2 Re[(y.grad conjugate(w)+conjugate(w)+i r conjugate(w))grad w]
                                             -y(|grad w|^2-|w|^2).

Expanding the divergence and using Delta w=-w gives exactly

    div P=|grad w|^2+|w|^2-2 Im(conjugate(w)partial_r w)
         =|grad w-i(y/r)w|^2 >=0.                     (F5)

There is no singularity at r=0 in the integration domain because the
radial material contains the origin. On a large sphere the flux is

    R(|partial_r w-iw|^2-|grad_tan w|^2)
                                      +2 Re(conjugate(w)partial_r w).

The complete outgoing expansion outside an enclosing sphere has
w=e^ir(A(omega)/r+O(r^-2)), with the differentiated remainders;
its integrated flux tends to zero. This expansion is obtained by
separating the exact exterior spherical DtN/Hankel series, including
all degrees; smooth enclosing-sphere data justify the displayed
integrated limit. No physical angular truncation is used.
Integrating (F5) on the truncated exterior, whose inner-domain normal
is -nu_Sigma, therefore proves integral_Sigma P.nu<=0.

Let d=partial_n w, rho=y.nu, y_T=y-rho nu. Expanding this boundary
integral gives

    integral [rho |d|^2
      +2 Re{(y_T.grad conjugate(f)+(1+ir)conjugate(f))d}
      -rho |grad_Sigma f|^2+rho |f|^2] <=0.

Writing D=||d||_2, G=||grad f||_2, F0=||f||_2 and discarding only
the favorable last term yields

    m D^2 <= R G^2+2(R G+sqrt(1+R^2)F0)D.

The positive quadratic root and sqrt(A^2+B)<=A+sqrt(B) imply

    ||partial_n P_Sigma[f]||_2<=dG_Sigma G+dF_Sigma F0. (F6)

This derives the estimate directly for the actual outgoing solution.
It assumes no real shape inverse or bounded correction velocity.

## 3. Literal source bound and full field reconstruction

For l=0,1,2,3 the exact plane integral is

    j_l(|y|)P_l(y3/|y|)
          =(4 pi i^l)^-1 integral_S2 exp(i y.omega)P_l(omega3)dOmega.

It follows, for example, by the Legendre plane expansion and
orthogonality (or direct integration for these four polynomials).
Both sides have the same entire power series at the origin, so the
identity includes r=0 and complex y. On real y, |P_l|<=1 and
|omega|=1 show that the modulus and Euclidean gradient norm are
each at most 1. The same holds for the unit plane. Substitution of
the exact coefficients of q0,Q1,Q2 gives |I|,|grad I|<=S_I globally
on real space. On a complex compact an additional exp(|Im y|)
factor is legitimate, but this is a SOURCE bound only.

Apply F6 to w=P_A[-I|A]. Its boundary datum has both L2 and
tangential-gradient norms <=sqrt(A_A)S_I. Adding the incident
normal proves the first inequality of F2 and the separate F3.

The complete exterior Green representation, with the material
normal nu, is

    w(x)=integral_A [f(y)partial_ny G(x,y)-G(x,y)T_A f(y)]dS_y,
    G(x,y)=exp(i|x-y|)/(4 pi |x-y|), T_A=partial_n P_A.

For real |x-y|>=g, direct differentiation gives
|G|<=G0, |grad G|<=G1, ||Hess G||<=G2. Cauchy-Schwarz and F6
with f=-I yield the other two inequalities F2. This representation
uses only A's fluid at x, including all of B. It never evaluates
B's own field in B or prescribes independent two-phase Cauchy data.

For F4 first use the unconjugated outgoing reciprocity identity

    integral_A f T_A h = integral_A h T_A f.

It follows by subtracting the two Helmholtz Green identities for
P_A[f],P_A[h]; their outgoing large-sphere cross flux tends to zero.
Consequently

    P_A[f](x)=integral_A f(y)[partial_ny G_x-T_A(G_x|A)]dS_y.

Here T_A(G_x|A) is the nonsingular exterior Dirichlet solve with that
boundary datum. It is NOT identified with G_x in the exterior:
G_x has its pole at the exterior evaluation point x. Applying F6
to this smooth boundary datum bounds the bracket in L2 by the
first coefficient of F4. Applying the same argument to e.grad_x G
gives its second coefficient. This proves F4 and records explicitly
why no gradient of a sought correction velocity is needed there.

## 4. Finite flux transport and residual-dependent improvement

Freeze zeta0=u*+iv and put tilde I=e^-i chi I, tilde U=e^-i chi U,
F=tilde U|B, a=partial_nA tilde U, b=partial_nB tilde U,

    beta0(S)=Im[conjugate(zeta0)integral_B b dS],
    R0 F=Re F-(u*/v)Im F.

Along ANY smooth physical path with normal speeds H_A,H_B,
Eulerian differentiation of the actual inner zero condition gives

    Wtilde=U_A[dot(tilde I)]+P_A[-a H_A].

The full normal/area variation, Helmholtz equation and surface
integration by parts give the exact identity

    beta0'=Im[conjugate(zeta0)integral_B partial_n Wtilde dS]
                              +v integral_B H_B R0 F dS. (F7)

Thus the direct B speed term is weighted by the first-phase residual;
it vanishes on the lead's EXACT eliminated first-phase manifold.
No such cancellation is claimed if that root has only been predicted.

Set

    C_sh=A_A C_A[(1+dG_A)G2+dF_A G1].

Apply F2 to the actual source dot(tilde I) and F4 to -a H_A,
using the first F2 bound on a. For H_i^sup=||H_i||_infinity,

    |beta0'| <= |zeta0| A_B[C_b S_rate+C_sh S_I H_A^sup]
                               +v A_B H_B^sup ||R0 F||_C0. (F8)

All coefficients of this inequality are explicit source and geometry
expressions; the normal speeds are those of a PRESCRIBED path, not
assumed outputs of the missing real inverse. The literal source gives

    tilde I=(1-t)(q_m^0+zeta q_b^0)+t exp(-i chi)p
                                            +zeta sum c_j Q_j^0,
    S_rate=|tdot|(1+M0+Z M3)
          +|udot|[(1-t)M3+|c|_2 K]
          +t|chidot|+Z K|cdot|_2.                     (F9)

This bounds both modulus and gradient of dot(tilde I), by the same
plane-integral argument. The phase t-factor is exact here; no such
factor has been imposed on the u/monopole load. The physical plane
coefficient remains one before diagnostic phase normalization.

For a prescribed path on which direct geometric upper/lower bounds
make A_B,C_b,C_sh,C_U uniform, let V_i=int H_i^sup ds and let V_t,
V_u,V_chi,V_c be total variations of those actual parameters. Define

    Vsrc=(1+M0+Z M3)V_t
               +[(1-tmin)M3+rho_c K]V_u+t1 V_chi+Z K V_c,
    tmin=t0/2.

Since ||R0 F||<=|zeta0| C_U Smax/v, integration of F8 proves

    |beta0(S)-beta0(S*)|
       <= |zeta0| A_B[C_b Vsrc+C_sh Smax V_A+C_U Smax V_B]. (F10)

On an EXACT first-phase path the last term is zero. This is a useful
finite beta bound without a correction-velocity premise or an
unestimated forward operator norm. Its right side depends on finite
geometric/parameter variation that can be bounded directly on a
specified interpolation. If it is <|beta0(S*)|/2, the scalar is
protected. The old anchor's nonzero beta0 is legitimate old data;
its value is not a new inverse. No favorable value of F10 over the
ENTIRE proposed t interval has been demonstrated here.

For the dynamic zeta=u+iv of the original C112 projection there is
additionally udot integral b in beta'. The same reasoning adds at
most A_B C_b Smax V_u to F10, replacing |zeta0| by Z in its first
part. The fixed and dynamic projection conventions are not mixed.

## 5. Both physical responses and the residual contribution

Let b_own=partial_nB U_B[I]. Outgoing uniqueness on the COMPLETE
common exterior gives

    U_A[I]-U_B[I]=P_B[Fwall], b=b_own+T_B Fwall.

Bilinear outgoing reciprocity supplies

    integral_B T_B Fwall=integral_B Fwall T_B 1.

By F6, ||T_B 1||_2<=dF_B sqrt(A_B). Hence the actual residual-only
flux discrepancy satisfies

    |integral_B (b-b_own)|
                      <=dF_B sqrt(A_B)||Fwall||_L2(B). (F11)

This estimate controls a real physical L2 scalar. It is NOT a claim
that the full DtN difference is L2->L2 bounded, that a short analytic
norm controls the critical one, or that two source columns span the
residual. Equation F11 includes the full DtN and both actual solves.

## 6. Direct U002 geometry bounds and finite path costs

Let Psi_i*(theta)=Phi*(r_i* exp(i theta)), r_A*=Q*, r_B*=1.
On a real meridian set

    R_i*=sup|Psi_i*|, L_i*=sup|partial_theta Psi_i*|,
    ell_i*=inf|partial_theta Psi_i*|>0,
    m_i*=min X_i*.nu_i*>0.

These are geometrical quantities of the SAME actual anchor. Let
Qmin=min I>0, and B_j*=sup|D^j Phi*|, D=w partial_w, over the
real-radius argument segments between Q and Q* inside the retained
H_g annulus. Supremum over that whole annulus is a valid larger
choice. Direct integration in log r, not an inverse theorem, gives

    eps_A,j=rho_Phi+B_(j+1)* rho_Q/Qmin,
    eps_B,j=rho_Phi,       j=0,1,2,
    |partial_theta^j(Psi_i-Psi_i*)|<=eps_i,j.           (F12)

For rho=Im Psi, z=Re Psi, the actual oriented normal in the meridian
is (-z',rho')/|Psi'|. Normalizing these vectors gives
|nu_i-nu_i*|<=2 eps_i,1/ell_i*. Consequently

    m_i>=m_i*-eps_i,0-2R_i* eps_i,1/ell_i*,
    R_i<=R_i*+eps_i,0,
    A_i<=2 pi^2 (R_i*+eps_i,0)(L_i*+eps_i,1),
    gap>=gap*-eps_A,0-eps_B,0.                        (F13)

The area bound follows by integrating 2pi rho |Psi'| over [0,pi].
Both poles are included by smooth continuation of the meridian
normal. The unit-normal estimate holds whenever the perturbed
derivative is nonzero; eps_i,1<ell_i*/2 suffices. Requiring the first
right side of F13 positive gives an explicit UNIFORM m bound. The
direct candidate geometric filter remains in force; this calculation
does not silently replace reach, embedding or volume by a flux norm.

For the literal straight meridian/parameter interpolation
Phi_s=Phi*+s DeltaPhi, Q_s=Q*+s DeltaQ, etc., its normal speed is
bounded by its vector speed and

    V_B<=rho_Phi,
    V_A<=rho_Phi+(B_1*+rho_Phi)rho_Q/Qmin.             (F14)

The second term uses the actual Phi_s derivative, hence includes
the product of both geometric increments. Source variations in
F9 are bounded by |Delta t|,rho_u,rho_chi,rho_c on that segment.
Use F10 on this interpolation only if its real walls remain radial,
nested and regular; F12-F13 plus the direct polar/embedding margins
give a test for this, while reach/volume constraints must separately
be checked before calling it a protected path in all of U002.
For an exact normal-root path use its actual finite inner variation
instead; F7 removes the direct outer-speed term but does not prove
existence or bounded geometry of that path.

## 7. Scope boundary and reproduction

New actual estimate: F2-F4 and F8-F11 are explicit real-domain
source/forward/flux bounds for these actual candidate fields. All
response constants have been eliminated in favor of source and
direct geometry scalars. No new exact state or interval is proved.
No comparison showing expansion beyond the full C095/C105/C111
sufficient coverage has been obtained. The auxiliary (1-t)q0 remains.

First open arrow toward fixed-projection closure: establish the
COMPLETE complex evaluation/root majorants and finite conformal
chart on the paid H_c/sigma scales for this same U002. The real
absolute Green bounds above do not imply those critical-width
estimates. The full joint feedback lower bound is also unpaid;
coefficient inverses cannot erase delta^-15/delta^-40 losses.

Reproduce by expanding divergence F5, taking the full outgoing
large-sphere limit, differentiating the elementary kernel, applying
the four exact regular-wave integrals, and substituting the actual
source coefficients. F7 follows by normal/area differentiation as
in C112 C002, fully reconstructed in FIXED_PROJECTION_EQUIVALENCE.
No floating solve, numerical scan, symbolic certificate replay,
external theorem import, service call or reviewer verdict is used.
