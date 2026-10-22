# P002 — spatial exponential conjugation on the actual two-wall field

CB2D-R017, activation CB2D-R017-20261021T073820Z-74452e8e. Original T0 2026-10-21 07:38:20 UTC; hard end 13:38:20 UTC. Second-stage deadline 09:20 UTC. RH_MODE=RETHLAS_ONLY. TERMINAL_DUAL_TRACK. Requested gpt-6-astra/ultra; backend weights UNKNOWN.

**CHECKPOINT. AUTHOR_RESEARCH, with no new independent acceptance.** This is one substantive spatial PDE attack and its concrete failure tests. No original pair is constructed or excluded universally. It is not a complete blueprint or a request for whole-problem verification.

## 1. Scope, exchange, and exact distinction from P001

The original fixed k>0, d in S1, and coefficient-one plane p(x)=exp(ik d.x) remain unchanged. Let D and Omega be arbitrary original legal smooth Jordan materials with cl(D) strictly inside Omega. Set

    A = Omega \ cl(D),   Gamma = boundary D,   Sigma = boundary Omega,
    L = Delta + k^2.

Material normals nu_D, nu_Omega point into their respective fluids. The outward normal of A is -nu_D on Gamma and +nu_Omega on Sigma. Actual total fields, actual sources and complete far fields are U_j=p+s_j, q_j=partial_nu_j U_j, F_j. Only s_j is outgoing. Sources are never independently assigned.

We test the hypothesis F_D=F_Omega. Rellich and continuation then identify U_D=U_Omega in G_Omega. The SAME actual field

    w = U_D|A

has zero trace on both entire walls, Lw=0, and material derivatives q_D and q_Omega. The real phases are independent: a vanishing nontrivial real combination would continue through G_D and cancel a nondecaying sine/cosine combination of the original plane by a decaying scattered part. Thus w is nonzero, as is every nontrivial real projection of its two phases.

If the COMPLETE real Dirichlet kernel of A has dimension two, its full basis represents (Re w,Im w) with a constant GL(2,R) matrix. Conversely the all-wall normal matching gives a weak Cauchy gluing and exterior forward uniqueness. This standard endpoint interface is reused, not proved anew or counted as an exclusion. The calculation below does not select two modes and in fact applies to any complete kernel multiplicity supporting an actual match. No zero of q, common normal zero, winding, spectral-index bound, convexity, star shape, or inner-wall analyticity is assumed.

The full carrying portions of the exchanged MAIN001, R001, C001 derivation and numerical-evidence files, R002_INTERFACE_CHECK, and the coordinator fixed-first-operator diagnostic were read. Their author status remains unchanged. In particular:

* P001's smooth interior zero-curve analyticity, including arbitrary critical zeros, duplicates R002. It is **reuse**, not a new R017 exclusion. It is not needed in this proof.
* MAIN001's finite dilation retains its outer-source change and permits an isolated root.
* R001's time reversal retains a nonzero smooth incident correction. Its distribution-kernel example and the coordinator's prescribed-first-operator extension lack a second material realization.
* C001's ansatz failures and numerical physical decrease do not produce exact resonance, a near-root, or a complete annular kernel. No engineering or replay of its seed is undertaken.

The new attempt here is **real exponential conjugation in physical space**, followed by a signed two-wall and infinity analysis. It changes neither the geometry nor the physical input. It does not translate the field, infer a rank bound from translates, continue a source correlation, reflect a curved wall, or vary frequency/scale. Its use of a transverse spatial derivative to remove the plane is a standard reused observation; the new test is the full exponential commutator and its surviving spatial boundary terms. It is not the earlier phase-shear/current identity.

## 2. The proposed exclusion and what must actually be checked

The proposed mechanism is: strict support separation between the two walls, a positive exponential-conjugation bulk form, and outgoing radiation might force the outer source to vanish. A useful conclusion would have to use the actual two-material domain and the original unit plane, rather than only angular operator axioms.

Two tempting steps need testing, not assumption:

1. Is the signed exponentially weighted wall-pressure difference incompatible with strict nesting?
2. Can the outer boundary of a truncated exterior be discarded after removing the incident plane, merely because the remaining field is outgoing?

Both tests will fail concretely. Before testing them, derive the full identity, including nonzero body forcing and nonzero boundary traces. No Carleman theorem is imported as a black box.

## 3. Exact exponential-conjugation identity

### Statement and hypotheses

Let V be a bounded smooth planar domain, a in S1 a mathematical weight direction, tau>0, and h a smooth complex field on cl(V). Write

    t = a.x,       v = exp(tau t) h,
    c = tau^2+k^2,
    A_tau v = (Delta+c)v,
    P_tau v = (Delta-2 tau partial_a+c)v = exp(tau t)Lh.

The weight direction a is not a new physical incident direction. For an outward unit normal n, define the REAL boundary expression

    C_tau(v,n)
      = 2 Re[partial_n v conjugate(partial_a v)]
        - (a.n)|grad v|^2 + c(a.n)|v|^2.                 (3.1)

Then, with every norm taken over V,

    ||A_tau v||^2 + 4 tau^2 ||partial_a v||^2
      = ||exp(tau t)Lh||^2
        + 2 tau integral_boundary V C_tau(v,n) ds.       (3.2)

This is an identity, not a coercive estimate uniform over geometry. It applies componentwise and hence to both real phases without deleting conjugates.

### Proof and signs

Expand the square of P_tau v:

    ||P_tau v||^2
      = ||A_tau v||^2+4 tau^2||partial_a v||^2
        -4 tau Re integral_V (Delta v+c v)
                                  conjugate(partial_a v).

The derivative a is constant. Integration by parts and the product rule give

    Re integral_V Delta v conjugate(partial_a v)
      = integral_boundary V Re[partial_n v conjugate(partial_a v)]
        - (1/2) integral_boundary V (a.n)|grad v|^2,

    Re integral_V c v conjugate(partial_a v)
      = (c/2) integral_boundary V (a.n)|v|^2.

Their sum is half the integral of (3.1), proving (3.2). In particular C_tau(v,-n)=-C_tau(v,n). This fixes the inner-wall sign without an appeal to intuition about illumination.

If h has zero Dirichlet trace on the boundary, its tangential derivative is zero there. Consequently

    C_tau(v,n)=(a.n)exp(2 tau t)|partial_n h|^2.          (3.3)

If also Lh=0, A_tau v=2 tau partial_a v, so the left side of (3.2) is exactly 8 tau^2||partial_a v||^2. This equality is essential: its two positive terms are not independent estimates.

### Complete body term when a zero-wall representation is off root

If h=0 on the whole boundary but Lh=f is not zero, put g=exp(tau t)f. Since A_tau v=2 tau partial_a v+g, (3.2) also yields

    integral_boundary V (a.n)exp(2 tau t)|partial_n h|^2
      =4 tau||partial_a v||^2
        +2 Re integral_V partial_a v conjugate(g).      (3.4)

The last term is not sign definite. Equivalently retain ||g||^2 on the right of (3.2); it cancels only after the exact expansion leading to (3.4). Declaring a transported or corrected approximate annular field homogeneous would erase this term. No such declaration is made.

## 4. Strongest paid two-material source relation

Apply (3.2) to the actual matched w on A. Its outer material source is q_Omega; its inner annular derivative is -q_D. The squared derivative does not remove the sign of a.n. Therefore

    integral_Sigma (a.nu_Omega) exp(2 tau a.x)|q_Omega|^2 ds
      - integral_Gamma (a.nu_D) exp(2 tau a.x)|q_D|^2 ds
       =4 tau integral_A |partial_a(exp(tau a.x)U_D)|^2 dx
       >0.                                               (4.1)

This holds for EVERY tau>0 and EVERY a in S1, for the SAME original pair and field. It is an exact finite-weight source condition with a nonzero annular volume term, not a finite Taylor truncation and not equality of two source norms. The norm on the right is a spatial derivative of an exponentially weighted physical field, not a new physical response.

Strictness requires proof. If the right side were zero, the zero extension of exp(tau a.x)w from A would be a compactly supported H1 function on R2 with derivative in direction a identically zero. There is no wall delta in its first derivative, because its whole trace is zero. On almost every line parallel to a, this H1 function is constant and compactly supported, hence zero. Thus w=0, contradicting the original plane and continuation. This works with arbitrary common normal zeros and arbitrary smooth annular geometry.

For every nonzero real pair (b1,b2), the same argument applies to

    w_b=b1 Re U_D+b2 Im U_D,
    q_{j,b}=b1 Re q_j+b2 Im q_j.

Replace |q_j|^2 and U_D in (4.1) by q_{j,b}^2 and w_b. The result remains strictly positive. This keeps both phases; the underlying fact is their original-plane independence, not positivity of either source pointwise. At complete multiplicity two this covers the entire real kernel through the invertible coefficient matrix. At larger multiplicity it covers the actual two-dimensional phase span only; the remaining modes are not discarded or declared absent.

For clarity about its strength: (4.1) is a **necessary actual-source restriction**, derived from a standard integration-by-parts identity. It is not a new general Carleman theorem, an independently accepted claim, or a universal exclusion. A verified violation of (4.1) at a specified pair and specified finite (tau,a) would exclude matching there. No such violation is asserted or computed for C's geometry.

### Off-root actual trace and normal terms

For arbitrary actual nested materials without assuming equal data, U_D|A still solves Lh=0 and vanishes on Gamma, but its outer trace is T=U_D|Sigma, generally nonzero. Let J=partial_nu_Omega U_D-q_Omega. On Sigma, with unit tangent t_S,

    exp(-tau a.x)partial_nu_Omega v
       = q_Omega+J+tau(a.nu_Omega)T,
    exp(-tau a.x)partial_t_S v
       = partial_s T+tau(a.t_S)T.                        (4.2)

The full outer expression is (3.1) with these two components and v=exp(tau a.x)T. It is not the first integral of (4.1). The terms |T|^2, J, partial_s T and their complex cross products survive. A collar correction that makes T zero introduces the body term (3.4). Thus the source restriction has not been extended off root by silently suppressing body or Cauchy error.

## 5. First concrete failure test: strict nesting favors this sign

The first hoped-for exclusion would assert that outer support separation makes the left side of (4.1) nonpositive for a sufficiently large exponential parameter. Its sign is the opposite. In fact the eventual strict positivity holds for ANY original actual nested pair, without assuming matching or annular resonance.

### Statement

Fix an arbitrary direction a. For any two strictly nested original legal materials and their actual sources, define the left side of (4.1) as B(tau,a). Then B(tau,a)>0 for all sufficiently large tau, with an object-dependent threshold. The claim uses no source nonvanishing at an exposed point.

### Proof with all zero loci retained

Let H=max_cl(Omega) a.x and H_D=max_cl(D) a.x. Strict containment gives H_D<H. Every point of Sigma at height H has outward material normal a: the tangent is perpendicular to a, and the interior lies on the lower side of this support line. By compactness and continuity there is an open boundary neighborhood N of the entire maximum set on which a.nu_Omega>1/2. Its complement has maximal height H_c<H.

Choose delta>0 so that H_D,H_c <= H-3 delta. There is a nonempty open arc in N at height greater than H-delta. The actual q_Omega cannot vanish identically on that arc. Otherwise U_Omega would have both zero value and zero normal derivative there. Zero extension across the smooth arc is then a weak homogeneous Helmholtz solution, hence analytic by interior elliptic regularity; it vanishes on an open set and therefore in the connected exterior. That contradicts the coefficient-one plane plus decaying scattered part. This is open-arc Cauchy uniqueness, not pointwise nonvanishing. It permits any number and any order of point zeros, including flat zeros at the exposed maximum.

Select a smaller arc I above H-delta on which

    c0 = integral_I (a.nu_Omega)|q_Omega|^2 ds >0.

The negative outer contribution occurs outside N; its height is at most H-3 delta. The absolute inner contribution has the same upper exponential bound. For a finite constant C0 depending on the two full source L2 norms,

    B(tau,a)
      >= c0 exp(2 tau(H-delta))
         - C0 exp(2 tau(H-3 delta)).                    (5.1)

This is positive eventually. Exactly the same proof works for each nonzero real phase projection, since its actual total field cannot have zero Cauchy data on an open wall arc either.

The phase threshold can also be made uniform over b1^2+b2^2=1. Fix any nonempty arc I above H-delta with positive normal projection. The continuous quadratic function of b given by integral_I (a.nu_Omega)q_{Omega,b}^2 is strictly positive for every unit b, by that same open-arc Cauchy argument. Compactness of the unit circle of coefficients gives a positive minimum. The negative-outer and inner contributions have a uniform upper bound from |q_{j,b}|^2<=|q_j|^2. Thus, for each fixed a, all real phase inequalities have the compatible positive sign simultaneously once tau is sufficiently large. Passing from one phase to the complete actual two-phase span does not repair the proposed large-weight exclusion.

This proves that support separation by itself cannot supply the opposite sign needed by the proposed argument. The actual-source property was used, but it supports the necessary inequality rather than contradicting it. There is no claimed uniform tau threshold, no use of analyticity of the inner wall, and no deletion of exceptional source zeros. The small and intermediate tau inequalities may remain restrictive for a specified pair; (5.1) neither proves them nor yields a match.

## 6. The complete truncated-exterior identity

Take R containing cl(Omega), and V_j(R)=B_R\cl(j). Apply (3.2) to the actual U_j and write v_j=exp(tau a.x)U_j. Put

    Q_j(R)=||A_tau v_j||^2_{V_j(R)}
                   +4 tau^2||partial_a v_j||^2_{V_j(R)},
    P_j=integral_boundary j (a.nu_j)exp(2 tau a.x)|q_j|^2,
    I_j(R)=integral_C_R C_tau(v_j,radial normal) ds.

The inward normal of V_j at its material wall gives

    Q_j(R)=2 tau[I_j(R)-P_j].                            (6.1)

At an equal-data nested pair the two ACTUAL total fields coincide throughout G_Omega. Thus I_D(R)=I_Omega(R) for each finite R. Subtraction of (6.1) gives

    2 tau(P_Omega-P_D)=Q_D(R)-Q_Omega(R)
       =||A_tau(exp(tau a.x)w)||^2_A
                     +4 tau^2||partial_a(exp(tau a.x)w)||^2_A.
                                                               (6.2)

The last expression is exactly the positive annular quantity in (4.1). Equal far fields cancel the two identical exterior caps, but **they also leave the annular bulk difference**. They do not imply P_D=P_Omega. Declaring each P_j a function only of the far field would drop Q_j(R), an actual volume term. This statement is not justified by outgoing uniqueness, which identifies the exterior field but does not remove the added annulus.

All quantities in (6.1) are finite before R tends to infinity. The next sections show why that order matters. The total field is not outgoing, and an outgoing test still does not permit discarding the exponentially weighted cap.

## 7. The incoming plane term does not vanish

For v_p=exp(tau a.x)p, exact differentiation gives

    grad v_p=(tau a+ik d)v_p,
    C_tau(v_p,n)
       =2[tau^2(a.n)+k^2(a.d)(d.n)]exp(2 tau a.x).        (7.1)

In particular, in direction n=a the coefficient is 2[tau^2+k^2(a.d)^2]>0. The coefficient-one plane is present in (7.1); replacing U by an outgoing field without accounting for this term would change the problem.

For the actual U=p+s,

    partial_a(exp(tau a.x)U)
       =exp(tau a.x)[(tau+ik a.d)p
                         +partial_a s+tau s].            (7.2)

The bracketed scattered contribution is O(r^(-1/2)), uniformly in angle, whereas |(tau+ik a.d)p|>=tau. Thus it cannot cancel the incoming contribution for large r. Squaring (7.2) retains both the incident-scattered cross term and the scattered square; it is only after their exact presence is noted that the asymptotic lower bound follows. On any fixed cone with a.theta>=c1>0, the positive bulk Q_j(R) grows at least exponentially in R. Consequently the cap in (6.1) cannot be set to zero.

The ordinary unweighted flux cancellation of a plane, integral_boundary j d.nu_j=0, is irrelevant here. The exponential factor destroys that cancellation. No assumption about all boundary phases winding or about |U|, |s| being globally bounded by one enters the calculation.

## 8. Remove the plane legitimately: the outgoing cap still survives

The preceding failure might appear attributable only to the incident term. Test that proposal using a legitimate mathematical derivative of the SAME original field. Fix a unit e perpendicular to d and put

    z_j=partial_e U_j=partial_e s_j.

This is a homogeneous outgoing solution in the actual exterior. It is not an auxiliary physical illumination, not a derivative with respect to incidence, and not a new source chosen independently. Its far field in the original normalization is

    H_j(theta)=ik(theta.e)F_j(theta).                    (8.1)

The full source representation with compact smooth wall density justifies angular analyticity and the uniform differentiated far-field expansion. F_j is not identically zero: otherwise Rellich gives s_j=0, contradicting p=0 on the nonempty wall. Hence H_j is not identically zero. Analyticity implies it cannot vanish on an open angular arc. Individual zeros of every order are allowed.

### 8.1 All wall terms of this outgoing derivative

Parametrize a material boundary counterclockwise with tangent t_b, normal nu and signed curvature kappa defined by partial_s nu=kappa t_b. Put

    A=e.nu,    B=e.t_b,    alpha=a.nu,    beta=a.t_b,
    h=z_j|boundary j=A q_j.

Since U_j=0 there, the tangential Hessian is kappa q_j, the normal Hessian is -kappa q_j, and the mixed Hessian is partial_s q_j. Therefore

    partial_nu z_j = -kappa A q_j+B partial_s q_j,
    partial_s z_j  =  kappa B q_j+A partial_s q_j.        (8.2)

For v_z=exp(tau a.x)z_j, define the COMPLETE unweighted components

    M=-kappa A q_j+B partial_s q_j+tau alpha A q_j,
    N= kappa B q_j+A partial_s q_j+tau beta A q_j.

Then partial_nu v_z=exp(tau a.x)M, partial_t_b v_z=exp(tau a.x)N, and

    C_tau(v_z,nu)=exp(2 tau a.x){
       alpha(|M|^2-|N|^2)+2 beta Re[M conjugate(N)]
                          +(tau^2+k^2)alpha A^2|q_j|^2}.
                                                               (8.3)

This boundary expression includes curvature, tangential variation of both real source phases, and their conjugate cross products. It is not simply (a.nu)exp(2 tau a.x)|q_j|^2, because z_j has NONZERO Dirichlet trace A q_j. At q_j=0, partial_s q_j may survive; it is not erased. No division by q_j, A, curvature, or a normal pair occurs. Curvature is signed and need not be positive.

The exact exterior identity is now

    I_{z,j}(R)=Q_{z,j}(R)/(2 tau)
                    + integral_boundary j C_tau(v_z,nu) ds,    (8.4)

where Q is the nonnegative bulk from (3.2). The wall integral is a fixed finite number for fixed tau,a and the actual smooth geometry. Its full expression (8.3) is retained.

### 8.2 Exponential growth for EVERY weight direction, including far-field zeros

Fix any a. Because H_j is analytic and nonzero, there is a closed angular arc E in the illuminated open semicircle a.theta>0, and constants c1>0,h0>0, such that

    a.theta>=c1,     |H_j(theta)|>=h0   on E.

This chooses a mathematical integration region, not a physical input. It makes no nonvanishing assumption at theta=a or at a wall point. The outgoing expansion and its first derivatives give uniformly on E

    z_j(r theta)=C_k exp(ikr)r^(-1/2)[H_j(theta)+O(r^(-1))],
    partial_a z_j(r theta)
       =C_k exp(ikr)r^(-1/2)
                              [ik(a.theta)H_j(theta)+O(r^(-1))],
    |C_k|^2=1/(8 pi k).

For fixed tau>0,

    partial_a v_z
      =C_k exp(tau r a.theta)exp(ikr)r^(-1/2)
                     [(tau+ik a.theta)H_j(theta)+O(r^(-1))].    (8.5)

Since |tau+ik a.theta|>=tau, the remainder cannot cancel the leading factor on E once r is large. Integrate its squared modulus over R-1<r<R, theta in E, inside the actual exterior. The Jacobian r cancels r^(-1). There is a constant c2>0 such that

    Q_{z,j}(R) >=4 tau^2||partial_a v_z||^2
                        >=c2 exp(2 tau c1(R-1))             (8.6)

for all sufficiently large R. Equation (8.4) now proves

    I_{z,j}(R) >=(c2/(2 tau))exp(2 tau c1(R-1))-C3
                    --> +infinity.                         (8.7)

Here C3 is the absolute value of the full fixed wall term (8.3). Thus the weighted cap not only fails to vanish; it diverges positively. This holds for every a, even if H_j(a)=0 to high order. No pointwise phase or source nonvanishing has been imported.

### 8.3 Sharp leading cap when the cap direction is nonzero

As an additional normalization check, choose a with H_j(a)!=0, which exists. This is not needed for (8.7). Direct substitution of the uniform differentiated expansion into (3.1) gives on C_R

    C_tau(v_z,theta)
       = [2(tau^2+k^2)(a.theta)|H_j(theta)|^2/(8 pi k R)
                        +O(R^(-2))]exp(2 tau R a.theta).

Near theta=a the leading coefficient is positive. Write the angular displacement as u, so a.theta=cos u=1-u^2/2+O(u^4). Split off a fixed small neighborhood and put y=sqrt(tau R)u there. Gaussian integration, with exponentially smaller complement, yields

    I_{z,j}(R) ~ [(tau^2+k^2)/(4 pi k)] |H_j(a)|^2
                       exp(2 tau R) sqrt(pi/(tau R)).       (8.8)

The O(R^(-2)) surface integrand contributes a relative O(R^(-1)) near this nonzero cap. All outgoing tails are included in that controlled asymptotic; the exact inequality (8.7) already covers directions with zeros, where one must not apply (8.8) with a vanishing leading coefficient and infer a vanishing cap.

### Conclusion of the outgoing test

The inference 'outgoing after plane annihilation implies the exponentially weighted infinity term is zero' is FALSE for the actual original field of every nonempty legal material. Equations (8.1)–(8.7) prove the failure with the same source and radiation normalization, rather than with an arbitrary angular countermodel. At a matched nested pair the two caps agree, but subtracting them retains the corresponding actual annular bulk and the two complete wall expressions. Radiation equality cannot erase those terms.

## 9. Exact elementary sign checks and their limited role

The identity can be checked on a nonphysical rectangle without claiming a new annular example. On (0,pi)^2 set h=sin x sin y, k^2=2, a=e_x. This is a scalar Dirichlet eigenfunction. The signed wall integral is

    (pi/2)(exp(2 tau pi)-1).

The right side of (4.1), with the rectangle's single full boundary, is

    4 tau (pi/2) integral_0^pi exp(2 tau x)
                                      (cos x+tau sin x)^2 dx.

To check the sign and coefficient, solve directly for the primitive

    exp(2 tau x)[A0+B0 cos(2x)+C0 sin(2x)],

The derivative coefficients are 2 tau A0, 2 tau B0+2C0, and 2 tau C0-2B0. Matching the squared integrand gives

    A0=(1+tau^2)/(4 tau),
    B0=-tau/4,       C0=1/4.

Thus the exact primitive is

    exp(2 tau x)[(1+tau^2)/(4 tau)
                         -(tau/4)cos(2x)+(1/4)sin(2x)].  (9.1)

Its endpoint difference is (exp(2 tau pi)-1)/(4 tau), as required. The sibling exact arithmetic check compares the three derivative coefficients after clearing 4 tau. Two provisional guessed primitives in the working draft failed this coefficient check and were replaced by the solved coefficients; their failure is recorded separately. No rectangle result is used in Sections 3–8. The rectangle is not smooth at its corners, not an annulus, and not a physical original-plane pair. Its sole role is to check the algebraic wall orientation and factor 4 tau.

## 10. Paid relation, failed inference, and one first open arrow

The strongest paid source-specific relation is (4.1), including every real phase projection, together with the full body and off-root boundary terms (3.4),(4.2). Its strictness uses the actual original plane to exclude a zero phase. The geometric test (5.1) proves that its large-parameter sign is compatible with arbitrary strict nesting. The actual outgoing test (8.7) proves that the proposed infinity deletion is false, with every wall and radiation term retained.

The **one first open arrow** of this mechanism is:

    the finite-tau full-wall restrictions (4.1), with the actual fixed-plane
    sources and all retained exterior terms
       --> impossibility of a legal nested match.

No opposite finite-tau source bound is established. It cannot be supplied by deleting the cap, deleting an inner wall, assigning a free source, or using (5.1) with the wrong sign. This is not a request to assume an unproved positivity theorem. The present attempted closure is rejected at a concrete false implication.

**Go/no-go recommendation:** NO-GO for this exponential-support/vanishing-cap mechanism as a standalone general exclusion. Preserve (4.1) as an exact conditional screen and (8.7) as an actual-source countertest of proposed weighted infinity arguments. Do not spend the next stage adding larger exponential parameters or more Taylor coefficients: large tau already has the compatible sign, and outgoing radiation still has a growing cap. This recommendation concerns this mechanism only; it neither closes the round nor claims mathematical exhaustion. No C seed certification is recommended or undertaken by P.

## 11. Branch status, sources, failures, and reproducibility

| Target | P002 status |
|---|---|
| N2[2], arbitrary legal full rank-two annulus | OPEN; no universal exclusion or realization |
| U | OPEN |
| B | NOT_CONSTRUCTED |
| Certified near-root | NONE |
| General N2 | OPEN; (4.1) is conditional at every multiplicity, not a complete branch |
| X2 | OPEN; no hidden-fluid continuation supplied |
| X0 | OPEN |
| M | OPEN; historical same-source/same-S/original-mu scope unchanged |

The original source normalization and weak-gluing foundation are carried from the fully read fixed R001 source/errata and current problem. The GL2 interface and outer analyticity are reuse from the supplied R002/current interfaces. No external paper theorem is a premise. A web background search was performed, but no statement or proof was imported from its metadata. All claims in this draft are author-side and require independent scrutiny before promotion.

R016 C003's independent full replay remains MISSING after historical prelaunch EPERM. No retry, alternate launcher, role, or permission path is used. P001's unsuccessful Python execution and failed paper download remain historical failures; they are not repaired or reclassified here. No memory/search service, verifier, Lean build, extra role/model, Git, Goal, control edit, or permission change occurred. Only the P002 results directory is written.

To reproduce the analytic argument, expand the conjugated square in Section 3, check n_A=-nu_D, substitute the actual matched traces, and use the zero-extension line argument for strictness. Check the support heights and negative-wall contribution in Section 5 without dividing by q. For infinity, retain the full derivative traces (8.2)–(8.3), use the full-circle source representation to justify the outgoing expansion, and integrate (8.5) on a fixed nonzero arc inside the illuminated semicircle. No boundary discretization, selected spectral mode, or numerical tail estimate is required. Hashes bind files, not mathematical truth.
