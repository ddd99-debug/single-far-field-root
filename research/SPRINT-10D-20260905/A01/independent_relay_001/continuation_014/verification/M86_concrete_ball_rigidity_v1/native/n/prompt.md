Run_id: 20260909T141218Z_7489759620f7. Statement: # Concrete ka=1 ball-field rigidity: normalized candidate

Author-side proof candidate, 2026-09-09. No independent native verifier or Lean run has been performed for this follow-up.

Fix the given k>0 and d in S^2. Let c be any center and a=1/k, and let B=B_a(c). The incident field is exactly p(x)=exp(ik x dot d), with coefficient one. Define the continued ball total field on R^3\{c} by

    U(x)=p(x)+s(x),
    s(x)=exp(ik c dot d) sum_{l>=0} b_l h_l^(1)(kr) P_l(t),
    b_l=-(2l+1)i^l j_l(1)/h_l^(1)(1),
    r=|x-c|,  t=d dot (x-c)/r.

This is the SAME all-positive-radius continuation used in the frozen cap package. It is distinct from the cutoff field inside the cutoff annulus. It is analytic and solves Helmholtz on the punctured space; s is outgoing; U=0 on partial B.

Candidate conclusions proved in PROOF.md:

1. **Global amplitude bound:** |s(x)|<19/20 whenever k|x-c|>=2. Consequently every point of the punctured zero set of U lies in B_{2/k}(c).
2. **All complete smooth zero boundaries of this continued field:** if Omega is a nonempty bounded open set with C^infinity boundary, c is not on partial Omega, and U=0 on all of partial Omega, then Omega=B. No sphere, convexity, nesting, connectedness, symmetry, or eigenvalue-multiplicity condition is placed on Omega. In particular there is no complete bounded smooth zero domain avoiding c, and no different complete zero boundary enclosing c.
3. **Physical arbitrary-competitor uniqueness for this concrete ball:** if D is any admissible obstacle from ORIGINAL_PROBLEM.md, with no size assumption, and its full complex far field under the same p equals that of B, then D=B. The proof includes the case c in partial D. Equal-data continuation and the global amplitude bound first force D inside B_{2/k}(c); direct zero-extension energy arguments then exclude the discrepancy. No regularity of a set-theoretic mismatch boundary is assumed.

For the earlier cap, choose c=(H-1/(2k))d. Its retracted smooth source cannot be replaced by a different admissible sound-soft obstacle below H under this same plane incidence: any such replacement would have the ball's far field and conclusion 3 would force it to be the original ball, which extends above H.

For that same retracted source, there is also no complete bounded smooth zero domain wholly above H: above H the cutoff field equals U, and such a domain cannot contain c. The cap survives, but it cannot close into any smooth bounded zero boundary entirely in the upper half-space.

This settles the concrete missing physical bridge negatively for the constructed ka=1 ball field. It does NOT prove uniqueness for arbitrary original obstacles, does NOT settle the general compact-source CLOSED question, and does NOT claim that the entire punctured zero set consists only of the sphere. Remaining point, curve, or incomplete-sheet zeros are not classified.
. Proof:
# Complete candidate proof for the concrete ka=1 ball

This is a scoped rigidity result for one explicit family of data. It is not the unrestricted original uniqueness theorem. We preserve the given k and unit incident coefficient throughout. The radius a=1/k is an actual chosen obstacle radius, not a change of frequency. Rotating the coordinate frame changes neither x dot d nor the incident coefficient.

Write h_l=h_l^(1)=j_l+i y_l and D_l=(2l-1)!!, with D_0=1. The argument has two substantive steps: the full outgoing series traps all zeros inside a ball with a positive Helmholtz function; zero-extension energy then handles every smooth competing wall, including nonsmooth intersections of walls.

## 1. The exact continued field and global amplitude estimate

Let a=1/k, B=B_a(c), r=|x-c| and t=d dot (x-c)/r. Define

    b_l=-(2l+1)i^l j_l(1)/h_l(1),
    s(x)=exp(ik c dot d) sum_{l>=0} b_l h_l(kr)P_l(t),
    U(x)=exp(ik x dot d)+s(x).                               (1)

We recall exact identities used in the frozen cap proof. They are included here so that the new argument can be checked independently.

The spherical j_l power series at argument 1 is alternating, with strictly decreasing positive term magnitudes:

    j_l(1)=sum_{m>=0} (-1/2)^m/[m!(2l+2m+1)!!].

Therefore

    0<j_l(1)<1/(2l+1)!! .                                  (2)

The finite positive modulus identity is

    |h_l(x)|^2=sum_{m=0}^l
       [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] x^(-2m-2), x>0.    (3)

Its final term gives |h_l(1)|>=D_l, and all its coefficients are positive. Consequently

    |b_l|<D_l^(-2),                                        (4)

and |h_l(x)| is strictly decreasing for x>0. In particular its value at x=2 bounds its value for every x>=2.

The exact finite outgoing formula

    h_l(x)=(-i)^(l+1) exp(ix)/x
          * sum_{m=0}^l i^m (l+m)!/[m!(l-m)!(2x)^m]

gives

    |h_l(x)|<=exp(x)D_l x^(-l-1).                           (5)

For completeness, divide its absolute m=l-j term by the m=l term. The ratio is

    (2x)^j/j! * product_{q=0}^{j-1}(l-q)/(2l-q) <= x^j/j!.

Summing proves (5), including l=0. These are exact inequalities, not asymptotic estimates.

On every compact annulus r_0<=r<=r_1 with r_0>0, equations (4)-(5) and |P_l(t)|<=1 bound the lth summand in (1) by

    exp(kr_1)/[D_l (kr_0)^(l+1)].

The resulting positive series converges by its ratio test. The field therefore converges locally uniformly on the punctured space and solves Helmholtz in distributions, hence is smooth and real analytic by interior elliptic regularity. Interior estimates on tails give all required derivative convergence.

The outgoing condition for the infinite sum also follows directly from the same finite formula. For r>=R>0, the absolute sum of its polynomial terms is bounded by exp(kR)D_l/(kR)^l; combining with (4) makes the coefficient sums with any fixed polynomial factor in l finite. Thus s=O(r^-1) and (partial_r-ik)s=O(r^-2), uniformly in angle. Angular first derivatives acquire only polynomial factors in l, so the usual change from center c to the coordinate origin preserves Sommerfeld radiation and the far-field expansion. This is the outgoing scattered field of the physical ball outside B by the Rayleigh plane-wave expansion, which gives exact cancellation U=0 on r=a. It is nonzero, and U is not identically zero on the connected punctured space, since U=p+O(1/|x|) at infinity.

### All-radius tail control for x=kr>=2

The phase exp(ik c dot d) has modulus one. By (3), we may estimate every radial mode at x=2. We split l=0,1,2 and bound the entire remaining infinite tail.

For l=0,

    |b_0 h_0(x)|<=sin(1)/2 <17/40.

Indeed sin(1)<1-1/6+1/120=101/120<17/20 by its alternating series.

For l=1, (2) and the exact values from (3) give

    |b_1 h_1(x)| <sqrt(5)/(4sqrt(2)) <2/5.

Here |h_1(1)|=sqrt(2), |h_1(2)|=sqrt(5)/4, and the last inequality follows by squaring: 5/2<64/25.

For l=2,

    |b_2 h_2(x)| <sqrt(37)/(24sqrt(13)) <3/40.

Here |h_2(1)|=sqrt(13), |h_2(2)|=sqrt(37)/8, and j_2(1)<1/15. The last inequality is equivalently 37*1600<9*576*13.

For l>=3, (4)-(5) at x=2 imply

    sum_{l>=3}|b_l h_l(x)|
      <=(exp(2)/2) sum_{l>=3} [2^(-l)/D_l].

The first term of the latter sum is 1/120. Its consecutive ratio is 1/[2(2l+1)]<=1/14 for l>=3. Therefore

    sum_{l>=3} [2^(-l)/D_l] <= (1/120)/(1-1/14)=7/780.

Since e<3 by its elementary series, the full tail is strictly less than

    (9/2)*(7/780)=21/520<1/20.

Combining all four estimates gives the uniform, infinite-series bound

    |s(x)| <17/40+2/5+3/40+1/20=19/20,
                         whenever k|x-c|>=2.                (6)

Because |p(x)|=1, equation (6) yields

    Z:={x!=c:U(x)=0} subset B_{2/k}(c).                      (7)

This is a certified analytic tail argument; there is no numerical truncation or unspecified remainder.

## 2. An energy principle that does not require smooth discrepancy sets

Set R=2/k and E=B_R(c). The real function

    psi(x)=sin(k|x-c|)/(k|x-c|),   psi(c)=1,

is smooth, solves (Delta+k^2)psi=0, and is strictly positive on a neighborhood of the compact closure of E, since 2<pi. Its minimum on that compact closure is positive.

For any complex w in H^1_0(E), the ground-state identity is

    integral_E (|grad w|^2-k^2|w|^2)
       =integral_E psi^2 |grad(w/psi)|^2.                   (8)

For smooth compactly supported w, expand the right side and integrate the cross term using Delta psi=-k^2 psi. The identity extends to H^1_0(E) by density, because multiplication or division by psi is bounded on H^1(E). In particular,

    integral_E (|grad w|^2-k^2|w|^2)=0  implies w=0.         (9)

Indeed (8) says w/psi has zero weak gradient. It is constant on connected E and belongs to H^1_0(E), so that constant is zero. Equivalently one could use lambda_1(E)=(pi k/2)^2>k^2, but (8) proves exactly the coercive implication needed here.

### A zero-extension lemma for intersections and differences

Let V be a bounded open set with closure compactly inside E, with its boundary contained in finitely many compact C^1 surfaces. Let f be smooth on a neighborhood of closure V and vanish on all of partial V. Suppose f solves Helmholtz on an open set O containing closure V. Define

    w=f on V, and w=0 off V.

Then w is globally H^1, belongs to H^1_0(E), and its weak gradient is 1_V grad f almost everywhere. Moreover its support is a compact subset of O, so it can be used as an H^1 test function in the weak equation for f on O. This gives

    integral_E (|grad w|^2-k^2|w|^2)=0,

and (9) forces f=0 on V.

Here is a direct justification that avoids a trace assertion for a rough V. First multiply a smooth extension of f by a cutoff equal to one near closure V, obtaining a globally Lipschitz function F. If x is in V and y is outside V, the segment from x to y meets partial V at q; since F(q)=0, |F(x)|<=L|x-q|<=L|x-y|. Together with the cases where both points lie in V or both lie outside, this proves that F1_V is globally Lipschitz. Its boundary lies in the stated smooth surfaces, a set of three-dimensional Lebesgue measure zero. Its gradient is consequently 1_V grad f almost everywhere. A compactly supported global H^1 function with support inside the smooth ball E belongs to H^1_0(E) by mollification, and the same argument permits approximation in O. Testing the weak Helmholtz equation with conjugate w yields the asserted energy equality. No connectedness or Lipschitz-boundary condition on V is used.

In applications where f=U, O can be a bounded neighborhood of closure V disjoint from c. A global smooth extension F is obtained simply by cutting U off away from c and far away. Thus this lemma applies even when the two original smooth walls cross or have high-order tangency.

## 3. Classification of complete smooth zero boundaries in the punctured field

Let Omega be a nonempty bounded open set with smooth boundary, c not on partial Omega, and U=0 on all of partial Omega. It need not be connected or have connected exterior. Compactness and (7) imply partial Omega is compactly contained in E. The maximum of |x-c| on closure Omega occurs on partial Omega: an interior point different from c can be moved slightly away from c to increase the distance, and c is a minimum. Therefore closure Omega is compactly contained in E as well.

First suppose c is outside closure Omega. Apply the zero-extension lemma to V=Omega, f=U. All of closure Omega is separated from c, and U=0 on partial Omega. It follows that U=0 on Omega. Analytic unique continuation on connected R^3\{c} then contradicts U=p+O(1/|x|) at infinity. Hence no such Omega exists.

Now suppose c is in Omega. Let

    V_+=Omega\closure B.

Its closure lies in E and at distance at least a from c. Its boundary is contained in partial Omega union partial B, and U vanishes on both walls. Applying the lemma gives U=0 on V_+. If V_+ were nonempty, unique continuation would again be impossible. Thus V_+ is empty, which, since Omega is open, implies Omega subset B.

If Omega!=B, then

    V_-=B\closure Omega

is nonempty. To check this last topological point, choose a point of B\Omega. If it is not in closure Omega, the conclusion is immediate. If it is on partial Omega, the local one-sided description of a smooth open set supplies points outside closure Omega still in B. Also c is an interior point of Omega, so closure V_- stays a positive distance from c. Again its boundary is contained in the two smooth zero walls, and the lemma gives U=0 on V_-, an impossible open zero set. Thus Omega=B.

This argument also excludes extra connected components or holes: they would produce one of the nonempty sets just treated. If c is not on partial Omega, the alternatives c in Omega and c outside closure Omega exhaust the possibilities. A complete boundary contained in the punctured zero set, by definition, does not pass through the omitted point c. We have not assumed that other lower-dimensional or incomplete pieces of Z are absent.

## 4. Physical uniqueness against every admissible competitor, including c on its boundary

Let D be any bounded open obstacle with smooth boundary and connected exterior G_D=R^3\closure D. It may have multiple components and is not assumed to lie in a known small ball. Let U_D=p+u_D^s be its physical sound-soft field, with the same coefficient-one p. Suppose its full complex far field agrees with that of B.

### 4.1 Continuation, boundary traces, and an a posteriori size bound

By the standard Rellich uniqueness lemma, u_D^s=s outside a sufficiently large ball. Both total fields solve Helmholtz on G_D\{c}. This open set is connected: removing a single point from a connected open subset of R^3 preserves path connectedness, because a path through that point can be detoured through a small punctured ball contained in the open set. If c is not in G_D, there is nothing to remove. Unique continuation therefore gives

    U_D=U throughout G_D\{c}.                              (10)

For any x in partial D with x!=c, U is analytic near x. Taking the smooth exterior trace in (10) and using U_D=0 shows U(x)=0. Thus (7) puts every such boundary point inside E. The exceptional point c, if on the boundary, is already inside E. Compactness gives

    partial D compactly contained in E,
    closure D compactly contained in E.                    (11)

The second implication follows from the same maximum-distance argument as in Section 3. This step does not assert that U is removable at c and does not assume the competitor boundary avoids c.

The smooth exterior trace and regularity used here are standard for the smooth Dirichlet problem with plane incidence: U_D is smooth up to partial D on each compact exterior collar. The equation and boundary data meet those hypotheses regardless of boundary or obstacle connectedness.

### 4.2 The competitor cannot extend outside the ball

Let V_+=D\closure B. On its closure the continued field U is smooth, because r>=a. It vanishes on every point of the boundary: on partial B by construction, and on the relevant points of partial D by (10) and the trace just established. The closure of V_+ lies in E by (11), and its boundary lies in the two original smooth surfaces.

The zero-extension lemma, applied in the punctured space, forces U=0 on V_+. Hence V_+ is empty, and D subset B. This conclusion is valid whether c is inside D, outside D, or on partial D.

### 4.3 A proper obstacle inside the ball is impossible

Assume D subset B but D!=B. Then V_-=B\closure D is a nonempty open subset of G_D, by the smooth-boundary one-sided argument in Section 3. This time use the PHYSICAL field U_D, not the singular continued field at c.

Extend U_D by zero inside D on a neighborhood of closure E, calling the extension F. It is locally Lipschitz there: U_D and its first derivatives are bounded on compact smooth exterior collars, U_D has zero boundary trace, and its zero extension in local boundary coordinates is Lipschitz. A finite cover of the compact boundary gives the required uniform local bounds.

On partial B, F is zero. A point there is either on partial D, where this follows from the boundary condition, or lies in G_D, where (10) and U=0 on the sphere give the same conclusion. Set

    w=F on B, and w=0 outside B.

The sphere zero trace makes this another locally Lipschitz zero extension. It has compact support inside E and therefore w belongs to H^1_0(E). Almost everywhere, w equals U_D on V_- and zero elsewhere, and grad w equals grad U_D on V_- and zero elsewhere.

To test the physical equation, we also require w restricted to G_D to belong to H^1_0(G_D). This follows from the smooth-domain trace theorem; the following explicit approximation records why no rough discrepancy trace is needed. The function w is compactly supported and Lipschitz and vanishes on partial D. Near that boundary,

    |w(x)|<=C dist(x,partial D).

Cut it off in an epsilon-wide exterior collar of partial D, using a Lipschitz distance cutoff with gradient O(1/epsilon). The H^1 norm of the removed part tends to zero: both its gradient terms are uniformly bounded in a collar whose volume is O(epsilon), and its value tends to zero there. Mollify the remaining function away from partial D. This yields C_c^infinity(G_D) approximants. The original G_D is smooth; V_- itself is never treated as a smooth or Lipschitz domain.

The weak Helmholtz equation of U_D on G_D may now be tested with conjugate w, giving

    0=integral_{G_D} (grad U_D dot grad conjugate(w)-k^2 U_D conjugate(w))
     =integral_E (|grad w|^2-k^2|w|^2).

By (9), w=0. Hence U_D=0 on the nonempty open set V_-. Unique continuation in the connected physical exterior gives U_D=0 everywhere in G_D, contradicting U_D=p+O(1/|x|) at infinity. Thus D=B.

This covers c on partial D without asking whether the singularity of U has any one-sided removability property. It also avoids an unproved geometric claim about the regularity or connectedness of a mismatch region.

## 5. Consequence for the original cap's missing physical bridge

For the earlier cap take c=(H-a/2)d, with a=1/k. The active smooth source created there reproduces s outside its small support. If a different admissible sound-soft obstacle under the same coefficient-one plane wave had that scattered far field, Section 4 would force it to equal B_a(c). In particular no obstacle wholly below the plane x dot d=H can realize this ball-data source field, because the original ball extends to height H+a/2.

The cap counterexample to the broad compact-source patch exclusion remains valid. What fails is the attempted replacement of that particular active source by a lower physical obstacle. The unrestricted compact-source CLOSED question and the original inverse-obstacle alternatives remain outside this result.

## 6. Dependency and audit boundary

Exact spherical identities, the Rayleigh expansion, analytic unique continuation, smooth Dirichlet boundary regularity, and Rellich's lemma are the standard inputs. The decisive new calculation in this packet is the global full-series bound (6); no priority claim is made for ball-data uniqueness. The positive-function argument is a standard small-containing-domain method, here with an a posteriori containing ball forced by the explicit data. Section 2 and Section 4.3 supply the H^1 justification for intersections and tangencies directly.

This file is an author-side candidate for fresh verification. No native verifier, Lean proof, or unrestricted-problem success is claimed.


# Complete accompanying file: SOURCES.md

```text
# Sources and dependency provenance

Date consulted: 2026-09-09. This follow-up leaves the previous frozen `c014_halfspace_test/` package unchanged.

## Exact identities inherited from the already-read primary sources

* [NIST DLMF 10.53.1](https://dlmf.nist.gov/10.53.E1): spherical j_l power series. At argument 1 its alternating terms decrease, giving the sharper coefficient estimate used here.
* [NIST DLMF 10.49.17-18](https://dlmf.nist.gov/10.49.E18): finite positive sum for j_l(x)^2+y_l(x)^2. This proves radial monotonicity and all-degree lower bounds, as well as the exact low-degree numbers at x=1 and x=2.
* [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49.E6): finite outgoing spherical Hankel formula and coefficients. These control the full infinite remainder.
* [NIST DLMF 10.60.7](https://dlmf.nist.gov/10.60.E7): Rayleigh plane-wave expansion. The translation factor exp(ik c dot d) is retained exactly.

Their statements and derivation notes were actually read in the immediately preceding bounded helper execution; see the frozen package's SOURCES.md. They have not been replaced by search-result summaries.

## Newly read primary mathematical comparison

Masaru Ikehata, [On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation](https://arxiv.org/html/1912.05139), arXiv:1912.05139v1; the manuscript is dated February 10, 2012 and arXiv submission December 11, 2019. The [PDF](https://arxiv.org/pdf/1912.05139) and HTML were opened.

Read: Theorem 1.1 and its discussion of the containing-ball hypothesis; the warning concerning rough discrepancy boundaries in the recalled proof; Theorem 1.2; Proposition 2.1, Lemma 2.1, its proof, and Remark 2.1. They describe the established positive-supersolution approach to uniqueness within a common containing domain. Our explicit full-series calculation forces such a containing ball a posteriori for every competitor. PROOF.md derives its own ground-state identity and supplies zero-extension and test-function arguments directly, without assuming that mismatch boundaries are regular or invoking the paper's geometric discrepancy construction.

No novelty claim is made for that established energy method or for ball-data uniqueness in the literature. The retained contribution of this local packet is a complete explicit obstruction to the particular source-to-obstacle bridge under investigation.

## Other searches and nondependencies

An initial targeted search returned papers about identifying a ball among restricted ball families, a general one-wave uniqueness claim, and positive-supersolution uniqueness. No restricted-ball abstract was used to infer uniqueness against arbitrary obstacles. Two publisher/author PDF retrievals failed; no mathematical conclusion was drawn from those failures. The general claimed theorem was not used.

Rellich's lemma, analytic unique continuation, and smooth exterior Dirichlet regularity are standard PDE dependencies, explicitly instantiated in PROOF.md. The proof itself handles the single-point topology, source-center boundary case, radial containment, zero-extension regularity, and approximation of the physical exterior test function.

## Execution provenance

No B output, prior route evaluation, native verifier, Lean process, Git mutation, installation, upgrade, paid external API, or additional agent was used. The root independently suggested the same physical treatment of the center-on-boundary case while this helper was deriving it; the final proof incorporates that controller guidance. No independent verification status is asserted.

```


# Complete accompanying file: RESUME.md

```text
# Concrete ball-field follow-up: handoff

2026-09-09. All new work is confined to `.runtime/c014_halfspace_followup/`. The earlier `.runtime/c014_halfspace_test/` package remains untouched.

## Stable candidate outcome

For the SAME coefficient-one plane-wave scattered field of a radius a=1/k ball centered at c:

* The exact full infinite series gives |s|<19/20 whenever k|x-c|>=2. Therefore every zero point lies inside B_{2/k}(c).
* Every complete bounded smooth zero boundary of the punctured continued field is the original ball boundary. Domains avoiding c are impossible; domains containing c must equal the ball. No symmetry or sphere assumption is imposed on a competing wall.
* Every admissible physical equal-far-field competitor is the original ball, including when c lies on the putative competitor's boundary. The competitor is first forced into B_{2/k}; then two explicit zero-extension energy arguments settle it.

This is a scoped result for the concrete ka=1 ball and all arbitrary admissible competitors. It does not settle the original problem for arbitrary obstacles.

## Proof to verify

Read STATEMENT.md and PROOF.md. The argument uses exact spherical identities, not numerical evidence:

    l=0 contribution <17/40;
    l=1 contribution <2/5;
    l=2 contribution <3/40;
    complete l>=3 tail <1/20.

The tail comes from |b_l|<1/[(2l-1)!!]^2 and |h_l(2)|<=e^2(2l-1)!!/2^(l+1). Its remaining positive series starts at 1/120 and has ratio at most 1/14. Radial monotonicity transfers the x=2 estimate to all x>=2.

The positive function psi=sin(kr)/(kr) is bounded away from zero on closure B_{2/k}. Its ground-state identity excludes any nonzero H^1_0 function with Helmholtz energy zero.

## Topology and H^1 points not to skip

1. Removing c from a connected open three-dimensional exterior preserves connectedness; this permits equality of the physical competitor field with the continued ball field on its full punctured exterior.
2. At every competitor boundary point except c, exterior traces force the ball total field to vanish. The exceptional point c is already in the small containing ball. Compactness and the maximum-distance argument put all of D inside that ball.
3. For D outside the original ball, use the continued field away from its source and its Lipschitz zero extension on D\closure B. The boundary lies in two smooth surfaces, although their intersection can be rough.
4. After proving D subset B, use the PHYSICAL field U_D on B\closure D. Its extension is tested in the original smooth G_D, with an explicit distance-cutoff density argument. No trace theorem is imposed on the rough mismatch and no removability assumption is made at c.

## Meaning for the earlier cap

The cap counterexample remains valid. This particular retracted source cannot be realized by a distinct lower sound-soft obstacle, since it carries the original ball's far field. Above H it also has no complete bounded smooth zero domain of any shape. Thus the present concrete mechanism does not produce either the original physical counterexample or a CLOSED counterexample.

No claim is made that the complete zero set is just the sphere; point, curve, and incomplete-sheet zeros have not been classified. General compact-source CLOSED remains unresolved. No M8 phase-winding argument was used or rederived.

## Status

Author-side complete proof candidate, ready for fresh controller verification. No native verifier or Lean run was made. No final verification label or original-goal PASS is asserted.

```


# Fresh complete verification boundary

Freshly verify ALL THREE complete mathematical conclusions and every proof step; no previous PASS is a premise. The target data are exactly those of the concrete ball radius 1/k with any center c and coefficient-one plane exp(ik x.d); competitors are arbitrary original admissible obstacles without an assumed size/symmetry/nesting/connectivity restriction beyond connected exterior. Audit the alternating j_l(1) bound, exact positive Hankel identity and radial monotonicity, explicit l=0,1,2 rational bounds, complete l>=3 tail, uniform all-r>=2/k amplitude bound 19/20, and full-series local convergence/radiation. Check the entire punctured analytic continuation and boundary cancellation. Inspect the positive psi ground-state identity, every zero-extension test and compact-support argument for nonsmooth intersections/tangencies. For the arbitrary zero-wall classification, c not on the boundary is explicit; no connectedness or exterior-connectedness is imposed there. For the PHYSICAL competitor result c on its boundary is included: check punctured-exterior connectedness/UCP, exterior traces away from c, compact strict radius confinement, first D outside ball exclusion and then the physical-field H1_0 exterior test for a proper D inside ball. Never assume removable singularity at c, smooth mismatch boundary, simple eigenvalues, a spherical competitor, or an a priori size bound. Verify the consequence that this particular M84 cutoff-source field cannot have a whole smooth zero domain above H or a different lower physical obstacle with its far field; distinguish the cutoff field inside its transition shell from the all-r continued ball field. Do not claim every zero point lies on the sphere: incomplete sheets/curves/points are unclassified. The general compact-source CLOSED question and unrestricted original uniqueness remain unresolved. Source citations supply only named standard facts; if an exact hypothesis for their use is absent, report a gap. Check complete appended SOURCES and RESUME for scope consistency; no numerical or Lean certification is asserted.


Use AGENTS.md to verify the above proof for the statement.