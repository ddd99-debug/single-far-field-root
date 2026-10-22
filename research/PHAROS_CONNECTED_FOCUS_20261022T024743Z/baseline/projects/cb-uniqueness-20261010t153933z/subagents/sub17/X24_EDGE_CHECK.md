# X24 outer-edge mechanism: exposed nonauthor check

Native helper sub17, stage05, 2026-10-12. This is exposed nonauthor advice:
I saw the author's proof. It is neither native acceptance nor blind
reconstruction. Target: stages/20261012T061036Z/advice/X24_REVIEW_SNAPSHOT_0711.md,
SHA-256 e5c2444048e37489862bb9231413b66d07d75f17ced84d14ed44c45beebbe0d6.
Narrow advice stop: 07:30 UTC. Parent stage stop remains
2026-10-12T10:20:44.866909+00:00. No children, mathematical computation,
fact submission, verifier, external message, Git, new Goal or stage.
An early partial was saved separately before this full report.

## Verdict

I find no substantive defect in the assigned conditional mechanism, including
the complete outer-edge recurrence, both nonresonant degrees, the exhaustive
wall-source budget, the surviving cubic coefficient -5, transfer to actual
coefficients, reflection within the same kernel, finite polynomial spectral
projections and the ALL-finite-sums restriction argument.

The exact candidate is conditional: for each fixed exact cosine-wall model,
strict-slope regime, fixed analytic kernel K and trace domain specified below,
if K contains a nonzero element, then on every arc I with
0<|I|<=1/(100 e r), restriction of its closed common trace span to L2(I)
is not bounded below. This is equivalent to failure of a uniform full-circle
norm bound by the I norm over ALL finite sums of those traces.

This conclusion remains UNACCEPTED advice. It neither constructs nor excludes
a nonzero K, constructs no physical scattering pair, and proves no CB/SC
uniqueness result. Section 2's external analytic-boundary entrance is a separate
physical-application dependency. I read its role in the snapshot but did not
audit its external sources. The conditional result starting with h in K
does not itself need that external boundary theorem.

## 1. Exact geometry, analytic domain and accepted interfaces

The chart must be the exact full-circle chart
x=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a, R>0, kappa=1/R,
theta in R/(2pi Z), with an orthonormal circle frame and a sufficiently
small tube where R-X>0. The exact sheets, with their specified one-sided
fluid/material germs, are

    t v_1+a_1 t^4 w_1,
    t v_2+(a_2 t^4+epsilon cos(r theta)t^5)w_2.

Here v_1=(1,0), v_2=(cos(alpha),sin(alpha)), w_i is its positive quarter
turn, alpha is pi/3 or 2pi/3, a_1,a_2,epsilon are real, epsilon!=0 and
r is a positive integer. Additional higher wall jets are NOT allowed.
Set eta=cos(3alpha), zeta=sin(alpha)=sqrt(3)/2, D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0, mu(x)=sqrt(1/4+b(x+1)(x+2)).
An EXISTING n in positive multiples of 3 satisfies mu(n) in positive integers
and mu'(x)>=r/3+delta for every x>=n, with delta>0. All degrees below n
actually vanish. They cannot be deleted from a physical field to meet this
hypothesis.

The fixed analytic input space is the weighted Taylor/Fourier l1 space
of h=sum_(p>=n,ell)h_(p,ell)xi^p exp(i ell theta) with |ell|<=mu(p)
and finite sum |h_(p,ell)|R_0^p exp(tau|ell|). K is ker Bwall on that
space. Bwall evaluates the COMPLETE first-wall/PDE solution S h on the
COMPLETE second wall; its residual space includes every degree and frequency.

The quantitative hypotheses in the snapshot are retained:

    3rho<=R_0, |a_1|rho^3<1/4,
    kappa(4rho+|a_1|(4rho)^4)<1,
    J_rho=(1+4|a_1|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a_1|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    tau'=tau-Sigma_rho>0,
    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a_1|rho^4.

Reconstruction uses the exact inverse maps of
Phi_+(xi)=xi+i a_1 xi^4 and Phi_-(ups)=ups-i a_1 ups^4,
then the multiplier (1-kappa X)^(-1/2). These are theta independent.
Choose a connected small meridian neighborhood containing the origin on
which reconstruction is analytic and a nonempty open V_0 within it whose
entire theta product is the designated common fluid set. For a physical
application, that sector must belong to the unbounded common component E,
and no extra original wall may enter the collar. No equality on hidden
components is supplied by equality of far fields.

Accepted interfaces actually checked:

- c3b12ad171482057: the full recurrence P2–P9, support argument P10–P12,
  normalized formal columns of both signs, uniqueness inside each cone,
  and section 6's complete coefficientwise decomposition of EVERY compatible
  formal solution above n. Later independent periodic kernels are retained.
  The Gevrey bound supplies no convergence of a column or seed family.
- 652aba28e912217b: Part F sections 2, 5, 6 give the exact first-wall
  coordinate maps, entire S reconstruction, analytic forward bound and full
  bounded Bwall/closed kernel. Part A section 1 fixes the complete PDE/wall
  recurrence and residual sign. Part G section 2 retains both nonresonant
  character equations and the entire transformed forcing. Its formal
  inverses are not asserted bounded and no such bound is used here.
- acf7acdfa8c9fb8b: proof A–C gives complete pure-data PDE synthesis,
  all-order wall constraints and degree-frequency bandwidth. Its lifting
  theorem loses radius and is NOT an L2 short-arc lower bound, automatic
  column convergence or a common radius for uncontrolled seed families.

The first-axis coordinate change preserves the needed bandwidth: its degree
d receives only original pure degrees p<=d with unchanged frequencies,
so |ell|<=mu(p)<=mu(d). It also preserves actual vanishing below n.
Conversely h in K gives a genuinely analytic full two-wall solution, whose
Taylor jet can be classified by c3b12. No common radius over the union of
all analytic germs is inferred.

## 2. Exhaustive source budget and both nonresonant characters

Fix a positive normalized FORMAL column with origin q in A_n and m=mu(q).
Put gamma=epsilon/2, p_j=q+3j, nu_j=m+jr, p=p_j and

    tau_j=k^2+kappa^2(1/4-nu_j^2),
    t_j=kappa^2(mu(p_j)^2-nu_j^2).

Let a_j be its H_p coefficient at frequency nu_j, a_0=1, a_j=0 for j<0.
The strict slope gives t_j>0 for j>=1. No convergence of this column
is assumed.

At degree q+3i+s, 0<=s<=2, any frequency has offset i-h from m,
h an integer >=0. A quintic and B quartic normal displacements add
4A+3B degrees. If v of the A cosine factors choose their negative
frequency, their offset increment is A-2v. For target q+3j+c at offset j,

    i-h+A-2v=j,
    3i+s+4A+3B=3j+c,
    hence 3h+6v+s+A+3B=c.                         (R1)

For c=3 and A+B>=1 this forces h=v=0, leaving exactly

    (s,A,B)=(0,0,1),(2,1,0),(1,2,0),(0,3,0).

For c=1 the sole displaced case is (0,1,0). For c=2 the cases are
(1,1,0),(0,2,0). For c=0 none survives. This is exhaustive: every
displaced interior-cone source, negative cosine choice and extra mixed
wall word has excessive integer cost.

The A=B=0 case is NOT discarded. At target p+3 it is the current
particular solution, current cosine coefficient and current resonant
harmonic. The unknown H_(p+3) amplitude at frequency nu_j is inside the
next cone, but vanishes on BOTH tangent rays. It therefore cannot change
this compatibility. This is the precise handling of the nondisplaced
current interior harmonic.

Write Q=X^2+Y^2. At p, all PDE sources use degree <=p-2 and offset
<=j-1; the first wall supplies no edge cosine coefficient. Thus
[nu_j]V_p=a_j H_p. At p+1, PDE sources use degree <=p-1 and likewise
cannot reach the edge. Its only wall source is one quintic derivative
of a_(j-1)H_(p-3). Hence

    [nu_j]V_(p+1)=B_j H_(p+1),
    B_j=-eta(p-3)gamma a_(j-1)/zeta.                (R2)

At p+2 the entire edge PDE source is -tau_j a_j H_p. The particular
solution -tau_j a_j QH_p/[4(p+1)] vanishes on both rays. The single
quintic wall source is the derivative of B_(j-1)H_(p-2); the possible
double-quintic derivative of H_(p-6) is zero because it is
-(p-6)(p-7)sin((p-6)alpha). Therefore

    [nu_j]V_(p+2)=-tau_j a_j QH_p/[4(p+1)]+C_j H_(p+2),
    C_j=-eta(p-2)gamma B_(j-1)/(2zeta)
       =(p-2)(p-6)gamma^2 a_(j-2)/(2zeta^2).        (R3)

The signs follow from cos(alpha)=-eta/2, cos(2alpha)=-1/2,
sin(2alpha)=-eta zeta. These calculations retain BOTH nonresonant degrees.

## 3. Complete compatibility and the coefficient -5

At degree p+3, only the constant PDE potential acting on V_(p+1)
and 2kappa X L acting on V_p can reach nu_j. Every higher exact
potential coefficient acts on degree <=p-1, whose offset is <=j-1.
Putting L_j=kappa^2(1/4-nu_j^2), the full particular solution is

    -tau_j B_j QH_(p+1)/[4(p+2)]
    -kappa L_j a_j[QH_(p+1)/[4(p+2)]
                           +Q^2 H_(p-1)/[8(p+1)]].      (R4)

Its first-ray value is zero. The first-wall cosine amplitude is
-a_1 p a_j, whose second-ray contribution combines with the direct
quartic wall2 term to sigma_p p D a_j. The curvature term in (R4)
has second-ray value -K_p L_j a_j, where

    sigma_p=cos(p alpha),
    K_p=sigma_p kappa zeta p/[8(p+1)(p+2)].

Since sigma_p p D=K_p lambda_p and
lambda_p=-kappa^2 b(p+1)(p+2), their sum is -K_p t_j a_j.
This is the zero-trace sign convention, opposite to the accepted
required-minus-particular residual before imposing zero. There is no
sign conflict. The full normalization K_p is retained.

The remaining linear terms are

    +eta sigma_p gamma(p-3)tau_j a_(j-1)/[4(p+2)],
    -eta sigma_p gamma(p-3)tau_(j-1)a_(j-1)/[4(p-2)].

The first comes from the B_j part of (R4); the second is one quintic
derivative of the previous particular QH_(p-3), using that the normal
derivative of Q vanishes on a ray. Both tau values must remain:
the angular-frequency change, including its commutator content, is present.

The three cubic terms, exhaustively enumerated by (R1), are

    -eta sigma_p gamma^3(p-1)(p-5)(p-9)a_(j-3)/(4zeta^2),
    +eta sigma_p gamma^3(p-5)(p-6)(p-9)a_(j-3)/2,
    -eta sigma_p gamma^3(p-9)(p-10)(p-11)a_(j-3)/6.

They arise from one quintic derivative of C_(j-1)H_(p-1), two of
B_(j-2)H_(p-5), and three of a_(j-3)H_(p-9), respectively.
The A-th displaced harmonic coefficient is
binom(l,A)sin(l alpha+A pi/2), so all factorials and signs are included.
After factoring eta sigma_p gamma^3(p-9)a_(j-3) and zeta^2=3/4,

    -(p-1)(p-5)/3+(p-5)(p-6)/2-(p-10)(p-11)/6
    =[-2(p^2-6p+5)+3(p^2-11p+30)-(p^2-21p+110)]/6
    =-5.                                               (R5)

This was expanded by hand, without a numerical or symbolic program.
Division of the entire compatibility by K_p gives the printed recurrence

    t_j a_j=F_j a_(j-1)+G_j a_(j-3),
    F_j=2eta gamma(p-3)(p+1)/[kappa zeta p(p-2)]
                      *[(p-2)tau_j-(p+2)tau_(j-1)],
    G_j=-40eta gamma^3(p-9)(p+1)(p+2)/(kappa zeta p).     (R6)

For j>=3, p-9=q+3(j-3)>0, so G_j!=0. Three consecutive zeros
a_s,a_(s+1),a_(s+2) would, by (R6) at s+2, force a_(s-1)=0;
iteration contradicts a_0=1. The block starting at zero is impossible
directly. Thus among indices 0,...,J at least floor((J+1)/3) survive.
No sign or nonvanishing assumption on F_j is needed.

## 4. Actual finite/infinite seed support and same-kernel reflection

Reflection h(theta,xi)->h(-theta,xi) is an isometry on the fixed input
norm, preserves its band and commutes with S. It preserves Bwall=0
because g(-theta)=g(theta). At least one even/odd part of a nonzero h
is therefore nonzero in the SAME K. Fix that part once for all packets.
This is an actual analytic LOCAL solution, not a reflected scattering
field claimed to retain the fixed physical incident wave.

By c3b12, its Taylor jet has the complete unique formal seed representation.
Reflection of a positive normalized column is the negative normalized
column by uniqueness in the reflected cone. Therefore
c_(q,-)=c_(q,+) in the even case and c_(q,-)=-c_(q,+) in the odd case.
Write c_q=c_(q,+).

If only finitely many actual c_q are nonzero, choose their largest q.
At d=q+3j every lower origin p<q, of EITHER sign, has

    |ell|<=mu(p)+r(d-p)/3
          <mu(q)+r(d-q)/3=nu_j.

The strict inequality follows by integrating the same slope bound from
p to q. The negative seed at q has maximal frequency -mu(q)+jr<nu_j.
There are no higher nonzero seeds. Hence the actual coefficient at
nu_j is exactly c_q a_j H_d, with the parity mate at -nu_j.

If infinitely many actual c_q are nonzero, A_n is infinite and its gaps
tend to infinity. Indeed with beta=sqrt(b),
mu(q)=beta(q+3/2)+O(1/q). For irrational beta, arbitrarily late admissible
pairs with bounded positive degree differences have a subsequence with
fixed integer difference H. Their bounded integer mu differences also
have a fixed subsequence, but converge to beta H, irrational: impossible.
For rational beta=s/t in lowest positive terms,

    (2tm-s(2q+3))(2tm+s(2q+3))=t^2-s^2.

If s!=t, only finitely many integer factor pairs exist. If s=t=1,
2m=2q+3 is impossible. Thus rational beta cannot give infinite A_n.

More precisely, given any H>0 all sufficiently late distinct admissible
degrees differ by more than H. Given J choose a NONZERO ACTUAL c_q
far enough out that no admissible origin lies in (q,q+3J]. Up to that
degree no later seed enters, while the same strict inequality excludes
every lower seed. The whole packet therefore has the same actual
coefficient extraction. All later kernels remain in the field, but enter
too late to affect this finite packet.

Each extraction is a finite coefficient identity in one already convergent
field. No normalized column is independently realized or analytically
subtracted. No analytic summation of the formal seed decomposition is made.
Possible cancellations elsewhere between divergent formal columns are
irrelevant to the isolated coefficient. The field is fixed as J varies;
only its existing origin q, and hence the carrier m, may vary.

## 5. Coefficient span and polynomial-in-L projections

Let M be the closed complex span of U_h(.,B) for B in V_0 and h in
the fixed K. For psi in M-perp the scalar pairing

    B -> integral_T U_h(theta,B) conjugate(psi(theta)) dtheta

is real analytic on the connected reconstruction neighborhood. Uniform
smaller strip/polydisc bounds justify its coefficients and differentiation.
It vanishes on V_0 and hence throughout that neighborhood. Every transverse
Taylor coefficient belongs to M. Theta-independent invertible multipliers
and substitutions transfer this to V and W by finite triangular scalar
combinations. This uses the analytic germ, not physical values in material.

The original PDE gives, with zero degrees below n,

    L V_d=-Delta_perp V_(d+2)-k^2 V_d
          -sum_(a=1)^d(a+1)kappa^a X^a L V_(d-a).       (R7)

Induct in d for power one. For power j, assume all degrees known at
power j-1, apply L^(j-1) to (R7), then induct in d: the first terms use
power j-1 (including degree d+2) and the sum uses power j only at smaller
degrees. Thus every coefficient of every finite L^j V_d lies in M.
No unbounded operator has been applied to an arbitrary L2 limit.

Each coefficient is a finite Fourier polynomial by c3b12. Polynomial
interpolation at its finitely many distinct eigenvalues
kappa^2(1/4-lambda^2) projects onto any whole absolute-frequency block.
The preceding finite powers show that projection belongs to M.
It need not separate the two signs: parity gives precisely a cosine or
sine. Choose, for example, the nonzero z^d coefficient of H_d. If c_q a_j
is nonzero, its projected pair is a nonzero scalar times
cos(nu_j theta) or sin(nu_j theta). Division by that scalar is allowed.
These angular functions in M are NOT asserted to be two-wall solutions.

After fixing the parity part, this reasoning uses only coefficients of that
one field. It can therefore be run in the closure of that field's meridian
trace span alone. No norm bound for the scalar divisions or resulting
finite approximations is required.

## 6. Dimension/Taylor argument and ALL finite sums

For a packet let S_J be its nonzero indices, N=|S_J| and
K_J=floor((N-1)/2), so N>=floor((J+1)/3). There are fewer than N equations

    sum c_j(i jr)^ell exp(+i jr theta_0)=0,
    sum c_j(i jr)^ell exp(-i jr theta_0)=0, 0<=ell<K_J.

A nonzero complex null vector exists and can be normalized by
sum |c_j|^2=1. Put P_J(theta)=sum c_j exp(i jr theta). These equations
give vanishing derivatives at both theta_0 and -theta_0. The derivative
sign for P_J(-theta) is harmless since the derivatives vanish.
For a=|I|/2, Taylor's integral remainder on the real line gives

    |P_J(theta)|, |P_J(-theta)|
       <=sqrt(N)(rJ a)^K_J/K_J!
       <=sqrt(N)(e rJ a/K_J)^K_J, theta in I.

The derivative estimate is just sum |c_j|(rJ)^K_J<=sqrt(N)(rJ)^K_J.
For J>=14, K_J>=floor((J-2)/6)>=(J-7)/6>=J/12. For
|I|<=1/(100 e r), the last ratio is <=12/200<1/2.

The same-parity sum f_J=sum c_j cos((m+jr)theta), or the sine version,
lies in M. Its positive distinct integer frequencies give
||f_J||_T=sqrt(pi). In the even case

    f_J=[exp(i m theta)P_J(theta)+exp(-i m theta)P_J(-theta)]/2,

and the odd case has the difference divided by 2i. Therefore
||f_J||_I<=sqrt(|I|N)2^(-K_J)->0, using N<=J+1. The possibly moving,
arbitrarily large carrier m contributes only unit-modulus factors.
Arbitrary holes in the packet cause no problem beyond the already used
lower bound on N.

A uniform lower restriction bound on ALL finite trace sums extends to their
L2 closure by continuity. It would contradict this sequence. Explicitly
approximate each f_J by a finite trace sum F_J with full-circle errors
tending to zero. Then ||F_J||_T tends to sqrt(pi) and ||F_J||_I tends to
zero. Coefficients and numbers of terms may be unbounded, which the claimed
ALL-finite-sums consumer permits. This refutes no different estimate that
includes a coefficient norm, a state norm or restrictions on the combinations.

## 7. Clarifications and limits

No correction to the recurrence, cubic coefficient or arc constant was found.
For a submitted version I recommend making the following explicit:

1. The wall-budget exclusion concerns displaced sources. The nondisplaced
   current resonant harmonic is retained and has zero tangent traces.
2. "Physical traces of K" means physical-COORDINATE traces of actual local
   analytic kernel solutions. It does not mean every h has been realized
   by a global scattering problem. Reflection preserves this local K.
3. The conclusion concerns the entire common closed span and ALL finite
   sums. A relation retaining other correlated physical state is not ruled out.

Physical entrance still requires the independently audited analytic-boundary
theorem, actual matching-sector geometry, low-degree condition and strict
slope. No conclusion about general smooth walls follows. The outgoing
response, all original walls and fluid branches are not discarded.
A native worker/verifier gate is still required for any accepted new fact.

## 8. Exact reading ledger

Acquisition is not treated as reading. A first oversized combined retrieval
of 652aba was truncated; all load-bearing sections were then reread in bounded
sections. I make no whole-proof claim for its unrelated long algebra.

- PROBLEM.md: read in full, including fixed plane wave, own complete
  exteriors, CB/SC distinction and UNIQUENESS_ONLY/protected scope.
- OPERATOR.md: read the returned full file for preferences and existing
  scope; historical entries are not premises.
- Stage05 materials/task_packet/NEXT_TASK_ADDENDUM.md: read in full.
  SHA-256 3c0dd925f474ffbcec8d02ba75885b49197abceeaaf02c3522e55be6c299f9c6.
- Stage05 control/X24_EDGE_ADVICE_TASK.md: read in full.
- Frozen X24 snapshot: all 713 lines read in overlapping ranges 1–154,
  154–410, 400–713. Sections 7–10 reconstructed here; 1–6 and 11 read for
  the necessary interfaces and limits. Section 2's external source bodies
  were NOT fetched/read or independently audited.
- Native cache c3b12ad171482057: full statement and returned proof read.
  Detailed scrutiny of proof sections 1–3 (P1–P12) and 6 (complete seed
  decomposition, separation, actual-germ limitations). Sections 4–5 and 7
  read for the Gevrey result/limits, not independently reproved.
  Cache SHA-256:
  10a70d6da81bb90349dbe139812a41fbad5f559918ef70549d6245c46a26c685.
- Native cache 652aba28e912217b: full statement read. Detailed bounded proof
  reads, in decoded .proof line numbering: Part A section 1, lines 35–100;
  Part F section 2, lines 1368–1456; Part F sections 5–6, lines 1573–1809;
  Part G section 2, lines 1985–2018. These are the exact analytic, formal
  and inherited-source interfaces used. No complete read/audit is claimed
  for the other long finite-residual/Schur-growth parts.
  Cache SHA-256:
  a9af67a9070c56d29a3b7c8e19a1ff92af0975cc868dd70200c85e9faf0ad464.
- Native cache acf7acdfa8c9fb8b: full statement read. Proof A–C fully read
  and checked for PDE synthesis, all-order wall equations and bandwidth
  through (14). The targeted repeat also read D's opening through (17);
  D–E in the earlier returned text were read for lifting/limitations, not
  used as an L2 lower bound. Cache SHA-256:
  7ac219c479b7ff18ec64d03a01f39ef329f04244bc54859d3e30a670b8042029.
- The three wrappers were checked: isError false, complete results and
  requested fact IDs. c3b12 lists predecessor 918659; 652aba/acf7 list
  918659 and c3b12. These accepted interfaces were used without a blanket
  ancestor reread.
- 11da2d95328e9c19 and d293f2d5cf2747e2 were NOT read or used as premises.
  Their optional transformed-coordinate material is unnecessary here.
- C076 source proof, mutable round24 proof, max27's inward-edge proof,
  main's boundary-source audit, unrelated historical proof packages and
  other helpers' mathematical reports were NOT read for this check.
- Operational-only reads: CLI help, deployment docs/cli-and-tools.md,
  gm_add schema, role/scope/recovery-client definitions, and stage05
  TRACE_HULL_CHECK_GM_RECEIPT.json only for publication format.
  No mathematical premise came from that receipt; no worker-local memory,
  other project or archive was read.

## 9. Publication limitation

This native helper exposes the Pharos reader tools (fact_get/search,
gm_get/search), not gm_add. Deployment gateway/roles.py confirms that reader
does not have gm_add. The recovery CLI explicitly switches to main role;
I did not use that to bypass this helper's boundary. A concise exact gm_add
request is saved as X24_EDGE_CHECK_GM_REQUEST.json for main to publish.
No GM identifier or publication success is claimed by this helper.

This record is advice only and cannot be used as an accepted predecessor.

