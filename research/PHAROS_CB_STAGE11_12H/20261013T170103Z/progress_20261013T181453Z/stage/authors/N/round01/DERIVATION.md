# Complete two-wall transfer and the complex-source defect

Stage11N, controlled round01. Execution backend: PHAROS.
AUTHOR DERIVATION / UNVERIFIED / NOT SUBMITTED.

This is a complete calculation of the two implementations assigned to N,
with the failed inequalities and remaining source terms displayed. It is
not a general-N or scoped-pair exclusion. The physical problem is the
original fixed k>0, d in S^2, coefficient-one p(x)=exp(ik d.x).

## 0. Scope and carrying inputs

Let D_minus and D_plus be the original strictly nested CB obstacles:
closure(D_minus) is compactly contained in D_plus, and both complete
smooth one-sided embedded walls, materials, and own exteriors have the
connectivity in TASK.md. Write Gamma_j for the walls, G_j for their own
exteriors, Omega=D_plus minus closure(D_minus), and L=Delta+k^2.
All normals nu_j point out of the corresponding material. Thus the
shell-outward normal is -nu_minus on Gamma_minus and nu_plus on Gamma_plus.

Let E={e in H_0^1(Omega;C): Le=0} be the WHOLE eigenspace, with every
multiplicity retained. Write q_e=partial_nu_minus e and
r_e=partial_nu_plus e, both taken from the shell. They are smooth by
complete smooth-boundary elliptic regularity. No basis of dimension two
is selected. Define

    Phi_k(x)=exp(ik|x|)/(4pi|x|),
    S_j sigma(x)=integral_Gamma_j Phi_k(x-y)sigma(y)dS_y,
    g_e=(S_plus r_e)|D_plus.

Fact ccec61f8b1a236b2 supplies the original equal-data entrance, the
actual normals, the full outgoing inner-exterior Dirichlet Green
function and its complete boundary representation, and the complete
shell regularity. Its full native S/P was read. Fact
9777c4cd61c4e2fd was also read in full; its analytic outer-wall and
proper-support radiation conclusions are available but are NOT an
unproved incident-regularity input here. In particular the calculation
below requires neither outer-wall analyticity nor divisibility of r.

Imported source15/source16 and source14 were read in full as
AUTHOR_UNVERIFIED material. Their endpoint and source-sign calculations
are reconstructed below, not adopted as graph premises. The earlier
global-memory attempt 8dc27445931c473b already records the raw-Hankel
and smooth-density failures. Those failures are not claimed as discoveries
of this round.

All special-function arguments below concern nonnegative integer degree,
fixed real k>0 and positive real radii. The exact primary formulas were
checked in NIST DLMF version 1.2.8 (2026-09-15): 10.49.17--18,
10.50.1, 10.53.1, 10.60.1--2 and 10.60.7. Their mathematical content
and normalization are stated where used. No withdrawn uniqueness paper
or unprovided scattering column is used.

## 1. Whole-shell Green relation, including every resonance

Extend e by zero to R^3 and call it e_0. The zero Dirichlet trace makes
e_0 an H^1 function. For a smooth compactly supported test phi, integrating
twice over the full shell gives

    <L e_0,phi>
       =integral_Gamma_minus q_e phi-integral_Gamma_plus r_e phi.
                                                               (1.1)

The trace of e, rather than an assumed interior inverse, removes all
double-layer terms. Since L Phi_k=-delta,
S_plus r_e-S_minus q_e has the same distributional source as e_0.
Their difference is an entire outgoing homogeneous Helmholtz solution,
hence zero. One direct uniqueness check expands it both regularly and
outgoingly about a point; the nonzero j_l,h_l Wronskian forces both
coefficients to vanish degree by degree. Thus

    e=S_plus r_e-S_minus q_e                  in Omega,
    S_plus r_e=S_minus q_e                    in D_minus and G_plus.
                                                               (1.2)

The continuous layer traces and both one-sided derivatives retain the
complete value and conormal transfer:

    gamma_plus S_plus r_e = gamma_plus S_minus q_e,
    gamma_minus S_plus r_e = gamma_minus S_minus q_e,
    r_e=partial_nu_plus^in S_plus r_e-partial_nu_plus S_minus q_e,
    q_e=partial_nu_minus S_plus r_e-partial_nu_minus^out S_minus q_e.
                                                               (1.3)

Here in/out refer to the material bounded by the specified wall.
The free single-layer jump is partial_nu^out S sigma minus
partial_nu^in S sigma=-sigma, with the convention L Phi_k=-delta.
Equations (1.1)--(1.3) never invert either interior single-layer trace.

For clarity, the physical endpoint is also checked without deleting an
interior eigenmode. Extend a single-obstacle actual total field U_j by
zero into its material. Its distributional equation is
L U_j^0=q_j delta_Gamma_j. Therefore p-U_j^0 and S_j q_j have the
same source and their difference is entire outgoing. Hence

    U_j=p-S_j q_j in G_j,       S_j q_j=p throughout D_j.         (1.4)

If the original pair has equal far fields, fact ccec61f8b1a236b2 gives
e=U_minus|Omega and the actual q_e,r_e. Consequently g_e=p on all D_plus.
Conversely, if e in E satisfies g_e=p on all D_plus, then

    W_minus=p-S_minus q_e in G_minus,
    W_plus =p-S_plus r_e  in G_plus                              (1.5)

have the entire original zero-wall traces, the fixed incident part p,
and outgoing differences from p. Equation (1.2) makes W_minus=e in
Omega and the two fields equal in G_plus. Exterior Dirichlet uniqueness
identifies them as the two actual fields. This is the known equivalent
endpoint, not a new restriction on the original pair.

## 2. Exact regular and outgoing spherical coefficients

Choose a in D_minus. Set rho_j=min_{y in Gamma_j}|y-a|>0 and
R_j=max_{y in Gamma_j}|y-a|. Choose a real orthonormal spherical harmonic
basis Y_lm on S^2, -l<=m<=l. All coefficient inner products on a sphere
use its unit-sphere parameter and dS_theta, not R^2 dS_theta.
Here j_l and y_l solve t^2 f''+2t f'+[t^2-l(l+1)]f=0, with
j_l(t)~t^l/(2l+1)!! and y_l(t)~-(2l-1)!!t^(-l-1) at zero;
h_l=h_l^(1)=j_l+i y_l is outgoing. In particular
j_0(t)=sin(t)/t and h_0(t)=-i exp(it)/t.
For y!=a write eta_y=(y-a)/|y-a|. Put

    J_lm(y)=j_l(k|y-a|)Y_lm(eta_y),
    H_lm(y)=h_l^(1)(k|y-a|)Y_lm(eta_y),
    A_lm^j(e)=ik integral_Gamma_j H_lm sigma_j,
    B_lm^j(e)=ik integral_Gamma_j J_lm sigma_j,
    sigma_minus=q_e, sigma_plus=r_e.                            (2.1)

The exact fundamental-solution expansion is

    Phi_k(x-y)=ik sum_(l=0)^infinity sum_(m=-l)^l
       j_l(k min(|x-a|,|y-a|)) h_l(k max(|x-a|,|y-a|))
       Y_lm(eta_x)Y_lm(eta_y),                                  (2.2)

when the two radii differ. The constant ik can be checked directly:
the radial derivative jump of j_l(k r_<)h_l(k r_>) at r=|y-a|
is k[j_l h_l'-j_l' h_l]=i/(k r^2). Multiplication by ik gives
-1/r^2, the coefficient of -delta. The regular condition at the center
and the outgoing condition at infinity then identify this Green kernel.
The angular addition identity is

    sum_m Y_lm(theta)Y_lm(eta)=(2l+1)P_l(theta.eta)/(4pi).        (2.3)

It follows either by the rotation-invariant reproducing kernel of the
degree-l harmonic space, whose diagonal has integral 2l+1, or from the
Legendre addition formula. This also fixes all-m normalization.
DLMF 10.60.1--2 is the same radial addition identity in Legendre form.

On each compact subball |x-a|<rho_j, (2.2) and every fixed derivative
converge uniformly under the wall integral. Likewise they converge on
compact sets |x-a|>R_j. The large-degree radial factors are a geometric
ratio of these separated radii, times a polynomial in l for a fixed
derivative; hence these exchanges do not truncate any angular tail.
Thus

    S_j sigma_j(a+t theta)
      =sum_lm A_lm^j j_l(kt)Y_lm(theta),           0<=t<rho_j,
      =sum_lm B_lm^j h_l(kt)Y_lm(theta),           t>R_j.          (2.4)

Equality in the two regions of (1.2) gives, separately for every l,m,

    A_lm^plus=A_lm^minus=:A_lm,
    B_lm^plus=B_lm^minus=:B_lm.                                 (2.5)

To obtain the regular equality one can choose any sufficiently small
positive t at which j_l(kt)!=0 for that l. There is no division by
j_l at a prescribed possibly resonant observation radius.
For the outgoing equality h_l(kt) has no positive real zero, because
its real and imaginary parts have nonzero Wronskian.

## 3. The same-e adjoint transfer and its resonant sector

Let G_minus(x,y) be the full outgoing Dirichlet Green function of G_minus,
L_x G_minus=-delta_y, and
P(x,y)=partial_nu_y G_minus(x,y) for y in Gamma_minus.
Fact ccec61f8b1a236b2 provides its symmetry, complete outgoing boundary
representation, and smooth separated-wall kernel.

Extend e by zero from Omega into G_plus, now as a function on G_minus.
Its source in G_minus is -r_e delta_Gamma_plus and its inner trace is
zero. Outgoing uniqueness therefore gives

    e(x)1_Omega(x)=integral_Gamma_plus G_minus(x,z)r_e(z)dS_z,
    q_e(y)=integral_Gamma_plus P(z,y)r_e(z)dS_z.                 (3.1)

This is a smooth transfer T:r_e -> q_e on the actual correlated data.
For every H_lm, the singular center a lies in the material D_minus,
so H_lm is homogeneous and outgoing throughout G_minus. The complete
Dirichlet representation, with no inner real-frequency inverse, gives

    integral_Gamma_minus H_lm(y)P(x,y)dS_y=H_lm(x), x in G_minus.
                                                               (3.2)

Substitution of (3.1) into A_lm^minus and Fubini now gives exactly

    A_lm^minus=ik integral_Gamma_plus r_e(x)H_lm(x)dS_x
              =A_lm^plus.                                      (3.3)

Equation (3.2) is the full correlated interference, not an estimate of
one Hankel term. Although T has a smooth separated kernel, its transpose
on this rapidly growing family returns the SAME outgoing multipole.

For comparison, let w_lm be the mathematical outgoing solution with
inner trace J_lm. It is only a test solution, not an added physical
illumination or an observed incident column. The same boundary formula
gives T^t J_lm=w_lm|Gamma_plus. Since (2.5) also holds in the regular
moment channel,

    integral_Gamma_plus r_e(J_lm-w_lm)=0.                        (3.4)

This is an annihilation identity already supplied by the shell; it
does not state that J_lm=w_lm or suppress the regular incident mode.

There is an exact resonant warning against an inverse based only on B.
Define B(e) to be the full outgoing coefficient sequence in (2.5), and
let

    V_0={phi in H_0^1(D_plus;C): Lphi=0 in D_plus,
                                      phi|Gamma_minus=0}.       (3.5)

Restriction to Omega gives a bijection V_0 -> ker(B:E->sequences).
Indeed if B(e)=0, S_minus q_e is zero outside a large sphere and then
on the connected G_minus. Likewise S_plus r_e=0 in G_plus. Continuity
gives zero traces on the respective complete walls. The function
phi=S_plus r_e in D_plus is a full outer Dirichlet eigenfunction,
equals e in Omega, and has zero trace on Gamma_minus because it equals
S_minus q_e in D_minus. This proves one direction. Conversely, for
phi in V_0, Green representation in the full D_plus and D_minus gives
S_plus partial_nu_plus phi=phi in D_plus and zero in G_plus, and
S_minus partial_nu_minus phi=phi in D_minus and zero in G_minus.
Their shell difference is phi|Omega and both outgoing sequences vanish.
Restriction is injective by analytic continuation on connected D_plus.
No claim that V_0 is nonzero for a particular original pair is needed.
It has not been deleted in any calculation.

Thus even a finite-dimensional estimate from outgoing data alone would
first have to specify this kernel. A hypothetical actual plane has
B(e)!=0 by (1.4) and |p|=1 on its wall, but that observation does not
provide an incident-tail estimate on the whole E.

## 4. The incident normalization and the actual failed estimate

Let E_ent consist here of those e for which g_e has an entire Helmholtz
continuation f_e; imposing tempered growth further selects the usual
angular-distribution incident class. No entire continuation is asserted
for arbitrary e in E. The regular coefficients of f_e are precisely A_lm.
The Rayleigh formula, DLMF 10.60.7 in the normalization (2.3), gives

    p(a+t theta)=4pi exp(ik d.a)
                    sum_lm i^l j_l(kt)Y_lm(d)Y_lm(theta).

Therefore the prescribed plane requires

    A_lm=4pi i^l exp(ik d.a)Y_lm(d),
    N_l(e):=(2l+1)^(-1)sum_m|A_lm|^2=4pi.                       (4.1)

If f_e=integral_S2 exp(ik theta.x)alpha_e(theta)dS_theta in the
distributional sense, its angular coefficients centered at a are
A_lm/(4pi i^l). A sufficient restriction for this fixed plane would be
N_l(e)->0. An L^2 incident density would imply this, but no such input
regularity is assumed.

Choose R enclosing closure(D_plus). For e in E_ent define
U_e=f_e-S_minus q_e in G_minus. On S_R about a set

    u_lm=integral_S2 U_e(a+R theta)Y_lm(theta)dS_theta,
    t_lm=integral_S2 partial_R U_e(a+R theta)Y_lm(theta)dS_theta,
    beta_lm=t_lm-[k h_l'(kR)/h_l(kR)]u_lm.                     (4.2)

Equation (2.4) gives u_lm=A_lm j_l(kR)-B_lm h_l(kR) and its full
radial derivative. Since j_l h_l'-j_l' h_l=i/(kR)^2,

    beta_lm=-i A_lm/[kR^2 h_l(kR)],
    N_l(e)=[k^2 R^4 |h_l(kR)|^2/(2l+1)]sum_m|beta_lm|^2.       (4.3)

This formula retains the entire outgoing correction; it cancels it
exactly in beta, then restores the necessary incoming normalization.
There is no stable inverse on arbitrary smooth beta implicit in (4.3).

The strongest direct absolute-value bound from (3.3) and (2.3) is

    N_l(e) <= (k^2/(4pi))
                [integral_Gamma_plus |r_e(y)| |h_l(k|y-a|)|dS_y]^2
            <= (k^2/(4pi))||r_e||_1^2
                       sup_Gamma_plus |h_l(k|y-a|)|^2.          (4.4)

It includes the sum over all m by the norm of the degree-l vector,
rather than estimating one component and silently losing multiplicity.
The wall gap gives rho_plus>rho_minus: the delta-neighborhood of the
compact inner material is contained in D_plus for a positive delta.
Consequently this bound has a better geometric radius than its inner
version, but its large-l size still has the factor

    [(2l-1)!!/(k rho_plus)^(l+1)]^2.                            (4.5)

For precision, the exact positive formula in DLMF 10.49.17--18 is

    |h_l(t)|^2=sum_(s=0)^l
       [(2s)!(l+s)!/(2^(2s)(s!)^2(l-s)!)]t^(-2s-2), t>0.       (4.6)

Its final term is [(2l-1)!!]^2 t^(-2l-2). An explicit uniform upper
bound on any fixed compact positive t-interval follows from

    h_l(t)=-i(2l-1)!! t^(-l-1) exp(it) C_l(t),
    C_l(t)=sum_(j=0)^l (-it)^j/j!
                      product_(s=0)^(j-1) 2(l-s)/(2l-s).

This is the finite outgoing Hankel polynomial, equivalently checked
from h_0,h_1 and h_(l+1)=(2l+1)h_l/t-h_(l-1). Each product is in
[0,1], so |C_l(t)|<=exp(t). In (4.4) one may therefore use the full
upper bound exp(k R_plus)(2l-1)!!/(k rho_plus)^(l+1).
Thus no decaying sequence epsilon_l has been obtained in
the desired estimate

    k^2 R^4 |h_l(kR)|^2 sum_m|beta_lm|^2
                  <=(2l+1)epsilon_l ||e||^2, epsilon_l->0.      (4.7 OPEN)

The proposed implication from a smooth separated transfer to (4.7)
is not paid by (4.4). This is a failure of the estimate, not a lower
bound on the actual integrated A_lm, and not a refutation of (4.7)
under the full same-e hypotheses.

A minimal logical check already suffices to refute a one-wall
replacement: for ANY actual single obstacle, its smooth physical
density obeys S q=p throughout the material by (1.4). Its regular
coefficients therefore have (4.1), despite smoothness and the positive
distance of an interior observation ball from the wall. Such a check
does not supply correlated inner and outer eigenconormals and is not
a nonunique physical pair. No geometry or root search is involved.

## 5. Complex Green pairing: every sphere and plane term

For a complex vector zeta in C^3 let h_zeta(x)=exp(i zeta.x), and use
the bilinear square zeta.zeta. Define entire functions of zeta

    M_plus(zeta)=integral_Gamma_plus r_e h_zeta,
    M_minus(zeta)=integral_Gamma_minus q_e h_zeta,
    E_e(zeta)=integral_Omega e h_zeta.

The full distribution equation (1.1), tested with h_zeta times a cutoff
equal to one near the shell, gives

    M_plus(zeta)-M_minus(zeta)
                         =(zeta.zeta-k^2)E_e(zeta).             (5.1)

On the complex characteristic quadric Q_k={zeta:zeta.zeta=k^2}, this
is the complete equality of both wall moments. Off Q_k the volume
defect is present; no resonant complement has been removed.

For an original matching pair let s be the common scattered field on
G_plus, and let S_R about a enclose both walls. For any f,h near S_R put

    W_R(f,h)=integral_S_R [h partial_R f-f partial_R h]dS.

Apply Green's identity on each actual truncated own exterior, using
the inner fluid normal -nu_j and the entire zero-wall trace of U_j:

    M_j(zeta)=W_R(U_j,h_zeta)
             =W_R(p,h_zeta)+W_R(s,h_zeta),  zeta in Q_k.        (5.2)

Both p and h_zeta solve Helmholtz on the whole enclosing ball. Thus

    W_R(p,h_zeta)=0,
    M_plus(zeta)=M_minus(zeta)=W_R(s,h_zeta).                    (5.3)

This evaluates the original p term; it does not discard it by an
outgoing assumption. The outgoing contribution is generally nonzero.
For real zeta=k eta it is -F(-eta) in FF4. For nonreal zeta the test
grows exponentially in some real spatial directions, so the pointwise
1/R decay of s does NOT allow W_R(s,h_zeta) to be sent to zero.
The finite-radius equality (5.3) already determines this contribution.

One can also keep every spherical term explicitly. Let
h_zeta(a+t theta)=sum_lm c_lm(zeta)j_l(kt)Y_lm(theta), where
c_lm(zeta)=4pi i^l exp(i zeta.a) P_lm(zeta/k), and P_lm is the
homogeneous harmonic polynomial whose sphere restriction is Y_lm.
This extension from real zeta is a polynomial identity on Q_k at each
degree. Since s=-sum_lm B_lm h_l(kt)Y_lm(theta) outside the enclosing
sphere, the same Wronskian as before gives

    W_R(s,h_zeta)=-(i/k) sum_lm B_lm c_lm(zeta).                 (5.4)

For each fixed zeta this series is absolutely convergent. The j_l
moment in B_lm decays factorially at fixed source radius, while the
solid harmonic evaluated at zeta/k grows at most exponentially in l.
Equivalently, use the smooth Cauchy data on the fixed sphere in (5.2)
to justify Parseval. Equation (5.4) probes B, not the factorially
renormalized A. This is the exact channel defect in the homogeneous
complex-Green attempt.

## 6. The source-gap estimate and its insufficient consumer

Choose real orthonormal b,c and put
zeta_tau=sqrt(tau^2+k^2)b+i tau c, tau>0. It lies in Q_k.
For a compact set K put H_K(v)=sup_{x in K}v.x. Equations (5.1)--(5.3)
give the valid complete two-wall restriction

    |M_plus(zeta_tau)|<=||q_e||_1 exp(tau H_closure(D_minus)(-c)).
                                                               (6.1)

Since closure(D_minus) is a positive distance inside D_plus, there is
delta>0 such that
H_closure(D_plus)(v)>=H_closure(D_minus)(v)+delta for every unit v.
This follows by adding a delta-ball to the compact inner material.
Consequently

    exp(-tau H_closure(D_plus)(-c))|M_plus(zeta_tau)|
                         <=||q_e||_1 exp(-delta tau).          (6.2)

This is a genuine necessary estimate, but it is the same-direction
upper bound furnished by moment equality. A contradiction would need
an independent lower exponential rate above H_closure(D_minus)(-c),
or another noncancellation statement for the SAME full r_e. Neither
the support of r_e nor its nonconstant physical phase gives that lower
bound. Section 7 tests that exact proposed consumer, with all degrees.

## 7. Minimal actual-source check of a support-based lower bound

This section tests ONLY the assertion that a full-support smooth
physical wall density for a unit plane forces the characteristic
Laplace moments to grow at its wall's support height. It is one
single-obstacle calculation, not a matching pair, and is not a
radius, root, donor, or material-construction search.

Take an arbitrary fixed ball D=B_a(0), a>0, with the SAME k,d and unit
p. The symbol a in this section is a radius and the center is zero;
the arbitrary-center formulas above are used with center zero. Write
t=ka and h_l=h_l^(1). Its actual outgoing field will be

    s(x)=-4pi sum_lm i^l [j_l(t)/h_l(t)]
                         h_l(k|x|)Y_lm(d)Y_lm(x/|x|).          (7.1)

There is no exceptional t: (4.6) implies h_l(t)!=0. Define a density
by the exact coefficients

    q_lm=-4pi i^(l+1)Y_lm(d)/[k a^2 h_l(t)].                   (7.2)

The h_l lower bound below makes these density coefficients decay faster
than any geometric rate, including every fixed polynomial weight in l.
They therefore define a smooth density. Its single layer inside the
ball has coefficient ik a^2 h_l(t)q_lm=4pi i^l Y_lm(d), exactly the
coefficient of p. Hence S q=p throughout the ball. Continuity makes
U=p-S q zero on the entire wall, and the compact single layer is outgoing
outside. Exterior uniqueness identifies this as the actual field and
gives (7.1). Its normal derivative is q because
partial_nu^in S q-partial_nu^out S q=q and S q=p inside. Equivalently,
differentiating (7.1) at the wall and using the Wronskian gives (7.2).
All incident degrees and any vanishing j_l(t) remain included.
The density has full support:
vanishing on an open patch, together with U=0, would give zero Cauchy
data and then U=0 in the exterior, contradicting its unit plane.

For zeta in Q_k put M(zeta)=integral_{|y|=a}q(y)exp(i zeta.y)dS_y.
Using (7.2) and the complete Rayleigh expansion gives

    M(zeta)=-(4pi i/k) sum_(l=0)^infinity
           (2l+1)[j_l(t)/h_l(t)] P_l(-d.zeta/k).                (7.3)

This is also the analytic extension of -F(-zeta/k). The following
all-degree estimates prove absolute convergence and its growth.
The exact series from DLMF 10.53.1 is

    j_l(t)=t^l sum_(n=0)^infinity
                     (-t^2/2)^n/[n!(2l+2n+1)!!].

Since (2l+2n+1)!!/(2l+1)!! >= (2l+3)^n,

    |j_l(t)| <= [t^l/(2l+1)!!] exp(t^2/[2(2l+3)]).

The last positive term of (4.6) gives
|h_l(t)| >= (2l-1)!! t^(-l-1). With (-1)!!=1 this holds also at l=0.
As (2l-1)!!>=l! and (2l+1)!!=(2l+1)(2l-1)!!,

    (2l+1)|j_l(t)/h_l(t)|
                          <=exp(t^2/6)t^(2l+1)/(l!)^2.         (7.4)

The Legendre recurrence, starting from P_0=1 and P_1=z, gives
|P_l(z)|<=(1+2|z|)^l. To check the induction, set R=1+2|z|>=1;
the next bound is 2|z|R^l+R^(l-1)<=R^(l+1).
Finally, for X>=0,
sum_l X^l/(l!)^2<=exp(2sqrt(X)), since (2l)!/(l!)^2<=4^l.
Combining these inequalities yields the explicit complete-tail bound

    |M(zeta)| <= 4pi a exp(t^2/6)
                  exp(2t sqrt(1+2|d.zeta|/k)), zeta in Q_k.     (7.5)

Along EVERY zeta_tau above, |zeta_tau|=sqrt(2tau^2+k^2), so

    limsup_(tau->infinity) tau^(-1)log|M(zeta_tau)| <=0.         (7.6)

Meanwhile H_closure(B_a)(-c)=a>0. Thus an actual smooth full-support
unit-plane conormal need not have positive characteristic exponential
type equal to its wall height. Its incoming coefficient block is still
exactly (4.1), since S q=p inside the ball. This refutes the proposed
one-wall support-height or source-smoothness consumer of (6.2), with
no finite angular truncation and no numerical evidence.

The check does NOT satisfy the additional correlated two-wall
eigenfunction hypothesis. It therefore neither refutes a genuine
same-e noncancellation theorem nor constructs a physical counterpair.
It demonstrates why (6.2) cannot be converted into the desired conflict
using only the outer source's actual-plane status and support.

## 8. Inhomogeneous complex test retaining an explicit plane term

The homogeneous pairing removed the incident plane. To retain a volume
term, fix zeta in Q_k and v in C^3 with v.zeta!=0, and define the
mathematical test

    H_(zeta,v)(x)=[(v.x)/(2i v.zeta)]exp(i zeta.x).

Direct differentiation gives L H_(zeta,v)=h_zeta. Applying Green's
formula on the full shell, with e=0 on both walls, gives

    integral_Gamma_plus r_e H_(zeta,v)
      -integral_Gamma_minus q_e H_(zeta,v)=-integral_Omega e h_zeta.
                                                               (8.1)

For the actual original pair insert e=p-S_minus q_e from (1.4).
Define the complete source kernel and known plane integral

    K_zeta(y)=integral_Omega Phi_k(x-y)exp(i zeta.x)dx,
    P_Omega(zeta)=integral_Omega exp(i(kd+zeta).x)dx.

The locally integrable 1/|x-y| singularity permits Fubini with the
smooth compact wall density and bounded domain. Thus (8.1) becomes

    integral_Gamma_plus r_e H_(zeta,v)
      -integral_Gamma_minus q_e H_(zeta,v)
       =-P_Omega(zeta)+integral_Gamma_minus q_e(y)K_zeta(y)dS_y.
                                                               (8.2)

No conormal correction or complementary spectrum has been omitted.
This is also the normal derivative of (5.1) at Q_k, not a new free
moment equality: differentiation gives

    integral_Gamma_plus (v.x)r_e h_zeta
      -integral_Gamma_minus (v.x)q_e h_zeta
                       =-2i(v.zeta)E_e(zeta).                  (8.3)

For the especially explicit choice zeta=-kd and v=d, put
H(x)=-(d.x)conjugate(p(x))/(2ik), so LH=conjugate(p).
Then P_Omega(-kd)=|Omega| and

    integral_Gamma_minus q_e K_(-kd)
       -[integral_Gamma_plus r_e H-integral_Gamma_minus q_e H]
                         =|Omega|>0.                           (8.4)

To use (8.4) as a contradiction one would need an independent upper
bound on the real part of its LEFT side which is strictly less than
|Omega| (a nonpositive bound would suffice). The calculation gives
equality, not that upper bound. In particular q_e K and both wall
moments are complex bilinear pairings, not nonnegative energies.

For completeness, on an enclosing sphere the same inhomogeneous test
retains all outgoing terms. Write X_j=B_R(a) minus closure(D_j).
Green's identity on each full actual X_j gives

    integral_Gamma_j q_j H
       =W_R(U_j,H)+integral_X_j U_j h_zeta
       =-integral_D_j p h_zeta
                       +W_R(s_j,H)+integral_X_j s_j h_zeta.    (8.5)

The last line uses W_R(p,H)=-integral_B_R p h_zeta, because Lp=0
and LH=h_zeta. Thus neither p nor the sphere term is zero here.
Subtracting the two versions under the original equality makes the
common outer Wronskians cancel, and X_minus minus X_plus is exactly
Omega. The result is (8.2). Sending either sphere term to zero before
this subtraction would change the identity.

There is a precise limitation on extending this calculation merely by
adding polynomial factors to h_zeta. For every polynomial P in x,
P(x)h_zeta(x)=P((1/i)partial_zeta)h_zeta(x). Since both walls and the
shell are compact, these finite derivatives commute with all integrals
in (5.1). Thus every Green identity obtained with a polynomial times
this exponential is exactly the corresponding derivative of (5.1),
including the derivatives of its factor zeta.zeta-k^2. At first order
that extra derivative is the volume term in (8.3); at higher orders
the lower derivatives of E_e also remain. Purely adding such linear
tests cannot supply the missing inequality. A new estimate or sign
on the same correlated source would still be required.

## 9. Result of the direct proof screen

First implementation: complete Green, value/conormal, regular/outgoing
and adjoint transfers are written in (1.2)--(3.4). The true incoming
consumer is (4.3); the attempted bound (4.4) does not prove (4.7).
The complete outgoing kernel (3.5) remains present. This is not an
arbitrary-input inverse argument.

Second implementation: complex homogeneous testing gives (5.1)--(5.4)
and the valid support-gap upper estimate (6.2). It gives no independent
source restriction on A. The complete actual-source check (7.1)--(7.6)
rules out using outer support alone to manufacture a lower bound.
The inhomogeneous test keeps the original p explicitly in (8.2)--(8.5),
but leaves the signed complete-source quantity (8.4), with no opposite
bound obtained.

The exact three-line chain is therefore

    original matching pair
       -> full same-e transfer, N_l=4pi, and (8.4)
       -> [OPEN: decay in (4.7), or independent opposite bound in (8.4)]
       -> conflict with the fixed unit plane.

The two possible middle arrows are proposed sufficient consumers,
not assumptions of the original problem and not assertions that they
hold. All new calculations in this file remain AUTHOR_UNVERIFIED.
No fact_submit was authorized or made. No original pair has been
excluded. General N, X, CB and SC remain OPEN.
