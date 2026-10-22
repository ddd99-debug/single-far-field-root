# MAIN07 — actual regular-vortex trace cost for the rho quotient

2026-10-14. Main AUTHOR_UNVERIFIED local derivation. This scrutinizes the
response-domain step in MAIN06; it does not assume that the whole nodal
set is regular or that any nonzero response value actually occurs.
Accepted a47/184062 supply the original interior analytic/nodal setting;
no wall-divisor theorem from e1a is generalized to this setting.
Native overlap search is saved in control/MAIN07_FACT_SEARCH.json.

Let Z0 be a compact smooth arc of ACTUAL interior zeros of U where
rank d(Re U,Im U)=2, away from other nodal strata and the physical walls.
Use arclength s and smooth orthonormal normal coordinates (X,Y),
r=sqrt(X²+Y²). A smooth phase/frame choice on sufficiently small patches
puts the actual Taylor expansion in the form

 U=e^{i alpha(s)}[a(s)X+i b(s)Y]+O(r²), a,b>0.        (1)

The positive singular values stay bounded away from zero on the chosen
compact arc. If a singular-value multiplicity prevents a chosen smooth
SVD frame, use overlapping frames or keep the positive2x2 quadratic
form; the integral below depends smoothly only on its two eigenvalues.
No analyticity of an obstacle boundary is used: this arc is in the
original own fluid. Let v be ANY C¹ complex function near this arc,
v0(s)=v(gamma(s)), rho=|U|, beta=Im(dU/U), mu=rho²|beta|².

For c(s,theta)²=a² cos²(theta)+b² sin²(theta), finite Taylor expansion
of the actual U gives uniformly on the arc

 rho=r c+O(r²),
 |grad log rho|²=r^-2[1+(partial_theta log c)²]+O(r^-1),
 |beta|²=r^-2 a²b²/c^4+O(r^-1).                       (2)

Tangential components are bounded and cannot affect the logarithm.
The tube Jacobian is r(1+O(r)), and v=v0+O(r). Thus on the punctured
fixed tube T_epsilon={epsilon<r<r0}, including its endcaps,

 int_Tepsilon rho²|grad(v/rho)|²
       =log(r0/epsilon) int_Z0 K(s)|v0(s)|² ds+O(1),
 int_Tepsilon mu|v/rho|²
       =log(r0/epsilon) int_Z0 K(s)|v0(s)|² ds+O(1),    (3)

where the SAME strictly positive coefficient is

                  K(s)=pi[a/b+b/a].                  (4)

The remainders may depend on the fixed actual arc, U,v and r0, but not
epsilon. Terms with grad v or one Taylor correction have at most1/r
singularity before the transverse Jacobian, and are integrable.

For completeness both angular coefficients in(3) agree, not just in
the circular case. The leading linear harmonic field gives
c''+c=a²b²/c³. Divide by c and integrate one full angle; the integral
of (c'/c)' is zero. Hence

 int[1+(c'/c)²]=int a²b²/c^4.

The latter integral is pi(a/b+b/a). To check the value directly, split
into quadrants and set t=tan theta; it becomes
4a²b² int_0^infinity(1+t²)/(a²+b²t²)² dt.
The substitution t=(a/b)u and elementary integrals
int_0^infinity(1+u²)^-2 du=
int_0^infinity u²(1+u²)^-2 du=pi/4 give (4).

In particular local finiteness of BOTH terms in(3), for C¹ v, is
EQUIVALENT to v0=0 on the arc. If it vanishes, |v|=O(r) and
|grad v-v grad log rho| is bounded, proving finiteness directly.
If it does not vanish somewhere, continuity and K>0 give a positive
logarithmic coefficient. This concerns the exact admitted weighted
form/norm, not a choice of representative at a measure-zero curve.

## The finite defect after the two positive logarithms cancel

The divergence identity is exact off U=0:

 rho²|grad(v/rho)|²-mu|v/rho|²
  =|grad v|²-k²|v|²-div(|v|² grad log rho).             (5)

Indeed Lrho=a gives Delta log rho=|beta|²-k²-|grad log rho|².
Integrating(5) keeps ALL tube boundaries. On its inner radius the outward
normal points toward the removed curve, and

 int_(r=epsilon) |v|² partial_n log rho
                    ->-2pi int_Z0 |v0(s)|² ds.        (6)

The coefficient here is2pi, independent of a/b. Therefore

 lim int_Tepsilon[rho²|grad(v/rho)|²-mu|v/rho|²]
   =int_T0(|grad v|²-k²|v|²)
      -int_(outer tube and endcaps)|v|² partial_n log rho
                       +2pi int_Z0 |v0|².            (7)

The outer/endcap term is retained exactly, not assigned a sign.
Equation(7) does not turn two infinite form terms into an admitted
positive-form vector. Their common leading logarithm in(3) cancels;
the remaining trace defect is explicit. No global source inequality
follows just from their positivity.

## SAME-source meaning for the proposed N continuation

If v is the actual outgoing response v_mu to MAIN06's f_mu=mu psi_mu,
then bounded f_mu gives the needed local C¹ regularity after standard
interior elliptic bootstrap; this bootstrap must be paid in the whole
candidate before using the conclusion. At a point z on Z0 the literal
full original inner-exterior Green response is

 v_mu(z)=int_Omega G_-(z,y) mu(y)psi_mu(y)dy.           (8)

It is not automatically zero because U(z)=0. The Green kernel is in
L²(mu dy) locally at z in3D, since mu is bounded and |z-y|^-2 is locally
integrable. Thus phase orthogonality permits the exact subtraction

 v_mu(z)=int mu psi_mu
                   [G_-(z,y)-P_mu G_-(z,·)(theta(y))]dy.      (9)

Full E orthogonality may also be retained by projecting the conjugate
kernel onto E+phase functions in the mu Hilbert space, with the stated
sesquilinear convention; neither projection is an asserted zero.
The actual condition for this transformed response to enter the form
space on a regular vortex arc is that every complete source pairing(8)
vanish there. Equations(8)--(9) display its unpaid source content.

No regular vortex arc is asserted to exist in every original pair;
other interior strata, nodal sheets and both physical walls remain in
any whole-shell treatment. No claim that the canonical v_mu is nonzero
on Z0 is made. This is a scoped source-domain test, not a physical
counterpair, a proof of nonradiation, or general N/X/CB/SC exclusion.

The local C¹ regularity in the proposed application also has a direct
kernel proof, without an additional imported boundary theorem. In a
compact interior ball the outgoing response is Phi_k*f_mu plus a smooth
homogeneous correction. For bounded f_mu, the first derivative kernel
is O(|x-y|^-2), integrable in3D. Comparing this derivative at two points
a distance h apart, split |x-y|<2h and its complement: the first part
is O(h), the second O(h log(R/h)), using one more kernel derivative.
Thus the gradient is continuous (indeed Hölder of every exponent<1).
The inner-wall correction is smooth in this interior ball. This pays
the C¹ hypothesis locally for that actual bounded source, while all
other strata/outer conormal obligations above remain unchanged.
