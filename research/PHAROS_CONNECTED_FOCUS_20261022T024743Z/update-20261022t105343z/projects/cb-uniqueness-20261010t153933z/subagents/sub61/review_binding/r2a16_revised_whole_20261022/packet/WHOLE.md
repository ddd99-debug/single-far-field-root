# Complete R2A16 author revision and evidence

stage11a; assignment labelled round44; execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED. No native gate or accepted fragment.
Original source: 58d4591043c22a62. Original run: 20261022T080054Z_4f01f5c85aea, wrong / 1 critical / 0 gaps.
The originals and rejected run are frozen. This is one complete revised theorem/proof, not an append-only patch or narrowed scalar claim.

<!-- BEGIN S.md -->

# R2A16 — uniform local actual Dirichlet/Gevrey input

Original author stage11r2a; integrated revision by stage11a, round44.
execution_backend: PHAROS; 2026-10-22 UTC.
Status: **AUTHOR_UNVERIFIED. Complete norm-budget revision; no native gate.**
The original complete candidate 58d4591043c22a62 was rejected in run
20261022T080054Z_4f01f5c85aea (wrong / 1 critical / 0 gaps). This revision
retains all four conclusions and the component-summed norm below. Its
internal proof replaces the false tensor-to-component conversion and
recomputes all dependent budgets. The old verdict remains unchanged;
this new object has no native correctness verdict or accepted fragment.
All new lemmas are internal to P.md. This is not an accepted repair of
R2A14 or a signed-response, self-map, control-cost, or zero-wall theorem.

## Fixed physical data and the independent ball

Fix the original k>0, d in the real unit sphere, and p(x)=exp(ik d·x)
with coefficient one. Fix one finite legal CB material D*: a nonempty
bounded path-connected open subset of R³, with a connected compact
one-sided embedded C∞ complete boundary Γ*, and connected complete
own exterior. Let U*=p+s* be its actual sound-soft field, with s*
outgoing, and let q*=∂ν U*, where ν points from material into fluid.
Assume a protected open boundary patch is real analytic and contains
an actual transverse zero of q*. No analyticity is assumed elsewhere.

This includes the actual finite body in fact 710f3a7e2925744b, Part B:
fix its ε and then one strictly positive h before making any choice
below. Its selected zero lies on an exactly unchanged spherical patch.
No estimate here is uniform when those parameters degenerate.

Fix a real analytic chart X0:V→Γ* containing that zero, compactly
nested source regions Vout compactly contained in Vmid compactly
contained in V, a positive normal-collar thickness, and positive
separations from the rest of the wall and the artificial collar edges.
The reference chart may be the actual q*-coordinate chart: P.1 and
P.7 construct its analytic bounds internally from the fixed problem.
Fix a compact support set S contained in Vout (including, if desired,
the preassigned protected annulus of R2A15). Fix s>1 and ρ>0 BEFORE
choosing any graph. Define, for a function on a real d-dimensional
coordinate set V and multi-indices α,

    |v|s,r;V = Σα r^|α|/(|α|!)^s ||∂α v||L∞(V).             (1)

Use the sum of component norms for vectors and matrices, including
every scalar matrix entry. A complex scalar counts as one component
with absolute-value norm; its real/imaginary two-vector is accounted
for explicitly in P.7. All derivative tensors use induced l1 norms
only for the auxiliary pair estimates in P.1; these do not replace (1).
Define the independent ball

    B = {f∈C∞(Γ*;R): supp f⊂X0(S), |f∘X0|s,ρ;V≤δ}.       (2)

Functions supported on a closed set are required to have smooth zero
extension. The family is not an output image. Df is the actual normal
graph material, realized by the fixed compactly supported tubular
ambient map. Put Xf(z)=X0(z)+f(X0(z))ν0(z), Γf=∂Df, and let Uf,
qf=∂νf Uf be the complete original-plane field and scalar conormal.

The fixed data also include a truncation sphere on which the map is
identity, the full outgoing operator TR, the norm K*=||B*^-1|| of the
complete fixed weak inverse, its finite perturbation and collar
constants, and one finite global H1/2 trace-lifting norm. They are
finite geometric data, not universal constants or projected inverses.

For observations, prescribe the complete compact complex collar O
used in the full observation norm. It has an open enlargement O+
with a positive coordinate-polydisk margin ηo, and satisfies the
strict source-to-entire-wall separation and square-root-branch
conditions in P.6. These are satisfied by the collar with imaginary
width less than half its real source clearance in R2A15. Also fix the
complete compact complex direction set Z in {ζ∈C³:ζ·ζ=1}, an open
enlargement Z+, and a finite analytic atlas with coordinate margin ηζ.
The dot is bilinear. No measured incident fields are added.

## Claimed local input theorem

There is a δ>0 and explicitly constructed positive output widths and
finite common bounds, depending only on the named data, with the
following properties simultaneously for every f in (2). P.md gives
the choices in their order, including the width and amplitude recipes;
no conclusion below is an assumption of that recipe.

1. **Actual conormal.** Df remains legal CB, its full weak inverse has
norm at most 2K*, and

    |qf∘Xf|s,rq;Vout ≤ Cq.                                 (3)

Cq includes the actual nonzero starting norm, bounded by a fixed local
constant times 2K*||ℓp||. rq comes from the flattened coefficient
bounds, the finite Dirichlet estimate, and the real patch gaps.

2. **Nonhomogeneous full outgoing DtN.** Fix a separate input width
ρb>0. Let b be a complete trace on Γf, with pulled trace b# in
H1/2(Γ*) and local pullback b(Xf(z)) in the class (1) on Vmid.
No global Gevrey hypothesis on b is imposed. For the complete outgoing
Dirichlet solver Ef and Λfb=∂νf Efb there are rΛ>0, CΛ<∞ such that

    |(Λfb)∘Xf|s,rΛ;Vout
      ≤ CΛ ( |b∘Xf|s,ρb;Vmid + CE ||b#||H1/2(Γ*) ),        (4)

where CE=CL(1+2K* MB), CL is the fixed trace lift norm and MB a common
full weak-form bound. The same conclusion applies after multiplication
by a prescribed Gevrey cutoff, at the minimum of its width and rΛ,
with its norm included. The exact conormal contains tangential b
derivatives, as displayed in P.5. This is a local upper estimate for
the full operator, including the response to remote rough trace data.

3. **Complete separated kernels and observation derivatives.** Let

    Gf(o,y)=Φk(y-o)-Ef[Φk(·-o)|Γf](y),
    Φk(x)=exp(ik sqrt(x·x))/(4π sqrt(x·x)),
    Pf(o,y)=∂νy Gf(o,y),
    Kf(ζ,y)=∂νy Uf[y;exp(-ik ζ·y)].                        (5)

The latter notation means the total zero-wall solution for a
mathematical test plane, used only to represent the kernel. Pf is the
actual Poisson kernel for physical surface area; Kf is its FF4 kernel:

    Efb(o)=∫Γf Pf(o,y)b(y)dSy,
    FEfb(ζ)=∫Γf Kf(ζ,y)b(y)dSy,
    Efb(rθ)=exp(ikr)FEfb(θ)/(4πr)+O(r^-2).                (6)

There are rK>0, CK<∞ such that on the ENTIRE prescribed compacts,
for every observer multi-index β,

    |∂o^β Pf(o,Xf(·))|s,rK;Vout
        ≤ CK β! ηo^-|β|,
    |∂ζ^β Kf(ζ,Xf(·))|s,rK;Vout
        ≤ CK β! ηζ^-|β|.                                 (7)

Direction derivatives mean the specified analytic coordinates of
the finite atlas. The separated Gf itself has the corresponding
estimate on a smaller real source collar, with its full three real
source coordinates and a named width rG. P.6 gives finite-load bounds
over O+ and Z+, including the actual full inverse and all modes.
The source width is real Gevrey. No holomorphic source continuation
is claimed when s>1.

4. **Actual q coordinates and transport.** Write
Qf(z)=(Re(qf(Xf(z))),Im(qf(Xf(z)))). There are nested real image disks
W compactly contained in W+, with positive image margin ηw, such
that the actual inverses Zf=(Qf)^-1 exist on W+, take values in
Vout, and satisfy a common positive singular-value bound for DQf.
These finite-order properties use fact 9c6765dbbdd8695f. In addition,
this proof supplies a real Gevrey inverse bound

    |Zf|s,rZ;W ≤ CZ,                                     (8)

where rZ explicitly depends on the bound and width in (3), the
singular-value lower bound σ, and ηw. In P(70) the corrected bound is
CZ=8AZ, with AZ bounding the real inverse in the l1 convention.
For every two-variable m-component object with auxiliary pair (Ai,Bi),
P(73) uses the actual component count and the bound 4m Ai.
Full Jacobians and their scalar entries have the additional derivative
accounting in P(15). Put

    xf(w)=Xf(Zf(w)),
    gf(z)=DXf(z)^T DXf(z),
    μf(w)=sqrt(det gf(Zf(w))) |det DZf(w)|.               (9)

The maps xf, the metric gf and its inverse, their q-coordinate
pullbacks, μf and μf^-1 all have positive common output widths and
finite common norms. P.7 gives a finite budget calculation for them
and positive upper and lower bounds for μf. If rhat is supported in
W with finite Gevrey norm, the exact density transport

    rf(xf(w))=μ0(w) rhat(w)/μf(w)                        (10)

has a bound at a positive common width, linear in the rhat norm,
and preserves ∫Γf rf dS=∫W μ0 rhat dw, including exact zero mean.
On every fixed protected annulus a≤|w|≤b contained in W, division
by qf or its conjugate in the actual chart has an explicit positive
width depending on a and the annulus margin. Division is not made
at the zero. P.7 also gives the corresponding bound in reference
coordinates when a lower bound for |qf| is supplied.

## Exact scope

This is the necessary local input requested in TASK. Its new proof is
author-level and unverified; the only native facts used at their stated
scopes are 710f3a7e2925744b, 9c6765dbbdd8695f and edce6d1507222d53.
Murthy's original Dirichlet recursion is specialized and proved with
the actual coefficients, rather than imported as a uniformity claim.

The amplitude may be large, the permissible δ may be small, and the
q-coordinate width may deteriorate with the full resonant inverse
or the q-chart margin. There is no uniform small-mouth assertion.
In particular this theorem does not pay N41's actual target-tail
control price, the signed quadratic carrier remainder, a Gevrey
self-map, an exact control inverse, a nonlinear iteration, or a
complete second zero wall. General CB uniqueness and construction
of a complete original counterpair remain unresolved.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Complete author proof of the local actual input

AUTHOR_UNVERIFIED; PHAROS; R2A16, complete stage11a round44 revision.
The original run20261022T080054Z_4f01f5c85aea rejected its false P(14);
no original section or revised section is treated as accepted.
The proof is one object. Internal
estimates below are not separately accepted facts. Native facts are
cited where their verified scopes enter. All constants are chosen
before the variable graph, trace, or observer.

## P.0. Source, conventions, and what is being specialized

The primary source is M. K. Venkatesha Murthy, *A remark on the
regularity at the boundary for solutions of elliptic equations*,
Annali della Scuola Normale Superiore di Pisa, series 3, 15(4) (1961),
355–370, paper identifier ASNSP_1961_3_15_4_355_0, no arXiv identifier.
Original scan: https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf.
The original printed pp.356–370 were personally read as page images;
the cached OCR alone omits essential formulas.

Here is its full relevant theorem, in present notation. For an elliptic
operator A of order 2m in a half ball in R^ν, and boundary operators Bj
of order at most 2m-1-j, suppose the compactly supported estimate (2)
on p.359 holds: the L² norm of all derivatives of order 2m is bounded
by a fixed multiple of the L² norm of A applied to the function and
the H^(j+1/2) norms of its Bj traces. Suppose the coefficients of A
and Bj obey |D^α a|≤H1 H2^|α| M_|α| on compact subsets up to the flat
face, where binom(n,j) Mj M(n-j)≤C Mn. A smooth solution Au=F,
Bju=gj, with F in the same derivative class and gj in the shifted
class with weights M(n-j-1), belongs locally up to that face to the
class with weights M(n-2m+floor(ν/2)+1).

For ν=3, m=1, B1=identity and B0=0 this is a Dirichlet result with
unshifted output. It does not impose an extra Neumann condition.
For Mn=(n!)^s the sequence condition follows from
binom(n,j)^(1-s)≤1. The proof uses the weighted tangential norms on
p.360, Lemma 3.1 (8), pp.361–365, and Lemma 3.2 (12), pp.365–366.
The cutoff movement is (R-r)/(n+1). The normal induction solves for
the top normal derivative, (16)–(20), pp.367–369, followed by Sobolev
on pp.369–370. Those steps retain normal derivatives of coefficients.

For orientation the source chooses λT=(3C5+1)(H2 R1+1), and then
θ≤min(1/2,1/(16 C H1)), λbar≥max(2H2R1/θ,λT/θ). The constants
in this proof below are deliberately larger. They are obtained by
writing the scalar second-order recurrence explicitly, with a maximum
over multi-indices instead of the source's square sum. This avoids
importing the source's nonhomogeneous boundary norm conversion. We
subtract a local constant-normal lift, and prove the resulting forced
zero-Dirichlet estimate. The finite starting solution norm is retained.

Only the native complete weak inverse and finite-order material
regularity of 9c6765dbbdd8695f, Part II, are used at the global level.
The actual finite geometry is 710f3a7e2925744b, Part B and P §§1,4,5.
The complete Green/FF4 convention is edce6d1507222d53, Part 1,
and 9c6765dbbdd8695f, P.I §2. Their scope is not Gevrey regularity.

Throughout factorials of negative integers in recurrence denominators
are replaced by 1. Constants named as norms of fixed finite-order
maps are legitimate numerical data of the fixed body. No high-order
solution norm is placed among those data.

## P.1. A quantitative calculus and the actual flattened coefficients

Write N(d,r) for the summed norm (S.1) in d real coordinates. On this
space multiplication is an algebra operation of norm at most one:

    N(d,r)(uv) ≤ N(d,r)(u) N(d,r)(v).                     (11)

Indeed for α=β+γ, n=|α|, j=|β|, the weighted Leibniz coefficient is
binom(α,β)(j!)^s((n-j)!)^s/(n!)^s≤binom(n,j)^(1-s)≤1.
Summing over all β,γ proves (11). Entrywise sum matrix norms make
matrix multiplication submultiplicative as well. Restrictions to
smaller real domains decrease the norms.

For 0<θ<1 and integer l≥0 define the finite number

    Dl(s,θ)=sup(n≥0) θ^n ((n+l)!/n!)^s.                  (12)

Every fixed derivative of order l obeys

    |D^β v|s,θr ≤ r^-l Dl(s,θ) |v|s,r,   |β|=l.         (13)

This follows term by term from the definition, using the injection
α↦α+β; the supremum is finite since its factorial ratio is a fixed
polynomial raised to s. Sums over finitely many derivatives carry
their finite number of terms. We will also use Js,l=Dl(s,1/2).

For explicit budgets a function v with m scalar output components
has pair (A,B) if sup_x ||D^n v(x)||_(l1,...,l1;l1)≤A B^n(n!)^s
for n≥0. Domain and output are real or complex as appropriate; a
matrix output is its list of ALL scalar entries with l1 norm. The
derivative norm is the induced multilinear norm, not the sum of the
suprema of its entries. For n=0 use sup_x ||v(x)||1. Fixing coordinate
input vectors and one output component bounds each coordinate
derivative by the same A B^n(n!)^s. Therefore in d variables

    |v|s,r ≤ m A(1-Br)^-d,  0<r<1/B.                   (14)

Indeed there are binom(n+d-1,d-1) multi-indices of order n; sum that
bound first over those indices and then over the m output components.
The converse is exact: a component-summed norm at r bounded by A gives
pair (A,1/r). To prove it, fix an ordered coordinate derivative of
order n. Its output l1 norm is at most the sum of the component
suprema, which is ≤A r^-n(n!)^s. Multilinearity and expansion of
l1-unit inputs show that the induced norm is the maximum over these
coordinate input tuples. No output factor is needed in this direction.

For example on (-1,1), v=((1+x)/2,(1-x)/2) has pair (1,1) but
component-summed norm 2+r. Formula (14) gives 2/(1-r), which bounds it;
the old 1/(1-r) does not. The norm in S(1) has not been changed.

Useful recipes, with each resulting output component list specified,
are

    sum:               (ΣAi, max Bi),
    product:           (A1 A2, B1+B2),
    one fixed ∂a:      (A B Js,1, 2B),
    full Jacobian Dv:  (d A B Js,1, 2B).                (15)

The product rule applies to scalar products and to any fixed bilinear
contraction of l1 norm ≤1, including entry-list matrix multiplication.
Transpose and the 2-by-2 adjugate permute entries up to signs and have
norm one. The Leibniz coefficients after division by (n!)^s are ≤1;
Σj B1^j B2^(n-j)≤(B1+B2)^n proves the product recipe.
The fixed-coordinate derivative recipe follows from (12). For a full
Jacobian, sum the output l1 norms over its d coordinate columns BEFORE
taking the supremum. This gives the displayed factor d. More generally
the array of all ordered derivatives of order l has pair
(d^l A B^l Js,l,2B); taking a subset of entries decreases this bound.
This accounts for every later passage from a tensor to an entry list.

We abbreviate the first two rules by Sum and Prod, and the last by
Der_d(A,B). If a proof estimates scalar entries separately, their
amplitudes must first be summed to form a pair for the entire array.
Alternatively (14) may be applied separately to each scalar entry;
one must never interchange sum(supremum) with supremum(sum).

We record a real composition recipe, including its proof, for use both
here and in P.7. For positive integers j1+...+jk=n, all ji≥1,

    k! Πi ji! ≤ n!.                                    (16)

For fixed n,k the product is maximized when k-1 entries are one:
replacing a,b≥2 by a+b-1,1 increases the product, since
(a+b-1)!≥a!b!. The remaining inequality k!(n-k+1)!≤n! follows from
binom(n,k-1)≥k for 1≤k≤n. In the Faà di Bruno partition formula,
division by (n!)^s therefore leaves each coefficient no larger than
the ordinary analytic coefficient after dividing each input derivative
by its own (j!)^s. More explicitly, if mj is the number of j-blocks,
the extra factor is

    [ k! Πj(j!)^mj / n! ]^(s-1) ≤ 1,

and the remaining coefficient is k!/Πj mj!.
This proves a positive scalar formal-series majorization of the jets.
It is a statement about real derivatives, not convergence of the
Taylor series of the underlying functions.

If F has pair (A,B) on a neighborhood of G's range, and G has pair
(H,C), the series G(t)-G(0) is majorized by H C t/(1-Ct). Hence
the jets of F∘G are majorized by A/[1-BH C t/(1-Ct)]. On the complex
scalar disk |t|≤[2C(1+2BH)]^-1 its modulus is at most 2A. Cauchy's
coefficient bound gives the concrete composition recipe

    Comp((A,B),(H,C))=(2A, 2C(1+2BH)).                   (17)

The analytic scalar series is an algebraic majorant only. If an outer
function h is analytic on a complex R-neighborhood of the compact
real range and |h|≤M there, Cauchy gives its pair (M,1/R); (17) applies.
For reciprocal of a real quantity ≥a>0 use R=a/2, M=2/a. For its square
root with range in [a,A0], use R=a/2, M=sqrt(A0+a/2). Complex reciprocal
on a compact set with |z|≥a has the same disk radii and bound. Finite
polynomials are handled by (15). These rules pay every division below.
For later tables write, explicitly,

    Rec_a(A,B)=(4/a, 2B(1+4A/a)),
    Root_[a,b](A,B)=(2sqrt(b+a/2), 2B(1+4A/a)).          (17a)

These are (17) for the reciprocal and positive square root, not
new assumptions. They have scalar output. For a complex scalar
reciprocal, use the complex one-variable disk and its complex modulus;
the real-domain derivative bound follows by the same jet calculation.
Comp preserves the output component list of its OUTER function.
Neither its amplitude nor its growth needs a new dimension factor
until (14) is used to convert the final pair to the stated norm.

Now put f#=f∘X0 and define the REAL local flattening on the fluid side

    Ff(z,t)=X0(z)+(t+f#(z))ν0(z),  t≥0.                 (18)

It agrees in a smaller collar with the global tubular map of native9c
composed with the reference chart. The smooth global cutoff changes
only outside this collar. Let Jf=DFf, jf=det Jf. Choose the orientation
of z so j0>0. The three columns of Jf are exactly

    ∂aX0+(t+f#)∂aν0+(∂a f#)ν0, a=1,2;   ν0.           (19)

In particular the t-dependence of the coefficients is retained.
Fix rref>0 for which X0, ν0, J0 and J0^-1 on the closed reference
collar have finite summed Gevrey norms. This is supplied by their
fixed real analytic extensions and positive reference Jacobian.
Choose ra=min(ρ/4,rref), rc=ra/2. Let M0=|J0^-1|s,ra,
MJ=|J0|s,ra, and define Mν=|ν0|s,ra+Σ(a=1,2)|∂aν0|s,ra,
with every vector component included in each norm. By (13), with

    Ef=J0^-1(Jf-J0),
    Cmat=M0 Mν [2+2ρ^-1 D1(s,ra/ρ)],                   (20)

we have |Ef|s,ra≤Cmat δ. To check the count, the two perturbation
columns in (19) have sum of norms at most
δ Σa|∂aν0|s,ra+2δρ^-1D1(s,ra/ρ)|ν0|s,ra; the third is zero.
Thus (20) is already an ENTRY-SUM estimate, not an application of (14).
Take δ≤min(1,1/(2Cmat)). Then

    |Jf^-1|s,ra≤2M0,    |Jf|s,ra≤MJ+1/(2M0).           (21)

For the inverse, expand Jf^-1=Σ(n≥0)(-Ef)^n J0^-1 and estimate
the n=0 term directly by M0. The remaining terms are bounded by
M0 Σ(n≥1)(Cmat δ)^n, giving 2M0. This does not assign norm one
to the identity matrix in the entry-sum norm. For the forward
matrix the two-column estimate preceding (21) gives
|Jf-J0|s,ra≤Cmat δ/M0≤1/(2M0), which proves its stated bound.
Determinants are finite polynomials, so both
jf and jf^-1=det(Jf^-1) have norms bounded, for example, by six times
the cube of the corresponding matrix bound. No qualitative reciprocal
closure is used without a bound.
All matrix bounds in (20)–(23) are direct component-summed bounds:
Jf and Jf^-1 each have nine scalar entries, and transposition preserves
their entry-sum norms. Thus no conversion by the false old (14) is
hidden in (21), the determinant bounds, or the matrix product in (22).

The pulled-back Helmholtz operator, in nondivergence form, is

    Lf u=Σij aij ∂ij u +Σj bj ∂j u+k²u,
    a=Jf^-1 Jf^-T,    bj=jf^-1 Σi ∂i(jf aij).           (22)

This is exactly jf^-1 div(jf a∇u)+k²u. The ra algebra bounds and
(13) for one derivative, at rc, give a named finite coefficient norm
as follows. Put VJ=2M0, WJ=MJ+1/(2M0), Jb=6WJ³, Ib=6VJ³,
Cder=ra^-1D1(s,1/2), and take

    H=1+k²+2VJ²+6 Ib Cder Jb VJ².

The last term bounds the sum of the bj norms; the factor two allows
mixed second derivatives to be combined. Thus, for all entries cγ
of (22), with |γ|≤2,

    |D^α cγ|≤H A^|α|(|α|!)^s,  A=max(1,rc^-1),
    λ0 I≤a≤Λ0 I,                                      (23)

where λ0=(MJ+1/(2M0))^-2 and Λ0=4M0² are allowable bounds.
Here and below enlarging a bound means replacing it by the displayed
sum/max of finitely many already named constants, not taking a
supremum over unknown high solution derivatives. Set E1=3HA,
Eb=3H, Ec=k². These bound the leading coefficient's Lipschitz norm
and the lower-order coefficient sums. The rules (15),(17), using
a33≥λ0, also give common pairs (HN,AN) for every coefficient of

    ∂tt u=G+Σ(|γ|≤2,γ3≤1) cN,γ D^γu,
    G=F/a33,                                           (24)

when Lf u=F. The sum has at most nine terms after equal mixed
derivatives are combined; taking ten instead changes nothing below.
The same rules give a common pair (Hν,Bν) for sqrt(a33), a3a/sqrt(a33),
and a common metric/area pair. All these quantities depend only on
the graph input and reference analytic geometry, not on the field.
Here is a fixed choice resolving every amplitude and scalar count in
these instructions. Each individual cγ has scalar pair (H,A) by (23).
Put

    (AR,BR)=Rec_λ0(H,A),
    HN=max(1,10H AR),       AN=max(1,A+BR),
    (AS,BS)=Root_[λ0,Λ0](H,A),
    (AT,BT)=Rec_sqrt(λ0)(AS,BS),
    Hν=max(1,AS,H AT),     Bν=max(1,BS,A+BT).            (24a)

Then every divided cN,γ has pair (H AR,A+BR); HN also bounds the
sum of their at most ten amplitudes. The coefficients sqrt(a33)
and a3a/sqrt(a33), a=1,2, individually have pair (Hν,Bν).
They are scalars, so they have m=1 when (14) is applied. The two
tangential terms will be summed explicitly in (53a). The complete
real normal νf, if kept as a three-component vector, has pair
Prod((VJ,ra^-1),(AT,BT)); its output count is three.
The metric/area computation is specified, entry by entry, in P.7.

Finally choose δ small enough that the global ambient displacement
has C6 norm in the native9c ball. If Cext is the fixed normal-extension
norm, (1) gives the sufficient bound

    ||Vf||C6≤Cext δ Σ(j=0..6) Nj ρ^-j(j!)^s,             (25)

where Nj counts the finitely many chart derivatives in this norm.
Also impose K* Cpert ||Vf||C1≤1/2, using native9c (R8).
Then ||Bf^-1||≤2K*. The ambient isotopy in native9c (R31) preserves
the ENTIRE material, wall, and own exterior connectedness and all
positive separations after a further finite C1 shrink. The load ℓp
on the fixed outer sphere is unchanged. In particular

    ||Uf∘Φf||H1 ≤ 2K*||ℓp||.                            (26)

These are finite-order uses of a verified fact, not factorial input.

If X0 is to be the exact q*-coordinate chart, first run P.2–P.4
below at the single graph f=0 in any ordinary analytic geometric
chart, with s=1 and F=0. The same factorial arithmetic is valid for
s=1. It gives an analytic bound for q*. The inverse construction in
P.7 with s=1 has a convergent Taylor majorant and gives an analytic
inverse at its transverse zero. Its finite chart constants then define
X0 and rref before (2) is introduced. This is an internal preliminary
fixed-body argument and is not an appeal to unverified R2A15.

## P.2. Uniform finite-order Dirichlet admissibility

We supply the local estimate needed by Murthy's recursion. Its
constant does not depend on a derivative order. Let the half balls
B_R^+ be centered at a point of the flat face, in the coordinates
of (18). Choose one R0>0, smaller than all fixed real chart/collar
margins divided by eight, and so small that

    R0≤1,
    λ0^-1(3E1 R0+2Eb R0+4Ec R0²)≤1/4.                  (27)

For example additionally taking
R0≤λ0/[1000(1+E1+Eb+Ec)] suffices. This choice works at every center
in the protected intermediate patch and for every graph.

For a constant real SPD matrix a0 with eigenvalues in [λ0,Λ0],
a linear change x=S y, a0=SS^T, turns a0:D² into Δ and turns the
boundary plane into a plane. A rotation makes that plane horizontal.
The odd extension of an H² function with zero trace is H² on the
whole space; its value and first derivatives match at the plane.
Fourier transformation then gives ||D²v||2≤λ0^-1||a0:D²v||2,
where the Hessian uses the Frobenius sum. The constant Jacobian
cancels between the two L² norms. This also holds by density.

For nonzero trace, subtract the Fourier lift with multiplier
exp(-t sqrt(1+|ξ|²)). Integrating its derivatives of order at most
two in t bounds its H² norm by a numerical constant times the
H3/2 norm of its trace. The preceding linear map distorts these
norms by a finite factor determined by λ0,Λ0. Denote this explicit
finite map norm by Ctr(λ0,Λ0). Consequently the frozen-coefficient
estimate also has the term Ctr||v|t=0||H3/2.

For a smooth v supported in the half ball of radius R0, freezing a
at its center leaves at most 3E1R0||D²v||2. Tangential-line
Poincaré, applied to v and its first derivatives (which vanish at
the ends of the tangential support intervals), gives
||Dv||2≤2R0||D²v||2 and ||v||2≤4R0²||D²v||2. Thus (27) absorbs
every lower-order term and the coefficient difference. We obtain

    ||D²v||2 ≤ 2λ0^-1||Lf v||2+2Ctr||v|t=0||H3/2.        (28)

This is Murthy's admissibility estimate for B1=identity, B0=0,
with, for example, C3=8max(λ0^-2,Ctr²). No global coercivity or
nonresonance statement is used.

Choose a fixed radial cutoff profile whose first two derivatives
have bound Cχ, and apply (28) to χr,h v, equal to v on B_r^+,
supported in B_(r+h)^+, with r≥R0/4 and 0<h≤r. If v has zero flat
trace, all trace terms vanish. Expanding Lf(χv) gives

    ||D²v||L2(B_r^+)
       ≤ CD[ ||Lf v||L2(B_(r+h)^+)
                    +h^-1||Dv||L2(B_(r+h)^+)
                    +h^-2||v||L2(B_(r+h)^+) ].          (29)

One may take CD=10^6(1+λ0^-1)(1+Λ0+Eb+Ec)(1+Cχ)^2.
There are only the nine leading products, three first-order products,
and derivatives of the one cutoff of orders at most two. Since h≤1,
this bound covers each coefficient. Higher cutoff derivatives never
enter the factorial recursion.

The same local estimate initially applies to H1 weak solutions with
L² forcing by tangential difference quotients, followed by solving
for ∂tt using a33≥λ0. This is the finite-order proof in native9c
II.2, (R13)–(R14), now on the fixed small half ball with the displayed
bounds. A preliminary cutoff gives, for a fixed R≤R0/2,

    ||v||H2(B_R^+) ≤ Cst ( ||v||H1(B_(2R)^+) +||F||L2(B_(2R)^+) ), (30)

where Cst can be taken as a fixed multiple of CD(1+R^-2).
Repeated finite applications yield local smoothness when coefficients
and forcing are smooth, without claiming any all-order constant yet.
This also handles a globally H1/2 trace whose restriction to this
patch is smooth, after the local lift in P.5.

## P.3. The complete factorial recursion and its finite starting norm

Fix R≤R0/2 so every B_(2R)^+ in use lies in the protected collar.
Suppose Lf u=F, u=0 on the flat face, and

    ||D^α F||L2(B_R^+) ≤ J AF^|α|(|α|!)^s               (31)

for all α, with AF≥1. Use an L∞ forcing bound times the fixed collar
volume if necessary. Put E=||u||H2(B_R^+). Both E and J are actual
finite starting quantities; E is not set to zero when F=0.

For m≥0 let dm(r) be the maximum L² norm on B_r^+ of all derivatives
of total order m+2 having at most two normal indices. Put d-1(r)
equal to the maximum first-derivative norm and d-2(r)=||u||L2.
For m≥-2 define

    Nm=sup(R/2≤r<R) (R-r)^(m+2) dm(r)/[m!]^s.           (32)

Here [m!]=1 when m<0. N-2,N-1,N0≤E since R≤1.

For m≥1 apply (29) to each tangential derivative D_z^αu, |α|=m,
with h=(R-r)/(m+1). These derivatives retain zero trace. The full
commutator, without omitting the lower-order coefficients, is

    Lf D_z^αu = D_z^αF
      -Σ(|γ|≤2) Σ(0<β≤α) binom(α,β)
                           (D_z^β cγ)D_z^(α-β)D^γu.   (33)

For |β|=j, the binomial coefficients sum to binom(m,j). There are
at most ten cγ terms, and the derivative of u in such a term is
bounded by dm-j-l with l=2-|γ| in {0,1,2}. The cutoff terms are
h^-1 dm-1 and h^-2 dm-2. Thus (29), (23) give the fully explicit
recurrence before weights:

    dm(r)≤CD[ J AF^m(m!)^s
       +h^-1 dm-1(r+h)+h^-2 dm-2(r+h)
       +10H Σ(j=1..m) binom(m,j) A^j(j!)^s
                                 Σ(l=0..2) dm-j-l(r+h) ]. (34)

For the weighted conversion, (R-r)/(R-r-h)=(m+1)/m and its powers
through m+2 are at most 8. The first cutoff ratio is at most 2,
and the second at most 9, using s≥1 and the negative-index convention.
For each commutator term,

    binom(m,j)(j!)^s [ (m-j-l)! ]^s/(m!)^s≤1.            (35)

There is an additional factor (R-r)^(j+l)≤R^(j+l).
Take C5=10^6 CD(1+H), and x=AR, y=AF R. Regrouping j+l=i,
with at most three representations for each i, proves

    Nm≤C5[ J R² y^m+Nm-1+Nm-2
                         +Σ(i=1..m+2) x^i Nm-i ].       (36)

We used A≥1 and increased C5 to cover the at most three terms.
This is precisely the scalar second-order form of Murthy (8), with
zero boundary load. It includes every coefficient commutator.

Choose

    λ=16(1+C5)(1+x+y),
    M=λ² max(1,4C5)(E+J).                              (37)

Then N-2≤Mλ^-2, N-1≤Mλ^-1, N0≤M. If Nm-i≤Mλ^(m-i), the right
side of (36), divided by Mλ^m, is at most

    C5 J R²/M + C5(λ^-1+λ^-2)
                         +C5 (x/λ)/(1-x/λ) < 1.        (38)

The source term is at most 1/4, since y≤λ and R≤1. The other two
terms are less than 1/4 each by (37). Induction therefore proves
Nm≤Mλ^m for all m≥-2. If E+J=0, u=0 and all assertions hold
directly. In particular at r=R/2,

    ||D_z^α ∂t^j u||2 ≤ M (2λ/R)^n(n!)^s,
         n=|α|+j,  0≤j≤2.                             (39)

For n=0,1 this uses the starting inequalities; for n≥2 it follows
from Nn-2 and [(n-2)!]^s≤(n!)^s. The larger constant is harmless.

All normal derivatives remain to be paid. Write (24); from (15),(17)
there are constants HN,AN for the divided coefficients and JG,AG
for G, where JG≤CN J, AG depends only on A,AF and λ0,H.
More precisely use (24a) and choose JG=AR J, AG=max(1,AF+BR).
For the L² forcing hypothesis (31), Leibniz with the L∞ derivatives
of 1/a33 gives this directly; no L²-to-L∞ implication is used.
These choices specify CN=AR. Define

    B=max(1,2λ/R,2AN,AG),
    τ=max(2,80HN),
    HU=max(M,4JG,E).                                   (40)

HN in (24a) already bounds the ten-term coefficient sum; the factor
ten and τ=80HN below are conservative with that fixed choice. We claim

    ||D_z^α ∂t^j u||L2(B_(R/2)^+)
            ≤ HU B^n(n!)^s τ^j,   n=|α|+j.             (41)

The cases j≤2 are (39). For j≥3 differentiate (24) by
D_z^α ∂t^(j-2), retaining ALL β derivatives of each coefficient:

    D_z^α∂t^j u = D_z^α∂t^(j-2)G
       +Σγ Σβ≤(α,j-2) binom((α,j-2),β)
            (D^β cN,γ)D^((α,j-2)-β+γ)u.               (42)

Induct first on total n, then on j at fixed n. For |γ|=2, β=0,
the other u derivative has the same total order but at most j-1
normal indices; every other term has smaller total order. For r=|β|,
Vandermonde sums the multi-index binomials to binom(n-2,r), and
the factorial ratio is at most one by the same inequality as (35).
Dividing by the right side of (41), the entire coefficient sum is
at most

    (10 HN/τ) Σ(r≥0)(AN/B)^r ≤20HN/τ≤1/4.              (43)

This uses γ3≤1, giving τ^(γ3-2-β3)≤τ^-1. The forcing ratio is at
most JG/HU≤1/4. This closes the induction. In particular every
normal derivative of every curved-graph coefficient was retained;
no independence from t was used. This is the normal-induction
mechanism of Murthy (16)–(20), with τ=1/θ in a different weight.

Set D=Bτ. A fixed half-ball Sobolev estimate, obtained by extension
across the flat face and a cutoff inside B_(R/2), gives on B_(R/4)^+
and its flat face

    ||D^αu||∞≤CS R^-3/2 HU D^(n+2)((n+2)!)^s,
                       n=|α|.                          (44)

CS is one numerical extension/Fourier H²→L∞ constant, enlarged for
the ten derivatives through order two; it does not depend on n.
For instance the extension on the negative normal side is a fixed
linear combination of u(z,-t) and u(z,-2t) chosen to match the
value and first derivative. The scaling costs are bounded by R^-3/2
since R≤1. Formula (12) now yields the pair

    ( AU, BU )=(CS R^-3/2 HU D² Js,2, 2D).              (45)

Since HU is bounded by a named constant times E+J, the amplitude in
(45) is linear in E+J. Every growth constant and every width is
independent of this solution amplitude. In dimension three take
rG=1/(2BU); (14) bounds the collar norm by 8AU. Restriction to t=0,
one derivative and multiplication by the conormal coefficients in
(24) use (15), giving a pair

    ( Aq, Bq )=(Hν AU BU Js,1, Bν+2BU)                 (46)

for the zero-trace scalar conormal. Consequently rq=1/(2Bq) has
summed two-coordinate norm at most 4Aq. A finite covering of the
fixed source patch takes the smallest R and the largest listed
constants; no number of cover elements depending on f is used.

Equations (20)–(46), consisting of finite norms, sums, maxima and
the explicit numbers (12), are the promised quantitative recipe.
In particular its width contains the real patch separation through
R and the factor λ/R. The starting norm E has never been discarded.
For unambiguous later linear amplitude budgets, for each forcing
growth AF define, using exactly (37),(40),

    Hlin(AF)=max(λ²max(1,4C5),4AR,1),
    Ulin(AF)=CS R^-3/2 D² Js,2 Hlin(AF),
    Qlin(AF)=Hν Ulin(AF) BU Js,1.                       (46a)

Then AU≤Ulin(AF)(E+J), Aq≤Qlin(AF)(E+J). The growth BU=2D
and Bq=Bν+2BU depend on AF and the fixed coefficients, not E or J.
All fields used in P.3–P.6 are complex SCALARS. Consequently their
three-dimensional collar conversion is exactly 8AU and their
two-dimensional conormal conversion exactly 4Aq under corrected (14).
No vector or matrix conversion occurs in (31)–(48).

## P.4. Applying the estimate to the actual original-plane conormal

The complete actual weak field is (26). Change of coordinates between
the fixed reference collar and (18) has finite H1 norm bound Cpull,
determined by (21), the fixed chart, and its Jacobian bounds. In the
local chart u=Uf∘Ff satisfies Lf u=0 and u(z,0)=0. From (30),

    E≤Cst Cpull 2K*||ℓp||,    J=0, AF=1.                (47)

The material normal and gradient transform are

    νf=Jf^-T e3/sqrt(a33),    ∇y v=Jf^-T∇z,t(v∘Ff).

For zero trace the tangential derivatives vanish. The physical scalar
normal derivative is therefore

    qf(Xf(z))=sqrt(a33(z,0)) ∂t u(z,0).                 (48)

It is not an area density. Equations (37),(40),(45),(46), with (47),
give rq=1/(2Bq) and Cq=4Aq. This proves (S.3). If multiple centers
are used, use the common smallest R and common largest coefficient
and finite chart constants. The starting field norm remains the
actual full-plane norm in (47). Large cavity amplification has not
been dropped or replaced by a complementary inverse.
Fix from here on the uniform choices
Ep=Cst Cpull 2K*||ℓp||, Aq=Qlin(1)Ep, Bq=Bq(1), Cq=4Aq.
They dominate (46) for every allowed f and depend only on the named
fixed inputs. The subsequent real Qf and inverse budgets use this
common Aq, not an f-dependent value of the starting H² norm.
In particular this revision
does not add a component factor to a complex scalar merely because
its real/imaginary pair will be used later for Qf.

The sphere patch in native710 is exact: its smoothed minimum agrees
with the separated active outer-sphere constraint, and the inner
tuning map is identity near that sphere. The accepted final choice
puts the selected zero patches more than ε/4 from the entire mouth
and rounding, after choosing one positive h. Thus its hypotheses
give the real analytic local chart and positive margins used here.
We do not pass to the limiting point-port field.

## P.5. Complete nonhomogeneous DtN and the local lift

Define the fixed global trace norm by pullback under Φf to Γ*.
The small C1 bounds give a common equivalence with the physical
H1/2(Γf) norm. One fixed bounded right inverse of the trace map
on the reference truncated exterior, of norm CL, can be chosen to
vanish near the outer sphere. In boundary charts the Fourier lift
exp(-t sqrt(1+|ξ|²)) has H1 integral bounded by its H1/2 trace norm.
A fixed finite smooth partition and collar cutoff give the complete
wall lift with finite CL. No global Gevrey extension is assumed.

Let MB be a common norm of the full weak forms Bf, obtained from
native9c R2's finite coefficient bounds and the unchanged full TR.
If vb is the trace lift and Bf w=-Bf vb in the zero-trace space,
then vb+w is the outgoing solution with trace b. Hence

    ||(Efb)∘Φf||H1≤CE ||b#||H1/2(Γ*),
    CE=CL(1+2K* MB).                                   (49)

This is the full nonhomogeneous exterior solver; there is no mode
cutoff and no whole-wall high-order trace norm.

On each B_(2R)^+ above the source patch put b0(z)=b(Xf(z)) and
v=(Efb)∘Ff. Subtract the local normal-constant lift l(z,t)=b0(z),
without a cutoff inside the factorial argument. Then

    u=v-l,    u(z,0)=0,
    Lf u=F=-[Σ(a,b=1,2) aab ∂ab b0
                     +Σ(a=1,2) ba ∂a b0+k²b0].         (50)

This forcing retains every coefficient's t-dependence. A smooth
cutoff can be placed outside B_(2R)^+ if a global extension is
desired; it has no role in (50).

Let Bb=|b0|s,ρb;Vmid and rb=min(rc,ρb/2). Formula (13) gives

    |F|s,rb ≤ CF Bb,
    CF=H[1+2ρb^-1D1(s,rb/ρb)
                         +4ρb^-2D2(s,rb/ρb)].          (51)

Increase CF by max(1,the fixed collar volume square root) to use
(31). Take J=CF Bb, AF=max(1,rb^-1). The local lift has H1 norm at
most Cb1 Bb, where Cb1 is the volume square root times 1+2ρb^-1.
Equations (30),(49) give

    E≤Cst[ Cpull CE||b#||H1/2 + Cb1 Bb+CF Bb ].         (52)

The growth constants now depend on ρb and the coefficient data;
the amplitudes are linear in Bb+CE||b#||H1/2. A globally H1/2 trace
is enough: (49) gives H1, and the locally smooth zero-trace equation
(50), using the finite argument after (30), gives the local smoothness
needed for the recurrence. Difference quotients give the same result.

For this nonzero trace the EXACT normal formula is

    (Λf b)(Xf(z))=sqrt(a33) ∂t u(z,0)
                       +Σ(a=1,2) a3a/sqrt(a33) ∂a b0.  (53)

The second term is generally nonzero. Apply (46) to u and (15) to
each of the two scalar tangential terms. With AF=max(1,rb^-1), set

    MDT=max(Cst Cpull, Cst(Cb1+CF)+CF),
    LΛ=Qlin(AF) MDT+2Hν ρb^-1 Js,1,
    BΛ=max(Bq(AF), Bν+2/ρb),
    rΛ=1/(2BΛ),       CΛ=4LΛ.                          (53a)

Equations (51),(52) give E+J≤MDT(Bb+CE||b#||H1/2).
Each ∂a b0 has pair (Bb ρb^-1 Js,1,2/ρb). Thus the full scalar
quantity in (53) has pair (LΛ(Bb+CE||b#||H1/2),BΛ).
Corrected (14), with m=1,d=2, proves (S.4).
Remote trace data have local Gevrey conormal because
they generate a local homogeneous zero-Dirichlet solution with
amplitude paid by (49). This is not an inference from a C∞ smoothing
kernel. A prescribed Gevrey cutoff is handled by (11), at the minimum
of its width and rΛ.

## P.6. Separated Green/Poisson and full FF4 kernels

We give finite load estimates on the ENTIRE prescribed compacts.
Choose the open enlargement O+ of the real observer collar so its
real parts remain at distance at least ℓ>0 from the complete Γf
and the real source collar, for every allowed f, and |Im o|≤b<ℓ/2.
The preassigned strict margins permit this after decreasing δ.
A general branch-safe compact can instead use its positive complex
distance and branch bounds; the following concrete choice covers
the complete R2A15 collar, without dropping any part of it.

For every real y on that wall or source collar,

    Re[(y-o)·(y-o)]≥ℓ²-b²>0.                            (54)

Use the principal square root, positive at real separated points.
Take the ambient y-coordinate polydisk radius ry=ℓ/(16sqrt(3)).
On this polydisk the real distance is at least 15ℓ/16 and the
imaginary length at most b+ℓ/16<9ℓ/16. The squared argument stays
in the right half-plane; its square root has modulus at least
3ℓ/4 and imaginary part of modulus at most b+ℓ/16. For the last
bound write the root as a+ic and use a²-c²=|Re(y-o)|²-|Im(y-o)|²,
|ac|≤|Re(y-o)||Im(y-o)|. Thus an allowable common bound is

    SΦ=exp(k(b+ℓ/16))/(2πℓ),
    ||D_y^α Φk(y-o)||≤SΦ α! ry^-|α|.                    (55)

These functions are holomorphic in o on O+. Let CΓ be a fixed
C1(Γ*)→H1/2(Γ*) norm, and Cchart1 the finite C1 norm of the actual
whole-wall pullback. The H1/2 difference-quotient integral on a
compact smooth two-dimensional surface is bounded by its Lipschitz
constant and a fixed finite chart integral. Therefore the COMPLETE
trace load satisfies

    ||Φk(·-o)∘Φf||H1/2(Γ*)
         ≤ LΦ:=CΓ Cchart1 SΦ(1+3/ry)                   (56)

uniformly over O+. Its local collar H1 norm is at most

    HΦ=Cvol Cpull SΦ(1+3/ry),                          (57)

where Cvol is the fixed volume/Jacobian factor. No high-order distant
boundary regularity is required in (56). Define the actual correction

    Gf(o,y)=Φk(y-o)-Ef[Φk(·-o)|Γf](y).                  (58)

On the entire source collar this is a homogeneous local Helmholtz
solution with zero wall trace, whose starting norm is

    EG≤Cst( HΦ+Cpull CE LΦ ).                           (59)

Use P.3 with J=0, AF=1. Equations (45),(46) give positive common
real source widths and finite amplitudes for Gf and Pf, uniformly
over O+. This estimates the actual complete correction, including
the far C∞ geometry through CE and K*.

For real separated o, native9c P.I §2, (2.1)–(2.4), gives
Pf(o,y)=∂νy Gf(o,y) and Efb(o)=∫Γf Pf(o,y)b(y)dSy. The sign is
positive for the material-outward normal. The kernel and its full
trace are holomorphic H1/2-valued functions of o by (55),(56).
The bounded linear solver Ef is independent of o, so its application
is holomorphic in local H1. The local estimates justify the boundary
derivatives. Analytic continuation from the real observer collar
gives the complete complex representation on the prescribed tube.
No source variable has been continued holomorphically.

If every observer point has its coordinate polydisk of radius ηo
in O+, Cauchy applied to each fixed source derivative gives

    ||D_z^α ∂o^β Pf(o,Xf(z))||
       ≤ AP BP^|α|(|α|!)^s β! ηo^-|β|.                 (60)

Sum the nonnegative source weights and take rK≤1/(2BP) to get the
first part of (S.7). The same argument using (45) gives the Gf
collar bound. Source width does not decrease with β: the independent
observer margin pays those derivatives.

For FF4 choose a sphere of radius Rout containing every graph, and
put Zmax=max(1,sup(ζ∈Z+)|ζ|). For the mathematical test plane
pζ(x)=exp(-ik ζ·x), ζ·ζ=1, the full total-field load is

    ℓζ(v)=<∂r pζ-TR(pζ|SRout),γRout v>.

The unchanged sphere trace maps give, with a fixed finite CR,

    ||ℓζ||≤LZ:=CR(1+||TR||)(1+k Zmax)^2
                                      exp(k Rout Zmax). (61)

Specifically the H1/2 norm of pζ is bounded by its C1 norm, the
H-1/2 norm of ∂r pζ by its L2 norm, and the test trace by its H1
trace norm. CR includes these fixed norms and the sphere radius.
The full zero-wall total field has H1 norm at most 2K*LZ and local
H2 norm at most Cst Cpull 2K*LZ. P.3 and (48) give a common source
pair (AFF,BFF), with BFF equal to the zero-forcing growth constant.

Native9c P.I §2 (2.6)–(2.8), in the convention of fact
edce6d1507222d53, gives the exact full kernel

    Kf(ζ,y)=∂νy Uf[y;pζ].                              (62)

There is no extra 4π in (62): the asymptotic prefactor is already
exp(ikr)/(4πr). The real-direction identity follows from the full
Green correction. Both sides continue through the entire test-plane
load to the prescribed compact complex directions; no auxiliary
physical data are requested. In each fixed analytic coordinate
chart of the complex quadric, Cauchy with margin ηζ gives

    ||D_z^α ∂ζ^β Kf(ζ,Xf(z))||
       ≤ AFF BFF^|α|(|α|!)^s β! ηζ^-|β|.               (63)

Take the minimum source width and maximum amplitude over the finite
atlas and (60). This gives rK,CK on the COMPLETE prescribed sets.
In particular put EG=Cst(HΦ+Cpull CE LΦ),
EZ=Cst Cpull 2K*LZ, AP=Qlin(1)EG, AFF=Qlin(1)EZ.
Both scalar conormals have growth Bq(1); one may set
rK=1/(2Bq(1)), CK=4max(AP,AFF), and rG=1/(2BU(1)) with
the collar amplitude 8Ulin(1)EG. For unequal local cover constants
take their finite maxima and minimum radii first. These are scalar
conversions. Observer derivatives multiply the corresponding
amplitude by β!η^-|β|; they do not increase the number of source
output components or the source growth. The entry counts for source
coordinate transport are given below, rather than folded into CK.
Finite observation derivative requirements are included in these
all-order bounds. No angular mode was discarded. The claim does
not cross a source-observer collision, and does not upgrade another
merely smooth boundary patch to a Gevrey source patch.

## P.7. Actual real q inverse, metric, area and protected division

First supply the finite common image, separately from the Gevrey
inverse. Choose a reference input disk B_r(z*) compactly contained
in Vout around the selected zero. Let A*=DQ0(z*), and shrink r so

    ||I-A*^-1 DQ0(z)||≤1/8 on B_r(z*).                  (64)

Native9c (R29) supplies a finite C6→C1 Lipschitz bound Cshape on a
sufficiently small ambient neighborhood: its continuously Fréchet
differentiable map has bounded derivative near zero. Use (25) and
decrease δ until

    sup ||A*^-1(DQf-DQ0)||≤1/8,
    |A*^-1 Qf(z*)|≤r/8.                               (65)

These norms are Euclidean. For |A*^-1 w|<r/4, the map
z↦z+A*^-1(w-Qf(z)) contracts the closed input disk into itself.
Its derivative norm is at most 1/4, and its center displacement
at most 3r/8; its image lies within 5r/8 of the center. It has one
fixed point. Integrating the derivative estimate along segments
also proves Qf injective on this disk. Thus its smooth inverse is
defined on that real ellipsoid. In particular choose

    W+=B_(r/(8||A*^-1||))(0),
    W =B_(r/(16||A*^-1||))(0),
    ηw=r/(16||A*^-1||),
    σ=(3/4)||A*^-1||^-1.                               (66)

There is a positive input-edge margin, and the least singular value
of DQf is at least σ. A finite common upper bound LQ comes from
(64),(65): take LQ=(5/4)||A*||2. This is the finite9c persistence/common-image step;
it has not supplied a high-order inverse estimate.

For the already prescribed R2A15 annuli, keep those same annuli
rather than replace them by smaller ones. In the reference actual
q-coordinate chart Q0(z)=z. Choose an input disk B_r containing
their closures with a margin 3η>0. Decrease δ until
||Qf-identity||C0≤η/4 and ||DQf-I||≤1/4 on that disk. For every
|w|≤r-η, the map z↦w-(Qf(z)-z) contracts B_r strictly into itself.
Thus take W+=B_(r-η), W=B_(r-2η) containing all the prescribed
annuli, ηw=η, σ=3/4 and LQ=5/4. These finite choices preserve
the independent input support and all preassigned protected annuli.
The calculation below uses either these constants or (66).

Take (AQ,BQ)=(2Aq,Bq) from the common pair (46) for the actual qf.
Indeed |Re z|+|Im z|≤2|z| applies at every derivative. This is a
pair in the original induced l1 tensor convention; it is not the
conversion of a vector pair to a component-summed function norm.
Put L=max(1,sqrt(2)/σ), so the
l1→l1 norm of DQf^-1 is at most L. At any w0∈W+, differentiate
Qf(Zf(w))=w. The first derivative of Zf is bounded by L. At order
n≥2 isolate DQf D^nZf. All other partitions have at least two
blocks. By (16), the normalized jets ||D^nZf||/(n!)^s are bounded
coefficientwise by the nonnegative scalar series

    g=Lt+L AQ (BQ g)^2/(1-BQ g).                        (67)

Define

    μ=L AQ BQ,
    a=min(1/4,1/[16(1+μ)]),
    rinv=a/(2BQ L).                                    (68)

For x=BQ g, T=BQ L t, this is x=T+μx²/(1-x). On |x|≤a and
|T|≤a/2 the right side stays in |x|<a and its x derivative is
bounded by 4μa≤1/4. Iteration from zero converges uniformly to a
scalar holomorphic solution on |t|≤rinv, with |g|≤a/BQ. Its
coefficients are the nonnegative formal recursion (67). Cauchy gives

    ||D^nZf(w0)||≤(a/BQ) rinv^-n(n!)^s, n≥1.            (69)

The constants do not depend on the real center w0. Define
Z0=sqrt(2)(|z*|2+r), which bounds ||z||1 on the fixed Euclidean
input disk B_r(z*), and put AZ=max(Z0,a/BQ). A common pair
for Zf is pZ=(AZ,Binv), where Binv=rinv^-1. Choose

    rZ=min(rinv/2,ηw/4),     CZ=8AZ.                    (70)

Formula (14) proves (S.8). This is a REAL Gevrey inverse proof.
Only the scalar rational majorant is holomorphic; no holomorphic
source continuation of Qf or Zf is assumed when s>1.

All transport bounds now follow from the following FINITE component
budget. No pair amplitude in this table means a summed Gevrey norm
until the conversion (73) has been performed. Put

    AX=|X0|s,ra+Mν,     BX=ra^-1,     pX=(AX,BX),
    pDX=(AD,BD)=Der_2(pX)=(2AX BX Js,1,2BX),
    pg=(Ag,Bg)=Prod(pDX,pDX)=(AD²,2BD),
    pdetg=(Adet,Bdet)=(2Ag²,2Bg).

The X0 norm here has all three components and uses the fixed
two-dimensional patch; restriction of ν0 from the collar decreases
its norm. Since δ≤1, (11) bounds |Xf|s,ra by AX, so pX follows
from the CONVERSE of (14). DXf has six entries; its pair includes
the factor two in Der_2. For any two 3-by-2 matrices H,K,
the entry-sum norm of H^T K is at most their entry-sum product:
Σab|Σi Hia Kib|≤Σiab|Hia||Kib|≤(Σia|Hia|)(Σib|Kib|).
Thus pg is a pair for the complete four-entry metric. Its determinant
has two scalar products, yielding pdetg. Put mJ=(2M0)^-1 and
WJ=MJ+1/(2M0). The singular values of Jf give

    mJ² I≤gf≤WJ² I,
    mJ²≤sqrt(det gf)≤WJ².                              (71)

For a positive scalar aS=sqrt(det gf), the determinant range is
[mJ^4,WJ^4]. All following pair operations are precisely (15),
(17),(17a); the parentheses on a symbol denote its pair, not its norm:

    pinvdet=Rec_(mJ^4)(pdetg),
    pginv=Prod(pg,pinvdet),
    pS=Root_[mJ^4,WJ^4](pdetg),
    px=Comp(pX,pZ),              pgw=Comp(pg,pZ),
    pginvw=Comp(pginv,pZ),       pSw=Comp(pS,pZ),
    pDZ=(AJZ,BJZ)=Der_2(pZ)=(2AZ Binv Js,1,2Binv),
    pdetZ=(2AJZ²,2BJZ),
    pμ=(Aμ,Bμ)=Prod(pSw,pdetZ).                        (71a)

The 2-by-2 adjugate is an entry permutation with signs, so pg also
bounds adj(gf); its four components have not been discarded.
DZf has four scalar entries and its pair includes the input factor
two. Its two-term determinant is scalar. The sign of det DZf is
fixed on W+ and throughout the small graph family, by (64),(65);
its absolute value is therefore a fixed sign times that polynomial.
This proves the pair pμ for the ACTUAL physical density
μf=(aS∘Zf)|det DZf|. In addition,

    μmin:=mJ²/LQ²≤μf≤WJ²/σ²=:μmax.                    (72)

Set pμinv=(Aμinv,Bμinv)=Rec_μmin(pμ). The lower bound in (72)
is supplied BEFORE this reciprocation; the complete q-chart upper
bound LQ and lower bound σ both remain. To make the meaning of
metric pullback explicit, we also bound the actual q-coordinate
metric h=(DZf)^T(gf∘Zf)DZf, besides the entrywise compositions
gf∘Zf and gf^-1∘Zf already listed. Its eigenvalues lie in
[μmin,μmax] and det h=μf². Its pairs are

    ph=(Ah,Bh)=Prod(Prod(pDZ,pgw),pDZ),
    pdeth=(2Ah²,2Bh),
    phinv=Prod(ph,Rec_(μmin²)(pdeth)).                  (72a)

The adjugate and matrix products again use their full entry lists.
Thus either interpretation of q-coordinate metric transport is
covered, with the actual density in (9) unchanged.
Let ηv>0 be a fixed input
patch margin for the uncomposed objects. The following table lists
the actual scalar entry count mi and its proved pair pi:

    Xf: 3,pX;             DXf: 6,pDX;
    gf: 4,pg;             det gf: 1,pdetg;
    (det gf)^-1: 1,pinvdet; gf^-1: 4,pginv;
    aS: 1,pS;             Zf: 2,pZ;
    DZf: 4,pDZ;           |det DZf|: 1,pdetZ;
    xf: 3,px;             gf∘Zf: 4,pgw;
    gf^-1∘Zf: 4,pginvw;   aS∘Zf: 1,pSw;
    μf: 1,pμ;             μf^-1: 1,pμinv;
    h: 4,ph;              det h: 1,pdeth;
    h^-1: 4,phinv.

For each row pi=(Ai,Bi), choose ηi=ηv for the first seven rows
and ηi=ηw for the remaining rows, and set

    ri=min(1/(2Bi),ηi/4),       Ci=4mi Ai.              (73)

Corrected (14), with d=2 and the displayed mi, proves the
component-summed bound Ci. In particular Xf and xf have bounds
12Ai, DXf has 24AD, all four-entry matrices have 16Ai, and Zf
has 8AZ. The scalar rows have 4Ai. Taking the minimum of all these
ri gives a positive common geometric/transport width rgeom.
If the complete normal is included, its pair from (24a) has mi=3
and the identical rule applies; include its width in rgeom.
No table row is subsequently substituted into another recipe using
Ci as though it were Ai. All downstream operations use the listed
pairs directly. The larger derivative amplitudes in pDX and pDZ
DO enter their descendants, including the growth constants in
pinvdet, pS and pμinv; hence the changed widths are explicitly paid.

For comparison the collar arrays Jf,Jf^-1,a have nine entries,
b=(b1,b2,b3) has three, and jf,jf^-1 are scalars. Their original
direct SUMMED bounds at ra (rc for b) are WJ,VJ,VJ²,H,Jb,Ib.
They were proved using (11),(13),(19)–(23), without (14).
If one elects to convert their auxiliary pairs back instead, the
correct three-variable factors are respectively 72,72,72,24,8,8
times their pair amplitudes at r≤1/(2B). The proof uses the direct
bounds, so this unnecessary weakening is not fed into (23)–(63).

The same recipes transport the kernels in P.6 into actual q
coordinates and multiply them by μf. For a fixed observer derivative
β the outer amplitude contains β!η^-|β| but its source growth
constant does not. Formula (17)'s growth constant is independent
of that outer amplitude. Consequently this transport retains the
same observer Cauchy factor with a positive common real source
width, independent of β.
Here are the resulting numerical budgets. For either scalar source
kernel H=P or H=K use its pair (AH,BH) from P.6 on the corresponding
complete enlarged observer set. Put

    BHand=2Binv(1+2BH AZ),
    rHq=min(1/(2BHand),ηw/4),
    rHarea=min(1/(2(BHand+Bμ)),ηw/4).                  (73a)

For every β the norm of ∂obs^β H(obs,xf(·)) at rHq is at most
8AH β!η^-|β|; after multiplying by μf it is at most
8AH Aμ β!η^-|β| at rHarea. Take the minimum of these widths for
P,K and the finite direction atlas if one common width is needed.
There is no truncation of the observer or direction compact. The
scalars P,K each have m=1; the two-component inner Zf enters through
its proved pair pZ, with all input and inverse costs already paid.
The corresponding reference Qf norm is ≤8AQ at
rQ=min(1/(2BQ),ηv/4). Neither this extra norm bound nor CZ is
needed to strengthen pZ or pQ in a circular way.

Apply the same calculation to μ0. If |rhat|s,ρr;W≤Rr, choose
rtr=min(ρr,rμ0,rμinv), where μ0 uses f=0 and may use the same
uniform pair pμ and width as μf. With Cμ=4Aμ and Cμinv=4Aμinv,
formula (11) gives the explicit bound

    |(μ0/μf)rhat|s,rtr;W ≤ Cμ Cμinv Rr
                           =16Aμ Aμinv Rr.            (73b)

This is the norm of rf in the actual q coordinates. Support inside
W means its closed support lies there; the scalar and its derivatives
are extended by zero outside the support. The actual change of
variables under xf gives

    ∫Γf rf dS=∫W μ0 rhat dw.                           (74)

This proves support and exact zero-mean transport, with no fixed-area
substitution. If a reference-coordinate norm of rf∘Xf is needed,
extend the supported density by zero to W+ and compose with Qf
using (17). This zero extension preserves the norm because the
closed support lies in W. Its pair is (Cμ Cμinv Rr,rtr^-1).
The composed pair is
(2Cμ Cμinv Rr, Btrref), Btrref=2BQ(1+2AQ/rtr).
At rtrref=min(1/(2Btrref),ηv/4) its scalar summed norm is therefore
≤8Cμ Cμinv Rr. On the remaining reference patch extend the resulting
supported function by zero; the support remains separated from the
chart edges by the common inverse image margin in (65)–(66).
All stated widths are positive and their growth is independent of Rr.

On a fixed protected annulus a0≤|w|≤b0 contained in W,

    qf(xf(w))=w1+iw2.                                  (75)

The complex coordinate polydisk of radius a0/8 about a real point
of this annulus keeps |w1+iw2|≥3a0/4. The reciprocal multipliers
1/(w1±iw2) have derivative bound (2/a0)(8/a0)^n n!, and hence
Gevrey-s bounds at rdiv=min(a0/32,ηann/4), where ηann is the fixed
annulus margin. Corrected (14) gives the scalar multiplier norm
≤8/a0 at rdiv (indeed 32/(9a0) also suffices). Thus an input scalar
of norm Rv at width rv has divided norm ≤(8/a0)Rv at
min(rv,rdiv), for qf and its conjugate alike.
In reference coordinates with |qf|≥a0 on the protected neighborhood,
use 1/qf=conjugate(qf)/(Re(qf)^2+Im(qf)^2). The denominator has
scalar pair (2Aq²,2Bq), with lower bound a0². The exact rule is

    pdivref=Prod((Aq,Bq),Rec_(a0²)(2Aq²,2Bq)),
    Adivref=4Aq/a0²,
    Bdivref=Bq+4Bq(1+8Aq²/a0²).

For the prescribed positive reference annulus margin ηref, set
rdivref=min(1/(2Bdivref),ηref/4); the multiplier norm is ≤16Aq/a0².
Products at the minimum width pay every reference-coordinate division.
No division is made across the actual zero.

## P.8. Uniformity audit and the next unpaid response estimate

The order of choices is: one fixed finite body, complete inverse
and reference analytic collar; s,ρ and independent support; the
coefficient constants (20)–(23), local radius (27); δ enforcing the
graph bounds, full inverse radius (25),(26), fixed clearances, and
finite q-chart conditions (65); then the PDE and transport budgets.
For prescribed ρb the DtN budget includes that additional input.
The graph ball is independent of its outputs.

Here is one simultaneous δ recipe. Write
Tm=Cext Σ(j=0..m) Nj ρ^-j(j!)^s for m=1,6, using (25),
with Cext,Cshape,Cpert each replaced by max(1,that constant).
Choose a fixed ε6>0 inside the native9c C6 neighborhood on which
the weak coefficient bounds, Cshape and the coordinate pullbacks
hold. Cshape is taken for the real Qf in the fixed reference chart,
so ||Qf-Q0||C1≤Cshape ||Vf||C6 there. Choose a positive finite
εgeo for the required ambient C1 clearances: for example the
minimum of 1/4 and one eighth of the fixed tubular thickness,
wall/source/artificial-edge/observer clearance margins, further
intersected with the fixed compact branch-safety neighborhood if
the general complex-observer option is used. These are geometric
input margins; neither contains a high-order solution bound.
For an explicit branch threshold, let Mbranch bound |y-o| on the
fixed reference wall/source collar and the closed observer enlargement,
and let Δbranch>0 be the distance of all (y-o)·(y-o) there from the
complement of the chosen square-root branch domain. Include
min(1,Δbranch/[4(2Mbranch+1)]) in εgeo. A real displacement v of
that size changes (y-o)·(y-o) by at most
(2Mbranch+1)|v|≤Δbranch/4. In the right-half-plane version of
(54), the positive real-part margin supplies Δbranch directly.
The tubular map is fixed, so displacement smaller than those
fractions preserves the named smaller clearances. Define

    δimage=min(1,r)/(8||A*^-1||2 Cshape T6)

in (64)–(66), or δimage=min(1,η)/(4Cshape T6) in the prescribed
Q0=identity annulus version. One allowed choice is

    δ=(1/2)min(1, (2Cmat)^-1, ε6/T6,
                    (2K* Cpert T1)^-1, εgeo/T1, δimage). (76)

This enforces (20),(21),(25),(26),(54),(65) and the annulus version
with strict slack. Coefficient bounds were obtained on the larger
preliminary ball δ≤min(1,(2Cmat)^-1); hence choosing R0 from them
before the final shrink creates no circularity. A fixed source
collar and observer enlargement may first be replaced by their
specified smaller collars with the available positive margins,
as already required in S; no prescribed observer point or protected
annulus is removed. The finite constants Cshape,ε6 may depend on
the full reference inverse K* and on the reference physical q.

After this δ, use the already fixed scalar coefficients (24a),
R0,R,CD,Cst in (37),(40),(45),(46a) for AF=1. They give rq,Cq and rG. For
the independent trace width ρb use (51)–(53a) to give rΛ,CΛ.
Complete loads (56),(59),(61) give rK,CK and their independent
observer Cauchy factors. The actual q pair (2Aq,Bq), σ,ηw,LQ
then give rinv,rZ,CZ in (68)–(70). The finite table (71a)–(73)
and (73a)–(75) gives every metric, density, transport and division
width and constant. A single common width for any specified finite
collection is its minimum; the relevant trace, profile and annulus
input widths are included in that minimum when present.

The corrected output factor m does not require an additional
shrink of (76): the geometric/weak-inverse ball used direct summed
bounds and the finite native C6→C1 map. It changes the explicitly
reported vector/matrix constants in (70),(73). The Der_2 factors
change the transport PAIRS and therefore some reciprocal and
composition widths in (71a)–(73a). All such changes occur downstream
of (76) and are given by the displayed formulas, with no unspecified
absorption into a constant. Scalar PDE estimates remain scalar.

Every starting solution norm is paid by (26),(49),(59), or (61).
The full resonant K* remains in these amplitudes, the permissible δ,
and, through AQ and the singular-value margin, (68)–(70). Local
zero-trace PDE growth constants can be separated from the solution
amplitude; the q-coordinate inverse costs generally cannot. There
is no uniform assertion in a narrowing mouth, shrinking protected
patch, vanishing source separation, or collapsing q-chart margin.

The old smooth-kernel diagnostic does not refute this proof: the
tail here solves an actual local Dirichlet PDE, and (33),(42) pay
its derivatives. The spherical rotation argument is not reused on
the changing wall. Formula (50) avoids silently ignoring Murthy's
nonzero-data derivative-sequence shift; (51) pays its two derivatives.

At author level the four requested local input components are proved
together. No conclusion of S.md was inserted as a hypothesis. The
complete candidate still requires independent/native correctness
review before downstream use as a fact; TASK prohibits a gate here.

The next response-level obligation is the actual uniform mixed-carrier
quadratic oscillatory estimate, with the full moving DtN and complete
second-order compensator. Positive widths here do not compare the
decay and carrier-growth constants needed for a Gevrey self-map.
They provide no signed right inverse, same-body target control cost,
summable iteration, complete second zero wall, or original CB pair.
N41's fixed-design actual target-tail lower price is unaffected.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# Complete R2A16 norm-budget revision

Worker stage11a, continuation round44; execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED — complete integrated candidate, no gate.**

The revised S.md/P.md retain all four original conclusions and their
independent graph-ball quantifiers. The component-summed norm S(1)
is unchanged. This is one complete theorem and proof, not an added
patch lemma or a claim that any part has been accepted.

The original source is 58d4591043c22a62. Its entire native run
20261022T080054Z_4f01f5c85aea returned wrong / 1 critical / 0 gaps.
The false P(14) was the conversion from an induced l1 derivative
pair to a sum of component supremum norms. That verdict and all
frozen original files remain unchanged. The prior independent
no-gap opinion is historical advice, not a correctness premise.

The repair is derived inside the full proof. An m-component pair
(A,B) in d real variables gives m A(1-Br)^(-d); the converse from
an actual component-summed norm needs no extra factor. A full
Jacobian regarded as its scalar entry list has derivative pair
(d A B Js,1,2B), while a fixed coordinate derivative retains
(A B Js,1,2B). Matrix products and transposes are accounted for
in that entry-list convention. No pointwise sup of a component
sum is substituted for a sum of component suprema.

The principal revised budgets are:

- P(70): the inverse has CZ=8AZ, with its zero-order bound explicitly
  in l1 and the original positive inverse radius/image margin retained.
- P(71a)–(73): a finite pair table gives every Jacobian, metric,
  determinant, inverse, positive square root, composition and density.
  The final norm is 4mi Ai for the actual scalar entry count mi.
  The factors in Der_2 propagate into all descendant amplitudes and
  the growth constants of subsequent reciprocals and compositions.
- P(72a) covers both entrywise metric compositions and the actual
  q-coordinate tensor metric, with its inverse and physical area.
- P(73a): actual q-coordinate kernels have norm 8AH times the original
  observer Cauchy factor; multiplication by physical area gives
  8AH Aμ times that factor, at the displayed common positive widths.
- P(73b)–(74): exact physical density transport has norm at most
  16Aμ Aμinv Rr, and preserves the actual area integral. The
  reference-coordinate bound is also explicit and linear in Rr.
- P(75): nonzero-annulus division has explicit scalar multiplier
  budgets in actual and reference coordinates, without division at
  the q zero.
- P(76): one simultaneous input δ pays the complete weak inverse,
  finite C6 neighborhood, geometric clearances and actual image
  persistence. It contains no unknown high-order output norm.

P(20)–(23) already use direct component-summed matrix algebra; their
bounds do not come from the false old conversion. P(31)–(63) apply
the scalar PDE recursion to complex scalar fields; their m=1
conversions retain 8AU in three coordinates and 4Aq in two.
The integrated proof makes the divided coefficients, conormal
coefficients, starting-amplitude factor and full DtN constant
explicit in (24a),(46a),(53a). This records the complete dependency
calculation rather than asserting that an unspecified C absorbs it.

The retained whole scope is one fixed finite actual legal CB body,
an analytic reference patch with an actual transverse q zero, all
inputs in the independent Gevrey-s graph ball, the unchanged
coefficient-one original plane, full resonant inverse K*, actual q,
complete nonhomogeneous outgoing DtN with remote H1/2 trace input,
the complete separated complex observer and FF4 kernels, and the
real q inverse, geometric transport and protected division. The
preassigned protected annuli may be retained by the original
identity-chart variant. Every original limitation remains.

There is no h-uniform result, holomorphic source continuation for
s>1, mixed-carrier response theorem, paid target/scalar inverse,
Gevrey self-map, convergent iteration, second complete zero wall
or original equal-FF4 CB pair. This revision supplies no accepted
input to R2A17 or R2A18. N41 is unchanged and parked.

Route worth continuing: **yes**, narrowly for a later main-authorized
whole-object assessment of this complete revised candidate. The
author audit finds no additional unresolved substantive issue in
this repair, but cannot substitute for the native verifier. No
fact_submit, retry, helper or automatic successor is authorized or
performed in this round.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_READINGS.md -->

# Personal source and dependency ledger

Reader/author of revision: stage11a, round44; 2026-10-22 UTC.
execution_backend: PHAROS. This records this round's personal reads;
neither original author nor independent reader credit is inherited.

## Assignment, originals and diagnostic

TASK.md was read first and copied to ASSIGNMENT.md. PROBLEM.md was
read in full. Current expert_guidance/GUIDANCE.md was read at its
current direction/control notices, high-intensity instruction,
historical-scope provisions and Do not cite / superseded section.
Substantial intervening historical text was displayed too; this
ledger does not claim a complete personal read of every historical
guidance revision. Two initial guesses at currentGUIDANCE.md did
not exist; the source ledger identified the correct GUIDANCE.md.

Own local notes/events were read at the recent continuation entries.
Targeted gm_search recalled the R16 source, native rejection and
separate R17 status. fact_search preceded proof work; no already
accepted matching moving-Gevrey theorem was adopted. Unrelated long
search hits are not claimed as read or used.

The entire original R2A16 S/P/RESULT/SOURCE_READINGS/SELF_AUDIT were
read, including P.0–P.8 and every original formula (11)–(75). The
complete independent card R2A16_WHOLE_GEVREY_INDEPENDENT_READ.md was
read in bounded ranges. Its historical no-gap judgment is not a
premise. The entire N44 natural report 20261022T082446Z.md was read,
as were its full VERIFICATION_TERMINAL.json, READING_SCOPE.md,
ACTUAL_PAYLOAD_AND_TERMINAL_BINDING.json and SOURCE_BINDING.json.
The rejection note R2A16_ACTUAL_NATIVE_REJECTION_0821.md was read
in full. The complete raw 9,435-line verifier execution log was
NOT newly read or copied here; N44's frozen copy remains its record.

The complete native diagnostic is preserved in this packet. It
contains exactly one critical error at P(14), with consequences at
(70),(73), and zero gaps. Its advice is checked inside the revised
proof, not treated as accepted mathematics.

## Fresh native source and dependencies

gm_get(58d4591043c22a62) was called afresh. Its full return is saved
as sources/FRESH_GM_SOURCE.json; the extracted full evidence equals
the frozen WHOLE.md. Each of the five complete source files is
bound individually. The original submitted S/P in N44 REQUEST.json
are compared exactly with those frozen files. All comparisons here
are file/string integrity checks, not mathematical computations.

All three carrying native facts were freshly retrieved with proof
via fact_get. Complete replies and S/P read copies are preserved
under sources/. The prior N44 native snapshots are compared with
the fresh statement/proof strings. The following portions were
personally read this round:

| Native fact | Personal read | Exact carrying scope |
|---|---|---|
| 710f3a7e2925744b | Full statement; proof lines 1–115 and 326–518, §§1,4,5 | Actual finite positive-h legal body, exact protected spherical patch, full physical field/inverse distinction, actual conormal transverse zeros and positive mouth/rounding margin. No fixed-j convergence is treated as factorial regularity. |
| 9c6765dbbdd8695f | Full statement; proof 339–414, 864–1135, 1236–1345, I§2 and II.1–II.2, II.4–II.5 | Full weak inverse on a fixed displacement neighborhood, unchanged original load, finite difference-quotient collar regularity, correct physical normal trace, C6→C1 actual q map, ambient normal graphs preserving the whole material/wall/exterior, exact complete Green/FF4 kernels. |
| edce6d1507222d53 | Statement lines 1–170 including all Part 1; proof 8–109 and 238–366, §0 and §2 | Complete outgoing existence/regularity, own-exterior Green representation, material-outward signs and full complex FF4 convention. |

Other parts of these accepted proofs were not newly read in full.
Their legacy AUTHOR_UNVERIFIED text headers are preserved in the
native returned statements; the native fact IDs, not a source
header or another reader's advice, identify their accepted status.
The revised mathematical S/P cite the three inputs at their actual
uses. No dependency exists only in metadata.

The original independent card cites the R2A15 annulus setup; this
round did not newly read the entire R2A15 packet and does not use
its unfinished physical-response argument. The current S/P itself
states the preassigned-annulus data and reproves its preservation.
N41, R2A17 and R2A18 are not new dependencies or editing targets.

## Primary mathematical source

M. K. Venkatesha Murthy, *A remark on the regularity at the boundary
for solutions of elliptic equations*, Annali della Scuola Normale
Superiore di Pisa, Serie 3, volume 15, no.4 (1961), pp.355–370.
Paper identifier ASNSP_1961_3_15_4_355_0. No arXiv identifier.

Primary record:
https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/
Primary scan:
https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf

Personally viewed every original scanned printed page 356–370
through the cached Venkatesha_Murthy_1961_page-03.png to page-17.png.
Read cached TXT lines 1–230, including the printed p.355 introduction.
The full 645-line TXT was not newly read; essential formulas were
read on the original images. The first guessed short TXT filename
did not exist; SOURCE_SHA256SUMS supplied the exact cached name.
No download, re-extraction or rerendering was performed.

The relevant definitions and sequence condition on pp.356–358,
admissibility estimate and complete theorem on pp.359–360,
Lemmas 3.1/3.2 and recurrences (8),(12) on pp.361–366, and full
normal induction (16)–(20) plus Sobolev conversion (21) on
pp.367–370 were personally checked. The original theorem concerns
local classes at an admissible elliptic boundary system; it is not
an assertion of uniform constants on the present moving graph ball.
P.1–P.3 provide the actual coefficients, finite entry estimate,
nonzero starting norms and both factorial recursions internally.

The exact-source search_arxiv_theorems query returned unrelated
arXiv:2012.10960 Theorem 1.2 and arXiv:1609.01231 Lemma 5.15.
Neither is used. A fresh web open of the primary Numdam record
confirmed the original bibliographic metadata. A narrow search for
the exact author/title with correction/corrigendum terms returned
the original record/scan and no correction in its returned results;
this does not establish that no correction exists. Search output is
preserved; secondary hits are not mathematical premises.

Cached PDF SHA256:
1b01fca4fb1832b5cdac646317c2da16f9bf77b4cb3be01dddb64455a2246599
Cached TXT SHA256:
d92c72a35c383eb8f9a298e6d3a8da02c29e373b41ee2d2d320b5fab1b9d5f68

Kukavica–Vicol, Friedman, Magenes–Stampacchia and Morrey–Nirenberg
were not separately imported as new black boxes. Papers appearing
inside accepted predecessor proofs are not newly external inputs.
No external_refs submission has been made: this task forbids a gate.

## Tools, truncations and boundaries

Skills personally read/applied: query-memory, direct-proving and
search-math-results. Initial large combined tool outputs were
truncated; the mandatory proof, source, diagnostic and card portions
were subsequently read in bounded ranges. A truncated search result
is not counted as a personal read of unrelated material.

Only the assigned public source packet, named shared control/report
files, literature cache, native fact/memory tools and this worker's
own files were used. No sibling private memory, global-store scan,
fact edit, new actor, external message/upload, mathematical
computation, Git action, model/account/Goal or 2D action occurred.
All source originals and the rejected native run remain frozen.

## Resumed audit within this assignment

The on-disk draft and this ledger were already present when the
continuation resumed at 09:11 UTC. The earlier personal-read record
above belongs to this same stage11a assignment; it is retained as
such, not recast as a second fresh reading of all original images.
In this resumed audit I re-read TASK, PROBLEM, the current GUIDANCE
notices, recent own notes, the complete revised S/P, RESULT,
SELF_AUDIT and REVISION_MAP, the original P.7–P.8, and the complete
native terminal and N44 natural report. I additionally re-read the
full native9c statement and P.II.4–II.5 (R26–R31). Some combined
diff/control outputs were truncated; the original complete reads
recorded above are not replaced by those truncated displays.

I called gm_get(58d4591043c22a62) and all three full fact_get
operations again. Their complete returns are saved with the
RESUMED_ prefix and compared exactly with the earlier same-assignment
returns. This fresh retrieval establishes the source/version binding;
it does not claim a new personal read of unrelated native proof
sections or of all the primary page images in this resumption.

The resumed mathematical audit made the entry-sum Neumann-series
argument explicit (its zeroth term is J0^-1, not a unit-norm identity)
and fixed the common Aq from Ep=Cst Cpull 2K*||ℓp|| before every
Q/inverse budget. It independently checked the m-component
conversion, Der_d transition and full transport formulas. The
integrity scripts only compare strings, hashes and artifact contents;
they perform no mathematical experiment or symbolic calculation.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Complete author audit of the R16 revision

stage11a round44; PHAROS; AUTHOR_UNVERIFIED.
This is an author check, not an independent review or native verdict.
No original or revised fragment is treated as accepted.

1. Read the full original S/P and native diagnostic. The counterexample
   v=((1+x)/2,(1-x)/2) has induced pair (1,1): pointwise l1 value
   one, first derivative l1 norm one, higher derivatives zero. Its
   component-summed norm is 2+r. Thus the rejection cannot be fixed
   merely by rewording a norm description. Revised (14) keeps that
   norm and proves the missing m factor.

2. Checked the reverse conversion directly: each coordinate derivative's
   output l1 norm is bounded by the original sum of component suprema;
   the induced l1 multilinear norm is the maximum over coordinate
   input tuples. Thus (A,1/r) really follows from a summed norm A.
   The proof never uses the false forward conversion in reverse.

3. Checked the tensor-to-entry transition separately. A fixed ∂a has
   the original shifted pair. Listing every column of Dv requires
   d times its amplitude. As a local diagnostic, v(x)=x on a
   two-dimensional l1 unit ball has first derivative operator norm
   one but the Jacobian entry-sum norm is two. The revised Der_d
   distinguishes these quantities. This is an internal check, not
   a physical counterexample or separate result.

4. Traced every original formula (11)–(75). REVISION_MAP records all
   of them, including unchanged scalar uses and the precise revised
   budgets. S.diff/P.diff preserve exact differences. Original norm
   S(1), independent input ball S(2), complete body and all output
   quantifiers remain; no scalar-only or fixed-output weakening.

5. P(20)–(23) use genuine entry-summed algebra from the start.
   Mν counts all three components and both z derivatives, the graph
   perturbation counts both columns, and transpose preserves the
   entry-sum matrix norm. All nine entries of J, inverse J and a,
   and all three b components are included. Their direct bounds
   remain sufficient without the false old P(14). In the inverse
   series the n=0 term is J0^-1 itself, with norm M0; the proof
   does not give the identity matrix entry-sum norm one. The direct
   two-column perturbation estimate proves the forward J bound.

6. The divided coefficients and conormal coefficients now have
   explicit scalar Rec/Root pairs (24a). The full normal is separately
   counted as a three-vector. No unknown field amplitude enters
   these geometric coefficient bounds. Derivative growth of every
   t-dependent coefficient remains in the normal recursion.

7. The complete finite Dirichlet argument and both recursions are
   retained, including the -2,-1,0 indices and E+J. Their output
   is a complex scalar, so their summed conversions have m=1.
   The three-coordinate factor is 8 and the boundary factor is 4.
   Formula (46a) records the exact linear amplitude majorant. The
   actual original-plane starting norm retains full K*||ℓp||.
   The common pair used by Q and its inverse is explicitly fixed as
   Aq=Qlin(1)Ep, Ep=Cst Cpull 2K*||ℓp||, before those budgets.

8. The complete nonhomogeneous outgoing solver still pays the remote
   H1/2 trace through CE=CL(1+2K*MB). The local lift pays both
   derivative losses, and the physical conormal contains both
   tangential b terms. Their finite two-term sum is explicit in
   (53a). The argument never assumes a global Gevrey trace.

9. Complete Green and FF4 loads, not only local source traces, are
   bounded on the entire prescribed enlarged complex observer
   compacts. Original normal/FF4 signs and all modes are retained.
   Source derivative order and observer derivative order are paid
   separately. Scalar Cauchy factors do not create vector output
   components. The new transport formulas retain the entire compact.

10. Q=(Re q,Im q) has induced pair (2Aq,Bq). It is distinct from
    its summed norm. The real inverse proof remains the full
    normalized Faà di Bruno majorant. Z0 now explicitly bounds the
    zeroth derivative in l1, and (70) has CZ=8AZ. Only the scalar
    majorant is holomorphic; no s>1 source continuation is asserted.

11. The table (71a) includes Der_2 for both DX and DZ. Metric
    products use the exact l1 bilinear bound, determinant has two
    scalar products and adjugate is an entry permutation. Positive
    scalar lower bounds precede each root or reciprocal. All
    resulting amplitude increases propagate into composition and
    reciprocal growth, hence into the named widths. No output
    Ci=4mi Ai is silently substituted as an old pair amplitude.

12. Both entrywise metric compositions and the actual tensor metric
    h=DZ^T(g∘Z)DZ are included. Its determinant is μ². The physical
    area density remains sqrt(det g(Z))|det DZ|; neither a fixed
    reference area nor a missing Jacobian replaces it. Every
    two-by-two matrix has four entries in the final norm conversion.

13. For observer derivatives, the outer kernel amplitude carries
    β!η^-|β|, while Comp's growth depends on BH and pZ, not that
    amplitude. (73a) therefore has one β-independent source width
    for every observer derivative. The actual-area multiplier
    contributes Aμ,Bμ exactly.

14. Density transport uses the proved scalar norms Cμ,Cμinv and
    gives Cμ Cμinv Rr at the displayed minimum width. The exact
    area change yields (74), including zero mean. Supported zero
    extension and reference composition are described explicitly;
    the reference growth is independent of Rr. Annular division
    never crosses q=0 and all reciprocal factors are displayed.

15. Final δ in (76) uses finite native C6→C1 continuity, input norm
    bounds and fixed geometric margins, plus the full weak-inverse
    radius. It contains no Gevrey output condition. The added cap
    δ≤1 is explicit. Corrected output component factors need no
    further finite-ball shrink; Der_2 costs affect the downstream
    transport widths through the table. The actual q-coordinate
    preassigned annuli are preserved, with their margins retained.

16. All three native dependencies are cited at their mathematical
    uses inside P, not merely listed in metadata. The Murthy source
    is personally read at its carrying theorem and proof pages;
    its qualitative theorem is not imported as a uniform-family
    estimate. No unverified R16/R17/R18/N41 result is a premise.

17. The full physical and geometric dependency scope remains:
    fixed original k,d,p; one finite actual body; entire wall and
    connected own fluid; complete resonant inverse; finite trace
    and source loads; analytic reference patch; fixed real and
    complex gaps; σ,LQ,ηw; and nonzero-annulus margins. No h-uniform,
    target-price, self-map, iteration or second-wall claim follows.

Author outcome: the identified false conversion and its dependent
budgets have been replaced by complete derivations within this
integrated proof. No additional unresolved substantive issue was
identified in this audit. This is not native acceptance and cannot
be cited downstream as a fact. A future whole assessment, if main
authorizes it, must read the full revised S/P and its dependencies.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN REVISION_MAP.md -->

# Original-to-revised scope and budget map

stage11a round44; PHAROS; AUTHOR_UNVERIFIED.
Old source 58d4591043c22a62 and rejected run
20261022T080054Z_4f01f5c85aea are preserved under sources/.
S.diff and P.diff are the complete exact unified textual diffs.

## Statement scope

The independent family S(2), all four conclusions S(3)–(10), the
complete fixed physical data, and every original scope limitation
are retained. S changes only the author/status notice, the explicit
component convention, and the corrected output accounting associated
with S(8). No hypothesis on an unknown solution or successful output
has been inserted. The graph ball is not replaced by an output image.

## Complete formula audit

| Original location | Revised treatment and downstream budget |
|---|---|
| P.0 | Same Murthy theorem and internal scalar Dirichlet specialization; same three native predecessors cited inside mathematical text. Rejected original is identified as provenance only. |
| (11) | Scalar/product algebra and entry-sum matrix multiplication unchanged. Transpose/adjugate entry counts are now specified. |
| (12)–(13) | Same fixed-partial derivative loss. Component sums are already included in the stated norm. |
| (14) | Replace A(1-Br)^(-d) by m A(1-Br)^(-d). Prove the dimension factor and exact converse; retain the native counterexample as a diagnostic. |
| (15) | Distinguish one fixed partial from the full Jacobian entry list. Full derivative acquires factor d in its amplitude; full ordered l-derivative array has d^l. |
| (16) | Faà di Bruno factorial inequality unchanged. Applies to induced multilinear pairs before any final norm conversion. |
| (17) | Same real-jet composition; outer component list is retained. (17a) expands the reciprocal and positive-root recipes explicitly. |
| (18)–(19) | Exact full curved-graph flattening unchanged, including t-dependence and both perturbed tangential columns. |
| (20) | Mν is explicitly a sum over all vector components and both tangential derivatives. The direct entry-sum proof of Cmat δ is displayed; no missing pair-conversion factor. Add the harmless explicit cap δ≤1 used in the later Xf budget. |
| (21)–(23) | Direct entry-sum Neumann inverse, determinant, leading/lower coefficient norms and ellipticity bounds retained. The inverse series starts with J0^-1 itself; no identity norm of one is assumed. The forward J bound follows directly from the two perturbation columns. Arrays J,J^-1,a have nine entries; b has three. No false (14) is used here. |
| (24) | (24a) makes AR,BR,HN,AN,AS,BS,AT,BT,Hν,Bν explicit via scalar Rec/Root rules. HN already bounds the coefficient sum. A complete three-component normal pair is specified separately. |
| (25)–(26) | Retain full C6 normal extension and full Bf inverse ≤2K*. (76) names all simultaneous finite smallness thresholds and the unchanged full original load. |
| (27)–(30) | Finite scalar Dirichlet entry, cutoff and weak-to-H2 argument retained. Input coefficients are direct summed norms; no vector output conversion enters. |
| (31)–(38) | Full tangential recurrence, low indices -2,-1,0 and E+J retained. Scalar coefficients are those fixed in (24a); numerical recurrence structure is unchanged. |
| (39)–(43) | Full normal induction retained. JG=AR J and AG=max(1,AF+BR) now explicit, including L2 forcing multiplication. All differentiated normal coefficients remain. |
| (44)–(46) | Scalar pair and conversion use m=1: 8AU in d=3 and 4Aq in d=2. (46a) explicitly bounds the amplitude linearly in E+J; growth stays independent of solution amplitude. |
| (47)–(48) | Actual physical unit-plane scalar q and nonzero full K* starting norm retained. Set Ep=Cst Cpull 2K*||ℓp|| and common Aq=Qlin(1)Ep explicitly before Q/inverse use; Cq=4Aq. |
| (49)–(52) | Complete H1/2 trace lift and full solver, local constant-normal lift, all forcing coefficients and two derivative losses retained. No global Gevrey trace assumption. |
| (53) | Full physical normal including both tangential b terms retained. (53a) writes MDT,LΛ,BΛ,rΛ,CΛ; the finite sum contributes exactly the displayed factor two. |
| (54)–(59) | Complete complex observer enlargement, branch separation, entire-wall H1/2 load and full Green correction retained. No nonanalytic far wall is discarded. |
| (60)–(63) | Scalar observer Cauchy factors and full FF4 kernel remain. Explicit AP,AFF,rK,CK,rG use scalar m=1. The earlier FF symbol (AZ,BZ) is renamed (AFF,BFF) to avoid collision with the inverse amplitude. |
| (64)–(66) | Native finite C6→C1 q persistence, singular bound, common image, edge margins and preassigned annuli retained. Specify LQ=(5/4)||A*||2, or 5/4 in identity coordinates. δimage is included in (76). |
| (67)–(69) | Same real inverse-jet majorant and radii, with explicit (AQ,BQ)=(2Aq,Bq). Q is a two-real-component map. No holomorphic continuation of Q or Z is assumed. |
| (70) | Correct CZ=4AZ to 8AZ. Explicit Z0=sqrt(2)(|z*|2+r) pays the l1 zeroth derivative. rZ retains rinv/2 and ηw/4. |
| (71) | Same physical singular-value bounds for metric and area. (71a) replaces the informal finite-operation instructions by complete pairs for X,DX,g,det g, inverse determinant, inverse metric, positive root, Z,DZ,det DZ, all compositions and μ. |
| (71a) derivatives | pDX=(2AX BX Js,1,2BX), pDZ=(2AZ Binv Js,1,2Binv). Their factors propagate before all products, determinant, reciprocal and composition calculations; no later width is left at an unjustified old value. |
| (72) | Retain actual positive μmin=mJ²/LQ² and μmax=WJ²/σ². Reciprocal uses Rec_μmin(pμ). (72a) additionally spells out the actual tensor pullback metric h=DZ^T(g∘Z)DZ and inverse, so entrywise and tensor interpretations are both covered. |
| (73) | Each two-variable row has ri=min(1/(2Bi),ηi/4) and Ci=4mi Ai. Counts: X,xf,normal 3; DX 6; all 2-by-2 matrices 4; Z 2; determinant/root/density/reciprocal 1. Common width is their finite minimum. |
| (73), collar comparison | Direct collar summed norms remain WJ,VJ,VJ²,H,Jb,Ib. If converting pairs instead, m=9,9,9,3,1,1 and d=3 give 72,72,72,24,8,8. The proof uses the direct norms and does not feed unnecessary conversion losses into PDE coefficients. |
| (73a) | Kernel source composition has growth 2Binv(1+2BH AZ); area multiplication adds Bμ. Scalar norms are 8AH and 8AH Aμ times the complete observer Cauchy factor, at stated widths independent of observer derivative order. |
| (73b)–(74) | Cμ Cμinv Rr=16Aμ Aμinv Rr bounds exact physical density transport; rtr is the explicit minimum. Reference composition has Btrref=2BQ(1+2AQ/rtr) and norm ≤8Cμ Cμinv Rr. Actual physical mean identity is unchanged. |
| (75) | Actual annulus multiplier norm ≤8/a0 at original rdiv. Reference denominator pair (2Aq²,2Bq), reciprocal and product give Adivref=4Aq/a0² and Bdivref=Bq+4Bq(1+8Aq²/a0²), with final norm 16Aq/a0². No zero division. |
| P.8 / (76) | Final order of choices retained; explicit δ uses only fixed direct geometry/coefficients and native finite continuity. Output dimension factors do not shrink the already valid finite input ball. Full-Jacobian factors change downstream transport widths through the displayed pair recipes. All K*, source, trace, real/complex gaps and q margins remain. |

## No inherited acceptance

The native statement that the qualitative theorem is not refuted is
not used as proof. Every revised formula belongs to this complete
author candidate. The full original scalar recursion is present,
including its finite entry estimate and nonzero starting norm; it
is not replaced by an unverified Gevrey input assumption.

The actual metric clarification is a direct consequence inside the
same transport calculation, not a separate fact or an additional
physical claim. All old exclusions of h-uniformity, target costs,
quadratic carrier control, self-map, iteration and complete wall
closure remain. No sibling packet or fact graph file was edited.

<!-- END REVISION_MAP.md -->

<!-- BEGIN SOURCE_BINDING.json -->

{
  "timestamp_utc": "2026-10-22T09:22:43.368Z",
  "status": "AUTHOR_UNVERIFIED",
  "source_id": "58d4591043c22a62",
  "old_run": "20261022T080054Z_4f01f5c85aea",
  "original_hashes": {
    "S.md": "4f01f5c85aea1faa5c9d4fa7cd3cb3a8b183171e84d89da21aa725d5307f37ed",
    "P.md": "a305fb32a4e6dc36f7f31904b9a2ac8b3427ace01bf6371904d639375b949a39",
    "RESULT.md": "7aec944c9a17c36fea48626f359a74aaef77fe8ef8a31bea5ab86026a58a4d05",
    "SOURCE_READINGS.md": "2f5cee77fb8bab3bf6b17e2976c91e06514569199adbd2803427a5b092037fa5",
    "SELF_AUDIT.md": "39327d7cc49f7eb9aec4424434b07c81bf0c77bfb8fa900b522cf82907221d2e",
    "WHOLE.md": "11b5ea0ca2ce4ccb20aef819ffb3938829cee4b2a41c98e012cef05d2cc1492f"
  },
  "fresh_facts": {
    "710f3a7e2925744b": {
      "statement_sha256": "79a0a493cea36ea98608e7bf58468ee58cffb17857ddf2d50b418e0509ab2290",
      "proof_sha256": "868bff874fb1a6d10b75ef731ef035c97dcaaf110f032319a173bf5709f183f8",
      "readcopy_convention": "Only terminal LF normalization for generated reading copies; comparison to N44 native strings is exact."
    },
    "9c6765dbbdd8695f": {
      "statement_sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
      "proof_sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
      "readcopy_convention": "Only terminal LF normalization for generated reading copies; comparison to N44 native strings is exact."
    },
    "edce6d1507222d53": {
      "statement_sha256": "6f74fe155a64a1abddeb29644dacd4e1a3ef9af27b1896790d77573f9b3a216d",
      "proof_sha256": "c37d49abf0f66ee043de39d07b55b528c1b8dd1edb10a62bbf8ff248ec5f7196",
      "readcopy_convention": "Only terminal LF normalization for generated reading copies; comparison to N44 native strings is exact."
    }
  },
  "revised_S_sha256": "021c49ae49389b94d924abbb864cc749e36ddab73a62148ef9a48c084e586d15",
  "revised_P_sha256": "94793c128a44b24e795f8361032edaf4927762097f35737b26afa99a27f5abd0",
  "checks": {
    "resumed_source_claim_exact": true,
    "resumed_source_evidence_exact": true,
    "resumed_source_status_exact": true,
    "original_unchanged_S.md": true,
    "fresh_evidence_contains_S.md": true,
    "original_unchanged_P.md": true,
    "fresh_evidence_contains_P.md": true,
    "original_unchanged_RESULT.md": true,
    "fresh_evidence_contains_RESULT.md": true,
    "original_unchanged_SOURCE_READINGS.md": true,
    "fresh_evidence_contains_SOURCE_READINGS.md": true,
    "original_unchanged_SELF_AUDIT.md": true,
    "fresh_evidence_contains_SELF_AUDIT.md": true,
    "original_unchanged_WHOLE.md": true,
    "fresh_evidence_contains_WHOLE.md": true,
    "whole_equals_fresh_evidence": true,
    "original_source_unverified": true,
    "old_submitted_statement_exact": true,
    "old_submitted_proof_exact": true,
    "resumed_fact_id_710f3a7e2925744b": true,
    "resumed_fact_S_exact_710f3a7e2925744b": true,
    "resumed_fact_P_exact_710f3a7e2925744b": true,
    "fresh_fact_id_710f3a7e2925744b": true,
    "fresh_fact_S_matches_N44_710f3a7e2925744b": true,
    "fresh_fact_P_matches_N44_710f3a7e2925744b": true,
    "fresh_fact_readcopy_S_710f3a7e2925744b": true,
    "fresh_fact_readcopy_P_710f3a7e2925744b": true,
    "resumed_fact_id_9c6765dbbdd8695f": true,
    "resumed_fact_S_exact_9c6765dbbdd8695f": true,
    "resumed_fact_P_exact_9c6765dbbdd8695f": true,
    "fresh_fact_id_9c6765dbbdd8695f": true,
    "fresh_fact_S_matches_N44_9c6765dbbdd8695f": true,
    "fresh_fact_P_matches_N44_9c6765dbbdd8695f": true,
    "fresh_fact_readcopy_S_9c6765dbbdd8695f": true,
    "fresh_fact_readcopy_P_9c6765dbbdd8695f": true,
    "resumed_fact_id_edce6d1507222d53": true,
    "resumed_fact_S_exact_edce6d1507222d53": true,
    "resumed_fact_P_exact_edce6d1507222d53": true,
    "fresh_fact_id_edce6d1507222d53": true,
    "fresh_fact_S_matches_N44_edce6d1507222d53": true,
    "fresh_fact_P_matches_N44_edce6d1507222d53": true,
    "fresh_fact_readcopy_S_edce6d1507222d53": true,
    "fresh_fact_readcopy_P_edce6d1507222d53": true,
    "old_gate_copy_unchanged_REQUEST.json": true,
    "old_gate_copy_unchanged_VERIFICATION_TERMINAL.json": true,
    "old_gate_copy_unchanged_ACTUAL_PAYLOAD_AND_TERMINAL_BINDING.json": true,
    "old_gate_copy_unchanged_SOURCE_BINDING.json": true,
    "native_original_wrong_1critical_0gaps": true,
    "native_response_rejected": true,
    "native_response_report_exact": true,
    "native_response_repair_hints_exact": true,
    "frozen_rejected_log_hash": true,
    "independent_card_unchanged": true,
    "original_norm_formula_retained": true,
    "original_graph_ball_retained": true,
    "native_dependency_in_S_and_P_710f3a7e2925744b": true,
    "native_dependency_in_S_and_P_9c6765dbbdd8695f": true,
    "native_dependency_in_S_and_P_edce6d1507222d53": true
  },
  "all_integrity_checks_pass": true,
  "meaning": "Provenance/string checks, not mathematical verification. No fact_submit authorized or made."
}

<!-- END SOURCE_BINDING.json -->

<!-- BEGIN sources/VERIFICATION_TERMINAL.json -->

{
  "verification_report": {
    "summary": "Sequential review of P.0–P.8 found one critical quantitative error: equation (14) is false for the stated vector norm, leaving the subsequent vector/matrix norm budgets unjustified. This does not refute the qualitative local Gevrey conclusions. The three native citations fit their used scopes and contain no inherited P3 narrowing premise. Following the required arXiv search, the cited theorem and recursions were verified against [Murthy's original paper, pp.359–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf).",
    "critical_errors": [
      {
        "location": "P.1, equation (14); subsequent applications in P.7, equations (70) and (73)",
        "issue": "The conversion from a Frechet-derivative pair measured in induced ell^1 norms to the specified sum of component Gevrey norms loses an output-dimension factor. For a concrete counterexample, take V=(-1,1) and v(x)=((1+x)/2,(1-x)/2). Its pointwise ell^1 norm is 1, its first derivative has induced ell^1 norm 1, and every higher derivative vanishes. Thus it has pair (A,B)=(1,1) for every s>1 under the stated pair definition. However, the sum of its component Gevrey norms is 2+r. At r=1/4 this is 9/4, whereas (14) asserts the upper bound (1-r)^(-1)=4/3. The error is interchanging a supremum of a component sum with a sum of component suprema. In particular, the tensor estimate (69) does not yield the advertised C_Z=4A_Z by the stated application of (14), and the analogous vector/matrix budgets in (73) have the same defect. A stronger componentwise definition of pairs would require corresponding changes to the preceding derivations."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Retain the induced tensor-norm definition and replace (14) by |v|_{s,r} <= m A(1-Br)^(-d) for an m-component output; for matrices, a safe factor is the number of scalar entries. Propagate these factors through every conversion to the required component-summed norms. For example, the current inverse pair safely gives C_Z=8A_Z at the width in (70), and (73) gives 4m_i A_i for an m_i-component object on the two-dimensional domain. Alternatively, redefine pairs using sums of component supremum bounds and rederive the inverse and calculus constants consistently. Update the complete explicit transport budget after making this correction."
}

<!-- END sources/VERIFICATION_TERMINAL.json -->

<!-- BEGIN sources/ACTUAL_PAYLOAD_AND_TERMINAL_BINDING.json -->

{
  "run_id": "20261022T080054Z_4f01f5c85aea",
  "log_region_lines": "16–1060 (user payload and following startup lines before first codex message)",
  "statement_exact_in_actual_user_region": true,
  "proof_exact_in_actual_user_region": true,
  "both_match_including_single_terminal_lf": true,
  "statement_start": 50,
  "proof_start": 8623,
  "interstitial": ". Proof:\n",
  "report_equals_native_response": true,
  "verdict_equals_native_response": true,
  "repair_hints_equal_native_response": true,
  "verification_gm_id": "5f04d18d9ca763ee",
  "verification_statement_equals_submitted": true,
  "verification_statement_terminal_lf_convention": "exact including LF",
  "verification_report_equals_native_response": true,
  "verification_fact_id": null,
  "accepted": false,
  "critical_errors": 1,
  "gaps": 0,
  "new_fact_id": null
}

<!-- END sources/ACTUAL_PAYLOAD_AND_TERMINAL_BINDING.json -->

<!-- BEGIN S.diff -->

--- original/S.md
+++ revised/S.md
@@ -1,7 +1,14 @@
 # R2A16 — uniform local actual Dirichlet/Gevrey input
 
-Worker stage11r2a; execution_backend: PHAROS; 2026-10-22 UTC.
-Status: **AUTHOR_UNVERIFIED. One complete author theorem, no native gate.**
+Original author stage11r2a; integrated revision by stage11a, round44.
+execution_backend: PHAROS; 2026-10-22 UTC.
+Status: **AUTHOR_UNVERIFIED. Complete norm-budget revision; no native gate.**
+The original complete candidate 58d4591043c22a62 was rejected in run
+20261022T080054Z_4f01f5c85aea (wrong / 1 critical / 0 gaps). This revision
+retains all four conclusions and the component-summed norm below. Its
+internal proof replaces the false tensor-to-component conversion and
+recomputes all dependent budgets. The old verdict remains unchanged;
+this new object has no native correctness verdict or accepted fragment.
 All new lemmas are internal to P.md. This is not an accepted repair of
 R2A14 or a signed-response, self-map, control-cost, or zero-wall theorem.
 
@@ -34,8 +41,12 @@
 
     |v|s,r;V = Σα r^|α|/(|α|!)^s ||∂α v||L∞(V).             (1)
 
-Use the sum of component norms for vectors and matrices. Define the
-independent ball
+Use the sum of component norms for vectors and matrices, including
+every scalar matrix entry. A complex scalar counts as one component
+with absolute-value norm; its real/imaginary two-vector is accounted
+for explicitly in P.7. All derivative tensors use induced l1 norms
+only for the auxiliary pair estimates in P.1; these do not replace (1).
+Define the independent ball
 
     B = {f∈C∞(Γ*;R): supp f⊂X0(S), |f∘X0|s,ρ;V≤δ}.       (2)
 
@@ -136,7 +147,12 @@
     |Zf|s,rZ;W ≤ CZ,                                     (8)
 
 where rZ explicitly depends on the bound and width in (3), the
-singular-value lower bound σ, and ηw. Put
+singular-value lower bound σ, and ηw. In P(70) the corrected bound is
+CZ=8AZ, with AZ bounding the real inverse in the l1 convention.
+For every two-variable m-component object with auxiliary pair (Ai,Bi),
+P(73) uses the actual component count and the bound 4m Ai.
+Full Jacobians and their scalar entries have the additional derivative
+accounting in P(15). Put
 
     xf(w)=Xf(Zf(w)),
     gf(z)=DXf(z)^T DXf(z),

<!-- END S.diff -->

<!-- BEGIN P.diff -->

--- original/P.md
+++ revised/P.md
@@ -1,6 +1,9 @@
 # Complete author proof of the local actual input
 
-AUTHOR_UNVERIFIED; PHAROS; R2A16. The proof is one object. Internal
+AUTHOR_UNVERIFIED; PHAROS; R2A16, complete stage11a round44 revision.
+The original run20261022T080054Z_4f01f5c85aea rejected its false P(14);
+no original section or revised section is treated as accepted.
+The proof is one object. Internal
 estimates below are not separately accepted facts. Native facts are
 cited where their verified scopes enter. All constants are chosen
 before the variable graph, trace, or observer.
@@ -82,26 +85,55 @@
 polynomial raised to s. Sums over finitely many derivatives carry
 their finite number of terms. We will also use Js,l=Dl(s,1/2).
 
-For later explicit budgets use the following equivalent derivative
-description. A scalar or vector function has pair (A,B) when all
-Fréchet derivatives satisfy ||D^n v||≤A B^n(n!)^s, n≥0. Use l1 norms
-on finite-dimensional domain and range; a sum of coordinate derivative
-bounds bounds these tensor norms. A coordinate derivative is bounded
-by the same tensor norm. A pair in d variables yields
-
-    |v|s,r ≤ A(1-Br)^-d,  0<r<1/B.                     (14)
-
-The number of multi-indices of order n is binom(n+d-1,d-1).
-Conversely a summed-norm bound A at r gives a pair (A,1/r), enlarging
-A by the number of output components if a maximum convention was used.
-Useful recipes are
-
-    sum:        (ΣAi, max Bi),
-    product:    (A1 A2, B1+B2),
-    derivative: (A B Js,1, 2B).                         (15)
-
-Products follow from the Leibniz rule and
-Σj B1^j B2^(n-j)≤(B1+B2)^n. Derivative is (12).
+For explicit budgets a function v with m scalar output components
+has pair (A,B) if sup_x ||D^n v(x)||_(l1,...,l1;l1)≤A B^n(n!)^s
+for n≥0. Domain and output are real or complex as appropriate; a
+matrix output is its list of ALL scalar entries with l1 norm. The
+derivative norm is the induced multilinear norm, not the sum of the
+suprema of its entries. For n=0 use sup_x ||v(x)||1. Fixing coordinate
+input vectors and one output component bounds each coordinate
+derivative by the same A B^n(n!)^s. Therefore in d variables
+
+    |v|s,r ≤ m A(1-Br)^-d,  0<r<1/B.                   (14)
+
+Indeed there are binom(n+d-1,d-1) multi-indices of order n; sum that
+bound first over those indices and then over the m output components.
+The converse is exact: a component-summed norm at r bounded by A gives
+pair (A,1/r). To prove it, fix an ordered coordinate derivative of
+order n. Its output l1 norm is at most the sum of the component
+suprema, which is ≤A r^-n(n!)^s. Multilinearity and expansion of
+l1-unit inputs show that the induced norm is the maximum over these
+coordinate input tuples. No output factor is needed in this direction.
+
+For example on (-1,1), v=((1+x)/2,(1-x)/2) has pair (1,1) but
+component-summed norm 2+r. Formula (14) gives 2/(1-r), which bounds it;
+the old 1/(1-r) does not. The norm in S(1) has not been changed.
+
+Useful recipes, with each resulting output component list specified,
+are
+
+    sum:               (ΣAi, max Bi),
+    product:           (A1 A2, B1+B2),
+    one fixed ∂a:      (A B Js,1, 2B),
+    full Jacobian Dv:  (d A B Js,1, 2B).                (15)
+
+The product rule applies to scalar products and to any fixed bilinear
+contraction of l1 norm ≤1, including entry-list matrix multiplication.
+Transpose and the 2-by-2 adjugate permute entries up to signs and have
+norm one. The Leibniz coefficients after division by (n!)^s are ≤1;
+Σj B1^j B2^(n-j)≤(B1+B2)^n proves the product recipe.
+The fixed-coordinate derivative recipe follows from (12). For a full
+Jacobian, sum the output l1 norms over its d coordinate columns BEFORE
+taking the supremum. This gives the displayed factor d. More generally
+the array of all ordered derivatives of order l has pair
+(d^l A B^l Js,l,2B); taking a subset of entries decreases this bound.
+This accounts for every later passage from a tensor to an entry list.
+
+We abbreviate the first two rules by Sum and Prod, and the last by
+Der_d(A,B). If a proof estimates scalar entries separately, their
+amplitudes must first be summed to form a pair for the entire array.
+Alternatively (14) may be applied separately to each scalar entry;
+one must never interchange sum(supremum) with supremum(sum).
 
 We record a real composition recipe, including its proof, for use both
 here and in P.7. For positive integers j1+...+jk=n, all ji≥1,
@@ -139,6 +171,18 @@
 root with range in [a,A0], use R=a/2, M=sqrt(A0+a/2). Complex reciprocal
 on a compact set with |z|≥a has the same disk radii and bound. Finite
 polynomials are handled by (15). These rules pay every division below.
+For later tables write, explicitly,
+
+    Rec_a(A,B)=(4/a, 2B(1+4A/a)),
+    Root_[a,b](A,B)=(2sqrt(b+a/2), 2B(1+4A/a)).          (17a)
+
+These are (17) for the reciprocal and positive square root, not
+new assumptions. They have scalar output. For a complex scalar
+reciprocal, use the complex one-variable disk and its complex modulus;
+the real-domain derivative bound follows by the same jet calculation.
+Comp preserves the output component list of its OUTER function.
+Neither its amplitude nor its growth needs a new dimension factor
+until (14) is used to convert the final pair to the stated norm.
 
 Now put f#=f∘X0 and define the REAL local flattening on the fluid side
 
@@ -156,22 +200,34 @@
 collar have finite summed Gevrey norms. This is supplied by their
 fixed real analytic extensions and positive reference Jacobian.
 Choose ra=min(ρ/4,rref), rc=ra/2. Let M0=|J0^-1|s,ra,
-MJ=|J0|s,ra, and let Mν be the sum of the ra norms of ν0 and its
-first z derivatives. By (13), with
+MJ=|J0|s,ra, and define Mν=|ν0|s,ra+Σ(a=1,2)|∂aν0|s,ra,
+with every vector component included in each norm. By (13), with
 
     Ef=J0^-1(Jf-J0),
     Cmat=M0 Mν [2+2ρ^-1 D1(s,ra/ρ)],                   (20)
 
-we have |Ef|s,ra≤Cmat δ (enlarging Mν to include all component sums).
-Take δ≤1/(2Cmat). Then
+we have |Ef|s,ra≤Cmat δ. To check the count, the two perturbation
+columns in (19) have sum of norms at most
+δ Σa|∂aν0|s,ra+2δρ^-1D1(s,ra/ρ)|ν0|s,ra; the third is zero.
+Thus (20) is already an ENTRY-SUM estimate, not an application of (14).
+Take δ≤min(1,1/(2Cmat)). Then
 
     |Jf^-1|s,ra≤2M0,    |Jf|s,ra≤MJ+1/(2M0).           (21)
 
-These are the convergent Neumann series for (I+Ef)^-1 and the exact
-identity Jf=J0(I+Ef). Determinants are finite polynomials, so both
+For the inverse, expand Jf^-1=Σ(n≥0)(-Ef)^n J0^-1 and estimate
+the n=0 term directly by M0. The remaining terms are bounded by
+M0 Σ(n≥1)(Cmat δ)^n, giving 2M0. This does not assign norm one
+to the identity matrix in the entry-sum norm. For the forward
+matrix the two-column estimate preceding (21) gives
+|Jf-J0|s,ra≤Cmat δ/M0≤1/(2M0), which proves its stated bound.
+Determinants are finite polynomials, so both
 jf and jf^-1=det(Jf^-1) have norms bounded, for example, by six times
 the cube of the corresponding matrix bound. No qualitative reciprocal
 closure is used without a bound.
+All matrix bounds in (20)–(23) are direct component-summed bounds:
+Jf and Jf^-1 each have nine scalar entries, and transposition preserves
+their entry-sum norms. Thus no conversion by the false old (14) is
+hidden in (21), the determinant bounds, or the matrix product in (22).
 
 The pulled-back Helmholtz operator, in nondivergence form, is
 
@@ -208,6 +264,24 @@
 The same rules give a common pair (Hν,Bν) for sqrt(a33), a3a/sqrt(a33),
 and a common metric/area pair. All these quantities depend only on
 the graph input and reference analytic geometry, not on the field.
+Here is a fixed choice resolving every amplitude and scalar count in
+these instructions. Each individual cγ has scalar pair (H,A) by (23).
+Put
+
+    (AR,BR)=Rec_λ0(H,A),
+    HN=max(1,10H AR),       AN=max(1,A+BR),
+    (AS,BS)=Root_[λ0,Λ0](H,A),
+    (AT,BT)=Rec_sqrt(λ0)(AS,BS),
+    Hν=max(1,AS,H AT),     Bν=max(1,BS,A+BT).            (24a)
+
+Then every divided cN,γ has pair (H AR,A+BR); HN also bounds the
+sum of their at most ten amplitudes. The coefficients sqrt(a33)
+and a3a/sqrt(a33), a=1,2, individually have pair (Hν,Bν).
+They are scalars, so they have m=1 when (14) is applied. The two
+tangential terms will be summed explicitly in (53a). The complete
+real normal νf, if kept as a three-component vector, has pair
+Prod((VJ,ra^-1),(AT,BT)); its output count is three.
+The metric/area computation is specified, entry by entry, in P.7.
 
 Finally choose δ small enough that the global ambient displacement
 has C6 norm in the native9c ball. If Cext is the fixed normal-extension
@@ -392,14 +466,17 @@
 All normal derivatives remain to be paid. Write (24); from (15),(17)
 there are constants HN,AN for the divided coefficients and JG,AG
 for G, where JG≤CN J, AG depends only on A,AF and λ0,H.
-The same conversion from L∞ to L² is made for G. Define
+More precisely use (24a) and choose JG=AR J, AG=max(1,AF+BR).
+For the L² forcing hypothesis (31), Leibniz with the L∞ derivatives
+of 1/a33 gives this directly; no L²-to-L∞ implication is used.
+These choices specify CN=AR. Define
 
     B=max(1,2λ/R,2AN,AG),
     τ=max(2,80HN),
     HU=max(M,4JG,E).                                   (40)
 
-Increase HN to bound the ten-term coefficient sum if necessary; using
-ten terms and τ=80HN is then still sufficient. We claim
+HN in (24a) already bounds the ten-term coefficient sum; the factor
+ten and τ=80HN below are conservative with that fixed choice. We claim
 
     ||D_z^α ∂t^j u||L2(B_(R/2)^+)
             ≤ HU B^n(n!)^s τ^j,   n=|α|+j.             (41)
@@ -461,6 +538,19 @@
 the explicit numbers (12), are the promised quantitative recipe.
 In particular its width contains the real patch separation through
 R and the factor λ/R. The starting norm E has never been discarded.
+For unambiguous later linear amplitude budgets, for each forcing
+growth AF define, using exactly (37),(40),
+
+    Hlin(AF)=max(λ²max(1,4C5),4AR,1),
+    Ulin(AF)=CS R^-3/2 D² Js,2 Hlin(AF),
+    Qlin(AF)=Hν Ulin(AF) BU Js,1.                       (46a)
+
+Then AU≤Ulin(AF)(E+J), Aq≤Qlin(AF)(E+J). The growth BU=2D
+and Bq=Bν+2BU depend on AF and the fixed coefficients, not E or J.
+All fields used in P.3–P.6 are complex SCALARS. Consequently their
+three-dimensional collar conversion is exactly 8AU and their
+two-dimensional conormal conversion exactly 4Aq under corrected (14).
+No vector or matrix conversion occurs in (31)–(48).
 
 ## P.4. Applying the estimate to the actual original-plane conormal
 
@@ -486,6 +576,14 @@
 and finite chart constants. The starting field norm remains the
 actual full-plane norm in (47). Large cavity amplification has not
 been dropped or replaced by a complementary inverse.
+Fix from here on the uniform choices
+Ep=Cst Cpull 2K*||ℓp||, Aq=Qlin(1)Ep, Bq=Bq(1), Cq=4Aq.
+They dominate (46) for every allowed f and depend only on the named
+fixed inputs. The subsequent real Qf and inverse budgets use this
+common Aq, not an f-dependent value of the starting H² norm.
+In particular this revision
+does not add a component factor to a complex scalar merely because
+its real/imaginary pair will be used later for Qf.
 
 The sphere patch in native710 is exact: its smoothed minimum agrees
 with the separated active outer-sphere constraint, and the inner
@@ -554,10 +652,18 @@
                        +Σ(a=1,2) a3a/sqrt(a33) ∂a b0.  (53)
 
 The second term is generally nonzero. Apply (46) to u and (15) to
-the two other terms. Let BΛ be the maximum growth constant and AΛ
-the sum of amplitude bounds; set rΛ=1/(2BΛ). Formula (14) proves
-(S.4), with CΛ the finite coefficient bounding 4AΛ linearly in
-Bb+CE||b#||H1/2. Remote trace data have local Gevrey conormal because
+each of the two scalar tangential terms. With AF=max(1,rb^-1), set
+
+    MDT=max(Cst Cpull, Cst(Cb1+CF)+CF),
+    LΛ=Qlin(AF) MDT+2Hν ρb^-1 Js,1,
+    BΛ=max(Bq(AF), Bν+2/ρb),
+    rΛ=1/(2BΛ),       CΛ=4LΛ.                          (53a)
+
+Equations (51),(52) give E+J≤MDT(Bb+CE||b#||H1/2).
+Each ∂a b0 has pair (Bb ρb^-1 Js,1,2/ρb). Thus the full scalar
+quantity in (53) has pair (LΛ(Bb+CE||b#||H1/2),BΛ).
+Corrected (14), with m=1,d=2, proves (S.4).
+Remote trace data have local Gevrey conormal because
 they generate a local homogeneous zero-Dirichlet solution with
 amplitude paid by (49). This is not an inference from a C∞ smoothing
 kernel. A prescribed Gevrey cutoff is handled by (11), at the minimum
@@ -656,7 +762,7 @@
 trace norm. CR includes these fixed norms and the sphere radius.
 The full zero-wall total field has H1 norm at most 2K*LZ and local
 H2 norm at most Cst Cpull 2K*LZ. P.3 and (48) give a common source
-pair (AZ,BZ), with BZ equal to the zero-forcing growth constant.
+pair (AFF,BFF), with BFF equal to the zero-forcing growth constant.
 
 Native9c P.I §2 (2.6)–(2.8), in the convention of fact
 edce6d1507222d53, gives the exact full kernel
@@ -671,10 +777,20 @@
 chart of the complex quadric, Cauchy with margin ηζ gives
 
     ||D_z^α ∂ζ^β Kf(ζ,Xf(z))||
-       ≤ AZ BZ^|α|(|α|!)^s β! ηζ^-|β|.                 (63)
+       ≤ AFF BFF^|α|(|α|!)^s β! ηζ^-|β|.               (63)
 
 Take the minimum source width and maximum amplitude over the finite
 atlas and (60). This gives rK,CK on the COMPLETE prescribed sets.
+In particular put EG=Cst(HΦ+Cpull CE LΦ),
+EZ=Cst Cpull 2K*LZ, AP=Qlin(1)EG, AFF=Qlin(1)EZ.
+Both scalar conormals have growth Bq(1); one may set
+rK=1/(2Bq(1)), CK=4max(AP,AFF), and rG=1/(2BU(1)) with
+the collar amplitude 8Ulin(1)EG. For unequal local cover constants
+take their finite maxima and minimum radii first. These are scalar
+conversions. Observer derivatives multiply the corresponding
+amplitude by β!η^-|β|; they do not increase the number of source
+output components or the source growth. The entry counts for source
+coordinate transport are given below, rather than folded into CK.
 Finite observation derivative requirements are included in these
 all-order bounds. No angular mode was discarded. The claim does
 not cross a source-observer collision, and does not upgrade another
@@ -711,7 +827,7 @@
 
 There is a positive input-edge margin, and the least singular value
 of DQf is at least σ. A finite common upper bound LQ comes from
-(64),(65). This is the finite9c persistence/common-image step;
+(64),(65): take LQ=(5/4)||A*||2. This is the finite9c persistence/common-image step;
 it has not supplied a high-order inverse estimate.
 
 For the already prescribed R2A15 annuli, keep those same annuli
@@ -725,8 +841,11 @@
 the independent input support and all preassigned protected annuli.
 The calculation below uses either these constants or (66).
 
-Take a pair (AQ,BQ) for Qf from (46), enlarged by two for its real
-components and the l1 convention. Put L=max(1,sqrt(2)/σ), so the
+Take (AQ,BQ)=(2Aq,Bq) from the common pair (46) for the actual qf.
+Indeed |Re z|+|Im z|≤2|z| applies at every derivative. This is a
+pair in the original induced l1 tensor convention; it is not the
+conversion of a vector pair to a component-summed function norm.
+Put L=max(1,sqrt(2)/σ), so the
 l1→l1 norm of DQf^-1 is at most L. At any w0∈W+, differentiate
 Qf(Zf(w))=w. The first derivative of Zf is bounded by L. At order
 n≥2 isolate DQf D^nZf. All other partitions have at least two
@@ -749,50 +868,120 @@
 
     ||D^nZf(w0)||≤(a/BQ) rinv^-n(n!)^s, n≥1.            (69)
 
-The constants do not depend on the real center w0. Let Z0 bound
-|z| in the fixed input disk, and put AZ=max(Z0,a/BQ). A common pair
-for Zf is (AZ,rinv^-1). Choose
+The constants do not depend on the real center w0. Define
+Z0=sqrt(2)(|z*|2+r), which bounds ||z||1 on the fixed Euclidean
+input disk B_r(z*), and put AZ=max(Z0,a/BQ). A common pair
+for Zf is pZ=(AZ,Binv), where Binv=rinv^-1. Choose
 
-    rZ=min(rinv/2,ηw/4),     CZ=4AZ.                    (70)
+    rZ=min(rinv/2,ηw/4),     CZ=8AZ.                    (70)
 
 Formula (14) proves (S.8). This is a REAL Gevrey inverse proof.
 Only the scalar rational majorant is holomorphic; no holomorphic
 source continuation of Qf or Zf is assumed when s>1.
 
-All transport bounds can now be given by a finite budget calculation.
-Obtain pairs for Xf and DXf from (19),(13),(15), and for
-gf=DXf^T DXf and det gf by (15). Put mJ=(2M0)^-1 and
+All transport bounds now follow from the following FINITE component
+budget. No pair amplitude in this table means a summed Gevrey norm
+until the conversion (73) has been performed. Put
+
+    AX=|X0|s,ra+Mν,     BX=ra^-1,     pX=(AX,BX),
+    pDX=(AD,BD)=Der_2(pX)=(2AX BX Js,1,2BX),
+    pg=(Ag,Bg)=Prod(pDX,pDX)=(AD²,2BD),
+    pdetg=(Adet,Bdet)=(2Ag²,2Bg).
+
+The X0 norm here has all three components and uses the fixed
+two-dimensional patch; restriction of ν0 from the collar decreases
+its norm. Since δ≤1, (11) bounds |Xf|s,ra by AX, so pX follows
+from the CONVERSE of (14). DXf has six entries; its pair includes
+the factor two in Der_2. For any two 3-by-2 matrices H,K,
+the entry-sum norm of H^T K is at most their entry-sum product:
+Σab|Σi Hia Kib|≤Σiab|Hia||Kib|≤(Σia|Hia|)(Σib|Kib|).
+Thus pg is a pair for the complete four-entry metric. Its determinant
+has two scalar products, yielding pdetg. Put mJ=(2M0)^-1 and
 WJ=MJ+1/(2M0). The singular values of Jf give
 
     mJ² I≤gf≤WJ² I,
     mJ²≤sqrt(det gf)≤WJ².                              (71)
 
-For gf^-1 use its adjugate and reciprocal determinant, with (17)
-and det gf≥mJ^4. For aS=sqrt(det gf), use the square-root outer
-pair from P.1 on disks of radius mJ^4/2 about the real determinant
-range. For xf=Xf∘Zf, aS∘Zf, gf∘Zf, and gf^-1∘Zf use (17).
-
-Obtain DZf's pair by (15) and det DZf's pair by its two-term
-polynomial. The sign of det DZf is fixed on W+ and throughout the
-small graph family, by (64),(65). Thus its absolute value is a fixed
-sign times this polynomial. Multiplying gives a pair for
+For a positive scalar aS=sqrt(det gf), the determinant range is
+[mJ^4,WJ^4]. All following pair operations are precisely (15),
+(17),(17a); the parentheses on a symbol denote its pair, not its norm:
+
+    pinvdet=Rec_(mJ^4)(pdetg),
+    pginv=Prod(pg,pinvdet),
+    pS=Root_[mJ^4,WJ^4](pdetg),
+    px=Comp(pX,pZ),              pgw=Comp(pg,pZ),
+    pginvw=Comp(pginv,pZ),       pSw=Comp(pS,pZ),
+    pDZ=(AJZ,BJZ)=Der_2(pZ)=(2AZ Binv Js,1,2Binv),
+    pdetZ=(2AJZ²,2BJZ),
+    pμ=(Aμ,Bμ)=Prod(pSw,pdetZ).                        (71a)
+
+The 2-by-2 adjugate is an entry permutation with signs, so pg also
+bounds adj(gf); its four components have not been discarded.
+DZf has four scalar entries and its pair includes the input factor
+two. Its two-term determinant is scalar. The sign of det DZf is
+fixed on W+ and throughout the small graph family, by (64),(65);
+its absolute value is therefore a fixed sign times that polynomial.
+This proves the pair pμ for the ACTUAL physical density
 μf=(aS∘Zf)|det DZf|. In addition,
 
     μmin:=mJ²/LQ²≤μf≤WJ²/σ²=:μmax.                    (72)
 
-Apply (17) with reciprocal outer pair (2/μmin,2/μmin) to get a
-pair for μf^-1. For each of this finite list of resulting pairs
-(Ai,Bi), take
-
-    ri=min(1/(2Bi),ηw/4),                              (73)
-
-giving norm at most 4Ai on W. For objects on Vout without Zf,
-include their fixed real patch margin in place of ηw. All Ai,Bi
-are finite expressions using (15),(17),(69),(71),(72); their
-construction does not depend on f or on a derivative order.
-Taking the minimum of this finite list of widths supplies one
-positive transport width. This explicitly pays the inverse,
-composition, positive square root, and reciprocal operations.
+Set pμinv=(Aμinv,Bμinv)=Rec_μmin(pμ). The lower bound in (72)
+is supplied BEFORE this reciprocation; the complete q-chart upper
+bound LQ and lower bound σ both remain. To make the meaning of
+metric pullback explicit, we also bound the actual q-coordinate
+metric h=(DZf)^T(gf∘Zf)DZf, besides the entrywise compositions
+gf∘Zf and gf^-1∘Zf already listed. Its eigenvalues lie in
+[μmin,μmax] and det h=μf². Its pairs are
+
+    ph=(Ah,Bh)=Prod(Prod(pDZ,pgw),pDZ),
+    pdeth=(2Ah²,2Bh),
+    phinv=Prod(ph,Rec_(μmin²)(pdeth)).                  (72a)
+
+The adjugate and matrix products again use their full entry lists.
+Thus either interpretation of q-coordinate metric transport is
+covered, with the actual density in (9) unchanged.
+Let ηv>0 be a fixed input
+patch margin for the uncomposed objects. The following table lists
+the actual scalar entry count mi and its proved pair pi:
+
+    Xf: 3,pX;             DXf: 6,pDX;
+    gf: 4,pg;             det gf: 1,pdetg;
+    (det gf)^-1: 1,pinvdet; gf^-1: 4,pginv;
+    aS: 1,pS;             Zf: 2,pZ;
+    DZf: 4,pDZ;           |det DZf|: 1,pdetZ;
+    xf: 3,px;             gf∘Zf: 4,pgw;
+    gf^-1∘Zf: 4,pginvw;   aS∘Zf: 1,pSw;
+    μf: 1,pμ;             μf^-1: 1,pμinv;
+    h: 4,ph;              det h: 1,pdeth;
+    h^-1: 4,phinv.
+
+For each row pi=(Ai,Bi), choose ηi=ηv for the first seven rows
+and ηi=ηw for the remaining rows, and set
+
+    ri=min(1/(2Bi),ηi/4),       Ci=4mi Ai.              (73)
+
+Corrected (14), with d=2 and the displayed mi, proves the
+component-summed bound Ci. In particular Xf and xf have bounds
+12Ai, DXf has 24AD, all four-entry matrices have 16Ai, and Zf
+has 8AZ. The scalar rows have 4Ai. Taking the minimum of all these
+ri gives a positive common geometric/transport width rgeom.
+If the complete normal is included, its pair from (24a) has mi=3
+and the identical rule applies; include its width in rgeom.
+No table row is subsequently substituted into another recipe using
+Ci as though it were Ai. All downstream operations use the listed
+pairs directly. The larger derivative amplitudes in pDX and pDZ
+DO enter their descendants, including the growth constants in
+pinvdet, pS and pμinv; hence the changed widths are explicitly paid.
+
+For comparison the collar arrays Jf,Jf^-1,a have nine entries,
+b=(b1,b2,b3) has three, and jf,jf^-1 are scalars. Their original
+direct SUMMED bounds at ra (rc for b) are WJ,VJ,VJ²,H,Jb,Ib.
+They were proved using (11),(13),(19)–(23), without (14).
+If one elects to convert their auxiliary pairs back instead, the
+correct three-variable factors are respectively 72,72,72,24,8,8
+times their pair amplitudes at r≤1/(2B). The proof uses the direct
+bounds, so this unnecessary weakening is not fed into (23)–(63).
 
 The same recipes transport the kernels in P.6 into actual q
 coordinates and multiply them by μf. For a fixed observer derivative
@@ -801,18 +990,52 @@
 of that outer amplitude. Consequently this transport retains the
 same observer Cauchy factor with a positive common real source
 width, independent of β.
+Here are the resulting numerical budgets. For either scalar source
+kernel H=P or H=K use its pair (AH,BH) from P.6 on the corresponding
+complete enlarged observer set. Put
+
+    BHand=2Binv(1+2BH AZ),
+    rHq=min(1/(2BHand),ηw/4),
+    rHarea=min(1/(2(BHand+Bμ)),ηw/4).                  (73a)
+
+For every β the norm of ∂obs^β H(obs,xf(·)) at rHq is at most
+8AH β!η^-|β|; after multiplying by μf it is at most
+8AH Aμ β!η^-|β| at rHarea. Take the minimum of these widths for
+P,K and the finite direction atlas if one common width is needed.
+There is no truncation of the observer or direction compact. The
+scalars P,K each have m=1; the two-component inner Zf enters through
+its proved pair pZ, with all input and inverse costs already paid.
+The corresponding reference Qf norm is ≤8AQ at
+rQ=min(1/(2BQ),ηv/4). Neither this extra norm bound nor CZ is
+needed to strengthen pZ or pQ in a circular way.
 
 Apply the same calculation to μ0. If |rhat|s,ρr;W≤Rr, choose
-rtr=min(ρr,rμ0,rμinv). Formula (11) gives a bound, linear in Rr,
-for (μ0/μf)rhat. The actual change of variables under xf gives
+rtr=min(ρr,rμ0,rμinv), where μ0 uses f=0 and may use the same
+uniform pair pμ and width as μf. With Cμ=4Aμ and Cμinv=4Aμinv,
+formula (11) gives the explicit bound
+
+    |(μ0/μf)rhat|s,rtr;W ≤ Cμ Cμinv Rr
+                           =16Aμ Aμinv Rr.            (73b)
+
+This is the norm of rf in the actual q coordinates. Support inside
+W means its closed support lies there; the scalar and its derivatives
+are extended by zero outside the support. The actual change of
+variables under xf gives
 
     ∫Γf rf dS=∫W μ0 rhat dw.                           (74)
 
 This proves support and exact zero-mean transport, with no fixed-area
 substitution. If a reference-coordinate norm of rf∘Xf is needed,
-compose this density with Qf by (17), on a slightly larger protected
-image domain before restricting to the support. The amplitude stays
-linear in Rr and the growth constant is independent of Rr.
+extend the supported density by zero to W+ and compose with Qf
+using (17). This zero extension preserves the norm because the
+closed support lies in W. Its pair is (Cμ Cμinv Rr,rtr^-1).
+The composed pair is
+(2Cμ Cμinv Rr, Btrref), Btrref=2BQ(1+2AQ/rtr).
+At rtrref=min(1/(2Btrref),ηv/4) its scalar summed norm is therefore
+≤8Cμ Cμinv Rr. On the remaining reference patch extend the resulting
+supported function by zero; the support remains separated from the
+chart edges by the common inverse image margin in (65)–(66).
+All stated widths are positive and their growth is independent of Rr.
 
 On a fixed protected annulus a0≤|w|≤b0 contained in W,
 
@@ -822,10 +1045,22 @@
 of this annulus keeps |w1+iw2|≥3a0/4. The reciprocal multipliers
 1/(w1±iw2) have derivative bound (2/a0)(8/a0)^n n!, and hence
 Gevrey-s bounds at rdiv=min(a0/32,ηann/4), where ηann is the fixed
-annulus margin. Multiplication (11) pays division in the actual
-chart. In reference coordinates with |qf|≥a0, use (15),(17) on
-1/qf=conjugate(qf)/(Re(qf)^2+Im(qf)^2), whose denominator is at
-least a0². No division is made across the actual zero.
+annulus margin. Corrected (14) gives the scalar multiplier norm
+≤8/a0 at rdiv (indeed 32/(9a0) also suffices). Thus an input scalar
+of norm Rv at width rv has divided norm ≤(8/a0)Rv at
+min(rv,rdiv), for qf and its conjugate alike.
+In reference coordinates with |qf|≥a0 on the protected neighborhood,
+use 1/qf=conjugate(qf)/(Re(qf)^2+Im(qf)^2). The denominator has
+scalar pair (2Aq²,2Bq), with lower bound a0². The exact rule is
+
+    pdivref=Prod((Aq,Bq),Rec_(a0²)(2Aq²,2Bq)),
+    Adivref=4Aq/a0²,
+    Bdivref=Bq+4Bq(1+8Aq²/a0²).
+
+For the prescribed positive reference annulus margin ηref, set
+rdivref=min(1/(2Bdivref),ηref/4); the multiplier norm is ≤16Aq/a0².
+Products at the minimum width pay every reference-coordinate division.
+No division is made across the actual zero.
 
 ## P.8. Uniformity audit and the next unpaid response estimate
 
@@ -837,6 +1072,68 @@
 For prescribed ρb the DtN budget includes that additional input.
 The graph ball is independent of its outputs.
 
+Here is one simultaneous δ recipe. Write
+Tm=Cext Σ(j=0..m) Nj ρ^-j(j!)^s for m=1,6, using (25),
+with Cext,Cshape,Cpert each replaced by max(1,that constant).
+Choose a fixed ε6>0 inside the native9c C6 neighborhood on which
+the weak coefficient bounds, Cshape and the coordinate pullbacks
+hold. Cshape is taken for the real Qf in the fixed reference chart,
+so ||Qf-Q0||C1≤Cshape ||Vf||C6 there. Choose a positive finite
+εgeo for the required ambient C1 clearances: for example the
+minimum of 1/4 and one eighth of the fixed tubular thickness,
+wall/source/artificial-edge/observer clearance margins, further
+intersected with the fixed compact branch-safety neighborhood if
+the general complex-observer option is used. These are geometric
+input margins; neither contains a high-order solution bound.
+For an explicit branch threshold, let Mbranch bound |y-o| on the
+fixed reference wall/source collar and the closed observer enlargement,
+and let Δbranch>0 be the distance of all (y-o)·(y-o) there from the
+complement of the chosen square-root branch domain. Include
+min(1,Δbranch/[4(2Mbranch+1)]) in εgeo. A real displacement v of
+that size changes (y-o)·(y-o) by at most
+(2Mbranch+1)|v|≤Δbranch/4. In the right-half-plane version of
+(54), the positive real-part margin supplies Δbranch directly.
+The tubular map is fixed, so displacement smaller than those
+fractions preserves the named smaller clearances. Define
+
+    δimage=min(1,r)/(8||A*^-1||2 Cshape T6)
+
+in (64)–(66), or δimage=min(1,η)/(4Cshape T6) in the prescribed
+Q0=identity annulus version. One allowed choice is
+
+    δ=(1/2)min(1, (2Cmat)^-1, ε6/T6,
+                    (2K* Cpert T1)^-1, εgeo/T1, δimage). (76)
+
+This enforces (20),(21),(25),(26),(54),(65) and the annulus version
+with strict slack. Coefficient bounds were obtained on the larger
+preliminary ball δ≤min(1,(2Cmat)^-1); hence choosing R0 from them
+before the final shrink creates no circularity. A fixed source
+collar and observer enlargement may first be replaced by their
+specified smaller collars with the available positive margins,
+as already required in S; no prescribed observer point or protected
+annulus is removed. The finite constants Cshape,ε6 may depend on
+the full reference inverse K* and on the reference physical q.
+
+After this δ, use the already fixed scalar coefficients (24a),
+R0,R,CD,Cst in (37),(40),(45),(46a) for AF=1. They give rq,Cq and rG. For
+the independent trace width ρb use (51)–(53a) to give rΛ,CΛ.
+Complete loads (56),(59),(61) give rK,CK and their independent
+observer Cauchy factors. The actual q pair (2Aq,Bq), σ,ηw,LQ
+then give rinv,rZ,CZ in (68)–(70). The finite table (71a)–(73)
+and (73a)–(75) gives every metric, density, transport and division
+width and constant. A single common width for any specified finite
+collection is its minimum; the relevant trace, profile and annulus
+input widths are included in that minimum when present.
+
+The corrected output factor m does not require an additional
+shrink of (76): the geometric/weak-inverse ball used direct summed
+bounds and the finite native C6→C1 map. It changes the explicitly
+reported vector/matrix constants in (70),(73). The Der_2 factors
+change the transport PAIRS and therefore some reciprocal and
+composition widths in (71a)–(73a). All such changes occur downstream
+of (76) and are given by the displayed formulas, with no unspecified
+absorption into a constant. Scalar PDE estimates remain scalar.
+
 Every starting solution norm is paid by (26),(49),(59), or (61).
 The full resonant K* remains in these amplitudes, the permissible δ,
 and, through AQ and the singular-value margin, (68)–(70). Local

<!-- END P.diff -->

