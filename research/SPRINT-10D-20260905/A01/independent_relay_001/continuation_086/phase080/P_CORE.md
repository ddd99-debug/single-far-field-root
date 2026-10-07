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
