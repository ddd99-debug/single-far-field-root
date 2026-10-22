# C1: the actual-source quadratic compatibility, with the full kernel retained

Author research, 2026-10-21/22. **UNVERIFIED; no native gate authorized.**
This is a construction-method manuscript, not an original-plane example.
There is no certified geometric seed, no evaluated whole Schur matrix at
a new seed, and no claim that the final sufficient conditions hold.

The new calculation identifies what genuine kernel directions could pay
after the complete linear compatibility equations have been exposed.
For every full cokernel row, the explicit curvature terms in the actual
second shape response cancel. The remaining quadratic form uses the
complete outgoing Dirichlet-to-Neumann maps on both walls. Away from a
matching root it also contains an explicit residual term. At a root the
form kills both translations, including their mixed terms with every
other kernel direction, and kills the scalar flux row. These cancellations
prevent counting translations, curvature corrections, or flux twice.

The manuscript also gives an exact real analytic normal frame without
dividing by the complex normal. Common complex zeros produce specified
finite jet equations. This resolves a linear chart issue; it does not
assert the failed fixed mixed-width nonlinear estimate.

Finally, a conditional quantitative range reduction and finite quadratic
root certificate are proved. Its hypotheses explicitly include a valid
positive-width nonlinear map and the entire high-tail inverse. The
certificate is not being applied to the old large-residual endpoint or
to the excluded small triple-annulus family.
Its square finite inverse also requires enough usable kernel dimensions
after exact structural compatibility removal. The auxiliary C3 block
index fails that screen; merely creating more kernel there cannot fix it.

## 1. Physical objects and complete shape spaces

Fix the original k>0 and d in S^1, and keep p(x)=exp(ik d.x) with
coefficient one. Let Gamma and Sigma be real analytic embedded Jordan
curves bounding D and Omega, respectively, with closure(D) contained in
Omega. Their material normals nu_a,nu_b point into their own exteriors.
Let t_a,t_b be arclength unit tangents and define curvature by

    d_s nu_j=kappa_j t_j,       d_s t_j=-kappa_j nu_j.

All integrations use complete walls and positive arclength. Set

    U=p+s_D,   q=partial_nu_a U|Gamma,
    f=U|Sigma, g=partial_nu_b U|Sigma.                         (1.1)

Here s_D is the complete actual outgoing solution with U|Gamma=0.
In particular, g is the normal of THIS field on Sigma. It is not replaced
away from a root by the independently solved exterior current for Omega.

For a Dirichlet datum v on Gamma, let E_a[v] be the unique full outgoing
Helmholtz solution outside D with trace v. Use

    E v=E_a[v]|Sigma,       Lambda_a v=partial_nu_a E_a[v],
    Lambda_b z=partial_nu_b E_b[z],
    N v=partial_nu_b E_a[v]|Sigma=Lambda_b E v.                (1.2)

The last equality holds because the restriction outside Omega is the
actual outgoing solution with its full Sigma trace. These operators are
not angular truncations, annular eigenfunction replacements, or Robin
approximations. The planar fundamental solution is i H_0^(1)(k|x-y|)/4,
with (Delta+k^2)Phi_free=-delta_y.

Fix analytic periodic parametrizations of both curves. For sigma>0 and
s>=8, let A_sigma^s be the Fourier Hilbert space with squared norm
sum_n exp(2sigma|n|)(1+|n|)^(2s)|h_n|^2. The real subspace satisfies
h_-n=conjugate(h_n). The full normal-graph shape space is

    X_sigma=A_sigma^s(Gamma;R) x A_sigma^s(Sigma;R).          (1.3)

No low Fourier mode is deleted. The graphs are X_a+h nu_a and
X_b+H nu_b. A sufficiently small C1 ball lies inside fixed tubular
neighborhoods of the two curves, keeps their separation positive, and
preserves their Jordan topology. Both interiors and complete exteriors
remain connected. The map of interest is the whole pulled-back trace

    F(h,H)=U_(D_h)(X_b+H nu_b).                              (1.4)

The derivative formulas below first concern smooth real normal graphs
and finite smooth parameter families. They require no claimed analytic
gain. A bounded nonlinear map into a desmoothed positive-width target is
an ADDITIONAL hypothesis in Section 8, not a consequence of (1.3).

## 2. Derivatives of the complete physical field

Write v=(h,H), w=(j,J). The first derivative is

    A v=DF(0)v=-E(qh)+gH.                                   (2.1)

For the field at a fixed exterior point, U'_h=-E_a(qh).
To see the boundary condition, differentiate
U_(D_th)(X_a+t h nu_a)=0 at t=0. The derivative satisfies the homogeneous
Helmholtz equation and is outgoing, since the original p has no parameter.
Uniqueness identifies it with the stated complete solution.

For the mixed second derivative use the AFFINE normal graph
X_a+(t h+u j)nu_a. Its mixed acceleration is zero. Twice differentiating
the exact zero boundary condition gives

    U''_(h,j)|Gamma
      =-h partial_nu_a U'_j-j partial_nu_a U'_h
                                      -hj partial_nu_a^2 U.

The boundary trace of U is zero, and in signed normal coordinates
Delta U=partial_nu_a^2 U+kappa_a partial_nu_a U+partial_s^2(U|Gamma).
Therefore partial_nu_a^2 U=-kappa_a q, and

    b_(h,j)=h Lambda_a(qj)+j Lambda_a(qh)+kappa_a qhj,
    U''_(h,j)=E_a[b_(h,j)].                                 (2.2)

The same Taylor calculation at the moving outer graph yields

    D2F[v,w]=E b_(h,j)-H N(qj)-J N(qh)
                   -HJ[kappa_b g+partial_s^2 f+k^2 f].      (2.3)

The term partial_s^2 f+k^2 f is present at EVERY off-root base. Its
omission is not a change of normal convention. It follows directly from
the Helmholtz equation evaluated on Sigma. The field derivative in
(2.2) includes the complete changing inner source; q is not frozen as
an independent density.

For arbitrary boundary velocities h nu_a+tau_a t_a and
H nu_b+tau_b t_b the first response is instead

    -E(qh)+gH+tau_b partial_s f.                             (2.4)

The inner tangential term vanishes because U|Gamma=0. The outer one
vanishes only at a matching root, or for a chart with zero tangential
velocity at that base. Formula (2.3) uses the particular affine normal
chart, so it does not silently discard a radial-chart tangent term.

These differentiations can be justified for a finite C^{m,alpha} family,
m sufficiently large, by pulling the actual exterior problem to a fixed
bounded annulus, using the exact outgoing circle DtN at its fixed outer
end, and differentiating its bounded inverse. The coefficients depend
smoothly on the deformation and the inverse derivative is
-B^(-1)(DB)B^(-1). A second differentiation retains both product terms
and D2B. Exterior Dirichlet uniqueness identifies every differentiated
solution. No interior nonresonance is needed. This is the usual first
domain-derivative mechanism of Kirsch; (2.2)-(2.3) were obtained directly
from the two boundary Taylor identities to fix the second-order chart
and normalization, rather than imported from a flow convention.

## 3. All cokernel rows and the curvature cancellation

Let ell be ANY real linear functional on the chosen trace domain that
annihilates the full derivative (2.1). All evaluations below must belong
to its domain. In particular, for every allowed real a,b,

    ell(E(qa))=0,             ell(gb)=0.                     (3.1)

The independence of the two FULL shape variables is essential here.
These equalities need not hold if one retained an arbitrary finite shape
section and called its extra annihilators the full cokernel.

For v,w in ker A, the complete boundary identity is

    E(qh)=gH,              E(qj)=gJ.                        (3.2)

Use N=Lambda_b E in (2.3), and apply (3.1) to the real functions
kappa_a hj and kappa_b HJ. Both explicit curvature terms disappear.
The result is the exact quadratic compatibility formula

    Q_ell(v,w):=ell(D2F[v,w])
       =ell( E[h Lambda_a(qj)+j Lambda_a(qh)]
               -H Lambda_b(gJ)-J Lambda_b(gH)
               -HJ[partial_s^2 f+k^2 f] ).                 (3.3)

At f=0 the final line's residual term is zero. It is retained for a
nonzero base, even if the ordinary trace is numerically small.
Equation (3.3) is symmetric in v,w. It involves the actual original
source, two complete exterior DtN maps, and the whole transfer E.
It supplies a finite matrix only after an ACTUAL finite kernel and the
FULL cokernel functionals have been determined.

There is no pointwise division by q or g in (2.1)-(3.3). If an individual
term has insufficient analytic width, one must either establish its
membership or evaluate the well-defined combined expression through the
full Hessian. Formal desmoothing is not a justification for either.

When ell has an ordinary L2 density and q,g are nonzero on the real walls,
one can also display its physical adjoint meaning. Write

    ell(z)=Im integral_Sigma conjugate(eta) z ds.

The outer equation in (3.1) says eta=w_b g for a real w_b. The inner
equation says E^*(w_b g)=w_a q for a real w_a; E^* is the full Hilbert
adjoint with the two arclength measures. Conversely these two identities
give a real cokernel row. Put a_h=qh and b_H=gH=E a_h. At a root (3.3)
becomes

    Q_ell(v,w)=Im integral_Gamma w_a[
                  conjugate(a_h)Lambda_a(a_j)
                       +conjugate(a_j)Lambda_a(a_h)] ds
                -Im integral_Sigma w_b[
                  conjugate(b_H)Lambda_b(b_J)
                       +conjugate(b_J)Lambda_b(b_H)] ds.    (3.4)

It is a difference of weighted outgoing flux forms. Variable real weights
do not make it positive or negative. At an off-root base, append exactly
-Im integral_Sigma w_b conjugate(g) HJ(f_ss+k^2 f) ds.

This L2 representation is not imposed on every desmoothed cokernel row:
such a row may be an analytic functional rather than an L2 density.
Formula (3.3) and the complete Schur construction below cover those rows
without falsely assigning them an L2 representative.

There is a further off-root correction if an EXACT nonlinear flux
projection has already been made. Let P0 be the fixed projection in
Section 4, let ell_bar annihilate P0 A and put ell=ell_bar P0. For
v,w in ker(P0 A), their raw first responses Delta_v=A v and Delta_w=A w
need not vanish. Now E(qh)=gH-Delta_v, so the correct projected formula is

    ell_bar(P0 D2F[v,w])
      =ell( E[h Lambda_a(qj)+j Lambda_a(qh)]
              -H Lambda_b(gJ)-J Lambda_b(gH)
              +H Lambda_b(Delta_w)+J Lambda_b(Delta_v)
              -HJ[f_ss+k^2 f] ).                          (3.5)

Both curvature terms still cancel because ell A=0 on the full input
space. The two Delta terms cannot be omitted by calling the projected
kernel a kernel of the raw trace derivative. At a root Delta_v=Delta_w=0.
For any further moving output normalization its residual-dependent
derivatives must likewise be retained; (3.5) only concerns this FIXED P0.

## 4. The one flux row contributes no quadratic control

For every nearby real pair the imaginary Green identity in its complete
annulus gives

    Im integral_(Sigma_H) conjugate(U_(D_h))
                              partial_nu U_(D_h) ds=0.     (4.1)

There is no inner contribution because its total trace is exactly zero.
At a root f=0, first differentiation gives the cokernel row

    ell_flux(z)=Im integral_Sigma conjugate(g) z ds,
    ell_flux(A v)=0.                                       (4.2)

If v,w lie in ker A, differentiating (4.1) twice kills all terms containing
the zero trace or either first trace derivative, including all measure
and normal variations. Hence

    ell_flux(D2F[v,w])=0.                                  (4.3)

An independent check uses the annular Green identity between conjugate(U)
and E_a[z], giving E^*g=q at a root. Thus w_a=w_b=1 in (3.4), and the
outgoing flux of the same two solutions is invariant between the walls.
This proves the same cancellation. Removing this scalar compatibility
does not remove any additional cokernel row.

The exact nonlinear scalar removal is available near ANY base with a
nonzero actual outer normal g0 in L2, not only near a known root. Use
the reference arclength, put L0=integral |g0|^2 ds>0, r0=i g0, and

    ell0(z)=Im integral conjugate(g0)z ds,
    P0 z=z-r0 ell0(z)/L0.                                 (4.4)

For a nearby geometry x let g_x denote its actual material normal
pulled to the reference outer circle and j_x its arclength ratio.
If

    Re integral conjugate(g0) g_x j_x ds >= L0/2,           (4.5)

then P0 F(x)=0 implies F(x)=kappa i g0 with real kappa. Substitution
in (4.1) gives 0=-kappa Re integral conjugate(g0)g_x j_x ds,
so kappa=0. Hence P0 F=0 is exactly equivalent to the whole F=0 on
this neighborhood. Continuity supplies such a neighborhood in smooth
finite parameter families; a quantitative application must certify it.
Boundedness of P0 in any chosen positive-width target must also be
checked. At a root ell0 A=0, so ker(P0 A)=ker A. Away from a root it
is ker(P0 A), with the nonzero Delta responses in (3.5), that enters
the projected Schur reduction. The flux row cannot be retained as an
independent quadratic equation and simultaneously removed by (4.4).

## 5. Translation covariance and a legitimate geometric slice

For any real t in R^2, the EXACT physical covariance is

    U_(D+t)(x+t)=exp(ik d.t) U_D(x).                        (5.1)

The incident remains the original coefficient-one plane in laboratory
coordinates. At a common translated observation parametrization, the
whole trace is multiplied by this known nonzero factor. The two far
fields acquire the same factor exp(ik(d-theta).t), so their equality is
preserved. This is not an extra incident parameter.

Let z_t=(t.nu_a,t.nu_b) be the pair of normal shape velocities. Define

    W_t=(t.grad-ik d.t)U.

The incident term cancels, W_t is outgoing and Helmholtz, and its inner
trace is q(t.nu_a). Thus E_a[q(t.nu_a)]=W_t exactly. Consequently,
in the FIXED NORMAL chart of Section 1,

    A z_t=ik(d.t) f-(t.t_b)partial_s f.                     (5.2)

At a matching root both translations are in ker A. Off a root neither
term on the right may be dropped. A translation of embedded curves also
reparametrizes their normal-graph representatives; it is incorrect to
declare two off-root normal kernels from (5.1) alone.

At a root, for every w in ker A and every full cokernel row ell,

    Q_ell(z_t,w)=0.                                        (5.3)

Here is a chart-independent proof. Apply the translation action to a
normal-graph family in direction w and pull the output back to the
chosen reference parametrization. The transformed residual is a
nonzero phase times a reparametrization of the original residual.
Its mixed derivative at a zero with DF w=0 is zero. On the geometric
side that mixed derivative equals D2F[z_t,w]+A a_(t,w) for the actual
mixed acceleration of the translation action in this normal chart.
The output phase/reparametrization derivative multiplies either f or
DF w and vanishes. Applying ell kills A a_(t,w), proving (5.3).
Finite smooth parameter differentiation suffices; no same-width
analytic composition bound is used.

Translations can be normalized by a REAL geometric condition. Let
c(D)=|D|^(-1) integral_D x dx. Its derivative is

    Dc(D)[h]=|D|^(-1) integral_Gamma (x-c(D))h ds.            (5.4)

For h=t.nu_a, the divergence theorem makes (5.4) equal to t.
Therefore, at a root,

    ker A = {z_t:t in R^2} direct-sum
            {v in ker A:Dc(D)[h]=0}.                       (5.5)

Nonlinearly every pair has a unique joint translation with c(D)=0.
This fixes two actual geometric freedoms through (5.1); it is not a
tangential gauge or an arbitrary deletion of two normal Fourier modes.
Equation (5.3) says that the genuine quadratic compatibility descends
to the second summand in (5.5). If this summand is zero, there are no
quadratic kernel controls at that root after translation normalization.

More generally, a C2 change of shape chart adds A times its second
derivative to the Hessian. At a root, a moving invertible output frame
adds terms containing f or A v. Thus on kernel pairs, modulo the full
range, (3.3) is intrinsic. This invariance is NOT asserted at a nonzero
base; there the corresponding residual terms must be kept.

## 6. A real analytic frame and the exact common-zero jet equations

This addresses the wide-strip normal-division issue independently of
the existence of a physical root. For a periodic holomorphic g define
g#(theta)=conjugate(g(conjugate(theta))). Assume g is holomorphic past
the closed strip |Im theta|<=rho, is nonzero on the real circle, and
g and g# have no common zero on the closed strip. There exist periodic
holomorphic a,a# on a slightly larger strip such that

    a g+a# g#=1.                                           (6.1)

An elementary construction proves this. Set w=exp(i theta) and use a
slightly larger compact annulus without common zeros. The zeros of g
there are finite, with their multiplicities. Hermite interpolation
gives a polynomial B(w) whose jets at these zeros equal the jets of
1/g#. Then A=(1-Bg#)/g is holomorphic on that annulus. It obeys
A g+B g#=1. Taking a=(A+B#)/2 and reflecting this identity gives (6.1).
One may choose the larger annulus boundaries away from all zeros.

Define the real linear analytic coordinates

    R z=a z+a# z#,
    S z=(g# z-g z#)/(2i).

They are real on the real circle and satisfy the exact inverse identity

    z=g R z+2i a# S z.                                    (6.2)

Both directions are bounded on A_rho^s because their finitely many
coefficient multipliers are holomorphic on a larger closed strip.
Moreover R(gH)=H and S(gH)=0 for every real H. Individual complex zeros
of g cause no division or pole in this frame. Its norm still depends
on the actual g; a sampled nonzero real normal is not a norm certificate.

If g and g# share complex zeros, (6.1) is impossible there. Suppose the
chosen strip boundary avoids them. Group the finitely many common
zeros into reflected pairs alpha_j+i beta_j, alpha_j-i beta_j,
0<beta_j<rho, with minimum common multiplicity m_j. Then

    d(theta)=product_j [cos(theta-alpha_j)-cosh(beta_j)]^m_j

is real under # and has precisely these common zeros in the strip,
with multiplicity. Put g0=g/d. The pair g0,g0# has no common zero, so
construct R0,S0 by (6.1)-(6.2) with g0. The COMPLETE real outer range is

    z=gH for H real in A_rho^s
      iff S0 z=0 and J_d(R0 z)=0,                           (6.3)

where J_d records all jets of orders 0,...,m_j-1 at the upper zero
alpha_j+i beta_j, as complex values or equivalently two real values
per jet. Reflection supplies the lower jets. Thus J_d has
2 sum_j m_j real components.

Indeed (6.2) with g0 makes z=g0 R0 z when S0 z=0. The jets in (6.3)
are exactly the removability conditions for H=(R0 z)/d. This quotient
is real under #. Division on the jet-zero subspace is bounded in
A_rho^s: the quotient is holomorphic in the strip and its two boundary
traces equal multiplication by the smooth, nonvanishing 1/d there;
the sum of their H^s norms is equivalent to the A_rho^s norm.
Jet evaluation at a strictly interior point is continuous by Fourier
Cauchy-Schwarz. These observations also prove closedness of that range.

The finite jet rows in (6.3) must be included in a full Schur analysis.
They are not new physical controls and cannot be added to a cokernel
dimension already computed from the full operator. Some may be paid
by inner variations. This frame resolves an outer LINEAR range issue;
it does not prove nonlinear gained width or the absence of common
zeros for any proposed actual-source geometry.

## 7. The whole Schur complement, kernel and cokernel

Suppose a candidate has a genuine bounded normalized derivative
T:X_L direct-sum X_H -> Y_L direct-sum Y_H, where the low spaces are
finite dimensional and the entire high block T_HH has inverse B_H.
The normalization must remove the FULL Laurent symbol, retain its
integer shift, and pay the full commutator/tail bound. This is precisely
the retained R014 mechanism, not a finite singular-value table.

Set

    S=T_LL-T_LH B_H T_HL,
    J v=(v,-B_H T_HL v), v in ker S,
    C y=P_c[y_L-T_LH B_H y_H],                              (7.1)

where P_c is the orthogonal projection of Y_L onto ker S^T in chosen
real low coordinates. Then J(ker S)=ker T, and C gives EVERY real
cokernel coordinate. In particular, a row l in ker S^T corresponds to

    Lambda_l(y)=l.[y_L-T_LH B_H y_H].                       (7.2)

To verify completeness, solve the high equation first. Substituting
its unique solution leaves exactly S x_L=y_L-T_LH B_H y_H. This
equation has a solution iff its right-hand side has zero P_c part.
Nothing remains outside those finite rows. The corresponding full
physical cokernel is (7.2) composed with the ACTUAL normalization.
At a root, its evaluation on the actual quadratic response is (3.3),
up to the specified output frame, by the chart invariance in Section 5.

For a concrete range projection, let S^+ be the inverse on the
orthogonal complement of ker S onto ran S, zero on ker S^T. Define

    x_L=S^+[y_L-T_LH B_H y_H],
    x_H=B_H[y_H-T_HL x_L],       R y=(x_L,x_H).

Then TR y=y-(C y,0). Thus Pi=TR is a bounded projection onto ran T,
R is its inverse in this specified slice, and ker R is the selected
cokernel complement. Low shape freedom in S has already been used.
It cannot be invoked again as independent compatibility controls.

No S or B_H at a new original-plane geometry is certified in this
manuscript. Equations (7.1)-(7.2) specify what must be certified before
the next section can be used. The accepted general-input section,
fact_id 1a8e9272aeee0a0b, has auxiliary regular fields; its inverse is
not being identified with T for fixed p.

## 8. Quantitative conditional reduction and a quadratic-root test

Here is a complete sufficient test once the missing analytic hypotheses
are available. Let F_* be a C3 map between real Banach spaces X,Y on
||x||<=r_geom. Its zero must be equivalent to the COMPLETE physical
trace zero. Its derivative at zero is the fully normalized T of
Section 7. Assume on this ball

    ||D2F_*||<=L, ||D3F_*||<=T3, ||R||<=M, ||C||<=c_*.

Exact structural compatibility such as (4.4)-(4.5) must already have
been removed if it would make the finite polynomial derivative
identically singular. At a root the raw flux row annihilates the whole
kernel Hessian, so including it in a purported invertible quadratic
matrix would fail this test immediately.

All norms are in those SAME positive-width spaces. They may be supplied
by a proved moving-scale reduction, but not by the invalid fixed
mixed-width map on independent thin-strip outer motions. A candidate
residual F_*(0) must belong to Y. Require that the base is range-balanced:

    Pi F_*(0)=0.                                           (8.1)

This requires an actual range correction if it is not already true.
One cannot merely project away the range residual and keep the same
geometric base. Let V:R^m -> ker T be a chosen injection with norm<=J0,
where m=dim ker S^T. At an actual root its usable columns must be
independent of translations as explained in Section 5. At a nonzero
base, use its actual kernel and retain (5.2) and all chart-residual terms.
If P0 F is the map used at that base, use (3.5), not (3.3).

The existence of V is an essential DIMENSION SCREEN: the number of
usable real kernel directions must be at least m. At an actual original-
plane root, if translations have not already been quotiented, this
requires dim ker T-2>=m. When dim coker T>dim ker T, a square
nonsingular quadratic-root certificate of this form is impossible.
Adding a degeneracy to a finite Schur matrix increases its nullity and
cokernel dimension together and does not fix that deficit. An exact
zero of an overdetermined finite map may still exist, but then the
extra equations need an actual identity or a different simultaneous
existence argument. Dimension counting alone is not such an argument.

Write N(x)=F_*(x)-F_*(0)-Tx. For |xi|<=r put a=J0 r and assume

    4 M L a<=1,             (3/2)a<=r_geom.                 (8.2)

There is a unique slice correction z(xi) in the ball
||z||<=2 M L a^2 solving

    z=-R N(Vxi+z),           Pi F_*(Vxi+z)=0.               (8.3)

For proof, the ball has radius b=2MLa^2<=a/2, so
||RN(Vxi+z)||<=ML(a+b)^2/2<=9MLa^2/8<b. The Lipschitz
constant is at most ML(a+b)<=3/8. Contraction proves (8.3).
Moreover z(0)=0 and Dz(0)=0. The finite residual is

    c(xi)=C F_*(Vxi+z(xi)),
    P(xi)=c0+(1/2) C D2F_*(0)[Vxi,Vxi], c0=C F_*(0).

The exact estimates on |xi|<=r are

    |c(xi)-P(xi)|<=K3 r^3,
    ||Dc(xi)-DP(xi)||<=K2 r^2,
    K3=c_*(3 M L^2+T3)J0^3,
    K2=c_*(7 M L^2+2T3)J0^3.                               (8.4)

Here is the error accounting. With x=Vxi+z, Taylor's remainder is at
most T3||x||^3/6. The discarded quadratic terms have size at most
L a b+Lb^2/2. Since b<=a/2 and MLa<=1/4, their sum with the cubic
term is at most (3ML^2+T3)a^3. For derivatives, differentiating (8.3)
gives ||Dz||<=3MLa J0. Expand DF_*(x)=T+D2F_*(0)[x,.]+R_D,
with ||R_D||<=T3||x||^2/2. The three errors after C removes T are
bounded by LbJ0, L(a+b)||Dz|| and
(T3/2)(a+b)^2(J0+||Dz||). Their sum is bounded by
(7ML^2+2T3)a^2 J0. This proves (8.4) without a finite-tail replacement.

A checkable finite root test follows. Suppose P(xi_*)=0 and
D_*=DP(xi_*) is invertible with ||D_*^(-1)||<=N_*. Choose t>0 with
|xi_*|+t<=r. Put L_P=||C D2F_*(0)[V.,V.]|| and require

    eta=N_* K3 r^3,
    c=N_*[L_P t+K2 r^2]<1,       eta+c t<=t.                (8.5)

The map xi -> xi-D_*^(-1)c(xi) is a contraction of the closed ball
|xi-xi_*|<=t into itself: its derivative norm is <=c and its displacement
at xi_* is <=eta. Hence it has a zero of c. Equations (8.1)-(8.3) then
give the WHOLE F_*=0. Every geometry must still lie in its fixed positive
separation and analyticity ball. This proves the sufficient criterion.

This is a kernel construction, not an extra-input construction. The
leading polynomial coefficients must be calculated from the ACTUAL
response (3.3) or (3.5), with the whole cokernel (7.2) and all transformations
of the chosen valid nonlinear chart. Merely increasing the number of
shape columns in a truncated matrix establishes none of (8.1)-(8.5).

## 9. Stress tests and the new seed-selection requirement

An elementary positive model illustrates the intended scale. Take
X=R^m_x direct-sum R^m_z, Y=R^m_y direct-sum R^m_c, and

    F_epsilon(x,z)=(z+x^2, -epsilon*1+x^2), epsilon>0,      (9.1)

where squares are componentwise. At zero, the full range is the first
block, the full kernel is x, and the cokernel is the second block.
The exact range correction is z=-x^2. Its compatibility is
-epsilon*1+x^2, with the positive root x=sqrt(epsilon)*1.
The kernel displacement is O(sqrt(epsilon)); the range correction is
O(epsilon). A C3 perturbation with zero jets through order two and
uniformly bounded third derivative has O(epsilon^(3/2)) residual
at this root and an O(epsilon) corrected displacement because
||DP^(-1)||=1/(2sqrt(epsilon)); (8.5) certifies it for small epsilon
with a correction ball of radius B epsilon and a suitable fixed B.
This is a finite Banach-space toy model, not a physical example.

The contrasting model (z+x^2, +epsilon*1+x^2) has the same derivative,
same kernel, same cokernel and same quadratic tensor, but no real zero.
Thus kernel count and quadratic rank alone do not pay the actual load.
The relative sign and a real quadratic root are essential. This is a
countertest of a proposed inference, not a scattering counterexample.

The recorded C3 auxiliary seed fails the new dimension screen before
any computation. Its full high-row inverse in the proof of native
fact_id 1a8e9272aeee0a0b leaves 2N-1 real inner low variables and
2N+4 nonconstant real low equations after the structural mean is
removed. The whole Schur matrix therefore gives
dim coker=5+dim kernel for that auxiliary-input linear operator.
Releasing low modes or creating additional kernel at the same block
index cannot produce the square V required in Section 8. This is not
an index assertion for the actual original-p derivative: its actual
normal symbol can be different, and no transfer of the auxiliary
index is made. It is another reason not to relabel C3 as this new launch.

For the physical formula the exact translation test (5.2)-(5.3) and
flux test (4.2)-(4.3) are stronger than comparing a few matrix entries.
They test full-source changes, chart acceleration, the current on the
outer wall and the off-root residual at the same time.

The seed decision remains to leave the small C3 spectral neighborhood
as an actual-p launch. The earlier C1 source-sensor findings give a
specific missing original dipole and a positive full-trace floor there;
they remain author findings, not premises of this manuscript. The new
accepted C3 theorem is valuable for local input control, but does not
turn q0 into p or set all its control coefficients to zero.

The next direct family should be selected for a different property:
a range-balanced actual-p base with positive geometry/width margins,
an explicitly computed complete kernel beyond translation effects
with enough dimensions after every exact structural compatibility,
and a quadratic tensor whose real image reaches the negative finite
load with an invertible finite derivative. Equations (3.3)-(3.5), (7.1),
(8.1) and (8.5) are the exact equations to test. If the entire kernel
contains only symmetry directions at a root, that geometry supplies
no such nonlinear control. If its usable kernel is smaller than its
cokernel, the square certificate also fails even if the kernel is
nonzero. If a separating cokernel row is positive
on both the residual and the attainable quadratic cone, with a lower
margin larger than the K3 r^3 remainder in (8.4), the chosen small box
is excluded rather than rescued by more low-mode controls.

No such original-source base or polynomial zero has yet been found.
In particular this manuscript does not claim a hypothetical-root
index classification, does not certify C3's source-free geometry for
p, and does not construct or audit C2's connecting arms.

## 10. Sources, status and retained obligations

Memory and verified facts were searched before this branch; no accepted
duplicate of the full actual-source quadratic compatibility was found.
The new native fact 1a8e9272aeee0a0b was read at its exact general-input
scope. No unverified C1 result is used as a brick in the derivations here.
R014's full Laurent symbol, integer shift, commutator and whole Schur
architecture are retained at their reviewed scope; no old certificate
is relabeled as an inverse at a different actual-source pair.

Public references read for the differentiation convention:

* Andreas Kirsch, The domain derivative and two applications in inverse
  scattering theory, Inverse Problems 9 (1993), 81-96, Theorem 2.1 and
  its fixed-domain proof in Section 2, pp. 83-88; DOI
  10.1088/0266-5611/9/1/005. Its first derivative is the outgoing
  Helmholtz field with data -(V.nu)partial_nu U for fixed illumination.
  The paper states dimensions two and three and writes the proof in
  dimension three. The full planar DtN and normal Taylor formulas in
  this manuscript specify the two-dimensional application directly.
* Gang Bao, Haoran Ma, Jun Lai and Jingzhi Li, Shape Taylor expansion
  for wave scattering problems, arXiv:2501.03719v2 (21 March 2025;
  latest arXiv version checked this round), Sections 2, 3.1 and 5.1,
  pp. 4, 7-10 and 18-19. Their sound-soft second boundary formula
  retains both first differentiated fields and the second spatial
  derivative of the total field. Their iterated-flow definitions are
  not adopted as the affine mixed derivative used here; (2.2) is
  derived directly, with no convention-dependent factor or acceleration
  imported. The paper is corroborating background, not a black-box
  proof of (3.3) or an analytic-width estimate.
* Tan Bui-Thanh and Omar Ghattas, Analysis of the Hessian for Inverse
  Scattering Problems. Part I: Inverse Shape Scattering of Acoustic
  Waves, ICES Report 11-20, June 2011, Sections 2-4, pp. 3-6, read
  from the University of Texas copy. Its object is a least-squares
  misfit Hessian in a radial Banach chart, with an incoming adjoint.
  That Hessian is not the cokernel-valued second derivative here;
  no compactness or least-squares theorem from it is invoked.

Two Matlas queries for the second derivative returned first-order or
unrelated results. The exact newer paper was located through public
search and read in its saved v2 PDF/text. No missing Matlas theorem is
silently cited. All new results remain AUTHOR UNVERIFIED. No
fact_submit, mathematical computation, extra actor, outward message,
account/model change or Goal operation was performed.

The outstanding physical obligations remain substantial: one viable
actual-p geometry, actual broad-strip current and common-zero data,
full Laurent/high inverse and Schur rank, a valid positive-width
nonlinear range chart, range balance, and a real finite compatibility
zero with the quantitative bounds. The original target remains OPEN.
