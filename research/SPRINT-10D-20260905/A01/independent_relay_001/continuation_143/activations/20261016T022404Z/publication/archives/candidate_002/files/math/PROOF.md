# C143 — actual Green-source return and a nonzero quartic wall defect

The exact frozen packet 001 received an independent correct response for
T_return_Q1 only; see ACCEPTANCE_PACKET_001.json. RH_MODE=RETHLAS_ONLY,
HISTORY_VISIBILITY=V2_FULL_HISTORY within the supplied workspace. The original
T_Q1 is not proved here. This proof concerns exactly T_return_Q1 in STATEMENT.md.
The separate original-branch central-class proof is PROOF_PACKET_002.md;
that packet is frozen but not yet independently accepted.

## 1. Notation, physical foundation and real-source norm

Let Omega={y in R^3:P(y)<0}, Gamma=partial Omega, and G=R^3\closure(Omega).
Dots in complex space are bilinear; ||.|| is Hermitian. Normalize exactly by

    y=O^T(x-c)/a, kappa=ka, delta=O^T d,
    u(y)=exp(-ik d.c)U_K(c+a O y), p=exp(i kappa delta.y), s=u-p.

Then (Delta+kappa^2)u=0 on G, u has zero whole Dirichlet trace, and s is the
one actual outgoing scattered field. The normal nu points from Omega into G.
Set gamma=partial_nu u and t=partial_nu s=gamma-partial_nu p.

The exact imported fixed-obstacle foundation is the following. For a fixed
bounded smooth obstacle with connected exterior and fixed real kappa>0,
the outgoing exterior Dirichlet problem is uniquely solvable for any
H^(1/2) datum; its solution is bounded in H^1 on a fixed enclosing annulus,
and its outward-from-material Neumann trace is bounded in H^(-1/2). Smooth
data give smooth traces. The actual solution has outgoing asymptotics with
derivatives, and zero full far field forces an outgoing solution to vanish
on its connected exterior. There is no interior nonresonance assumption.

Source: paper_id=local-C048, theorem_id=Appendix F section 2,
arXiv_id=not applicable; data/c143.refs/C048_P.md, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, SHA-256
869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.
Its full carrying Appendix F was read. It proves the fixed annular inverse
using the complete outgoing spherical DtN, a coercive compact perturbation,
and positive imaginary flux in every harmonic. Smoothness is obtained by
boundary difference quotients and the equation. It supplies smooth, not
analytic, boundary regularity; no stronger assertion is imported.

Here P has Hessian diag(2+12y_i^2)>0, and on P=0,
y.grad P=2|y|^2+4sum y_i^4>0. Each real ray has exactly one positive root.
Thus Omega is bounded, strictly convex, has connected real analytic smooth
boundary and connected exterior. Every source v satisfies rho<=|v|<1,
where rho^2+rho^4=1, rho=sqrt(2/(1+sqrt(5))). These facts verify every
geometric hypothesis of the imported physical foundation.

Choose compatible Sobolev norms with ||f||H^(1/2)<=||f||H1 and
||g||H^(-1/2)<=||g||L2. Let C_nu be the fixed outgoing DtN norm. Then

    N=||gamma||H^(-1/2)
       <=sqrt(area(Gamma))[kappa+C_nu sqrt(1+kappa^2)].       (1.1)

Indeed gamma=partial_nu p-Lambda_out p, |partial_nu p|<=kappa, and
||p||H1<=sqrt(area(Gamma))sqrt(1+kappa^2). The fixed real inverse explicitly
pays C_nu: with annular form bound C_b, a collar lift bound C_E, and
||B^(-1)||<=1/beta from C048, one may take
C_nu=C_b C_E^2(1+C_b/beta). These are inputs of this SAME real positive
problem, not norms of an unknown complex continuation. No uniform estimate
as kappa varies is asserted. If desired, the purely geometric bound
area(Gamma)<=12pi/rho follows from y.nu>=|y|/3>=rho/3 and
integral_Gamma y.nu=3 volume(Omega)<=4pi.

## 2. Both Green terms and the legitimate single-layer reduction

Define Phi_+(y-v)=exp(i kappa r)/(4pi r), r=|y-v| for real distinct points,
and D_+f=integral_Gamma f partial_nu_v Phi_+ dS_v,
S_+g=<g,Phi_+>_Gamma. The pairing used for holomorphic kernels is complex
bilinear. Its dual norm is the same as the usual sesquilinear one.

Apply Green's second identity to s on a large exterior annulus punctured at
y. Since (Delta+kappa^2)Phi_+=-delta_y, the puncture contributes -s(y).
The annulus normal on Gamma is -nu. On the outer sphere, the outgoing
leading terms of s partial_r Phi_+-Phi_+ partial_r s cancel, leaving an
integral tending to zero. The actual differentiated asymptotics in section 1
justify this. Therefore, with BOTH physical source terms retained,

    s=D_+(-p)-S_+t=-D_+p-S_+gamma+S_+(partial_nu p).       (2.1)

For the entire plane, bounded-domain Green's identity on Omega gives

    D_+p-S_+(partial_nu p)=0 on G,
    D_+p-S_+(partial_nu p)=-p on Omega.                   (2.2)

The signs follow from the same convention (Delta+kappa^2)Phi=-delta.
Combining (2.1) with ONLY the exterior line of (2.2) yields

    s=-S_+gamma, u=p-S_+gamma on G.                     (2.3)

The exterior source representation of s has value zero at an interior
evaluation point: apply exterior Green without a puncture. Equations
(2.1)-(2.2) then also give S_+gamma=p inside Omega. This is a piecewise
real-source identity, not analytic continuation of (2.3) through the wall.
It records the compensation that an interior use of the formula would
otherwise miss. No trace has been discarded.

Let Phi_-=exp(-i kappa r)/(4pi r) and define S_-,D_- correspondingly. It too
has fundamental-solution sign -delta, so the two bounded-domain identities
(2.2) hold with all plus subscripts changed to minus. No outgoing identity
for an incoming field is being assumed.

## 3. Explicit full-germ continuation, quantitative radius and norm

Take the path L specified in STATEMENT.md. On its first half,

    q_v(y)=(y-v).(y-v)
          =16exp(2i theta)-8exp(i theta)v1+|v|^2,
    |q_v(y)|>=16-8-1=7.                                 (3.1)

On the second, real, half q_v(y)=|y-v|^2>=9. Throughout ||y||=4.
For any complex h with ||h||<=1/8,

    |q_v(y+h)-q_v(y)|<=2(4+1)/8+1/64=81/64,
    |q_v(y+h)|>=367/64.                                 (3.2)

Each full complex Euclidean ball B_C(y,1/8) therefore has a holomorphic
square root of q_v, selected by continuation from the preceding ball. Its
dependence on the real source is smooth; the nonvanishing bound is uniform.
For an explicit finite chain use 256 equal theta steps on each half. The
distance between consecutive centers is at most 4pi/256<1/16. There are
512 pieces and overlapping balls of radius 1/8. The last ball has the same
projection as the first but retains its continued sheet label. Thus this
construction is a chain of full germs; it is not a claim of a single-valued
function on the projected union of the balls.

Put m=sqrt(367)/8 and M=41/8. On these balls the continued root r_v has

    m<=|r_v|<=M,
    |Phi_+|<=C0=exp(kappa M)/(4pi m),
    ||grad_v Phi_+||<=C0(kappa+1/m)M/m.                  (3.3)

Here grad_v r_v=(v-y)/r_v and ||v-y||<=M. Any branch obeys these estimates.
The intrinsic source H1 norm is bounded by the area times the displayed
C1 bounds, so the H^(1/2) kernel norm is at most

    C_L=sqrt(area(Gamma)) C0
                         sqrt(1+[(kappa+1/m)M/m]^2).    (3.4)

Consequently the ACTUAL source pairing satisfies |S gamma|<=N C_L and the
full field satisfies |u|<=exp(33kappa/8)+N C_L on every sheeted ball.
Cauchy estimates on a polydisk of radius 1/(16sqrt(3)) give, at its center,

    |partial^alpha u|<=alpha! (16sqrt(3))^|alpha|
                                     [exp(33kappa/8)+N C_L]. (3.5)

Local uniform C1 source bounds justify differentiation and holomorphy of
the H^(-1/2)-H^(1/2) pairing. Thus (3.2)-(3.5) pay both a nonzero full
transverse radius and its norm from real geometry and the real problem.
The source remains the ENTIRE real Gamma with its actual density. There
are no complex source deformations, smooth cutoffs used as analytic data,
deleted incidences, source truncations or suppressed modes in this step.

## 4. Exact return and nontriviality

For each source v, scale v continuously to zero while keeping L fixed.
The estimates (3.1) and the real-half bound stay valid during this homotopy.
At v=0, q_v winds once about zero on the complex half and is the constant
16 on the real half. Hence q_v has winding number one for EVERY source.
Its square root changes sign. In particular the return is globally
r_v -> -r_v on Gamma, and

    Phi_+(r_v) -> Phi_+(-r_v)=-Phi_-(r_v).               (4.1)

The source derivative in D_+ has the same transformation, since (4.1) is an
identity of smooth source-dependent kernels. Continuing the unsimplified
two-trace formula (2.1) gives

    s^L=D_-p+S_-(gamma-partial_nu p)=S_-gamma,
    u^L=p+S_-gamma                                     (4.2)

near the base point, where the second equality uses the EXTERIOR incoming
version of (2.2). This checks all signs and the double-layer compensation.
Both sides of (4.2) extend analytically on connected real G, so they agree
there by unique continuation. The continued field need not satisfy the
original outgoing radiation condition; it is a different analytic germ.

The return is nontrivial. If u^L=u near the base point, then by connected
continuation s=-S_+gamma=S_-gamma on G. Thus s satisfies both outgoing and
incoming radiation conditions. In the outgoing expansion the incoming
condition forces the full far-field coefficient to vanish. Rellich then
gives s=0, contradicting u=p with zero boundary trace, since |p|=1 on Gamma.
A second traversal reverses the square root again and returns the original
germ. This calculates this particular involution only; no assertion that
all possible source-cycle returns form a two-element group is made.

## 5. The entire return defect and its far-field formula

The difference of the two kernels is the following entire function of q:

    J_kappa(q)=i/(2pi) sum_(n=0)^infinity
                           (-1)^n kappa^(2n+1) q^n/(2n+1)!.

For a chosen root r it equals i sin(kappa r)/(2pi r), independently of the
root sign. The apparent singularity at r=0 is removable. Let

    H_gamma(y)=<gamma,J_kappa((y-v).(y-v))>_Gamma,
    E(y)=2p(y)-H_gamma(y).                              (5.1)

The power series and all fixed source derivatives converge uniformly on
compact target sets. Therefore H_gamma is entire in THREE independent
complex variables. Moreover Delta_y q^n=2n(2n+1)q^(n-1), so termwise
differentiation proves (Delta+kappa^2)H_gamma=0. In the real exterior it is
(S_+-S_-)gamma. Equations (2.3) and (4.2) give

    u^L=E-u.                                           (5.2)

Define full reflections in local conjugate charts by
u^sharp(y)=conjugate(u(conjugate(y))), and E^sharp analogously. This is
done before restriction to a curve. Since kappa,delta are real,
p^sharp=exp(-i kappa delta.y) and H_gamma^sharp=-H_bar(gamma).
The same root reversal in the reflected kernels yields
(u^sharp)^L=E^sharp-u^sharp. It does not constitute a second physical
illumination.

The full far-field convention in this proof is
s(r theta)=exp(i kappa r)F(theta)/r+O(r^-2). The actual source representation
then gives

    F(theta)=-(1/(4pi))<gamma,exp(-i kappa theta.v)>.

Integration over the real unit sphere gives
integral exp(i kappa theta.w)dtheta=4pi sin(kappa sqrt(w.w))/(kappa sqrt(w.w)).
For real w this follows by integrating exp(i kappa |w|t) over -1<=t<=1;
entire identity extends it to complex w. Substitution proves exactly

    E(y)=2p(y)+(i kappa/(2pi)) integral_S2
                                 F(theta)exp(i kappa theta.y)dtheta. (5.3)

For the standard physical far field measured about the original origin,

    F_norm(theta)=a^(-1)exp(ik(O theta-d).c)F_phys(O theta). (5.4)

This follows either from |c+a r O theta|=a r+(O theta).c+O(r^-1), or from
gamma_norm dS_y=a^(-1)exp(-ik d.c)gamma_phys dS_x in the source transform.
Consequently (5.3) becomes

    E_phys(x)=2exp(ik d.x)+(ik/(2pi)) integral_S2
                                F_phys(omega)exp(ik omega.x)domega. (5.5)

The initial journal omitted the observation translation phase in (5.4).
That error is preserved and corrected in journal/003_hostile_checks_and_erratum.md;
it is not used here. The original plane phase and unit coefficient are retained.

## 6. A paid two-sign bound on the quartic escape tail

For z>48 real, ||omega||<=2, omega.omega=1 and v in Gamma, put

    h^2=1-2omega.v/z+|v|^2/z^2, h near 1,
    psi=z(h-1)=(-2omega.v+|v|^2/z)/(h+1).

Then |h^2-1|<=193/2304<1/4, |h|>1/2, |h+1|>=1 and |psi|<5. This is one
common physical distance branch. The normalized plus and minus kernels are

    K_+=z exp(-i kappa z)Phi_+=exp(i kappa psi)/(4pi h),
    K_-=z exp(+i kappa z)Phi_-=exp(-i kappa psi)/(4pi h).

The exact source derivatives satisfy
grad_v h=(-omega/z+v/z^2)/h and grad_v psi=(-omega+v/z)/h. Hence
|grad_v psi|<5, |grad_v h|<5/z, and

    |K_+/-|<=exp(5kappa)/(2pi),
    |grad_v K_+/-|<=exp(5kappa)(5kappa+1)/(2pi).

Using the actual N from (1.1), set

    B=N sqrt(area(Gamma)) exp(5kappa)/(2pi)
                                      sqrt(1+(5kappa+1)^2). (6.1)

This gives |S_+/-gamma(z omega)|<=B/z, and therefore

    |H_gamma(z omega)|<=2B/z,
    |H_gamma^sharp(z omega)|<=2B/z.                     (6.2)

For the reflected bound, conjugate gamma has the same real source norm.
The real phase z makes |exp(+/-i kappa z)|=1. No growth assertion on all
angular Q at fixed z, and no estimate of a continued A0, is used.

## 7. Nonvanishing of the returned trace on every open quartic patch

Suppose E vanishes on a nonempty open real patch of Gamma. Its trace is
real analytic because E is entire and Gamma is analytic. Connectedness of
Gamma and overlapping real analytic charts then give E=0 on all of Gamma.
The full E^sharp also vanishes there.

At rho e1, P_1=2rho(1+2rho^2)>0. The holomorphic implicit theorem gives
y1=g(s,t), s=y2,t=y3, on a complex bidisk, with real coefficients. For real
s,t both E(g(s,t),s,t) and E^sharp(g(s,t),s,t) vanish. Apply the identity
theorem first in s at fixed real t and then in t to get vanishing on the
whole bidisk. This step uses TWO independent wall parameters.

Consider the exact curve

    Y(z)=z(1,Lambda(z),i Lambda(z)),
    Lambda(z)^4=f(z)=(1-z^2-z^4)/(2z^4).                (7.1)

Locally it is obtained by solving z^2+z^4(1+2lambda^4)=1 for z=zeta(lambda)
at (rho,0); the z derivative is 2rho+4rho^3!=0. For small lambda the point
zeta(lambda)(1,lambda,i lambda) lies in the just-established full complex
wall germ, so both entire fields vanish there. No inverse fourth root at
z=rho is asserted.

The zeros of f are +/-rho and +/-i eta, eta^2=(1+sqrt(5))/2; they are simple,
and its only pole is zero. Thus f is nonzero and holomorphic on Re z>rho,
which is simply connected. A holomorphic logarithm there gives the branch

    Lambda(z)=exp(i pi/4)(-f(z))^(1/4) for real z>rho.

It tends to zero at rho from the right, so it attaches to the preceding
germ. The compositions E(Y(z)), E^sharp(Y(z)) are holomorphic on Re z>rho
and vanish on a short real interval therein. Therefore they vanish on the
whole half-plane, in particular the entire positive ray. Only the ENTIRE
fields E,E^sharp are continued in this argument; no germ of u or A0 is
transported down (7.1).

On the positive ray, |Lambda|^4=1/2+1/(2z^2)-1/(2z^4), whose derivative is
(2-z^2)/z^5. Its maximum is 5/8 at sqrt(2), so
||omega||^2=1+2|Lambda|^2<=1+2sqrt(5/8)<4. The bounds (6.2) apply on the tail.
The two zero identities and (5.1) would then imply

    2p(Y(z))=H_gamma(Y(z)),
    2p^sharp(Y(z))=H_gamma^sharp(Y(z)),
    4=|H_gamma(Y(z))H_gamma^sharp(Y(z))|<=4B^2/z^2.

This is impossible for z>max(48,B). Thus E has no open zero patch on Gamma.
Its nonzero trace points form a relatively open dense subset. On the actual
wall the returned trace from (5.2) is E, since u=0. This proves the claimed
all-kappa failure of zero-wall preservation, without an interior spectral
exception and without a hypothetical product domain for u.

For calibration, direct substitution into P gives P(Y)=0,
sum Y_i^2=z^2, sum Y_i^4=1-z^2, sum Y_i^6=z^6, and
chi(Y)=4(4-3z^2+4z^6)=12+4(z^2+1)(2z^2-1)^2>=12 on this real parameter ray.
These target-point identities are not source characteristic conditions and
are not used as a continuation theorem. The global entire property in
section 5 is the actual payment in the present argument.

## 8. Exact implication for an arbitrary equal-data actual wall

Normalize any stipulated competitor D with the same a,c,O. Write u_D for
its actual total field and G_D for its own connected exterior. Equality of
complete complex far fields identifies u_D and u only outside a large ball
and then in the infinity-connected component of G intersect G_D. No
comparison in another fluid component is made.

The source argument of sections 2, 4 and 5 applies to D with its own actual
traces. Choose a common base R e1 with R>4 max(1,sup_{partial D}|v|) and use
the correspondingly scaled loop. The distance homotopy is still uniformly
nonzero and reverses every source root. Its return for D is E_D-u_D.
Formula (5.3), which uses only the common full far field, proves E_D=E as
entire functions. The returned common far germ therefore extends through
G_D as E-u_D. Since u_D is smooth up to its entire original wall, its return
has the full one-sided boundary trace

    (u_D)^L|partial D=E|partial D.                      (8.1)

This is a statement about D's ACTUAL wall, including portions hidden from
the common exterior. It is proved from D's own solution and the entire
observable E, not by comparing u_K to u_D in hidden fluid. It imposes no
analyticity, convexity, nesting or exceptional-set inclusion on D.

If a proposed continuation argument says that this return preserves the
complete zero wall, (8.1) requires E=0 on partial D. E is not identically
zero: on real infinity, each S_+/-gamma=O(1/|y|), hence E=2p+O(1/|y|).
An entire function vanishing identically inside nonempty D would vanish
everywhere, so E|D is nonzero. It would then be a nonzero H1_0(D) solution
of (Delta+kappa^2)E=0. Thus kappa^2 must be an interior Dirichlet eigenvalue.
This observation is conditional on RETURN PRESERVATION. It is not an
automatic necessary condition on every equal-far-field pair. The elementary
slab observation in the research journal is not principal progress and is
not part of the theorem submitted here.

## 9. Reproduction, limits and the remaining mathematical arrow

Replay (2.1)-(2.3) with both physical traces, the explicit 512-piece loop,
the homotopy in section 4, the entire kernel series, and the two independent
wall parameters in section 7. No floating scattering calculation or mode
truncation is present. Small exact integer checks in computation/ confirm
only the polynomial calibration, Leibniz coefficients and tube gap. The
original supplied Python script was copied before its unsuccessful launch;
the separate PowerShell exact check ran successfully. Neither computation
is an analytic proof or independent verification.

The generic root-reversal loop is not a newly discovered maximal continuation
domain. The quartic-specific state increment is its computed ACTUAL defect
E and the all-frequency proof that it cannot preserve any open quartic
wall patch, together with the complete competitor trace law (8.1). No
claim of global literature novelty is made. The old C142 product obstruction
is respected, not reopened. The present proof gives an explicit return
rather than inferring the location of a singularity from that obstruction.

The first unproved arrow remains: this return law -> exclusion of a distinct
complete zero wall of the ORIGINAL physical branch. Equal far fields do
not imply that walls must be fixed by L. Indeed the known quartic itself
is a counterexample to that proposed premise by section 7. Consequently
T_Q1 and general CB remain unresolved.

# theorem T_return_Q1

## statement

For the exact epsilon=1 quartic, arbitrary a>0,c,O, real k>0, real unit d,
and the original coefficient-one plane, the actual exterior field has the
explicit quantitative full-germ return, entire observable defect, all-frequency
nonpreservation of every open reference wall patch, and complete actual
equal-far-field competitor trace law stated in STATEMENT.md, with no added
restriction on those competitors. The ancillary spectral consequence is a
necessary condition for return preservation only. This is an intermediate
branch-return theorem, not T_Q1 or general CB uniqueness.

## proof

Sections 1-8 prove each assertion with the stated scope. Section 9 records
the exact remaining arrow and reproduction boundary. Independent review
of this author candidate is a separate, coordinator-owned gate.
