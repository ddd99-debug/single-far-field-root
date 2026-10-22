<!-- BEGIN S.md -->

# R2A16 — uniform local actual Dirichlet/Gevrey input

Worker stage11r2a; execution_backend: PHAROS; 2026-10-22 UTC.
Status: **AUTHOR_UNVERIFIED. One complete author theorem, no native gate.**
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

Use the sum of component norms for vectors and matrices. Define the
independent ball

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
singular-value lower bound σ, and ηw. Put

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

AUTHOR_UNVERIFIED; PHAROS; R2A16. The proof is one object. Internal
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

For later explicit budgets use the following equivalent derivative
description. A scalar or vector function has pair (A,B) when all
Fréchet derivatives satisfy ||D^n v||≤A B^n(n!)^s, n≥0. Use l1 norms
on finite-dimensional domain and range; a sum of coordinate derivative
bounds bounds these tensor norms. A coordinate derivative is bounded
by the same tensor norm. A pair in d variables yields

    |v|s,r ≤ A(1-Br)^-d,  0<r<1/B.                     (14)

The number of multi-indices of order n is binom(n+d-1,d-1).
Conversely a summed-norm bound A at r gives a pair (A,1/r), enlarging
A by the number of output components if a maximum convention was used.
Useful recipes are

    sum:        (ΣAi, max Bi),
    product:    (A1 A2, B1+B2),
    derivative: (A B Js,1, 2B).                         (15)

Products follow from the Leibniz rule and
Σj B1^j B2^(n-j)≤(B1+B2)^n. Derivative is (12).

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
MJ=|J0|s,ra, and let Mν be the sum of the ra norms of ν0 and its
first z derivatives. By (13), with

    Ef=J0^-1(Jf-J0),
    Cmat=M0 Mν [2+2ρ^-1 D1(s,ra/ρ)],                   (20)

we have |Ef|s,ra≤Cmat δ (enlarging Mν to include all component sums).
Take δ≤1/(2Cmat). Then

    |Jf^-1|s,ra≤2M0,    |Jf|s,ra≤MJ+1/(2M0).           (21)

These are the convergent Neumann series for (I+Ef)^-1 and the exact
identity Jf=J0(I+Ef). Determinants are finite polynomials, so both
jf and jf^-1=det(Jf^-1) have norms bounded, for example, by six times
the cube of the corresponding matrix bound. No qualitative reciprocal
closure is used without a bound.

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
The same conversion from L∞ to L² is made for G. Define

    B=max(1,2λ/R,2AN,AG),
    τ=max(2,80HN),
    HU=max(M,4JG,E).                                   (40)

Increase HN to bound the ten-term coefficient sum if necessary; using
ten terms and τ=80HN is then still sufficient. We claim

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
the two other terms. Let BΛ be the maximum growth constant and AΛ
the sum of amplitude bounds; set rΛ=1/(2BΛ). Formula (14) proves
(S.4), with CΛ the finite coefficient bounding 4AΛ linearly in
Bb+CE||b#||H1/2. Remote trace data have local Gevrey conormal because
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
pair (AZ,BZ), with BZ equal to the zero-forcing growth constant.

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
       ≤ AZ BZ^|α|(|α|!)^s β! ηζ^-|β|.                 (63)

Take the minimum source width and maximum amplitude over the finite
atlas and (60). This gives rK,CK on the COMPLETE prescribed sets.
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
(64),(65). This is the finite9c persistence/common-image step;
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

Take a pair (AQ,BQ) for Qf from (46), enlarged by two for its real
components and the l1 convention. Put L=max(1,sqrt(2)/σ), so the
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

The constants do not depend on the real center w0. Let Z0 bound
|z| in the fixed input disk, and put AZ=max(Z0,a/BQ). A common pair
for Zf is (AZ,rinv^-1). Choose

    rZ=min(rinv/2,ηw/4),     CZ=4AZ.                    (70)

Formula (14) proves (S.8). This is a REAL Gevrey inverse proof.
Only the scalar rational majorant is holomorphic; no holomorphic
source continuation of Qf or Zf is assumed when s>1.

All transport bounds can now be given by a finite budget calculation.
Obtain pairs for Xf and DXf from (19),(13),(15), and for
gf=DXf^T DXf and det gf by (15). Put mJ=(2M0)^-1 and
WJ=MJ+1/(2M0). The singular values of Jf give

    mJ² I≤gf≤WJ² I,
    mJ²≤sqrt(det gf)≤WJ².                              (71)

For gf^-1 use its adjugate and reciprocal determinant, with (17)
and det gf≥mJ^4. For aS=sqrt(det gf), use the square-root outer
pair from P.1 on disks of radius mJ^4/2 about the real determinant
range. For xf=Xf∘Zf, aS∘Zf, gf∘Zf, and gf^-1∘Zf use (17).

Obtain DZf's pair by (15) and det DZf's pair by its two-term
polynomial. The sign of det DZf is fixed on W+ and throughout the
small graph family, by (64),(65). Thus its absolute value is a fixed
sign times this polynomial. Multiplying gives a pair for
μf=(aS∘Zf)|det DZf|. In addition,

    μmin:=mJ²/LQ²≤μf≤WJ²/σ²=:μmax.                    (72)

Apply (17) with reciprocal outer pair (2/μmin,2/μmin) to get a
pair for μf^-1. For each of this finite list of resulting pairs
(Ai,Bi), take

    ri=min(1/(2Bi),ηw/4),                              (73)

giving norm at most 4Ai on W. For objects on Vout without Zf,
include their fixed real patch margin in place of ηw. All Ai,Bi
are finite expressions using (15),(17),(69),(71),(72); their
construction does not depend on f or on a derivative order.
Taking the minimum of this finite list of widths supplies one
positive transport width. This explicitly pays the inverse,
composition, positive square root, and reciprocal operations.

The same recipes transport the kernels in P.6 into actual q
coordinates and multiply them by μf. For a fixed observer derivative
β the outer amplitude contains β!η^-|β| but its source growth
constant does not. Formula (17)'s growth constant is independent
of that outer amplitude. Consequently this transport retains the
same observer Cauchy factor with a positive common real source
width, independent of β.

Apply the same calculation to μ0. If |rhat|s,ρr;W≤Rr, choose
rtr=min(ρr,rμ0,rμinv). Formula (11) gives a bound, linear in Rr,
for (μ0/μf)rhat. The actual change of variables under xf gives

    ∫Γf rf dS=∫W μ0 rhat dw.                           (74)

This proves support and exact zero-mean transport, with no fixed-area
substitution. If a reference-coordinate norm of rf∘Xf is needed,
compose this density with Qf by (17), on a slightly larger protected
image domain before restricting to the support. The amplitude stays
linear in Rr and the growth constant is independent of Rr.

On a fixed protected annulus a0≤|w|≤b0 contained in W,

    qf(xf(w))=w1+iw2.                                  (75)

The complex coordinate polydisk of radius a0/8 about a real point
of this annulus keeps |w1+iw2|≥3a0/4. The reciprocal multipliers
1/(w1±iw2) have derivative bound (2/a0)(8/a0)^n n!, and hence
Gevrey-s bounds at rdiv=min(a0/32,ηann/4), where ηann is the fixed
annulus margin. Multiplication (11) pays division in the actual
chart. In reference coordinates with |qf|≥a0, use (15),(17) on
1/qf=conjugate(qf)/(Re(qf)^2+Im(qf)^2), whose denominator is at
least a0². No division is made across the actual zero.

## P.8. Uniformity audit and the next unpaid response estimate

The order of choices is: one fixed finite body, complete inverse
and reference analytic collar; s,ρ and independent support; the
coefficient constants (20)–(23), local radius (27); δ enforcing the
graph bounds, full inverse radius (25),(26), fixed clearances, and
finite q-chart conditions (65); then the PDE and transport budgets.
For prescribed ρb the DtN budget includes that additional input.
The graph ball is independent of its outputs.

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

# R2A16 result and exact remaining scope

AUTHOR_UNVERIFIED; PHAROS; 2026-10-22 UTC.

The assigned local actual input theorem has a complete author proof
in S.md/P.md. It is not a fact and no fact_submit was authorized or
made. The full candidate must be reviewed before downstream citation.

The new work is the actual moving-wall Dirichlet specialization of
Murthy 1961, with all coefficients and their normal derivatives,
uniform finite admissibility, nonzero starting norms, tangential
factorial recursion, normal recursion, and conversion to the summed
Gevrey norm. It gives positive named widths for the actual unit-plane
conormal, the full nonhomogeneous outgoing DtN with finite global
trace input, the complete separated Green/Poisson and FF4 kernels,
and the real actual q inverse, metric, area transport and protected
division. The prescribed annuli can be kept unchanged.

The important quantitative expressions are P (20)–(27) for the
independent coefficient/finite inverse ball, (36)–(46) for the
recursion and conormal width, (49)–(53) for the complete DtN,
(55)–(63) for complete finite observer loads and separate Cauchy
widths, and (67)–(73) for the real inverse and transport costs.
The complete resonant inverse norm K* occurs in the actual starting
amplitudes and the allowed perturbation size. The q inverse width
also sees conormal amplitude, singular value and image margin.

No unproved local Gevrey estimate has been inserted as an assumption
of this candidate. The asserted theorem remains author-unverified;
this outcome does not upgrade R2A14 or previous source advice.

The first obligation beyond this local theorem is the complete actual
mixed-carrier quadratic oscillatory remainder on the independent
moving family, followed by the decay-versus-growth comparison required
for a Gevrey self-map. No signed control inverse, target-price estimate,
nonlinear iteration, whole zero wall, original CB pair or general
uniqueness conclusion follows here. In particular N41's fixed-design
actual tail-price obstruction is not changed by local regularity.

Route worth continuing: **yes**, specifically for whole-object review
of this local theorem and then assessment of its actual response
consumer. This is not a claim that the complete construction now has
a feasible cost budget. No automatic successor is started.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_READINGS.md -->

# Personal source and dependency ledger

Worker stage11r2a, R2A16; 2026-10-22 UTC; PHAROS.
Another reader's source or audit credit is not inherited.

TASK.md was read first and copied unchanged to ASSIGNMENT.md.
The full fixed PROBLEM.md was read. Current expert_guidance/GUIDANCE.md
top, the high-intensity instruction, the history-scope provisions and
Do not cite / superseded section were read. The attempted root-level
GUIDANCE.md did not exist; the exact expert_guidance path was then
used. No historical full-guidance reading is claimed.

Own local notes/events, the complete R2A15 natural report
worker_report/stage11r2a/20261022T061236Z.md, its S.md and source
ledger were read. P.md §§1–2 were reread for the original patch and
kernel conventions. The old diagnostic and carrier proofs were not
newly reread in full and are not premises. GM searches recalled
R2A15, its first missing M1 and the N41 scope. Fact searches preceded
proof work. Long unrelated search hits were not adopted or claimed
as fully read. Initial tool-output truncations were followed by
bounded reads of the needed source portions.

Native fact 710f3a7e2925744b was retrieved with proof. Its full
statement and proof §§1,4,5 were read for the full inverse, exact
finite patch, complete field representation, and selected zero
margins. Its transmission/Schur proof was not wholly reread.

Native fact 9c6765dbbdd8695f was retrieved with proof. Its complete
statement, II.1–II.2 and II.4–II.5, and I §2 were read. They supply
the complete weak inverse, fixed original load, finite collar
regularity, physical normal factor, C6→C1 scope, and exact full
Green/FF4 kernel convention. The saved sources/NATIVE_9c_II.md
contains all of Part II, including II.3; II.3 was not newly read in
full. The separate kernel extract was read in full. Unrelated
generic-transversality and historical-source appendices were not
newly read or used as factorial input.

Native fact edce6d1507222d53 was retrieved with proof. Its Part 1
statement and P §§0–2 were read for full outgoing existence,
regularity and exact Green/source/FF4 signs. Later torque, collar
and rigidity sections were not needed and were not claimed read.

The complete 256-line advice card
control/focus-review-1200-20261022/LOCAL_GEVREY_BOUNDARY_SOURCE.md
was read in two bounded ranges. It is ADVICE_ONLY and is not a
predecessor fact. Every carrying specialization is written in P.md.

Primary new mathematical source:
M. K. Venkatesha Murthy, A remark on the regularity at the boundary
for solutions of elliptic equations, Annali della Scuola Normale
Superiore di Pisa, series 3, 15(4) (1961), 355–370.
Paper identifier ASNSP_1961_3_15_4_355_0; no arXiv identifier.
https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/
https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf

Read the already cached TXT, all 645 lines, in bounded ranges.
Personally viewed the original scan's printed pages 356–370,
fifteen pages, through the cached page-03.png to page-17.png.
Printed p.355 was read as text. No redownload or re-extraction.
Definitions and sequence condition: pp.356–358. Exact admissibility
and theorem: pp.359–360. Tangential recurrence: pp.360–366,
Lemmas 3.1/3.2 and (8),(12). Normal recurrence and pointwise
conversion: pp.367–370, (16)–(21). Source arithmetic is reconstructed
for scalar second-order Dirichlet in P.2–P.3, with a retained
nonzero starting norm and a different equivalent maximum seminorm.

A narrow web check opened the primary Numdam record and searched
the exact author/title with correction/corrigendum terms. It found
the original record and scan; it did not reveal a correction in the
returned results. This is not a proof that none exists. No secondary
search snippet is a mathematical premise. No new arXiv theorem is
invoked and no external_refs submission metadata is fabricated.

The cached Kukavica–Vicol arXiv:1007.2012v1 comparison was not newly
downloaded, extracted, or reread in full. Its old Neumann analogy is
not used to prove the current Dirichlet estimates. Friedman 1958,
Magenes–Stampacchia, and Morrey–Nirenberg are not separately imported
as uninspected black boxes. The finite Dirichlet entry estimate and
real inverse majorant have complete internal arguments here.

Skills personally read: query-memory, obtain-immediate-conclusions,
search-math-results, direct-proving, construct-counterexamples.
The local diagnostics are recorded in SELF_AUDIT, not promoted into
separate trivial facts. No fact_submit is authorized. No computation
was needed; source image viewing and file integrity checks are not
mathematical computations.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Author self-audit — not an independent verification

R2A16; PHAROS; AUTHOR_UNVERIFIED. This file records checks, not a PASS.

1. The original fixed k,d, coefficient-one plane, complete CB material,
   complete wall and own exterior, and all-mode complex FF4 are retained.
   One finite h is frozen. Native710 provides an EXACT spherical patch;
   the limiting point-port field is not used in a factorial estimate.

2. The ball is defined by its input norm and support, before any graph.
   The reference q chart, if used, is constructed at f=0 internally by
   the same s=1 boundary recursion and inverse majorant. Small δ depends
   on fixed chart and full inverse constants, not on constructed outputs.

3. The flattened coefficients (19),(22) are the full curved-graph
   coefficients. Normal dependence and every differentiated coefficient
   in (33),(42) are present. The coefficient inverse uses the convergent
   matrix series with quantitative smallness in the Gevrey algebra.

4. Uniform finite admissibility is supplied on a common small half ball
   by freezing the SPD matrix, odd extension/Fourier, a finite trace
   lift and absorption (27). Global resonances are not excluded. The
   whole weak inverse is bounded by 2K*, including every channel.

5. The low recurrence indices -2,-1,0 are paid in M, (37). As a local
   diagnostic, u=t solves the zero-data Laplace equation on a flat
   half ball and has nonzero normal trace. Thus a purported estimate
   with only forcing amplitude and no starting solution norm would be
   false. This is a local diagnostic, not a new physical CB example.

6. Tangential cutoff derivatives have order at most two; their norm
   constants do not grow with the factorial index. The moving distance
   is (R-r)/(m+1), and the exact factorial/binomial ratios are in
   (34)–(38). The normal induction (42) reduces either total order or
   normal count and keeps every normal coefficient derivative.

7. Sobolev and trace losses are fixed derivative shifts, explicitly
   absorbed by Js,l. The summed two- and three-coordinate norms use
   (1-Br)^-d, not a single-derivative bound mislabeled as a sum norm.

8. For nonzero b, the normal-constant local lift pays both derivatives
   in (51), and the full scalar conormal is (53). A geometric check:
   for F(z,t)=(z1,z2,t+a z1) and v(y)=y1, v∘F=b=z1 and u=0.
   Formula (53) gives -a/sqrt(1+a²), exactly the physical normal
   derivative; the zero-trace simplification would incorrectly give 0.
   This checks a geometric identity, not an outgoing Helmholtz example.

9. Full Green loads are bounded on the entire Γf, not only its analytic
   patch. The principal square-root branch is controlled by a positive
   real part in (54),(55). All test-plane loads include the full TR
   and full K*. The FF4 normalization has no extra 4π in (62).

10. Observer derivatives use their own complex margins ηo,ηζ. Source
    derivatives use a real Gevrey width. Transport into actual q
    coordinates keeps the observer Cauchy factor because the source
    composition growth constant is independent of the outer amplitude.

11. The inverse proof is a real-jet Faà di Bruno majorant, (16),(67).
    Its scalar analytic contraction is not a holomorphic continuation
    of a Gevrey source. Formula (70) includes the image margin, and
    (72) supplies the positive area lower bound before reciprocation.
    The existing protected annuli are preserved in the Q0=identity
    version following (66). No division crosses q=0.

12. No new mathematical correctness gate, computation, helper, message
    to an external party, upload, Git action, root strategy edit,
    model/account/Goal change or 2D action occurred. All new deductions
    remain inside this one author candidate. A complete review is the
    next correctness step; no automatic successor is authorized.

Potential review focus: the explicit scalar recurrence (34)–(43),
the constant-normal lift and full conormal (50)–(53), and the
normalized real inverse majorant (67)–(69). These are new carrying
arguments; the source card and previous reviews do not certify them.

<!-- END SELF_AUDIT.md -->
