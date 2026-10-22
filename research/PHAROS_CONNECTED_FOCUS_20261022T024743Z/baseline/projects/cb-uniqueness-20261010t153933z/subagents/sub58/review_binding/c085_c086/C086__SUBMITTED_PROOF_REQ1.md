# C086 new carrying proof A-D

A is equation(6) and its complete proof in Module I. B is Module I section4 using the direct ORIGINAL rough-defect argument. C is sections5–6, including exact component localization and the full same-unit-plane symmetry return. D is Module II sections1–5 and the actual exterior sign argument of section6. Module II optional separate BACKGROUND_EXTENSION is NOT included. Later author quotient/projective/finite-source/torus tests are NOT part of this selected theorem.

All selected arguments are static. No robustness or repairability after adding a ball is assumed. Only scattered fields have radiation conditions. Distinct original obstacles and all their components/hidden fields remain on their true domains. S={d} merely reproduces the old two-phase restriction; the symmetry hypotheses of C are explicit extra hypotheses of a restricted exclusion, not conclusions of the original problem. No worldwide novelty claim is made.

# Module I: complete new direct physical rank and original-component theorem

# C086 R4 V2: direct original-pair rank and component-permuting symmetry

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; original target UNRESOLVED. Complete scoped author proof. V1 PROOF.md is preserved at SHA256 c2c8863263aba0b68cc7a62c63efafd1551dc9900ff007867f1a15aa50c24c0d.

## Repair scope

The one-active reduction may destroy a symmetry that originally permuted several differing filled components. V1 is correct for the one-active pair it explicitly assumes, but its symmetry premise cannot silently be inherited from an arbitrary pair before recombination.

This V2 applies DIRECTLY to the original arbitrary hypothetical matched pair. No recombination, replacement, deletion, added probe, physical deformation or auxiliary incidence is used in its return to the supplied plane. Complete obstacles, common material and all hidden fields remain unchanged. Finite direction responses are used only when equality is either separately hypothesized for the rank statement or rigorously derived from an actual symmetry of the complete original pair.

## 1. Exact selected theorem

Fix the original real k>0 and direction d in S2. Let D_1,D_2 be bounded open obstacles in R3 with complete one-sided C-infinity boundaries and connected exteriors G_j=R3 minus closure(D_j). Their physical unit-plane fields are

    U_(j,e)=exp(ik e dot x)+s_(j,e), e in S2,

with only s_(j,e) outgoing and U_(j,e)=0 on EVERY physical wall. Assume D_1 and D_2 are distinct and that their full complex far fields match at the original supplied direction d.

Let E be the unbounded component of G_1 intersect G_2, K=R3 minus E, and K_alpha its finite compact connected components. Define the true individual defects

    Omega_(j,alpha)=int(K_alpha) intersect G_j,
    E_(j,alpha)={v in H_0^1(Omega_(j,alpha)):
                (Delta+k^2)v=0 weakly},
    m_(j,alpha)=dim_C E_(j,alpha).

Empty defects have dimension zero. For a finite direction set S with N distinct members, put I=S intersect (-S) and define

    N_(Dj)(I)={a in C^I:
      sum_(e in I)a_e exp(ik e dot x)=0 on WHOLE boundary(D_j)}.

A. If the actual far fields of the ORIGINAL pair match separately for every e in S, then N_(D1)(I)=N_(D2)(I). Writing the common dimension as r, every nonempty original defect satisfies

    m_(j,alpha)>=2N-r.                                      (A)

In particular r=0 if I is empty or lies in an affine direction plane.

B. If a finite Euclidean isometry group permutes the two COMPLETE original obstacles as an unordered pair, equality at the ONE supplied d propagates to its actual direction orbit S. Thus A holds on every original defect without passing to a recombined pair. An affine-plane orbit gives m_(j,alpha)>=2|S|. A reflection or central inversion with Qd different from d gives m_(j,alpha)>=4 on every genuine defect, even if the symmetry exchanges obstacles or permutes their filled components.

C. Suppose both COMPLETE original obstacles are individually invariant under g(x)=o+R(x-o), where R in SO(3) has order N and d is not on its rotation axis. Set

    Omega_j^tot=int(K) intersect G_j
               =disjoint union_alpha Omega_(j,alpha),
    M_j=number of nonempty Omega_(j,alpha).

Let E_j^tot be the complete weak Dirichlet eigenspace on Omega_j^tot, centered at o, and let T v(y)=v(R^-1 y). For omega=exp(2pi i/N), define the complete sector

    E_(j,q)^tot={v in E_j^tot:T v=omega^q v}.

Then for every q modulo N,

    dim_C E_(j,q)^tot >= 2M_j.                              (C)

More locally, on the union of one rotation orbit of L nonempty original defects the bound is 2L in every character. An individually invariant original defect is the case L=1, giving dimension at least two per character. No character action is assigned to a single component that is merely permuted to another one.

These are necessary static restrictions. The original assumptions do not themselves imply the group symmetry or a deficient multiplicity/sector, so full original uniqueness is not concluded.

## 2. Physical and geometric dependencies

The fixed-obstacle physical foundations are the same as the carrying C085 Module0b/B4 foundations: actual solutions are smooth up to their original smooth walls, their zero extensions are Lipschitz on bounded sets, Helmholtz fields are analytic in their true open domains, and outgoing fields have uniform expansion

    s(r theta)=exp(ikr) f(theta)/r+O(r^-2).

A zero outgoing far field gives a zero field outside a ball and then on the connected true exterior. Exterior Dirichlet uniqueness follows from the imaginary Green identity and this Rellich argument. These statements are recalled with proofs in the carrying input and are also restated in V1 PROOF.md sections 2-3. No radiation condition is imposed on a total plane-plus-scattered field.

The exact topological input is Module0a, proof Lemmas 1-3 in

    staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md
    SHA256 7b29df9d480b0ab4736fe3cb0275c6b8a517ab0ea8d4c5a18a5d62150c1f027a.

Only those elementary topological conclusions are used; the symmetry-sensitive recombination is not used. The required proof is reproduced next.

Each admissible obstacle has finitely many complete material components with pairwise disjoint compact closures. Indeed a compact smooth boundary manifold has finitely many connected components, and the material half-chart at each boundary point belongs to one material component; this assignment is locally constant along a boundary component. Every bounded nonempty material component has a boundary component, so there are finitely many. Two material closures cannot meet because the connected material half-chart at a meeting point would join the components.

Let F=closure(D_1) union closure(D_2). Outside a containing ball the common fluid belongs to E, so K is compact. If H is a bounded connected component of R3 minus F, then boundary(H) is contained in F: a point off F has a small connected ball in the common fluid and hence cannot be a boundary point of a different fluid component. Its closure is connected, is contained in K and meets F. Every point of K is either in F or in one such H. Consequently each K-component contains at least one complete original material closure. There are only finitely many such closures; hence finitely many K_alpha. They are compact and mutually positively separated. Each bounded hidden common-fluid H remains wholly in its own K_alpha.

For every alpha,

    boundary(K_alpha) is contained in F and in closure(E).    (4)

If a boundary point were outside F, its open common-fluid component would make it either an exterior point of K or an interior point of that K_alpha, a contradiction. Positive separation from the other K-components shows that every point just outside K_alpha sufficiently near its boundary is outside all K and therefore in E. This proves (4). These arguments require no smoothness, finite perimeter, transversality, or finite decomposition of the intersections of the original walls.

A distinct matched pair is automatically nonempty in both members: if one were empty, its scattered field would be zero, so the other's scattered field would also vanish by Rellich; its total plane is nowhere zero and cannot satisfy its nonempty complete Dirichlet wall.

## 3. Actual rough-defect membership on EVERY original filled component

Assume for this paragraph that matching holds for one actual plane e. The actual total fields agree on E by Rellich and analytic continuation there. They are not identified in bounded common-fluid components.

Fix a nonempty Omega=Omega_(j,alpha). A point x of its boundary either lies on the original boundary of D_j, or lies on boundary(K_alpha) in the true open G_j. To see this, use the boundary inclusion for int(K_alpha) intersect G_j; points strictly inside D_j cannot lie in the closure of G_j, and points already inside both open sets cannot be boundary points.

The first case has zero actual trace. In the second case (4) says x belongs to the other original material closure. It is not an interior point of that material, since that would put it inside K_alpha; hence x is on the OTHER physical wall. Choose points x_n in E tending to x. The other actual field tends to zero on its smooth wall, while U_(j,e) is smooth through x because x belongs to its true G_j. Equality on E therefore gives U_(j,e)(x)=0. This proves the whole boundary value is zero, including all rough intersections.

Extend U_(j,e) by zero into its OWN obstacle only. Smooth original-wall regularity and zero trace make this extension W locally Lipschitz on a ball containing K. No homogeneous equation through its material is claimed; its genuine normal-wall source remains. The restriction to Omega obeys

    |U_(j,e)(x)| <= L dist(x,boundary(Omega))

for a finite L. A distance cutoff eta_epsilon equal to zero for distance<=epsilon and one for distance>=2epsilon has gradient O(epsilon^-1). The H1 difference between eta_epsilon U and U tends to zero: every error is supported in the shrinking interior boundary layer; the product U grad eta_epsilon is uniformly bounded there by the displayed distance estimate, and that layer's measure tends to zero. Mollification of each compactly supported cutoff inside the open Omega proves U|Omega belongs to H_0^1(Omega).

The actual equation in G_j proves the weak Helmholtz equation on Omega. The conjugate belongs as well because all coefficients and the boundary condition are real.

For any bounded open Omega, its H_0^1 zero extension into a containing cube has compact embedding into L2, by the ordinary cube Fourier-tail estimate. An infinite orthonormal family of k2 eigenfunctions would have identical gradient norm k, contradicting compactness. Thus each complete E_(j,alpha) is finite-dimensional. No artificial smooth boundary or finite-mode truncation enters.

The finite positive separation of the K_alpha gives

    H_0^1(Omega_j^tot)=direct sum_alpha H_0^1(Omega_(j,alpha)),
    E_j^tot=direct sum_alpha E_(j,alpha).                    (5)

For example, choose smooth cutoffs equal to one near each K_alpha and supported in pairwise disjoint neighborhoods. Multiplication splits compactly supported approximants in the total open domain; conversely, zero extension of each component approximant lies in the total H_0^1 space. Norms and weak equations split, proving (5). This fact will justify component localization in the sector count.

## 4. Exact finite-incidence relation kernel

Fix one actual nonempty D with connected exterior and a finite S. For any nonempty open O in that true exterior,

    dim_C span{U_e|O, conjugate(U_e)|O:e in S}
      =2|S|-dim_C N_D(S intersect (-S)).                     (6)

Here is the full argument. A finite sum P=sum c_e exp(ik e dot x) over distinct directions cannot be O(1/|x|) at infinity unless every c_e=0. Its mean squared modulus over B_R tends to sum|c_e|2 because every nonconstant exponential cross term has mean tending to zero. O(1/r) decay makes that same mean tend to zero. This proves the assertion.

If

    sum_(e in S)a_e U_e + sum_(e in S)b_e conjugate(U_e)=0

on O, analyticity continues the relation through connected G_D. Apply the preceding plane-separation assertion to the incident part, since the scattered part is O(1/r). With I=S intersect (-S) one obtains a_e=b_e=0 off I and b_e=-a_(-e) on I.

The remaining scattered relation is outgoing A=sum a_e s_e plus incoming B=sum b_e conjugate(s_e). Their expansions give

    exp(ikr)A_infty(theta)+exp(-ikr)B_infty(theta)+O(r^-1)=0.

Along r=2pi n/k and r=(2pi n+pi/2)/k both amplitudes must vanish. Rellich applied to A and conjugate(B), followed by continuation, yields A=B=0. The full wall condition now says P_a=sum_(e in I)a_e p_e is zero on WHOLE boundary(D).

Conversely, if P_a is zero on that wall, its actual outgoing scattered field sum a_e s_e is zero by exterior uniqueness. The conjugate entire incident polynomial is

    conjugate(P_a)=sum_(e in I)conjugate(a_(-e)) p_e,

and also has zero whole-wall trace, so its scattered field is zero. Conjugating shows the incoming part with b_e=-a_(-e) is zero as well. The plane parts cancel identically. Thus all field relations are in a linear bijection with N_D(I), and rank-nullity proves (6).

If I lies in an affine direction plane, choose t nonzero and beta real with t dot e=beta for all its directions. Then every P_a satisfies

    P_a(x+s t)=exp(ik beta s)P_a(x).

A nonzero such entire analytic polynomial is nonzero at some interior point x0 of the nonempty open D. Follow the ray x0+s t to its first exit from the bounded D. The displayed formula remains nonzero there, contradicting its zero whole-wall trace. Thus N_D(I)=0. If I is empty this is immediate.

For two actual obstacles matching separately at all e in S, a vector a belongs to N_(Dj)(I) if and only if sum a_e f_(j,e)=0, by the actual scattered solution and Rellich. Their full matched columns therefore identify the two nullspaces. By section 3 all 2N fields restrict into each nonempty E_(j,alpha), and their restriction rank is (6), since any relation continues through their own connected G_j. This proves A on EACH ORIGINAL component without recombination.

## 5. Complete-pair symmetry propagates the original equality directly

For g(x)=Qx+b, the actual unit-plane field and far field obey

    U_(gD,Qe)(x)=exp(ik (Qe) dot b) U_(D,e)(g^-1 x),
    f_(gD)(theta;Qe)
      =exp(ik (Qe-theta) dot b) f_D(Q^T theta;e).              (7)

Indeed the first expression has incident part exactly exp(ik(Qe) dot x), satisfies the complete transformed wall and has an outgoing scattered part. Physical uniqueness identifies it. The expansion |x-b|=|x|-theta dot b+O(1/|x|) gives the second formula, including its translation phase.

If g permutes the original unordered pair, the common phase factor in (7) sends original equality at d to equality at Qd, regardless of whether labels are preserved or exchanged. Every element of a finite group gives equality on its direction orbit S. This proves the data premise for A directly on the ORIGINAL pair.

The group preserves F and therefore its unbounded exterior E and total filled K. It may permute the K_alpha. Nothing requires an individual K_alpha to remain fixed for the separate rank bound A. A two-element reflection or inversion orbit with Qd distinct from d has two directions and affine-plane support, so each original genuine defect has dimension at least four. If Qd=d, only the inherited two-phase bound follows.

This proves B, avoiding the precise symmetry-loss issue of one-active recombination.

## 6. Cyclic sectors on the total actual defect, allowing component permutation

Assume C's complete individual invariance. In centered coordinates y=x-o, let d_l=R^l d and

    W_(j,l)(y)=exp(-ik d_l dot o) U_(j,d_l)(o+y).

The orbit has exactly N distinct directions because d is not on the axis. All directions lie in the affine plane a dot e=a dot d. Thus all 2N fields W_(j,l) and their conjugates are linearly independent on EVERY nonempty original defect by (6).

The complete geometry symmetry maps each K_alpha to K_(pi(alpha)). Since each D_j is individually invariant, it maps Omega_(j,alpha) to Omega_(j,pi(alpha)); it also preserves which defects are empty. It acts on their total union and on the complete H_0^1 eigenspace. In centered coordinates (7) gives exactly

    T W_(j,l)=W_(j,l+1),   T v(y)=v(R^-1 y).                 (8)

For each nonempty alpha define a function in the total eigenspace by component localization:

    F_(alpha,l)(y)=W_(j,l)(y) on Omega_(j,alpha)-o,
                 =0 on the other defect components.

By the finite H_0^1 direct sum (5), F_(alpha,l) and its conjugate are legitimate members of E_j^tot. They are NOT asserted to be global physical fields on G_j or homogeneous zero extensions across physical walls. Localization is used solely inside the complete Dirichlet eigenspace.

These 2NM_j localized functions are linearly independent: restrict a proposed relation to each component and apply the already proved actual field independence on that nonempty open set.

Equations (8) and the geometry action imply

    T F_(alpha,l)=F_(pi(alpha),l+1),
    T conjugate(F_(alpha,l))=conjugate(F_(pi(alpha),l+1)).    (9)

The permutation of the MN basis indices (alpha,l) is FREE under the cyclic group of order N. A power h that returns an index must have l+h=l modulo N, so h=0 modulo N; conversely the Nth power is the identity. It therefore has exactly M_j index orbits, each of length N. The independent conjugate family gives a second M_j such orbits.

On an index orbit choose a representative basis vector B and form

    B_q=(1/N)sum_(h=0)^(N-1) omega^(-qh) T^h B.

Then T B_q=omega^q B_q. The discrete Fourier matrix is invertible on each N-element independent orbit, so for each q one obtains exactly one nonzero eigenvector from each of the 2M_j independent orbits. The resulting 2M_j vectors are independent, being invertible combinations within disjoint parts of an independent basis. Hence the complete q-sector has dimension at least 2M_j, proving C.

Restricting this proof to the invariant union of one orbit of L nonempty defect components gives dimension at least 2L in every character. When a component itself is invariant, L=1. If a symmetry only exchanges D_1 and D_2, it maps their two spaces instead of acting on either one; no individual sector statement is then made.

## 7. Hostile audit, exact scope, and first open arrow

- The repaired assembly issue is real: an original finite group can permute active K_alpha, and a one-active selection can break that group. V2 never performs that selection.
- A finite direction polynomial can vanish on a complete smooth compact wall when its support is not restricted as above. R2's exact finite cosine construction with actual retained C gives nonzero N_D(S) for each single obstacle. It supplies matching only for the combined auxiliary incidence, NOT separately for every constituent plane. Thus it attacks unconditional independence, not A with all its premises.
- Every rank statement uses actual complete physical responses and their true connected exteriors. Hidden common fluid is retained, and equality of the two fields is only used on E to transfer boundary values.
- The stronger total-sector bound uses valid eigenspace localization (5). It does not reinterpret localized eigenfunctions as new physical illuminations or erase their possible global boundary sources.
- Common material, arbitrary components and topology are retained. The basic A has no symmetry assumption; B and C explicitly impose symmetry on the complete original obstacles, not on a selected active body alone.
- Schiffer finite-eigenspace counting and finite-group character decompositions are classical/previously used methods. Phase070's sparse angular argument and phase071's local C3 projectors are credited in TERMINAL_FOLLOWTHROUGH.md. No worldwide novelty claim is made.
- Original geometry admits no automatic useful symmetry. The exact coordinate-covariance test in TERMINAL_FOLLOWTHROUGH.md shows that jointly moving geometry and plane, then pulling back to the fixed original defect, gives only scalar multiples of U; conjugates return exactly the inherited two-dimensional span.

First open original arrow: obtain a further independent actual response or a restrictive property of the complete defect eigenspaces for an arbitrary unchanged one-plane matched pair WITHOUT an additional symmetry or geometry premise. Neither V1 nor V2 proves that arrow.

## 8. Reproduction

Read the exact original input, then verify sections 2-3 against the carried full topology and original-wall regularity arguments. Check the relation-kernel bijection in section 4 and all translation phases in (7). Finally verify the finite direct-sum localization and free index permutation (9), which is an exact finite algebraic argument. No numerical computation or verifier verdict is a premise. V1 remains frozen; this distinct V2 is submitted to root for independent review. Original full-class alternative remains UNRESOLVED.



# Module II: complete original-unit-plane countertest

# Complete proof of the actual boundary phase countertest

This is an author proof of the exact statement in STATEMENT.md. No verifier was called by this role. All mathematical objects use the original fixed k,d and coefficient-one plane. The ball is a diagnostic actual obstacle, not an original counterpair.

## 1. Physical normalization and the exact full normal density

Use dimensionless radius t=k|x| and mu=d.x/|x|. This does not change the original k or d: the selected physical obstacle has radius 3/k. Axial symmetry of the ball and the incident plane, together with uniqueness of the outgoing direct problem, makes U a function of t,mu.

Let P_l be the Legendre polynomial normalized by P_l(1)=1. Let j_l,y_l be the real spherical Bessel functions and h_l=j_l+i y_l the outgoing spherical Hankel function. They solve

    f''+2 f'/t+(1-l(l+1)/t^2)f=0.

The original unit plane has the complete expansion

    exp(i t mu)=sum_(l=0)^infinity i^l(2l+1) j_l(t) P_l(mu).       (1)

One direct derivation projects the exponential onto P_l and integrates the Rodrigues formula by parts l times. This gives the regular radial solution j_l and the coefficient i^l(2l+1); its normalization follows at t=0. The expansion is the actual entire plane, not a truncated incidence. Formula (1) is also NIST DLMF 10.60.7, https://dlmf.nist.gov/10.60.E7 (paper_id=NIST_DLMF; theorem_id=10.60.7; arXiv_id=not applicable).

For each angular mode, the outgoing scattered radial solution is a multiple of h_l. Zero trace at t=a gives the actual total-field coefficient

    i^l(2l+1)[j_l(t)-j_l(a)h_l(t)/h_l(a)],  a=3.                 (2)

There is no exceptional real a in this formula. The Wronskian is

    j_l h_l'-j_l' h_l=i/t^2,                                   (3)

so h_l(a) cannot vanish at a>0. For completeness, the radial equation gives that t^2 times this Wronskian is constant; the elementary leading behavior j_l(t)~t^l/(2l+1)!! and y_l(t)~-(2l-1)!!/t^(l+1) gives the constant i. This is the special-function identity NIST DLMF 10.50.1, https://dlmf.nist.gov/10.50.E1 (paper_id=NIST_DLMF; theorem_id=10.50.1; arXiv_id=not applicable). We used its proof mechanism, not an unexamined normalization.

Taking the physical radial derivative k partial_t at t=a and using (3) yields the COMPLETE physical normal density

    q/k = -i/a^2 sum_(l=0)^infinity i^l(2l+1)P_l(mu)/h_l(a).

Consequently

    z(mu)= -i/a^2 exp(-i a mu)
                 sum_(l=0)^infinity i^l(2l+1)P_l(mu)/h_l(a).    (4)

This is q itself, obtained from the direct solution, not an arbitrary solution of a resonant first-kind boundary equation. The standard smooth sound-soft direct problem used here is: for a bounded obstacle with smooth boundary and connected exterior, each smooth incident Helmholtz field has a unique total field with that whole zero trace and outgoing scattered part. In the present sphere case (2) also constructs it explicitly. Uniqueness follows by the outgoing imaginary Green identity, the vanishing outgoing harmonic coefficients, and continuation; it is not the inverse uniqueness under study.

The convergence needed for (4) follows from the all-mode estimate in Section2. Alternatively, first take each Legendre coefficient of the actual smooth normal trace; (2)-(3) compute that coefficient, and the factorial bound below shows its complete Fourier-Legendre reconstruction is uniformly convergent. Thus no differentiation of an unproved approximate series is required.

## 2. Positive Hankel modulus identity and infinite tail

The explicit finite formula is

    h_l(t)=exp(it) sum_(m=0)^l i^(m-l-1)
                  (l+m)!/[2^m m! (l-m)! t^(m+1)].             (5)

It follows by induction from h_0=-i exp(it)/t, h_1=-exp(it)(1+i/t)/t, and h_(l+1)=(2l+1)h_l/t-h_(l-1). The same recurrence follows by substitution in the radial equation. This is NIST DLMF 10.49.6 with its coefficient formula 10.49.1, https://dlmf.nist.gov/10.49.E6 and https://dlmf.nist.gov/10.49.E1.

For all real t>0 and all integers l>=0,

    |h_l(t)|^2 = sum_(m=0)^l c_(l,m) t^(-2m-2),
    c_(l,m)=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].                 (6)

Here is an all-l derivation, included to justify the tail without a finite numerical extrapolation. Write v=t h_l and Q=1-l(l+1)/t^2, so v''+Qv=0. Direct differentiation of M=v conjugate(v) gives

    M'''+4 Q M'+2 Q' M=0.

Formula (5) makes M a finite polynomial in 1/t. Its odd terms cancel in conjugate pairs, its constant term is one, and its highest possible degree is 2l. Write M=sum c_m t^(-2m). Comparing the coefficient t^(-2m-3) in the third-order equation gives

    c_(m+1)=(2m+1)[l(l+1)-m(m+1)] c_m/[2(m+1)], c_0=1.

This recurrence yields exactly (6), with termination at m=l. Thus every coefficient in (6) is positive. The complete statement is also NIST DLMF 10.49.17-18, https://dlmf.nist.gov/10.49.E17 and https://dlmf.nist.gov/10.49.E18 (paper_id=NIST_DLMF; theorem_ids=10.49.17,10.49.18; arXiv_id=not applicable). The DLMF surrounding derivation via the half-integer modulus formula was read; the elementary ODE proof here avoids importing an asymptotic series as an equality.

The highest coefficient is ((2l-1)!!)^2, hence

    1/|h_l(a)| <= a^(l+1)/(2l-1)!!.                            (7)

Also |P_l(mu)|<=1 for -1<=mu<=1. One proof uses the integral representation

    P_l(mu)=(1/pi) integral_0^pi
              [mu+i sqrt(1-mu^2) cos phi]^l dphi,

whose integrand has modulus at most one; the representation follows by expanding the binomial and comparing the Legendre generating function. Therefore the modulus of the lth term in (4) is at most

    t_l=(2l+1)a^(l-1)/(2l-1)!!.

The exact ratio is

    t_(l+1)/t_l=a(2l+3)/(2l+1)^2.

For a=3 and l>=25 this is less than 1/2 and decreases. Truncating after L=24 leaves the UNIFORM full tail bounded by

    T=2*51*3^24/49!! < 10^(-17).                              (8)

Both the ratio inequality and last rational inequality are checked exactly by the certificate. The uniform bound holds at every latitude, not only at the three selected points. Polynomial growth of any fixed Legendre derivative can also be absorbed by the same factorial decay, so the density is smooth.

## 3. Exact finite-head arithmetic

Set r_l=exp(-ia)h_l(a). Formula (5), or the following recurrence, shows r_l is a Gaussian rational at a=3:

    r_0=-i/a, r_1=-1/a-i/a^2,
    r_(l+1)=(2l+1)r_l/a-r_(l-1).

At each rational mu in {-1,1/2,1}, P_l(mu) is rational by

    P_0=1, P_1=mu,
    P_(l+1)=((2l+1)mu P_l-l P_(l-1))/(l+1).

Thus

    S_mu=(-i/a^2)sum_(l=0)^24 i^l(2l+1)P_l(mu)/r_l

is computed in exact rational real and imaginary arithmetic. The finite head of z is exp(-i a(1+mu)) S_mu. For each real rational t=a(1+mu), Taylor's integral remainder gives

    |exp(-it)-sum_(n=0)^80 (-it)^n/n!| <= |t|^81/81!,

because the modulus of every real-variable derivative of exp(-it) is one. Multiplying this error by |Re S_mu|+|Im S_mu| and adding T from (8) gives a rigorous bound on EACH coordinate error. No machine float enters the certificate assertions.

The executable exact_phase_certificate.py checks these strict rational boxes for the actual infinite sum:

| mu | Re z | Im z |
|---|---|---|
| -1 | (5788/10000,5789/10000) | (-21084/10000,-21083/10000) |
| 1/2 | (4112/10000,4114/10000) | (-294/10000,-292/10000) |
| 1 | (-1846/10000,-1844/10000) | (1398/10000,1401/10000) |

Every finite Gaussian rational sum, exponential error bound and total coordinate error is preserved in exact_phase_certificate.json. The raw execution reports ALL EXACT ASSERTIONS PASSED. The earlier floating diagnostic is saved separately and is not a proof premise.

## 4. Convex geometry and every constant-phase repair

Let v_1=z(-1), v_2=z(1/2), v_3=z(1), considered as vectors in R^2, and det(v,w)=Re(v)Im(w)-Im(v)Re(w). Rational interval arithmetic from the above boxes gives

    det(v_1,v_2) in (8499133/10000000,2126237/2500000),
    det(v_2,v_3) in (1301463/25000000,2612633/50000000),
    det(v_3,v_1) in (30766663/100000000,48171/156250).

In particular all three determinants exceed 1/20. The identity

    det(v_2,v_3)v_1+det(v_3,v_1)v_2+det(v_1,v_2)v_3=0

shows that zero is a strictly positive barycentric combination of the three vertices. Their triangle is nondegenerate, since its signed twice-area is the positive sum of the three determinants. The boxes also give |v_i|<3, so each edge has length less than 6. The distance from zero to the line through v_i,v_(i+1) is

    det(v_i,v_(i+1))/|v_(i+1)-v_i| > 1/120.

Since zero is inside the triangle, the closed disk of radius 1/120 lies strictly inside all three defining half-planes and hence strictly inside the triangle. Each real linear functional z -> Re(exp(-i alpha)z) of unit norm therefore has maximum over the three vertices greater than 1/120 and minimum less than -1/120. Multiplication by the positive original k proves assertions1-2.

This tests the stronger alternative of choosing the best constant phase for each obstacle; merely finding a negative real part at one point would not have tested that alternative.

## 5. Strictly positive smooth cancellation weight

Choose one point at each of the three latitudes and disjoint small caps around them. Choose nonnegative smooth functions eta_i supported in the caps and normalized by integral eta_i dS=1. By continuity the three averaged values

    w_i=integral eta_i(x) [q(x)/(k p(x))] dS(x)

can be made arbitrarily close to v_i. Strict positivity of all three cyclic determinants is open, so the caps may be chosen with zero still strictly inside the w_i triangle. There are then positive lambda_i with sum lambda_i w_i=0. The vectors w_1,w_2 are linearly independent.

Let B=integral_(partial D) q/(kp) dS. For a small epsilon>0 solve the two-real-dimensional linear equation

    delta_1 w_1+delta_2 w_2=-epsilon B.

Its solution depends linearly on epsilon, so for sufficiently small positive epsilon, lambda_1+delta_1 and lambda_2+delta_2 stay positive. Define

    b=epsilon+(lambda_1+delta_1)eta_1
                    +(lambda_2+delta_2)eta_2+lambda_3 eta_3.

Then b is smooth, b>=epsilon>0 on the complete sphere, and integral b q/(kp)=0 exactly. This proves assertion3; multiplying by k changes nothing. No finite sampling argument substitutes for this exact continuity and linear-algebra construction.

## 6. The tested variable-phase repair and the actual scalar sign failure

The exact demodulated field F=p^(-1)U satisfies

    Delta F+2ik d.grad F=0,
    F|partial D=0, F=1+O(1/r).

Write F=A+iB. Its real system is

    Delta A-2k d.grad B=0,
    Delta B+2k d.grad A=0.                                     (9)

It is not a scalar real convection-diffusion equation for A. At the shadow pole mu=1, the certified box has Re(q/p)<0. Taylor expansion into the exterior along the normal gives

    Re F(x+s nu)=s Re(q(x)/p(x))+O(s^2)<0

for all sufficiently small s>0. Yet Re F tends uniformly to one at infinity and is zero on the complete sphere. This proves assertion4 and supplies a direct actual-field failure of the tempting maximum-principle step.

The remaining repair is to choose a nonconstant real phase theta and set V=exp(-i theta)F so its boundary normal derivative is nonnegative where the density is nonzero. Substitution gives the EXACT transformed equation

    Delta V+2i(kd+grad theta).grad V
       +[i Delta theta-2k d.grad theta-|grad theta|^2]V=0.       (10)

Thus the phase alignment adds drift and zeroth-order terms. In particular it does not supply a scalar ordered elliptic equation. If theta differs for the two physical fields, their transformed equations differ as well; their common original outer data cannot be compared as data for one unchanged real operator. If theta is cut off near the wall, the original exterior normalization is retained, but the same terms in (10) remain in the cutoff region. A global phase may in addition have topological obstructions, but none is needed for this countertest.

Equation (10) is the fully executed repair audit: it identifies exactly the terms that a proposed variable-phase comparison would have to control. It does not claim that every possible phase-dependent method fails.

## 7. Static-pair scope, first false line, and terminal effect

For the unchanged hypothetical one-active pair, D_j=A_j union C with all original walls and hidden fields retained, one may form F_j=p^(-1)U_j and Q_j=q_j/p on EACH actual wall. The common full outer Cauchy data imply equality of F_1,F_2 and their derivatives in the unbounded common exterior. They do not remove the imaginary coupling in (9), nor give a sign for either Q_j in hidden regions.

The first FALSE line in the tested route is: 'actual coefficient-one plane incidence and outgoingness imply Q_j lies in some closed half-plane through zero.' The ball above satisfies every individual physical hypothesis and refutes that line, including obstacle-dependent rotation. The positive-weight variant is also false by Section5. A pair-specific consequence of exact equality could conceivably be stronger; it has not been ruled out or established here. Thus the theorem does not eliminate any hypothetical same-data pair and must not be presented as doing so.

No old stress/source/moment identity is asserted as the new result. The physical sphere normal density is obtained from the full direct problem, all angular modes and the actual unit plane. The remaining first open arrow is precisely the joint two-density restriction stated in STATEMENT.md. Original uniqueness and an exact original counterpair remain unresolved.

## 8. Reproduction and dependency boundary

Run the already-installed interpreter on exact_phase_certificate.py from this workspace. It uses only Python standard-library fractions, math, pathlib and json, writes exact_phase_certificate.json, and reports the strict rational assertions. No package installation, alternate interpreter, service, external paid API or verifier is needed. The analytic identification with the actual field and the all-l estimate are Sections1-2; the code alone without them would not certify an infinite physical field.

Only standard separation of variables for the actual sphere, Legendre completeness, Taylor's theorem, the explicitly proved radial formulas, elementary convex geometry, and smooth bump functions are used. Native theorem search returned no applicable new theorem; its real outputs and the NIST source search are saved. NIST formulas are stated with all variables and signs above, and the necessary mechanisms are proved. No historical verdict is a premise. No C085 repair theorem, old phase theorem, or source-moment identity is needed for the selected theorem.


# Module III: exact finite rational certificate used in Module II

The following full standard-library program computes exact rational head enclosures. Its all-degree analytic tail and physical interpretation are proved in Module II, so its finite output is not a substitute for the actual complete response. Two separate nonauthor roles executed byte-identical copies successfully; those reports are evidence records, not proof premises.

```python
"""Exact rational enclosure of the ACTUAL infinite-series sphere density.

No floating-point number is used in any assertion.  See PROOF.md for the
analytic infinite-tail bound and the identification with the physical field.
"""
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path
import json

def add(z,w): return (z[0]+w[0],z[1]+w[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def scale(z,c): return (c*z[0],c*z[1])
def div(z,w):
    n=w[0]*w[0]+w[1]*w[1]
    assert n>0
    return ((z[0]*w[0]+z[1]*w[1])/n,(z[1]*w[0]-z[0]*w[1])/n)
def ipow(l): return ((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))[l%4]
def interval_mul(a,b):
    c=[a[i]*b[j] for i in (0,1) for j in (0,1)]
    return (min(c),max(c))
def interval_sub(a,b): return (a[0]-b[1],a[1]-b[0])
def det_box(z,w): return interval_sub(interval_mul(z[0],w[1]),interval_mul(z[1],w[0]))
def exponential_minus_i(t,N=80):
    # Taylor theorem in the real variable t; every derivative has modulus 1.
    z=(F(0),F(0))
    for n in range(N+1): z=add(z,scale(ipow(-n),t**n/F(factorial(n))))
    return z,abs(t)**(N+1)/F(factorial(N+1))

a=F(3); L=24
rs=[(F(0),-1/a),(-1/a,-1/a**2)] # h_l(a)=exp(ia)*r_l
for l in range(1,L): rs.append(add(scale(rs[-1],F(2*l+1)/a),scale(rs[-2],F(-1))))
# Independently check the exact positive modulus-square identity for each
# retained term.  Its all-l proof is given in PROOF.md.
for l,r in enumerate(rs):
    expected=sum(F(factorial(2*m)*factorial(l+m),2**(2*m)*factorial(m)**2*factorial(l-m))*a**(-2*m-2) for m in range(l+1))
    assert r[0]**2+r[1]**2==expected

n=L+1
first_tail=F(2*n+1)*a**(n-1)/F(prod(range(1,2*n,2)))
ratio=a*F(2*n+3,(2*n+1)**2)
assert ratio<F(1,2)
tail=2*first_tail
assert tail<F(1,10**17)

mus=[F(-1),F(1,2),F(1)]
coarse=[[(F(5788,10000),F(5789,10000)),(F(-21084,10000),F(-21083,10000))],
        [(F(4112,10000),F(4114,10000)),(F(-294,10000),F(-292,10000))],
        [(F(-1846,10000),F(-1844,10000)),(F(1398,10000),F(1401,10000))]]
rows=[]
for mu,box in zip(mus,coarse):
    ps=[F(1),mu]
    for l in range(1,L): ps.append((F(2*l+1)*mu*ps[-1]-F(l)*ps[-2])/F(l+1))
    s=(F(0),F(0))
    for l in range(L+1): s=add(s,scale(div(ipow(l),rs[l]),F(2*l+1)*ps[l]))
    s=mul((F(0),-1/a**2),s)
    e,er=exponential_minus_i(a*(1+mu))
    z=mul(e,s)
    error=(abs(s[0])+abs(s[1]))*er+tail
    intervals=[(c-error,c+error) for c in z]
    for c,b in zip(intervals,box): assert b[0]<c[0]<=c[1]<b[1]
    rows.append({'mu':str(mu),'finite_sum':[str(c) for c in s],
                 'exponential_remainder':str(er),'total_coordinate_error':str(error),
                 'coarse_boxes':[[str(c) for c in b] for b in box]})

dets=[det_box(coarse[j],coarse[(j+1)%3]) for j in range(3)]
assert all(d[0]>F(1,20) for d in dets)
# All three vertices have norm < 3, so every edge has length < 6.
# The three positive oriented determinants put 0 strictly inside, and its
# distance from every side is > (1/20)/6 = 1/120.
for z in coarse:
    assert sum(max(abs(c) for c in b)**2 for b in z)<9

out={'classification':'EXACT_RATIONAL_CERTIFICATE_WITH_PROVED_INFINITE_TAIL',
     'a':str(a),'L':L,'exponential_order':80,'tail_bound':str(tail),
     'rows':rows,'cyclic_determinant_intervals':[[str(c) for c in d] for d in dets],
     'certified_closed_disk_radius':'1/120','assertions':'ALL PASSED'}
Path(__file__).with_name('exact_phase_certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('ACTUAL SPHERE PHASE CERTIFICATE: ALL EXACT ASSERTIONS PASSED')
print('a=3, L=24, exponential Taylor degree=80; infinite tail < 10^-17')
for row in rows: print('mu='+row['mu']+' boxes='+str(row['coarse_boxes']))
print('cyclic determinant intervals:',[[str(c) for c in d] for d in dets])
print('Closed disk B(0,1/120) lies strictly inside the three-value convex hull.')

```


# Appendix A: complete exact old filled-component statement and proof

# Module 0a: exact old original-pair reduction statement

## Part II (author R3)

# Original-pair filled-component recombination and one-active-component reduction

This is a complete proposed scoped theorem, with author proof in PROOF_v2.md. It is not a solution of the original uniqueness problem. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; no independent verifier has been called by this author.

Fix the original k>0, d in S^2 and coefficient-one incident p(x)=exp(ik x dot d). For j=1,2 let D_j be bounded open one-sided C-infinity obstacles with connected exteriors G_j=R^3\closure(D_j), and let U_j=p+u_j^s be their actual sound-soft fields, zero on their complete boundaries Gamma_j, with outgoing scattered parts. Assume equality of their full complex far fields. No connectedness, nesting, transversality, finite intersection decomposition, regularity of artificial boundaries, or spectral restriction is imposed. Let E be the unbounded component of G_1 intersect G_2, and put K=R^3\E, the compact filled union.

1. K has finitely many compact connected components K_1,...,K_N. Distinct components have positive distance. Each complete original material component and its closure belongs to exactly one K_alpha. Every bounded original common-fluid component H has closure contained in one K_alpha. The complement of each K_alpha is connected. There are mutually closure-disjoint bounded smooth artificial open enclosures B_alpha with K_alpha compactly contained in B_alpha and complete boundary(B_alpha) contained in E. The B_alpha need not be ball-shaped or have connected boundary.

2. Put D_{j,alpha}=D_j intersect K_alpha; this is a union of complete components of D_j. For any choices sigma_alpha in {1,2}, define

   D_sigma=union_alpha D_{sigma_alpha,alpha}.

   Then D_sigma is an admissible actual obstacle for the same coefficient-one p and has exactly the original full complex far field. Its entire field is obtained on the open cover of its exterior by using the common U_1=U_2 on E and the actual U_{sigma_alpha} on B_alpha intersect G_{sigma_alpha}. These definitions agree on all overlaps with all derivatives. Its complete material wall and material normal trace are inherited from the selected original field in each enclosure. If exactly m filled components have D_{1,alpha} unequal to D_{2,alpha}, these choices produce exactly 2^m distinct obstacles. If either original obstacle is nonempty, EVERY constructed D_sigma is nonempty. Thus the conclusion respects a convention requiring nonempty obstacles; if the empty obstacle is permitted, the both-empty original pair is the trivial exceptional case.

3. For any differing component alpha, compare D_1 with

   D^(alpha)=D_{2,alpha} union C_alpha,
   C_alpha=union_{beta unequal alpha} D_{1,beta}.

   This is a distinct same-data pair. All of C_alpha remains as an unchanged physical obstacle in both members. The filled union of this new pair is exactly K_alpha union closure(C_alpha). Its connected components are K_alpha and the individual closures of the unchanged original components making up C_alpha. Thus this new pair has exactly one filled component on which its two material configurations differ. Consequently, ruling out all such one-differing-filled-component pairs with arbitrary unchanged physical background is equivalent to original full-class uniqueness. This conclusion does not authorize deletion of the background or replace its illumination by the free plane.

4. Every original bounded common-fluid component H is retained WHOLE by every D_sigma: H intersect G_{D_sigma}=H. Its selected field is exactly the original U_{sigma_alpha} when closure(H) lies in K_alpha, retaining both the actual value and the same-oriented derivative. In particular this automatic recombination never splits an original disagreement component, and boundary(D_sigma) intersect H is empty. Even when m>=2 supplies nonendpoint candidates, it supplies no new face in H and does not force the split premise or foreign attachment of C083-E.

5. Let W_j be the original fields extended by zero into their original solids, W_sigma the analogous constructed physical extension, L=Delta+k^2, and q_j=partial_{nu_j}U_j with nu_j pointing from material into fluid. For each alpha there is a compactly supported Lipschitz field w_alpha equal to W_2-W_1 on K_alpha and zero elsewhere, and

   L w_alpha = q_2 dS_(Gamma_2 intersect K_alpha)
                 -q_1 dS_(Gamma_1 intersect K_alpha),
   W_sigma=W_1+sum_(alpha with sigma_alpha=2) w_alpha.

   Both source sets are unions of COMPLETE original boundary components, and every unchanged material source is retained. If the two material configurations differ in K_alpha, both w_alpha and L w_alpha are nonzero. Nevertheless each source difference has zero pairing with every entire Helmholtz test. This last moment identity is a consequence of the actual compact difference and is not used to erase the source. No values are assigned to an original physical field inside its own obstacle.

The theorem does not construct the first original pair, eliminate the single active component, force any third zero wall, or prove full uniqueness. The first open physical arrow after the reduction is exclusion or construction of one differing filled component in the presence of the unchanged actual background.


The filled-K definitions, elementary topology, open-gluing method and compact source-moment identities are carried tools, not separately claimed advances. The additional scope is arbitrary-contact physical recombination and the exact one-active-filled-component reduction with all physical background retained.




---

# Module 0a continued: exact complete old reduction proof

## Proof module II

# Proof of filled-component recombination for the original physical pair

## Dependency boundary and objects

The theorem in STATEMENT_v2.md is the complete selected statement. All fields below belong to the hypothetical original same-data pair or to obstacles explicitly constructed from it. No candidate wall or field is assumed realized without its construction. The original full-class problem remains unresolved.

The exact local input read is data/c018_original/C018_NATIVE_LEAD_001.md. The full current USER_ATTACHMENT and the exact staged C033_P.md were read. C033's no-transverse-contact reduction is not assumed in this proof. Its physical open-gluing and signed-source techniques are antecedents. Version 2 uses the original connected exteriors and first exits from the artificial enclosures to prove all newly constructed exterior connectivity; it does not require an additional Jordan-separation or solid-collar theorem. C033's exposed-contact restrictions, rational angles and finite-order argument are not needed. The complete staged B4_CARRYING_FOUNDATIONS.md supplies local smooth Dirichlet regularity, Lipschitz zero extensions and the constant-coefficient Rellich/continuation statements; the portions used are restated below. No historical accepted verdict is a premise.

The ordinary smooth tools used are: a compact set contained in an open set admits a compactly supported smooth cutoff equal to one on a neighborhood of the compact set; a smooth real-valued function on R^3 has a regular value in every nonempty interval of values after removing its measure-zero set of critical values; the inverse function theorem makes a compact regular level a smooth compact surface. The latter is the standard scalar Sard theorem, with domain dimension three, target dimension one and C-infinity regularity. These tools only produce artificial enclosures; their boundaries are not physical walls or asserted zero surfaces.

## Lemma 1. Finite complete original material components

For an admissible D, there are finitely many connected material components, their closures are mutually disjoint, and the boundary of each is a union of complete connected components of boundary(D). Each material component has its inherited one-sided C-infinity boundary. The proof below does not require connectedness of an individual material boundary or of an individual component's exterior.

Proof. A compact smooth boundary manifold has finitely many connected components: manifold components are open, so compactness supplies a finite subcover of the cover by its components. At each original boundary point a sufficiently small one-sided chart has a connected interior half-chart. This half-chart belongs to exactly one component of D. The assignment is locally constant along boundary(D), hence constant on each complete connected boundary component.

Every nonempty bounded open component C of D has a boundary point. Its boundary lies in boundary(D): a small ball contained in D at any putative boundary point inside D would be connected, meet C and hence belong to C, a contradiction. At a point of boundary(C), the original interior half-chart meets C and belongs to C. Consequently at least one complete connected original boundary component is assigned to C. Distinct C cannot receive the same boundary component, so there are finitely many material components. The same chart argument shows that the entire boundary of C is exactly a union of assigned original boundary components and inherits their smooth one-sided charts.

If two distinct material closures met, the common point could not lie in D by the preceding ball argument and would lie on boundary(D). Its connected interior half-chart would meet both components and make them identical. Thus all distinct closures are disjoint. They are compact and finite in number, so their mutual distances are positive. Connectedness of every material closure follows from connectedness of the material component itself. The empty obstacle has no components and satisfies these finite-family assertions vacuously. QED.

## Lemma 2. Finite compact filled components without intersection regularity

Let F=closure(D_1) union closure(D_2), and E be the unbounded component of R^3\F. Put K=R^3\E. Then K is compact and has finitely many connected components. Each bounded component H of R^3\F has closure contained in a single component of K and has nonempty boundary contained in F. Each component of K contains the closure of at least one complete original material component.

Proof. Outside a ball containing F, the common fluid is connected and belongs to E. Thus K is bounded; it is closed because E is open. There are finitely many original material closures by Lemma 1. Their finite union F therefore has finitely many connected components, even if opposite original walls have infinitely many intersections.

Every component H of the open set R^3\F is open. To check that boundary(H) subset F, take a putative boundary point outside F. A sufficiently small ball around it is disjoint from F and connected. Because it meets H, it lies in that same open component and puts the alleged boundary point in H, a contradiction. A bounded nonempty H has nonempty boundary. Its closure is connected and is contained in K when H is not E. Thus closure(H) meets F and lies in one component of K.

Every point of K either lies in F or in one of these bounded H. In the first case its K-component contains an F-component and hence an original material closure. In the second case closure(H) connects it to an F-point and hence to such a closure. Distinct components of K cannot contain the same connected original closure. There are finitely many such closures, so there are finitely many K-components, at most their number. Components of a compact set are closed and hence compact. Distinct members of this now FINITE family have positive distance. This argument does not assume finitely many H, finite perimeter of K, local connectedness of K, or finite decomposition of the wall intersections. QED.

Write these components as K_alpha. Every original material closure lies in one K_alpha by connectedness. Define F_alpha=F intersect K_alpha and D_{j,alpha}=D_j intersect K_alpha. F_alpha is the finite union of the complete original closures assigned to that component, and D_{j,alpha} is the corresponding union of complete open components. In particular D_{j,alpha} is open; its notation as intersection with a closed set does not create a partial material component.

## Lemma 3. Each filled component is itself filled; smooth enclosures exist

For each alpha, R^3\K_alpha is connected, and K_alpha is precisely the complement of the unbounded component of R^3\F_alpha. There are bounded smooth open enclosures B_alpha, with K_alpha compactly contained in B_alpha, whose closures are mutually disjoint and whose complete boundaries lie in E.

Proof. Suppose R^3\K_alpha had a bounded component V. Its boundary is contained in K_alpha by the same open-component argument as above. The connected unbounded set E lies in the unbounded component of R^3\K_alpha, so V is disjoint from E and therefore contained in K. The connected closure(V) is contained in K, meets K_alpha along its nonempty boundary, and contains a point outside K_alpha. This contradicts maximal connectedness of K_alpha. Thus the complement is connected.

If x belongs to K_alpha\F_alpha, it lies in a bounded original common-fluid component H. Its closure lies in K_alpha and its boundary is contained in F_alpha. It is a component of R^3\F_alpha as well: it is connected and open there, and closed relative to that complement because its boundary is in F_alpha. Consequently x cannot join infinity in R^3\F_alpha. On the other hand every point outside K_alpha can join infinity in the connected open set R^3\K_alpha, which avoids F_alpha. Hence the filled hull of F_alpha is exactly K_alpha.

Choose pairwise closure-disjoint bounded open neighborhoods N_alpha of the finitely many positively separated compacts K_alpha. Choose chi_alpha in C_c^infinity(N_alpha), with 0<=chi_alpha<=1, equal to one on a neighborhood of K_alpha. For a regular value t_alpha in (0,1), the open superlevel set {chi_alpha>t_alpha} is bounded with smooth compact boundary, contains K_alpha in its interior, and has closure in N_alpha. The connected K_alpha lies in a single component of this superlevel set; use that component for B_alpha. Its boundary is a union of components of the compact regular level, so is smooth and compact. Its closure is disjoint from all other B_beta closures. No point of boundary(B_alpha) belongs to K_alpha, since chi_alpha=1 near K_alpha, or to any other K_beta, since B_alpha is inside N_alpha. Hence the WHOLE artificial boundary lies in E. A neighborhood of that boundary also lies in E by compactness. Possible holes in B_alpha do not affect any subsequent argument. QED.

## Lemma 4. Full physical recombination on an open cover

The fields of the original pair agree on E. For every selection sigma, the material D_sigma in the statement is admissible, and its physical field is obtained by the stated open gluing.

Proof. The difference of the original scattered fields is outgoing outside a sphere and has zero full far field. In its outgoing spherical harmonic expansion every coefficient is a nonzero fixed normalization factor times the corresponding far-field coefficient. Thus every coefficient vanishes and the difference is zero outside that sphere. Constant-coefficient Helmholtz solutions are real analytic in their true domains, so continuation on the connected E gives U_1=U_2 there. This says nothing about a bounded H. These are precisely the Rellich/continuation facts in the staged B4 carrying foundations F2-F3; no equality on H is assumed.

D_sigma is a finite union of selected COMPLETE original smooth solids. Within each K_alpha they all come from one original obstacle, so their closures are disjoint by Lemma 1. Across different K_alpha their closures are positively separated by Lemma 2. Thus D_sigma is bounded, open and one-sided C-infinity, allowing a temporarily empty material choice. Its exterior connectivity is proved directly below, using only the ORIGINAL connected exteriors.

Put G_sigma=R^3\closure(D_sigma). Its following sets form an open cover:

    E, and B_alpha intersect G_{sigma_alpha} for alpha=1,...,N.

Indeed E avoids both original solids and is contained in G_sigma. A point of B_alpha intersect G_{sigma_alpha} avoids all selected material in K_alpha and, by disjoint enclosures, all selected material in other components. Conversely a point of G_sigma outside E belongs to a unique K_alpha. Since it avoids the selected original closures there, it belongs to G_{sigma_alpha} and hence to the indicated cover member. This argument also covers points on an unselected original wall: the selected original field is used only when that point lies in its true open exterior.

The same geometry proves G_sigma connected without regularity of K_alpha. If x belongs to G_sigma outside E, then x belongs to K_alpha compactly contained in B_alpha for one alpha and to the connected original exterior G_{sigma_alpha}. Choose a continuous path in that original exterior from x to a point outside closure(B_alpha). Let t_0 be its first exit time from B_alpha. For t<t_0 the path is in B_alpha intersect G_{sigma_alpha}, hence in G_sigma; at t_0 it lies on boundary(B_alpha), which is contained in E. Concatenate this initial segment with a path inside connected E to a common far point. Points already in E need only the latter path. Thus every exterior point reaches E, proving G_sigma path connected. This includes every retained hidden pocket and every possible hole of an artificial enclosure; none is omitted.

On E define F_sigma to be their common field. On B_alpha intersect G_{sigma_alpha} define it to be the actual U_{sigma_alpha}. Enclosures are mutually disjoint, and every other overlap lies in E, where the fields coincide on an OPEN SET. Thus all derivatives, in particular value and the SAME-ORIENTED normal derivative across any artificial interface, agree. The fields glue to one smooth homogeneous Helmholtz solution on ALL of G_sigma. This is open gluing, not gluing zero traces alone.

Every selected complete material boundary lies inside its corresponding B_alpha. In a complete exterior collar the glued field is the corresponding original U_j. Its entire Dirichlet trace is therefore zero, and its physical normal derivative is the original q_j. At infinity F_sigma equals the original U_1=p+u_1^s. Thus F_sigma-p is outgoing and has the same entire complex far-field function, with unchanged coefficient-one p, k and d.

This explicit solution is the actual direct scattering field. For completeness, the difference between two such solutions would be outgoing with zero full Dirichlet trace. The imaginary part of the Green identity on the exterior truncated by a sphere has zero inner-wall contribution and, in the radiation limit, outer contribution k times the squared L2 norm of the far field. It is zero, so the far field is zero; Rellich and continuation in connected G_sigma give zero difference. No interior-eigenvalue condition was used.

We now remove the temporarily allowed empty choice whenever either original obstacle is nonempty. If a constructed D_sigma were empty, its constructed total would be an entire Helmholtz field p+s with s entire and outgoing. The same imaginary Green identity on a ball, with no inner boundary, forces s to have zero far field, and Rellich/continuation gives s=0. Thus F_sigma=p and its common far field is zero. Each original scattered field then has zero far field and vanishes throughout connected G_j, so U_j=p there. But p(x)=exp(ik x dot d) is nowhere zero on real space and cannot have zero trace on the boundary of any nonempty bounded original obstacle. This contradicts the assumed nonempty original member. Hence every hybrid is nonempty in that case. If both original obstacles are empty and the convention permits that object, the construction consists of the single empty obstacle and is trivial. The theorem therefore respects a convention that admissible obstacles must be nonempty.

Let m be the number of components with D_{1,alpha} unequal to D_{2,alpha}. Two choice strings differing on one of these components yield different material there, since the K_alpha are disjoint. Equal local configurations contribute no choice. Hence exactly 2^m distinct D_sigma are obtained. QED.

## Lemma 5. Reduction to one differing filled component with background retained

For any active alpha, the original D_1 and D^(alpha)=D_{2,alpha} union C_alpha form the pair stated in assertion 3, and their filled union is exactly K_alpha union closure(C_alpha).

Proof. Lemma 4 gives D^(alpha), its physical field and data. It is distinct from D_1 by the active assumption. The material in every other original K_beta is exactly D_{1,beta} in BOTH new members; all those components are retained with their actual physical boundary conditions.

Let C=C_alpha and F'=closure(D_1) union closure(D^(alpha))=F_alpha union closure(C). The set closure(C) is a finite union of original smooth-solid closures, mutually separated and separated from K_alpha. The complement T'=R^3\(K_alpha union closure(C)) is connected by a first-exit argument in an ORIGINAL exterior. It contains E. If x belongs to T' outside E, it lies in some K_beta with beta unequal to alpha. Since all of D_{1,beta} is retained in C and all other original D_1 components lie in other K-components, x belongs to G_1. Follow a path in connected G_1 until its first exit from B_beta. Before that exit it avoids C because the only C material in B_beta is D_{1,beta}; it also avoids K_alpha because the enclosures are disjoint. The exit lies on boundary(B_beta) subset E. Concatenating a path in E shows that every point of T' joins the common far region in T'. Thus T' is connected, lies in R^3\F', and is contained in its unbounded component E'. No collar or boundary regularity of K_alpha is used.

No point of F' belongs to E'. Every point of K_alpha\F_alpha lies in a bounded component H of R^3\F_alpha whose whole boundary lies in F_alpha, as proved in Lemma 3. Such an H is disjoint from closure(C); it remains a bounded component of R^3\F' and cannot reach E'. Therefore

    E'=R^3\(K_alpha union closure(C)).

The right-hand complement is connected by the preceding argument, so no other component is hidden in this assertion. The compact filled union is exactly K_alpha union closure(C). Its connected components are K_alpha and the separated individual C closures. Only on K_alpha do the two new material configurations differ. This retains any unchanged/shared original component inside K_alpha too; those are not removed by naming K_alpha active.

If a distinct original pair exists, at least one alpha is active and this construction supplies a distinct pair in the asserted one-active-filled-component class. Conversely that class is a subclass of the original class. Hence uniqueness for it, with arbitrary actual background C and its sources kept, is equivalent to full uniqueness. The proof never constructs a first pair without the hypothetical pair premise. QED.

## Lemma 6. Every old hidden pocket is retained whole

Let H be any bounded component of G_1 intersect G_2. It lies wholly in one K_alpha and is contained in both original exteriors. Since every selected material point belongs to D_1 union D_2, H misses every selected closure as well: more explicitly, H is open and avoids closure(D_1) union closure(D_2), which contains closure(D_sigma). Hence H subset G_sigma and H intersect G_sigma=H. On all of H the open-cover construction chooses U_{sigma_alpha}. Its actual value and derivative are retained, whether or not it agrees with the other original field there. Also boundary(D_sigma) is a union of original boundaries, so boundary(D_sigma) intersect H is empty.

Thus the construction has COVER and is an actual pure selection, but no disagreement pocket is cut into two retained components. This remains true for every nonendpoint hybrid when m>=2. The construction does not supply a maximal new face inside H or C083-E's actual split premise. This is a theorem about the automatic operation just proved, not a claim that no other complete zero-wall candidate could ever exist. QED.

## Lemma 7. Complete localized source differences

The original zero extensions W_j are locally Lipschitz and satisfy

    L W_j=q_j dS_Gamma_j,
    q_j=partial_{nu_j} U_j,

where the normal points from material into fluid. These exact facts are carried by B4 foundations F1 and the full signed-source argument in C033. Here is the sign check: when the exterior equation is integrated against a compact test, the exterior-domain outward normal at its inner wall is -nu_j. Since the value trace is zero, Green's identity leaves +q_j times the test. There is no value-jump/double-layer term for an ORIGINAL physical zero extension. Smooth exterior regularity gives bounded local first derivatives, and zero trace makes the first weak derivatives equal the exterior derivatives extended by zero; this proves the local Lipschitz assertion. No homogeneous extension through material is claimed.

Choose smooth eta_alpha compactly supported in B_alpha, equal to one on a neighborhood of K_alpha. Set

    w_alpha=eta_alpha (W_2-W_1).

Since W_2-W_1 is identically zero on E, w_alpha equals that difference on K_alpha and is zero elsewhere, independently of eta_alpha. It is compactly supported and Lipschitz. The derivatives of eta_alpha are supported outside K, entirely in E where the difference and every derivative vanish. Thus the distributional product rule has no cross terms, and

    Lw_alpha=eta_alpha(LW_2-LW_1)
      =q_2 dS_(Gamma_2 intersect K_alpha)
        -q_1 dS_(Gamma_1 intersect K_alpha).

Each surface set is a union of COMPLETE original boundary components, because their full solid closures were assigned to K_alpha. Genuine common-wall sources are combined with their actual signs and are not individually erased. The identity W_sigma=W_1+sum_(sigma_alpha=2)w_alpha follows on E and on every K_alpha from the already-constructed actual field, hence globally by continuity. Applying L retains all unchanged sources.

For clarity, inside K_alpha the compact difference has the following true-domain values:

| Open region | W_2-W_1 |
|---|---|
| D_1 intersect D_2 | 0 |
| D_1 intersect G_2 | U_2 |
| D_2 intersect G_1 | -U_1 |
| a common-fluid component H | U_2-U_1 |

Joint-wall points are covered by continuity of the original zero extensions. Both the value and same-oriented normal derivative of U_2-U_1 on any cap inside H remain in w_alpha. No integration over an incomplete boundary of H, no deletion of a cap and no evaluation of U_j inside D_j occurs. The enclosing artificial boundaries lie entirely in E, where BOTH the difference and its normal derivative vanish. The outer-sphere nonhomogeneous incidence is retained by F_sigma=U_1 near infinity; equivalently (partial_r-Lambda_out)F_sigma=(partial_r-Lambda_out)p on such a sphere, with Lambda_out the exterior outgoing Dirichlet-to-Neumann operator there. Only the difference cancels that incident term.

If local material configurations differ, their regular-open one-sided geometry gives a nonempty open set of either D_{2,alpha}\closure(D_{1,alpha}) or the reverse difference. To justify this point, a difference point on the other boundary has an original exterior half-chart, and the first open material contains a smaller ball about it; their intersection contains an open strict difference. On that strict difference w_alpha is plus or minus an actual U_j. Such a field cannot vanish on any open subset of its connected exterior: continuation would make it identically zero, whereas U_j=p+O(1/|x|) is nonzero along a sufficiently distant sequence. Thus w_alpha is nonzero. If Lw_alpha were zero, interior elliptic regularity and analyticity would make this compactly supported weak solution an entire analytic Helmholtz field; its exterior zero open set would force it to vanish everywhere. Hence Lw_alpha is also nonzero.

Finally, for every entire Helmholtz test v choose a smooth cutoff equal to one near support(w_alpha). Distributional integration by parts moves L to v on that neighborhood and gives <Lw_alpha,v>=0. This exact identity is automatic for a compact field. The significant prior step is that w_alpha was proved to be the difference of two actual physical obstacles after one-component replacement; no inference from vanishing moments to vanishing source is made. QED.

## Main scoped theorem

The complete theorem is exactly STATEMENT_v2.md. Lemmas 1-3 prove its geometry, Lemma 4 its physical construction, Lemma 5 its full-class one-active-component reduction, Lemma 6 its limitation concerning original hidden pockets, and Lemma 7 all source and Cauchy assertions. These prove the selected statement without a pre-assumed candidate WALL, without excluding transverse contacts and without finite decomposition of smooth-wall intersections. Neither the filled-K definition, its elementary component topology, the open-gluing method nor compact source-moment identities is credited as a new mechanism. The claimed additional scope is the arbitrary-contact physical recombination and exact reduction to one active filled component with all unchanged material and sources retained, together with the proof that this automatic operation cannot force an old hidden pocket to split.

## First open physical arrow and reproducibility

The first open arrow is: exclude or construct an equal-data pair differing on one connected filled component while retaining the arbitrary unchanged physical background. Neither nested shell ambiguity nor the transverse-contact case inside that component has been excluded. This theorem removes extraneous independent clusters from a hypothetical ambiguity by choosing their FIRST material configuration in both members; it does not delete their scattering or turn the active component into a free-space isolated problem.

Reproduce by reading the exact original input and the staged carrying foundations, then checking Lemmas 1-7. This is a symbolic proof with no numerical claims or hidden runtime. The author's independent-verifier invocation is prohibited by assignment; no verifier acceptance is claimed. Rejected routes and hostile tests are preserved separately in ATTEMPTS_AND_TESTS.md.




---



# Appendix B: complete exact actual physical foundations

# Exact complete B4 carrying foundations

# Carrying foundations for the B4 rough-defect theorem

This is the complete dependency boundary intended to accompany PROOF.md. No artificial defect or nonzero-component boundary is assumed regular anywhere. All up-to-boundary regularity below concerns an ORIGINAL physical C-infinity wall only. The predecessor argument actually read in full is `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2; the old phase strategy is `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. Their verifier verdicts are not premises.

## F1. Smoothness on the original wall and a Lipschitz zero extension

**Statement.** Let D be a bounded open set with compact one-sided C-infinity boundary and let G=R^3 minus closure(D) be connected. Let U be its physical Dirichlet total field for a smooth entire incident Helmholtz wave. On every bounded exterior piece U belongs to H^1, its trace is zero on boundary(D), and U is C-infinity locally up to that boundary from G. On every fixed ball the function W equal to U in G and zero on closure(D) belongs to W^{1,infinity} and has a Lipschitz continuous representative. No claim that W solves the homogeneous Helmholtz equation across the wall is made.

**Argument.** The physical weak Dirichlet solution has the local H^1 regularity and the specified trace. In a boundary chart flatten the physical C-infinity wall to x_3=0 and its exterior to x_3>0. The pulled-back equation has smooth coefficients, real uniformly positive definite principal matrix (a_{ij}), bounded lower-order terms, and a_{33} uniformly separated from zero on a smaller chart. The Dirichlet trace on x_3=0 is zero. Tangential difference quotients preserve that trace. Testing the weak equation by the compactly supported function -delta_{-h}(chi^2 delta_h U), with the difference quotient in x_1 or x_2, gives a uniform L^2 bound for grad(delta_h U): principal ellipticity bounds its squared norm; derivatives of the smooth coefficients and cutoff produce terms bounded by a small multiple of that norm plus a constant times the local H^1 norm. Cauchy's inequality absorbs the small multiple. Letting h tend to zero supplies all second derivatives having at least one tangential differentiation. In nondivergence form the equation solves for a_{33} partial_3^2 U using these derivatives and bounded first-order terms, so the remaining second normal derivative is in L^2. Repeating the tangential quotient argument after differentiating, and then solving the differentiated equation for successive normal derivatives, yields H^m on smaller half-charts for every integer m. Sobolev embedding gives C^r for each fixed r. Away from the wall the same argument is ordinary interior regularity.

In particular U and grad U are bounded on each smaller compact half-chart and U=0 continuously on its flat boundary. Extend U by zero to the other half-chart. Integration by parts against a compactly supported test function produces no value jump, since its boundary trace is zero. Its weak first derivatives are therefore the exterior derivatives extended by zero, and are bounded. In the physical chart the same W^{1,infinity} statement follows by the smooth coordinate map. A finite cover of the compact physical wall and interior charts gives W in W^{1,infinity} on an enclosing ball. Mollify W on a slightly larger ball: the mollified functions have a common gradient bound and converge locally uniformly to its continuous representative, proving the Lipschitz bound by integration along segments. This argument remains valid for any number of original obstacle components; no connectedness of D or its boundary enters.

Only first derivatives of W have been used. Its second derivatives generally carry the genuine normal surface source. The proof never sets that source to zero or uses W as a homogeneous continuation through D.

## F2. Interior analyticity and continuation

**Statement.** A real or complex solution of (Delta+k^2)v=0 on a connected open subset O of R^3 is real analytic. If it vanishes on a nonempty open subset, it vanishes throughout O. A real linear combination of its real and imaginary parts obeys the same assertion. Products and derivatives, such as Im(conj(v) partial_d v), are real analytic as functions, so the ordinary identity theorem applies to them as well.

**Argument.** By interior regularity v is smooth. Around any point choose a ball whose closure lies in O and a smaller concentric ball. Green's formula expresses v at points of the smaller ball as a boundary integral of v and its normal derivative against Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its source normal derivative. Evaluation and source points remain separated. These kernels are real analytic in x on a fixed neighborhood of the smaller ball, with uniformly convergent differentiated local power series there. The boundary data are smooth on a compact sphere, so integrating those series proves local real analyticity. A connected open set is path connected; a compact path is covered by finitely many overlapping interior balls. The identity of analytic expansions propagates a zero open set along that chain. The same identity theorem for arbitrary real-analytic functions gives the assertion about products.

## F3. Outgoing far-field expansion, Rellich uniqueness and legal comparison domain

**Statement.** Let s solve Helmholtz outside a ball and satisfy the outgoing Sommerfeld radiation condition. In the standard normalization its expansion and first derivative are

    s(r theta)=exp(ikr) f(theta)/r + O(r^-2),
    grad s(r theta)=ik theta exp(ikr) f(theta)/r + O(r^-2),

uniformly in theta, with a smooth f. If f=0, then s=0 outside that ball. If s solves Helmholtz on a connected larger domain, it vanishes on that domain. Therefore equal far fields of two original obstacles imply equality of the scattered fields on the UNBOUNDED connected common exterior and nothing here asserts equality in other common-exterior components.

**Argument.** On a sphere enclosing all singularities, expand s into the complete orthonormal spherical harmonics Y_lm. Each radial coefficient satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

Its two independent solutions are h_l^(1)(kr) and h_l^(2)(kr). The outgoing radiation condition excludes the second, so the coefficient is c_lm h_l^(1)(kr). For each fixed degree,

    h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2).

Equivalently, outgoing Green representation on a fixed enclosing sphere S_R, with radial outward normal nu, is

    s(x)=integral_{S_R}[s(y) partial_nu_y Phi_k(x-y)
                       -Phi_k(x-y) partial_nu s(y)] dS_y,
    |x|>R.

This formula follows by Green's identity in the exterior annulus; the outer contribution vanishes on taking the radiation limit, or mode by mode from the preceding outgoing radial solution and its Wronskian. The fixed sphere carries smooth data. Expanding the separated kernel for x=r theta gives

    Phi_k(r theta-y)=exp(ikr)exp(-ik theta dot y)/(4pi r)+O(r^-2),

with uniform differentiated remainders for y in S_R. Applying it to the fixed-sphere integral proves the displayed uniform far-field and first-derivative formulas. It also identifies the l,m coefficient of f with c_lm(-i)^(l+1)/k. If f=0, every c_lm is zero, so harmonic completeness makes s zero outside S_R. This uses each fixed degree, with no exchange of a large-degree and large-radius limit. F2 then continues equality only in a connected domain on which the compared fields are both actually defined.

For two obstacles choose S_R around both. Their scattered difference is outgoing outside it and its far field is zero. The difference is zero outside S_R and solves Helmholtz on G_infinity, so F2 gives zero throughout G_infinity. Bounded overlap pockets are not included in this step. Any other fixed common far-field normalization differs by a fixed known nonzero convention factor and gives the same equality conclusion.

For completeness the standard direct uniqueness needed to identify an explicit outgoing Dirichlet field is as follows: for an outgoing homogeneous solution with zero whole physical Dirichlet trace, integrate its equation against its complex conjugate in the exterior truncated at S_R. The imaginary boundary identity has zero inner-wall term, and its outer limit equals k integral_{S^2}|f|^2. Thus f=0; the argument above and F2 give zero field. With no inner wall the same argument proves that an entire outgoing Helmholtz solution is zero.

## F4. Why the original plane forbids constant phase and gives a forward current at infinity

For the original coefficient-one plane, p_d=exp(ik x dot d), grad p_d=ik d p_d. F3 gives s=O(1/r), grad s=O(1/r), hence

    Im(conj(p_d+s) grad(p_d+s)) dot d = k+O(1/r).

Also if Im(exp(-i alpha)U)=0 on an open subset of connected G_D, F2 gives that identity everywhere. For any e perpendicular to d, x=c d+R e remains in G_D for all large R, and F3 gives

    0=lim_{R->infinity} Im(exp(-i alpha)U(c d+R e))=sin(kc-alpha).

This cannot hold for every real c because k>0. Thus no nonempty exterior open set has a constant complex phase. This is precisely where the traveling coefficient-one plane, rather than a real standing wave or arbitrary entire incidence, enters the rough-defect proof.

## F5. Artificial-boundary assumptions explicitly absent

F1 is applied only to boundary(D_j). Once W is Lipschitz, any bounded open V on whose WHOLE boundary W=0 satisfies |W(x)|<=C dist(x,boundary(V)). All cutoff, H_0^1 and phase conclusions are then proved in PROOF.md without a trace theorem on boundary(V), integration over boundary(V), a tubular neighborhood, finite perimeter, analyticity of boundary(V), or a regular-vortex decomposition. No source on an original wall is discarded.


---



# Appendix C: complete exact old rough-defect lemma

## Lemma 1. Rough bounded defects and their real eigenspaces

For j=1,2 define Omega_j=int(K_*) intersect G_j. Then Omega_j is bounded and open. At least one is nonempty. If two smooth one-sided material configurations differ, there is an open strict difference D_(3-j) minus closure(D_j) for some j: a material difference point on the other wall can be displaced into its exterior half-chart while remaining in the first open material. This strict difference lies in int(K_*) and G_j. Thus the assertion follows.

Every boundary point of Omega_j either lies on the original boundary of D_j or lies on boundary(K_*) outside D_j. To see this, use the elementary inclusion boundary(A intersect B) subset (boundary A intersect closure B) union (closure A intersect boundary B), with A=int(K_*), B=G_j; also boundary(int K_*) subset boundary K_* because K_* is closed. At a point x in boundary(K_*) that lies in G_j, x belongs to the OTHER original active boundary: boundary(K_*) is contained in closure(A_1) union closure(A_2), since any point off those materials is in an open common-fluid component, hence either inside K_* or in E. It cannot be an interior point of the other material because that would put it in int(K_*). Thus x is on its wall. Moreover x belongs to closure(E): for a compact component separated from C, the complement of K_* in a neighborhood is exactly E, so boundary(K_*) is a subset of boundary(E).

Suppose v_1,v_2 are smooth Helmholtz fields on G_1,G_2, smooth from the fluid side of all active original walls, zero on those WHOLE active walls, and v_1=v_2 on E. Values on C are irrelevant to this lemma because C is positively separated from K_*. Then v_j is continuous on closure(Omega_j), with zero value on its whole boundary. At its own-wall points this is the physical trace. At the remaining boundary points x described above, take x_n in E tending to x. The other field tends to its zero physical trace, and v_j is smooth through x because x is in G_j. Hence v_j(x)=0.

There is a Lipschitz extension of v_j to a neighborhood of K_*: locally extend by zero across its OWN active walls. This uses only the original smooth zero walls; no extension through C is needed. Finite charts on a compact neighborhood give a bound L. The restriction to Omega_j therefore obeys

    |v_j(x)| <= L dist(x,boundary Omega_j).

One may take a nearest boundary point and use the Lipschitz extension; for far interior points enlarge L by a bounded-value constant if necessary. Choose a Lipschitz scalar cutoff eta_epsilon(dist(x,boundary Omega_j)) which is zero for distance<=epsilon, one for distance>=2epsilon and has slope at most 2/epsilon. Then eta_epsilon v_j has compact support in Omega_j. Its H^1 difference from v_j tends to zero: the ordinary gradient term is supported in the shrinking interior boundary layer, while |v_j grad eta_epsilon|<=4L there. The measure of that layer tends to zero by dominated convergence, since every point of the open Omega_j has positive boundary distance. Each cutoff product can be mollified inside Omega_j. Therefore v_j|Omega_j belongs to H_0^1(Omega_j), without any trace theorem or integration over its rough boundary.

The Helmholtz equation tested first against C_c^infinity(Omega_j), then by H_0^1 density, proves that both real and imaginary parts lie in E_j^R. In particular the lemma applies to the original v_j=U_j.

Finally E_j^R is finite dimensional. Extend every H_0^1(Omega_j) function by zero into a fixed cube. This is an H_0^1 extension by its defining C_c^infinity approximation. The embedding into L^2 is compact: expand the zero extension on a larger fixed cube in its Fourier basis; the squared high-frequency L^2 tail is bounded by M^-2 times the H^1 bound, and finitely many low coefficients have convergent subsequences. If an infinite L^2-orthonormal family existed in E_j^R, its members would satisfy ||grad v||_2^2=k^2||v||_2^2=k^2, contradicting that compactness. Write m_j for its finite real dimension. Its complexification E_j^C has complex dimension m_j. QED.



# Selected theorem conclusion

The complete selected statement A-D in S.md follows from Modules I–III and the explicit carrying appendices. The full original problem is NOT claimed proved or refuted. No later author diagnostics inherit the scope of this statement.


# Exact executed rational certificate output for Module III

This is the actual standard-library rational output reproduced independently by both nonauthor reviewers, not a verifier service report. All values used as a full-field conclusion are paired with the analytic all-mode bounds above.

```json
{
  "classification": "EXACT_RATIONAL_CERTIFICATE_WITH_PROVED_INFINITE_TAIL",
  "a": "3",
  "L": 24,
  "exponential_order": 80,
  "tail_bound": "3188646/6468079124487757542390625",
  "rows": [
    {
      "mu": "-1",
      "finite_sum": [
        "214340531513212491815077829118949429048638632582012496998921482172346010594597495945366492754573852842565182138951677779933373397939630414454667196073306026970577831230609041071739502144347970896908286925086831913863563443785815831763021916571437759033600498887423095009224129969952845790089090507405028910069502825125415115967151963047097073338166619479289340095465373964722974603075064080157160513616001597069312394543442828374459615288714412851643205493813991702438244157073/370304572867685115361788671591741306977702485413011979646048006549036591742670843793215850549042758455607658396635978572926042056610920115132708118322677017664058018119022152114445874462952419400999498039810651075074302595711954044106778156733146061601346641759141907724579403228716182313048608281898103869124202880233121688368532135641886088545451990165882674135543491947111747126601971806971823249716335289097876917065134069021785490503452383145940116405277860716240204443875",
        "-260241359078988161694393791426800463622621755227794236124933275315717556985536234033001782094551039828927964936661446257390635546162453898713647328659913363211056205611284646900773530230480547411046550387326927268502911318139401832908830893025535325866444186151186914726439292361217915720368943196437194877642744259722807033800923597365829558435953259751144153442039521096167575122420522542092851286028034501920963022630687964998324493738627404433993434917414298217498416394512/123434857622561705120596223863913768992567495137670659882016002183012197247556947931071950183014252818535886132211992857642014018870306705044236039440892339221352672706340717371481958154317473133666499346603550358358100865237318014702259385577715353867115547253047302574859801076238727437682869427299367956374734293411040562789510711880628696181817330055294224711847830649037249042200657268990607749905445096365958972355044689673928496834484127715313372135092620238746734814625"
      ],
      "exponential_remainder": "0",
      "total_coordinate_error": "3188646/6468079124487757542390625",
      "coarse_boxes": [
        [
          "1447/2500",
          "5789/10000"
        ],
        [
          "-5271/2500",
          "-21083/10000"
        ]
      ]
    },
    {
      "mu": "1/2",
      "finite_sum": [
        "-124897268123785535733279264097319940768932129362060290490913404306107857198894589340433467436020879657911871306295494635795079809295209423574222473213454870568273559345497534220715856897679914874965803041862531632330821751376726778785759406392029740497414210127597256109123880207682535975092859388186386345233939279658088075843243312239960622948506769082896232874706547324917767392438174363310732997559088233732832965942903333591197079080761887060156101483384188780608930578684076768156241/1083089857826576072422899527463555903688132730905463684014856951879496799292199129131582774002439494315275296770073137405990445445278079655851080131976600491281702513093752069488175269629362636027198719453713715582500034669802555256673384178871064844356009570216031974423615044661901268484608587368168221515399118489690911676522337167648139046962926624512019224422700811629004008425467653186236469921683229582012364882363727478670537061927267181564946115227847307581449487531172696162304000",
        "-2233232496543804705277393891352163963248678349909917241112676952817514332796233984352477576697254498082799359471124519820452687520808701110413698818809940487481655188121856583557367751841871099636259379228387628038082535842949033545219631015326455642714132528682236974950868793301545021928789818906099621005217031060689975577285677310212359203073723939413666735314824077563225278666475285484905420757710809805308472398277298213656006926393779304517560898970871192485107100363219086002489/5641093009513417043869268372206020331709024640132623354244046624372379162980203797560326947929372366225392170677464257322866903360823331540891042354044794225425533922363292028584246195986263729308326663821425601992187680571888308628507209264953462731020883178208499866789661690947402440024003059209209487059370408800473498315220506081500724202931909502666766793868233393901062543882644027011648280842100154072981067095644413951409047197537849903984094350145038060320049414224857792512000"
      ],
      "exponential_remainder": "16173092699229880893718618465586445357583280647840659957609/1152901492419407255612397967690968373948121259525644280350779907676015884423675242828376423909398863109160960000000000000000000",
      "total_coordinate_error": "29313547442576667090841706051638831133959564686701857197656119414848126803719744968847673240038340873156577957699209451418910588662479502430663727166801790928571530864980492824124359038637125156745303644006769666738227194478472264277332080088220479112115477555625048389421223521818672512271963039586870201879691914121577955534263902083077994515521140604111216766127075913116789902158128646913156487541066316002343269643733355140272559294282406064596797167411333141455046813886082563076164692934675421981387747774261043085944668370340891962979314576242170260555155100613198524446849350421798982741/59461710167265865523834642120099672865071579153739779607525496638016690566330633149306060343695547310987079813049232959195446004840196274824924604619981925109617269978282702606261018029408810923006558110327406371091058335749962466632878607834902133671992589466604901480149836300955824100130868213198804417501131428986352606634749705778777903257966969837865916592804174839545837723404326880823417575420649910607321468141965487878924402432317693384261878970099218188362313979367723284582333638904409596386619921273460414525379335521778847778593539247332190574877723883364102649836309486543831040000000000000000000000",
      "coarse_boxes": [
        [
          "257/625",
          "2057/5000"
        ],
        [
          "-147/5000",
          "-73/2500"
        ]
      ]
    },
    {
      "mu": "1",
      "finite_sum": [
        "-869203627263981242305310504027726447525319723217014059697902163582756007660339581525444055289284183871769002030424709900314973362539129256196791397916457638369416158582713567440864960531254371068549758393140798241831043022698281641527919744848123973358348837945938131263589765043978316027649119934771010248656125679216256127666744740092571854891936463875131736356230714440937361773114917009066128011752791113842521528573354497276036904203593272472649446992518570910578970913259/6295177738750646961150407417059602218620942252021203653982816111333622059625404344484669459333726893745330192742811635739742714962385641957256038011485509300288986308023376585945579865870191129816991466676781068276263144127103218749815228664463483047222892909905412431317849854888175099321826340792267765775111448963963068702265046305912063505272683832820005460304239363100899701152233520718520995245177699914663907590107279173370353338558690513480981978889723632176083475545875",
        "390151532028500638248967590260704914351874343292174571910727987373115232146744167521440557176238383970690097655240542007931109209151299375231677958320456994207899041871169927887142920490200545383969254587309396005594742700405228469711776834582214667457240758881690505878528711253490794560252117039627191474180583322103196812618173663199055133923212317117509488054665979713081542174586520546900246720804143913450029462086388353713843825028907572710281125994506682818111817529796/2098392579583548987050135805686534072873647417340401217994272037111207353208468114828223153111242297915110064247603878579914238320795213985752012670495169766762995436007792195315193288623397043272330488892260356092087714709034406249938409554821161015740964303301804143772616618296058366440608780264089255258370482987987689567421682101970687835090894610940001820101413121033633233717411173572840331748392566638221302530035759724456784446186230171160327326296574544058694491848625"
      ],
      "exponential_remainder": "291783971017366291224/1577694424653422965733766545462634021864164575772480592249573885364532470703125",
      "total_coordinate_error": "27662320191178585794910158556129570136258168498254442632841756553368282186881405365357095682803615648229772909642615469349139457787048017997532799704179199321180929360354971474531914488284117539329798329912210298494156791574425596728450979099652863990086449406581829010160350203578373359332334808312659808017923906005260092192944837661076196108152826139572837658235120600448131632939296931956011701716019157265231808287052575665894251445964049398312768093489654557581836336582197661376569472285816421774628026432367464677732079964178114/56112241924458972569916250636625164713081463388803325821157820033824221903798558755763236634019146684784824134603202751388960922098754726708494892115856734900441096634697907659031183775226851722585911592575846929587594142939948887161050570177716763207211820495251501967070812445669446800324875437397637832700067797763933942477080684847682583614807409334817443752540733825304695300085925543521157927303611120046644123525252760509771091167097444440844732881891729466177549111799028669467435756340828182779400944791731148865482866642048771836757659912109375",
      "coarse_boxes": [
        [
          "-923/5000",
          "-461/2500"
        ],
        [
          "699/5000",
          "1401/10000"
        ]
      ]
    }
  ],
  "cyclic_determinant_intervals": [
    [
      "8499133/10000000",
      "2126237/2500000"
    ],
    [
      "1301463/25000000",
      "2612633/50000000"
    ],
    [
      "30766663/100000000",
      "48171/156250"
    ]
  ],
  "certified_closed_disk_radius": "1/120",
  "assertions": "ALL PASSED"
}

```
