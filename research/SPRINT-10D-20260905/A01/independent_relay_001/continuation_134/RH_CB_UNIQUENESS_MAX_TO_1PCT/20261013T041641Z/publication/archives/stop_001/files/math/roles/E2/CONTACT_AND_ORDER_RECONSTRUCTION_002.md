# Full carrying dependency and E1 contact audit

AUTHOR/hostile reconstruction. No cold-review or service-acceptance claim.
The hypotheses and actual object are exactly those of FIRST_DERIVATION_001.
All conclusions below are conditional on that hypothetical original
same-data pair, with fixed coefficient-one p, complete walls, connected
own exteriors and no deleted source, mode or resonance.

## 1. Exact sources and the naming ambiguity

The staged C044 statement is corpus blob
c269c1402b28d815b2f7ac3db7125a70f26f825e. Its proof is
831bee1f680f6df2bf2d386431c005463ff28244. BLOB_INDEX maps both to
commit 4c14d63549cd5085a38d4dd899c7b0e3cde39ead at
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/
phase033/native_phase_033/{S,P}.md. The SAME proof blob also has the alias
continuation_083/dependencies/c082/C033_P.md. Thus phase033/C033 here
must not be confused with continuation_033/native_phase_019/P.md.

The exact carrying finite-order lemma appears in that proof at lines
35–110 (heading at 35, statement at 37, proof at 39–110). The source
index independently locates its original phase009 N.md as blob
d2b94c7d09af6c6396abff487bba327d5fb3879b, commit
798490ce445b9aa3b8d2a688a8de0ab356e5eab2, path
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/
native_phase_009/N.md. That FULL file and the FULL C044 S/P have now been
read. C044 proof truncation was repaired by exhaustive numbered chunks
1–113, 113–172, and 173–280.

The separately indexed 285d54062f3536e780072b246ecee7d04b21c6cc is an
81-line carrying excerpt in continuation_082/phase076/tasks/C2/
cup_followthrough/C033_FINITE_BOUNDARY_ORDER_READ.md. It was read FULL
and is not substituted for the source proof. All index reads are selected
record reads, not full-index mathematical audits. No old verdict is used.

Original phase009 N.md contains further three-member/fiber results whose
prior phase008 dependency is NOT imported here. Its original Lemma 2
requires an accessible cone. The C044 no-cone argument below is different
and necessary for arbitrary exposed contacts.

## 2. Finite boundary order: complete independent reconstruction

**Statement.** A nonzero real Helmholtz solution on a connected true-side
neighborhood of a smooth graph, smooth up to and zero on the graph,
cannot have every derivative zero at a graph point. There is no uniform
order over fields or domains.

First take v harmonic in Ω={x_n>f(x')}, with f(0)=Df(0)=0 and
||D²f||≤M in a chart. v vanishes on the graph and is nonzero on every
interior open set. All weighted balls are strictly inside the chart, so
there are no artificial side-boundary terms. For y∈Ω set X=x-y,
w=s²-|X|², and integrate over Ω∩B_s(y):

    H=∫v²w,  I=∫|∇v|²w²,  J=∫(X·∇v)²w.

H>0. Integration of div(v∇v w²), using Δv=0, gives
I=4∫v(X·∇v)w. Integration of div(Xv²w) gives
0=nH+I/2-2∫|X|²v². Since H'=2s∫v² and
∫|X|²v²=s²∫v²-H, this yields

    sH'=(n+2)H+I/2.

For R=|∇v|²X-2(X·∇v)∇v, div R=(n-2)|∇v|². Its graph flux is
R·ν=-(X·ν)|∇v|², because ∇v is normal there. The sphere flux is
annihilated by w². Also ∇w²=-4Xw. Integrating div(Rw²) consequently gives

    -B=(n-2)I-4∫|X|²|∇v|²w+8J,
    B=∫_(∂Ω∩B_s(y))(X·ν)|∇v|²w².

Using I'=4s∫|∇v|²w and |X|²=s²-w obtains

    sI'=(n+2)I+8J+B.

Thus N=I/H satisfies

    N'=B/(sH)+8J/(sH)-N²/(2s).

Cauchy–Schwarz in I=4∫v(X·∇v)w gives I²≤16HJ. Therefore N'≥0
on any radius range with X·ν≥0 at the actual graph. The sign is verified
next, not assumed from a boundary-centred star-shaped ball.

For r small choose a=A r² with A>M+1 and y=a e_n. At a graph point
x=(x',f(x')) with |x|≤r,

    (x-y)·ν=(x'·Df-f+a)/sqrt(1+|Df|²)≥0,

since |x'·Df-f|≤M|x'|²/2. Every graph point in B_(r-a)(y) lies in
B_r(0), so N is nondecreasing for s≤r-a, for THIS fixed centre y.
As d log H/d log s=n+2+N/2, log H is convex in log s. Write
G(r)=∫_(Ω∩B_r(0))v²(r²-|x|²). For centres distance a apart,

    (s²-|x-y|²)_+ ≤ ((s+a)²-|x|²)_+.

This follows directly from |x|²-|x-y|²≤2as+a² wherever the left
weight is positive. Interchanging the centres gives the reverse-centre
comparison. For s1=r/4-a, s2=r/2+a, s3=r-a,

    H(s1)≤G(r/4), H(s2)≥G(r/2), H(s3)≤G(r).

Convexity gives

    log[G(r/2)/G(r/4)] ≤ L(Ar) log[G(r)/G(r/2)],
    L(ε)=log[(1/2+ε)/(1/4-ε)]/log[(1-ε)/(1/2+ε)].

All radii are positive and ordered for r sufficiently small.
L is smooth, L(0)=1 and 0<L(ε)≤1+Cε near zero. Put r_h=2^-h r0 and
F_h=log[G(r_h)/G(r_(h+1))]≥0. Then

    F_(h+1)≤(1+CA r_h)F_h,
    F_h≤F_0 exp(CA Σ_(l<h)r_l)≤F_0 exp(2CA r0)=C_*.

Hence G(r_h)≥G(r0)exp(-h C_*); monotonicity of G interpolates a
lower power bound G(r)≥c r^β with finite β. Infinite-order vanishing
would give |v(x)|≤C_N|x|^N for every N, and thus
G(r)≤C'_N r^(2N+n+2), a contradiction. Weighted identities hold first
at regular radii and then in integrated form by absolute continuity.

For (Δ+k²)u=0 in three dimensions, v(x,t)=e^(kt)u(x) is harmonic in
the four-dimensional product chart. The product boundary is still a
smooth graph, its Hessian bound is unchanged, and its zero trace is
preserved. Infinite order for u implies infinite order for v. Interior
analyticity and connectedness give nonzero v on every open set. This
proves the stated qualitative lemma. It does not continue the physical
field through material or alter its incident wave.

The phase009 source credits Banerjee–Garofalo, arXiv:1605.02363v1,
Theorem 1.1, for the broader shifted-centre technique. This reconstruction
does NOT invoke that external general theorem: all needed constant-
coefficient calculations are displayed above. The public paper was not
newly read by E2 and is not an imported black-box dependency.

## 3. No-cone tangent-sheet test, reconstructed

Let u be as above in z>f(s), and g another smooth graph tangent at 0.
Suppose an open A accumulates at 0, g>f on A, and u(s,g(s))=0 there.
Choose a smooth extension ũ through f merely to define

    J(s)=∫_0^1 ∂zũ(s,f(s)+τ(g(s)-f(s))) dτ

on a whole parameter disk. On A the integration segment is in the true
side, so J=0 by the two zero values and division by the positive gap.
Every derivative of the smooth J vanishes at every point of open A;
continuity at 0 makes every jet of J there zero. No cone or lower gap
bound is needed.

Let P_m be the first nonzero homogeneous Taylor polynomial of u at 0,
whose finite degree exists by section 2. True-side PDE derivatives give
ΔP_m=0, and the own trace gives P_m(s,0)=0. Because f,g=O(|s|²), the
degree m-1 term of J is ∂zP_m(s,0), hence that polynomial is zero.
Expand P_m=Σ z^a p_a(s). Then p0=p1=0 and harmonicity gives
(a+2)(a+1)p_(a+2)=-Δ_s p_a, forcing P_m=0. This contradicts its choice.
Only the graph gap was divided by; the normal derivative may vanish.

## 4. Exhaustive exposed-contact classification

Re U_j is nonzero on every open subset of its connected own exterior:
otherwise interior continuation makes it zero throughout G_j, contradicted
by Re U_j((2πN/k)d)=1+O(1/N). This supplies the real u used above with
the original incident coefficient exactly one.

* **Same oriented tangent plane:** write D_j={z<f_j(s)}. The local
  common epigraph z>max(f1,f2) is connected and meets E, so it is in E.
  On {f2>f1}, U1 vanishes on the second graph by its E-side trace; section
  3 excludes that open sign set accumulating at the contact. Apply the
  SAME argument to U2 on {f1>f2}. If the graphs differed arbitrarily near
  the point, one sign would accumulate. They therefore coincide in a
  neighborhood, with equal sides and exterior in E.
* **Opposite oriented tangent planes:** write D1={z<f}, D2={z>g}.
  Only project E within the small cylinder to obtain open A. Exposure
  makes A accumulate at 0. For s∈A the nonempty connected vertical fibre
  f(s)<z<g(s) meets E and hence lies in E. Its upper trace is U1=0;
  section 3 gives a contradiction. Inaccessible strips are never used.
* **Nonparallel normals:** defining functions a,b for own exteriors and
  a longitudinal t form smooth coordinates. The common quadrant
  {a>0,b>0} is connected, meets E and hence is wholly E. Both graphs
  really occur, with no tangency perturbation.

The same-side coincident exposed set is relatively open and closed in
both full boundaries: at a limit point exposure, equal normals and both
walls persist; the first bullet supplies coincidence there. Since each
Γ_j is connected, any such patch forces Γ1=Γ2 with equal material sides,
and therefore D1=D2. For a distinct CB pair this alternative is absent.
One elementary way to see the last implication is that each connected
compact embedded wall has a bounded and an unbounded complement side;
bounded one-sided D_j with that whole boundary must occupy its bounded
side. No genus-zero assumption occurs.

Transverse points form a closed smooth one-dimensional manifold: limits
cannot have opposite normals, nor same normals (which would give a
coincident neighborhood devoid of transverse points). The coordinate
axis a=b=0 supplies charts without boundary. Compactness gives finitely
many circles. At a point the common E-side jets yield a finite nonzero
homogeneous harmonic P vanishing on both tangent planes. In coordinates
along their intersection, its highest longitudinal coefficient is a
nonzero planar homogeneous harmonic polynomial. Its two zero lines give
sin(nα)=0 for an integer n≥2. Thus the normal angle is in πQ∩(0,π);
continuity makes it constant on each connected circle. This extra angle
claim is reconstructed for completeness, not needed for closure separation.

These alternatives cover arbitrary exposed smooth contacts: high-order
and infinitely flat tangencies, both relative signs, and transverse
intersections. They say nothing analogous about buried contacts.

## 5. Same-field closure separation, without hidden-wall assumptions

Fix j. Every x∈cl(O_j) has arbitrarily small chart neighborhoods Q for
which Q∩O_j is nonempty and connected:

1. At x∈G_j away from ∂E, a sufficiently small ball is in O_j.
2. At x∈Γ_j away from ∂E, x is outside cl(E); a small own-wall chart
   has O_j equal to its own-fluid half. Any opponent wall through it is
   an interior interface for this U_j and is NOT removed from O_j.
3. At x∈G_j∩∂E, the opponent wall divides a chart entirely in G_j;
   its exterior half lies in E, and O_j is its material half.
4. At x∈Γ_j∩∂E but not Γ_(3-j), the own-fluid half is entirely E,
   so such a point cannot belong to cl(O_j).
5. At x on both walls and ∂E, same-side coincidence likewise leaves
   no O_j; opposite normals are impossible. At a transverse point,
   O_j is exactly {a>0,b<0} in the appropriate coordinate box.

In case 5 the opponent wall b=0,a>0 belongs to cl(E) and is removed;
it must not be included in the strict quadrant. This confirms E1's formula.
These cases are exhaustive because cl(G_j)=G_j∪Γ_j for a smooth
one-sided material. If two different component closures met x, every
small such Q would meet both components, contradicting connected Q∩O_j.
They are disjoint. Cover compact cl(O_j) by finitely many such Q's.
Each Q meets only one component, while every component is met by the
cover. Thus there are finitely many components. Their compact disjoint
closures then have positive pairwise distance for this fixed pair only.

The direct entrance proof is in FIRST_DERIVATION_001. No error was found
in either of E1's two requested conclusions after this reconstruction.
The result does not assert regularity or finite stratification of all
buried intersections, uniform component separation, or a uniqueness
contradiction. No favorable foreign label has been imported.

## 6. Proof and scope status

Scope: conditional structural deductions for the original hypothetical
CB same-data pair, not a substitute pair, finite-mode system or normalized
field. Full-field uniqueness remains unproved. No verifier was called;
FRESH_NOT_SUBMITTED and NOT_FORMALIZED.

First unproved global arrow: exclude distinct original-p pairs satisfying
these entrance/contact constraints by an additional actual-source
incompatibility. The incidence question is examined in the next artifact.
Reproduce by checking the two weighted divergence identities, signed
shifted centres, both tangent sign sets, accessible-fibre projection, and
the five local O_j charts. Terminal verdict: CHECKPOINT.
