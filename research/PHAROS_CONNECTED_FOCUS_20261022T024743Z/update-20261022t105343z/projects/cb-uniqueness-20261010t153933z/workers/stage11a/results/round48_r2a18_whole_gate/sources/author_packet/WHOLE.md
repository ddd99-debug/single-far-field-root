# R2A18 complete author object

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No native gate.
This object contains the complete statement, integrated proof, result,
personal source record and self-audit, in that order. All local lemmas
are internal. New uniform estimates are not inferred from acceptance
of the fixed-body theorem or from either rejected/unverified precursor.
The original R16 and R17 packets remain frozen.
# R2A18 — uniform prescribed response on an independent Gevrey ball

execution_backend: PHAROS. Worker stage11r2a, 2026-10-22 UTC.
Status: AUTHOR_UNVERIFIED. This is one complete candidate, not a fact.
No gate is invoked. The frozen R16 and R17 objects remain unchanged.
The R16 verdict wrong/one critical/zero gaps is explicitly incorporated
by correcting the component-summed norm conversion in the internal
local proof. Its other conclusions are re-proved inside this object,
not adopted as a predecessor.

## Physical data fixed before the family

Fix k>0 and d in the real unit sphere in R3, and retain the sole incident
plane p(x)=exp(ik d·x), with coefficient exactly one. A legal CB material
is a nonempty bounded path-connected open set D in R3 with compact,
connected, embedded, one-sided C-infinity complete boundary Gamma_D
and connected own exterior G_D=R3\closure(D). Its actual total field
U_D=p+s_D solves (Delta+k²)U_D=0 on the whole G_D, U_D=0 on the whole
Gamma_D, and s_D is outgoing. The material normal nu_D points into G_D.
Write q_D=partial_nu_D U_D and use the full complex FF4 convention
s_D(r theta)=exp(ikr)F_D(theta)/(4 pi r)+O(r^-2).

Choose ONE finite legal D_* with an actual transverse zero of q_*,
lying on a protected real analytic patch. No analyticity is required
on the rest of its wall. Fact 710f3a7e2925744b supplies an example after
its construction parameters, including its positive mouth size, have
been fixed. Nothing below is uniform as those parameters degenerate.

Fix an analytic chart X_0:V -> Gamma_*, nested relatively compact real
patches V_out inside V_mid inside V, a closed support set S inside
V_out, and fixed positive collar, chart and support separations. Fix
the entire exterior truncation and its full outgoing sphere operator,
K_*=||B_*^-1|| for the complete weak inverse, and finite trace-lifting
and fixed-chart constants. These are full physical constants.

Fix a legal enclosing observer B separated from every permitted
deformation, with D_* compactly contained in B and connected shell.
Fix a real compact collar K of ALL of boundary B; a common enclosing
representation surface Gamma' inside B; and eta_o>0 such that the
entire compact O={x+iy:x in K, |y|<=eta_o} and an open enlargement O+
have positive source-to-entire-wall clearance and the principal
square-root branch for the free kernel. Fix sigma>0, the ENTIRE
Q_sigma={zeta in C3:zeta·zeta=1, |Im zeta|<=sigma}, its open enlargement,
and a finite analytic atlas with positive coordinate margins. Set

  ||v||_X = sup_O |v| + sup_(Q_sigma) |F_v|.                 (S1)

The dot in the complex quadric is bilinear. O and Q_sigma never depend
on a graph, profile, frequency, sign, or requested error. Holomorphic
extensions in this statement concern observers only.

## Independent input balls and exact physical-area transport

For v>=1, r>0, and a scalar function a on a real d-dimensional domain
define

  |a|_(v,r) = sum_alpha r^|alpha|/(|alpha|!)^v
                                      ||partial^alpha a||_infinity. (S2)

For vectors/matrices sum this norm over every scalar component/entry.
Every supported function has smooth zero extension. Fix 1<s<s_+,
rho>0, independently of all graphs. The base family is exactly

  B_delta={f real smooth on Gamma_*: supp f subset X_0(S),
                                |f composed X_0|_(s,rho;V)<=delta}. (S3)

The proof chooses delta>0 from these data alone. It is a full norm
ball, not an image of previous outputs. Let D_f be the actual normal
graph material, X_f(z)=X_0(z)+f(X_0(z))nu_*(X_0(z)). Use the actual
U_f, q_f, complete outgoing Dirichlet solver E_f, and complete outgoing
DtN Lambda_f=partial_nu_f E_f on the entire Gamma_f.

Before variable graphs, select nested reference real q-image disks
W compactly contained in W+ around zero and annuli

  0<a<a_0<a_1<b_1<b_0<b<radius(W),
  A={a<|w|<b}, A_0={a_0<|w|<b_0}, A_1={a_1<=|w|<=b_1}.    (S4)

Take the disks within one injective reference q_* chart and all
closures strictly inside the protected patch. They remain fixed.
The proof shrinks delta so Q_f(z)=(Re q_f(X_f(z)),Im q_f(X_f(z)))
has an actual inverse Z_f on W+, with a common positive singular-value
bound and common real Gevrey bounds. Put

  x_f(w)=X_f(Z_f(w)),
  mu_f(w)=sqrt(det(DX_f^T DX_f)(Z_f(w))) |det DZ_f(w)|.       (S5)

Thus q_f(x_f(w))=w_1+iw_2 and dS_f=mu_f(w)dw. Fix rho_r>0 and M>=0.
The independent profile ball is

  R_M={rhat real: supp rhat subset A_1,
          |rhat|_(s,rho_r;W+)<=M, integral mu_0 rhat dw=0}.  (S6)

For EVERY f and rhat in these two balls define the actual density by

  r_f(x_f(w))=mu_0(w)rhat(w)/mu_f(w),                       (S7)

and zero outside this annulus. Then integral_(Gamma_f) r_f dS_f=0
exactly. The reference weight mu_0 is fixed at f=0. No flat-area mean,
freely assigned conormal, or post hoc successful-response class is used.

## Claimed uniform physical theorem

There are a finite constant lambda>=1, a positive output width rho_+,
positive c and N_0, and finite C_1,C_2,C_3,C_G, depending only on the
independently fixed data above, with the following properties.
For every 0<alpha<1/2 and every requested eta>0 there is ONE
epsilon_*(alpha,eta)>0, independent of f, rhat, and sign, such that
every 0<epsilon<=epsilon_* admits the following explicit construction.

A single finite list of constant nonzero covectors kappa_j in the
real w plane is fixed for the WHOLE family. All doubled covectors and
all signed sums for distinct indices have a common positive lower
length. The real phases are phi_(f,j)=kappa_j·q_f in real coordinates,
exactly linear in w. There are supported real Gevrey-s amplitudes
a_(f,rhat,j)^tau, tau in {+1,-1}, with common bounds after division by
sqrt(lambda). Using the actual surface metric, they satisfy

  K_(f,rhat)^tau=sum_j (a_j^tau)^2 |grad phi_j|^-1
                                      (I-e_j tensor e_j),
  div_(Gamma_f)(K_(f,rhat)^tau J_f)=tau r_f,
  J_f=Im(conj(q_f)grad_(Gamma_f)q_f), e_j=grad phi_j/|grad phi_j|. (S8)

For integer N form the SINGLE real profile and its ENTIRE real
compensator

  h_N^tau=sum_j a_j^tau cos(N phi_j),
  g_N^tau=H_f(h_N^tau)^2
                +2h_N^tau Re[Lambda_f(q_f h_N^tau)/q_f],
  H_f=div_(Gamma_f)nu_f.                                  (S9)

Every supported quotient uses a fixed larger nonzero-q annulus and
zero extension; no division occurs at the actual zero. Put

  A=max(1,2/c), L=log(1/epsilon), N=ceil((A L)^s),
  t=sqrt(epsilon N), rho_(f,epsilon)^tau=t h_N^tau+t²g_N^tau/2. (S10)

For both signs, separately relative to the actual original U_f,
the resulting normal graph is a legal material D_(f,epsilon)^tau and

  ||(U_(D_(f,epsilon)^tau)-U_f)/epsilon
             -tau(i/4) E_f[r_f/conj(q_f)]||_X <= eta,       (S11)
  |rho_(f,epsilon)^tau composed X_f|_(s_+,rho_+;V)
                              <= C_G lambda epsilon^alpha. (S12)

The pulled scalar is zero outside its moving annular support in V;
the norm uses its entire smooth zero extension. The displacement
vector (rho nu_f) composed X_f obeys the same estimate after one
fixed recorded width loss and a fixed constant enlargement. The proof
also gives a normal graph over Gamma_* for the final body: if its
height is f_new, then |(f_new-f) composed X_0|_(s_+,rho_ref)
<=C_ref lambda epsilon^alpha at one COMMON rho_ref>0. The real
reparameterization and its inverse are included in that conclusion.

The full quantitative error before selecting epsilon_* is

  C_1 sqrt(lambda)epsilon^-1/2 N^1/2 exp(-c N^(1/s))
       + C_2 lambda/N + C_3 lambda^(3/2)epsilon^1/2 N^(13/2). (S13)

The common output width includes the actual q-chart inverse, both
chart compositions, all Gevrey cutoffs, the full nonhomogeneous DtN
loss, physical curvature and the annular reciprocal. The explicit
threshold contains a term with exponent s_+/(s_+-s). The complete
material, entire boundary, and own exterior remain connected; their
topology, fixed observation gaps, and a nearby actual transverse q-zero
are preserved. The actual zero can move even though the additional
graph vanishes near it. No favorable response sequence m_N is used.

For alpha<=0 the corresponding bound follows from any positive
alpha'<1/2, so every fixed real alpha<1/2 is covered.
The output is asserted at order s_+, not inside the original order-s
input ball. There is no claim of a same-order self-map, parameter
continuity through integer-frequency switches, control of an arbitrary
target, h-uniform seed cost, convergent iteration, second entire zero
wall, or original equal-FF4 counterpair. The target theorem of the
project remains open.
# R2A18 internal local PDE and transport proof

AUTHOR_UNVERIFIED; PHAROS; R2A18. The R16 gate returned wrong/1 critical/0 gaps; this internal copy carries the output-dimension correction and is not a predecessor. The proof is one object. Internal
estimates below are not separately accepted facts. Native facts are
cited where their verified scopes enter. All constants are chosen
before the variable graph, trace, or observer.

## P.0. Source, conventions, and what is being specialized

The earlier source reading and technique attribution are to M. K. Venkatesha Murthy, *A remark on the
regularity at the boundary for solutions of elliptic equations*,
Annali della Scuola Normale Superiore di Pisa, series 3, 15(4) (1961),
355–370, paper identifier ASNSP_1961_3_15_4_355_0, no arXiv identifier.
Source scan: https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf.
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

Write N(d,r) for the summed norm (S2) in d real coordinates. On this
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

    |v|s,r ≤ m A(1-Br)^-d,  0<r<1/B.                     (14)

Here m is the number of scalar output components (the number of entries for matrices); each component supremum is bounded separately before summing. The number of multi-indices of order n is binom(n+d-1,d-1).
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
norm, (S2) gives the sufficient bound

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
X0 and rref before the independent ball (S3) is introduced. This is an internal preliminary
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
give rq=1/(2Bq) and Cq=4Aq. This proves the internally stated actual conormal estimate. If multiple centers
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
the internally stated full local DtN estimate, with CΛ the finite coefficient bounding 4AΛ linearly in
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
the complete collar in (S1), without dropping any part of it.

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
first part of the internally stated complete kernel estimate. The same argument using (45) gives the Gf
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

For any already prescribed reference annuli in (S4), keep those same annuli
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
the l1 norm of z in the fixed input disk, and put AZ=max(Z0,a/BQ). A common pair
for Zf is (AZ,rinv^-1). Choose

    rZ=min(rinv/2,ηw/4),     CZ=8AZ.                    (70)

Formula (14) proves the internally stated inverse estimate. This is a REAL Gevrey inverse proof.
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

giving norm at most 4mi Ai on W, where mi is the number of scalar output components (all entries for matrices). For objects on Vout without Zf,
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
## P.8. A finite uniform construction of the COMPLETE actual DtN

P.0–P.7 are internal steps of this R2A18 proof. They carry the R16
norm correction: an m-component pair gives m A(1-Br)^(-d); the inverse
pair gives C_Z=8 A_Z; every two-coordinate vector/matrix conversion
gives 4m_i A_i. The R16 whole verdict was wrong/one critical/zero gaps.
It is not a predecessor. Repeat the scalar recurrence with order s_+
when needed: (23) also holds at s_+ because (n!)^s<=(n!)^(s_+).
No moving wall is required to be analytic.

This section supplies the uniformity absent from fixed-body native
91c17995419db195. Its repaired 6c–6e calculation needs a finite list:
localized ell derivatives |alpha|<=1,|beta|<=3 of order one; ell_0
derivatives |alpha|<=1,|beta|<=2 of order zero; separated-kernel input
C2; radiative-kernel input C2; metric/density/cutoff C8; noncritical
phase gaps; and observer-test C8. We construct all of these.

### 8.1. Finite physical data, without a symbol hypothesis

Transport one fixed finite smooth atlas and cutoffs of Gamma_* by
Phi_f. Add the actual q chart x_f on the protected patch. For every
finite j there is a common bound G_j for derivatives through j of
the embeddings, normals, densities, inverse metrics and transitions,
their positive lower bounds and reciprocal support/collar separations.
This is an input recipe: use the fixed reference C^(j+3) chart bounds;
the graph bounds delta rho^-l(l!)^s, l<=j+3; normal cross products and
positive divisions; and the finite sums m_i A_i sum_(l<=j+3)B_i^l(l!)^s
from the corrected pairs (69),(71)–(73) in the q charts. Apply (17)
to transitions and their inverses. No DtN symbol norm enters G_j.
The remote wall contributes only fixed finite smooth derivatives.

There are also common COMPLETE finite-order estimates

  ||Lambda_(f,±)b||_C^j <= T_j ||b pulled to Gamma_*||_C^(j+3), (76)

where T_j depends only on G_(j+6), fixed collar gaps, k, the trace
lift and 2K_*. To derive this, (49) gives the full H1 entrance from
the entire H1/2 trace. On the finite wall atlas subtract local
normal-constant smooth lifts. Their forcing has at most two trace
derivatives. Tangential differentiation has exactly commutator (33);
apply the finite estimate (29) successively on j+4 nested collars
and recover every normal derivative from (24). This gives H^(j+3)
of the solution from trace C^(j+3) and the retained H1 entrance.
The conormal is in H^(j+3/2), which embeds in C^j on a surface.
All constants are finite products/sums from j+3 such steps. Incoming
solutions are complex conjugates and obey the same bounds. With a
Fourier trace lift the same finite proof gives the H^(j+3)->H^(j+2)
DtN bounds used later. These are full operators, with full K_*.
Applying this finite zero-trace proof to the fixed original-plane
load also bounds the actual q_f in every requested finite global
C^j norm, by a constant times 2K_*||ell_p||. These bounds pay the
q factors in kernels with output outside the protected patch.

### 8.2. Finite calculus, its sources, and an explicit dependence rule

Use D=-i partial, the Fourier phase exp(i(x-y)·xi), and define

  [a]_(m,r)=max_(|alpha|+|beta|<=r) sup <xi>^(-m+|beta|)
                                  |partial_x^alpha partial_xi^beta a|. (77)

An S^m_(1,0) symbol has these bounds for every finite r. A classical
symbol also has the successive homogeneous expansion at large xi.
Each individual smooth surface has that calculus; the point here is
to bound only the named finite seminorms uniformly over the family.

Grubb, Distributions and Operators, author Chapter 7, paper_id
Grubb-dist7n, Theorem 7.5 gives compact-double-symbol H^t->H^(t-m)
boundedness, with a finite symbol bound; (7.20) permits derivative
count 2(max(|m-t|,|t|)+n+2), rounded upward. Theorem 7.13(1),(3)
gives finite amplitude reduction/composition with order drop J after
J terms. The finite geometric series in Theorem 7.18 is used below.
The source is https://web.math.ku.dk/~grubb/dist7n.pdf, personally
read with proofs on printed pp.169–171,178–181,184–187. We adjust its
printed D convention; its infinite asymptotic sum is not used here.

For clarity derive a quantitative finite composition bound. When b
has x support in a fixed compact set, the exact product symbol is

  (a#b)(x,xi)=(2pi)^-2 integral exp(ix·eta)
                              a(x,xi+eta)b_hat(eta,xi)deta.  (78)

Fourier integration of (1-Delta_x)^L bounds the xi derivatives of
b_hat by C[b]_(n,2L+r)<eta>^(-2L)<xi>^(n-|beta|). Taylor-expand
a in xi to degree J-1, with the integral remainder; for J=0 use a
itself. Peetre's inequality gives, for 0<=t<=1,

  <xi+t eta>^h <= 2^(|h|/2)<xi>^h<eta>^|h|.

After up to r x,xi derivatives, the eta power is at most
J+2r+|m-J|. Hence choose

  L=J+2r+ceil(|m-J|)+4,
  d(m,r,J)=max(r+J,r+2L).                                  (79)

The remainder's order-(m+n-J) seminorm r is bounded by a finite
constant times [a]_(m,d)[b]_(n,d). The constant includes the support
volume and the convergent integral of
<eta>^(-2L+J+2r+|m-J|). The polynomial terms use fewer derivatives.
This covers low xi and exact composition at J=0. Localizations are
finite products; operators with separated supports have the kernel
bounds obtained by integrating their symbols in xi by parts.

Pay moving chart conversion too. For a transition F on a small
diagonal neighborhood set

  F^-1(w)-F^-1(v)=M(w,v)(w-v),
  M(w,v)=integral_0^1 DF^-1(v+t(w-v))dt.

The G_j bounds and inverse-Jacobian lower bound give a common
neighborhood where M is invertible. Changing xi to M^(-T)theta
in the kernel gives the EXACT double amplitude

  a(F^-1(w),M^(-T)theta)|det DF^-1(v)|/|det M(w,v)|.          (80)

At v=w the determinants cancel and the principal symbol has its
cotangent transform. Taylor-expand in v at w and integrate by parts
in theta, as in the proof of Grubb 7.13(1). After J terms the
remaining double amplitude has order m-J. To request order-m
symbol seminorm r, set q=2r+2ceil(|m|)+16 and
J=ceil(|m|)+q+4. The remainder kernel then has a common C^q bound:
its differentiated integral is bounded by the integral of
<theta>^(m-J+q), whose exponent is below -2. Its localized Fourier
symbol has the requested finite order-m seminorm r, by integrating
in v more than r+|m|+2 times, including the powers (w-v)^beta.
The chosen q pays these integrations and r output derivatives.
The first J Taylor terms are explicit derivatives of (80) at v=w;
each has its indicated symbol degree and finite bounds. A sufficient
finite derivative request on a,F,F^-1 and cutoffs is 2J+2q+4,
including all derivatives of the inverse matrix M. Off the diagonal
the same q-kernel bound follows by integrating more than m+2+q
times in theta and retaining its positive gap. This argument uses
only finite Taylor sums and an absolutely bounded kernel tail.

Thus there is a FINITE dependence algorithm: at each composition
node of left order m, output request r and truncation J, request
the input seminorm d(m,r,J); at each coordinate conversion request
the derivatives in (80). Stop at layer kernels, principal inverse
symbols and fixed cutoffs. This determines finitely many G_j before
any f or frequency. It does not ask for a desired family-symbol bound.

### 8.3. Uniform expansions of the actual complete layers

Let Phi_±(z)=exp(±ik|z|)/(4pi|z|). On Gamma_f define the full
single layer S_± and integrable boundary double layer C_± using
Phi_± and partial_nu_y Phi_±, with physical area. Taylor, The
Dirichlet-to-Neumann Map and Fractal Variants, paper_id Taylor-dton,
§2.2 (2.2.1)–(2.2.9), printed pp.12–13, supplies the smooth Laplace
layer mechanism, personally read at
https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf.
Its positive interior DtN is not substituted for our outgoing map.
The following calculation fixes the free-kernel sign and normal.

In an actual chart X, with g=DX^T DX, mu=sqrt(det g), w=x-y,
the leading single-layer kernel and symbol are

  mu(x)/(4pi sqrt(w^T g(x)w)),
  sigma_(-1)(S_±)=1/(2|xi|_g).                              (81)

The Fourier transform is obtained from the Gaussian representation
of 1/|w|; the change g^(1/2) cancels mu. For a complete finite
expansion put w=r theta and write the chord as
r integral_0^1 DX(x-tr theta)theta dt. Its length divided by r is
uniformly positive. Expand this positive square root, the density,
normal and exp(±ik r times that length) in r to any fixed finite
order, with integral remainders. Every differentiated remainder is
bounded by a finite G_j and the positive metric bound. For C_±,
nu(X(y))·(X(x)-X(y)) is O(r²), while the differentiated free kernel
has leading degree -3; hence this layer also starts at degree -1.

A remainder R_M obeying
|partial_x^alpha partial_w^gamma R_M|<=C r^(M-|gamma|)
is split into r comparable to 2^-l. Rescaling w=2^-l z and
integrating by parts L times on a fixed z annulus gives

  |partial_x^alpha partial_xi^beta Rhat_(M,l)|
   <= C 2^(-l(M+2+|beta|))(1+2^-l|xi|)^(-L).                (82)

For L>M+2+|beta| sum before and after 2^-l|xi|=1 to get
<xi>^(-M-2-|beta|). The homogeneous terms have their corresponding
Fourier orders; the leading term is (81). Subtracting it leaves
order -2. All separated pieces use positive chord distances.
Choose M,L large enough for each requested finite r from (79).
This proves common order-minus-one layer seminorms and the common
order-minus-two remainder after (81), from input G_j alone.

### 8.4. Forty corrections, retaining the exact global remainder

Patch the cut-off principal inverses 2|xi|_g on the complete reference
atlas: sum chi_j=1, psi_j=1 near supp chi_j. Keep all separated terms.
This yields E_0 of order one. By (78)–(82), exactly

  R=I-E_0 S_+ is of order -1,
  E_40=sum_(j=0)^39 R^j E_0,
  E_40 S_+=I-R^40.                                        (83)

There is no small-norm assumption on R. The last formula is finite
operator algebra. Request order-one seminorm 40 of E_40, order-minus-
forty seminorm 28 of R^40, the finite J=1 principal remainders and
the chart conversions (80). Trace these finitely many products back
with (79); this constructs finite bounds in finitely many input G_j.
The resulting list can be large but neither its length nor indices
depend on f, N or a target. The independent Gevrey ball bounds it.
For the symbol of P=E_40(-I/2+C_+), include order-one seminorm 40
and the J=1 order-zero remainder in this same backward request
list. All changes of coordinates inside the reference atlas are
fixed; the additional q-chart change is paid by (80).

The kernel r_40 of R^40 has a common total C28 bound: differentiate
its Fourier kernel and integrate <xi>^(-40+28) in dimension two.
Separated pieces obey the same bound. The complete physical identities
from native91c §6b, at each individual body, are

  S_± Lambda_±=-I/2+C_±,
  Lambda_±^t=Lambda_±, bilinear transpose with physical dS_f. (84)

They follow from the +1/2 fluid-side double-layer jump and the vanishing
outgoing/outgoing or incoming/incoming Wronskian at infinity. No
single-layer inverse or interior nonresonance is required. Thus

  Lambda_+=P+R^40 Lambda_+,
  P=E_40(-I/2+C_+).                                       (85)

The last term's EXACT physical-area kernel is

  k_rem(x,y)=Lambda_(+,y)[r_40(x,·)](y).                    (86)

For a x derivatives and b y derivatives, a+b<=12, (76) requires at
most a+b+3<=15 derivatives of r_40, plus T_b. The C28 allowance
therefore gives a common C12 bound. These are complete boundary
traces: distant rough geometry, resonant amplification and radiation
are all retained through the actual Lambda and K_*. Smoothness for
each individual f justifies differentiation; (76) gives uniform bounds.

P has principal symbol -|xi|_g and a uniformly bounded finite order-
zero remainder. A compact C12 kernel has the needed symbol bounds by
integrating (1-Delta_y)^4, including (x-y)^beta for |beta|<=3; one x
derivative uses at most one further kernel derivative. Hence the
EXACT localized symbol of L_f=(Lambda_++Lambda_-)/2, in the actual
q chart, has the following COMMON finite bounds:

  ell_f=-vartheta(xi)|xi|_(g_f)+ell_(f,0),
  order-one derivatives |alpha|<=1,|beta|<=3,
  order-zero ell_(f,0) derivatives |alpha|<=1,|beta|<=2.      (87)

Vartheta is a fixed low-frequency cutoff. Formula (87) was constructed
from finite input derivatives, the full inverse and support gaps.
It is not a supremum postulated for an unspecified symbol family.
Repeat (83)–(86) for S_- and Lambda_-; conjugation of the full
physical problem gives the same inverse and finite constants. This
justifies taking the real operator L_f in (87).

### 8.5. Entire radiative part and all separated kernels

Delta S=S_+-S_- and Delta C=C_+-C_- have kernels formed from
sin(k|x-y|)/|x-y| and its normal derivative. Their power series are
smooth in |x-y|², including at the diagonal. Thus all requested
finite derivatives are bounded by G_j,k and the fixed diameter.
Subtract (84) and apply (83):

  Lambda_+-Lambda_-=E_40[Delta C-Delta S Lambda_-]
                                  +R^40(Lambda_+-Lambda_-). (88)

The Delta S Lambda_- kernel is Lambda_- applied in the second
variable by (84). Bound its finite derivatives using (76). Apply
E_40 in the first variable by the finite H15->H14 symbol bound and
H14->C12 on the surface; symbol seminorm 40 suffices by Grubb 7.5.
For mixed x,y derivatives request the corresponding extra derivatives
of the explicit smooth Delta S/Delta C kernels. Only finitely many
are needed and are provided by 8.1. The last two terms in (88) are
bounded by (86). Therefore

  K_f=(Lambda_+-Lambda_-)/(2i)

has a common total C12 kernel bound. This is the exact radiative
operator. For each f it is smooth to every order by repeating the
finite construction with larger J; only the stated finite bound is
needed here. L_f,K_f are real and bilinearly symmetric, and
Lambda_f=L_f+iK_f. Lambda_f itself is not declared real or Hermitian.

Separated kernels of L_f through input order two are also uniformly
bounded: integrate the order-one P symbol in xi by parts away from
the diagonal, with the fixed positive gap; (86) already has C12.
The area factors and total area are part of G_j. Finally P.6–P.7
give the C8 test families omega P_f/conj(q_f), omega K_f^FF/conj(q_f)
on the ENTIRE prescribed observer compacts, with division only on
the protected annulus. This completes every item in the native91c
finite seminorm list, including the moving real q-chart conversion.
## P.9. Independent profiles, common carriers, and the full mixed estimate

All domains, collars and reference data are fixed as in S. The finite
q-image construction in P.7 can retain ANY initially chosen strictly
interior disks/annuli: in the reference q_* coordinate shrink delta
until Q_f is C1-close to identity on a larger convex disk. The contraction
argument there keeps W+ and all its positive margins fixed. A reference
chart cutoff, equal to one on every Z_f(closure A), restricts all
following expressions to this one injective disk. Its complement
is separated from the supports. Extending by zero creates no other
q-preimages on the rest of the wall.

In polar q coordinates w=R exp(i theta), with theta periodic, use the
actual metric, J=Im(conj(q_f)grad q_f), and physical density mu_f:

  J^flat=R² dtheta, b_c=mu_f^-1 partial_theta,
  P_J=I-J tensor J/|J|²,
  S_0=(b_c tensor b_c)/(b_c·J)+P_J,
  K_0=chi² S_0,                                            (89)

where chi is a fixed Gevrey-s radial cutoff compactly supported in
(a,b), equal to one near [a_0,b_0]. Since b_c·J=R²/mu_f>0,
S_0 is positive definite: a vector in its nullspace would be both
parallel to J and orthogonal to b_c. S_0 J=b_c and the actual divergence

  div V=(mu_f R)^-1[partial_R(mu_f R V^R)
                                  +partial_theta(mu_f R V^theta)] (90)

gives div(K_0J)=0. The uniform metric/area bounds give a common positive
minimum eigenvalue on the support of chi.

For r_f in (S7), put F(R,theta)=mu_f R r_f=mu_0 R rhat. In particular
this weighted right side is independent of f. Choose fixed Gevrey-s
eta_0 compactly supported in (a_1,b_1), integral one, and set

  A_r(theta)=integral_(a_0)^(b_0) F(v,theta)dv,
  B_r(theta)=integral_0^theta A_r(t)dt,
  V^R=(mu_f R)^-1 integral_(a_0)^R [F(v,theta)-eta_0(v)A_r(theta)]dv,
  V^theta=(mu_f R)^-1 eta_0(R)B_r(theta),
  L_r=(V tensor J+J tensor V)/|J|²
                              -(V·J)J tensor J/|J|⁴.       (91)

The exact area mean says integral_0^(2pi)A_r=0, so B_r is periodic
with matching derivatives. Below a_1 both components vanish; above
b_1 the radial integral is A_r-A_r=0. Flat boundary jets give smooth
zero extension. Formulas (90),(91) show L_rJ=V and div(L_rJ)=r_f.

Every operation in (89),(91) has a common Gevrey-s pair. Use a finite
collection of analytic polar charts, at the fixed positive radial
margins, with (17) for each conversion. Radial and angular integration
bound the zeroth derivative by the interval length or 2pi times the
input norm; positive-order derivatives either pass under the integral
or evaluate one fewer input derivative. Replace each growth constant
B by max(1,B). Positive divisions by mu_f,R,|J| use (15),(17) and
the common positive lower bounds. Thus the amplitude of L_r is
bounded by C_L M with a fixed growth constant B_L, and its C0 bound
is common. There is no frequency in these bounds.

For completeness fixed Gevrey-s cutoffs are obtained from
beta=1/(s-1), b(t)=exp(-t^-beta) for t>0 and zero otherwise. On
|z-t|<=delta_b t, delta_b=min(1/4,1/(8beta)), its positive branch
obeys Re z^-beta>=c_b t^-beta, c_b=(1+delta_b)^-beta/2.
Cauchy and maximization in t^-beta give

  |b^(n)(t)|<=[delta_b^-1(c_b beta)^(-1/beta)]^n (n!)^s.

Products of translates/rescalings and the transition
b(t-a)/(b(t-a)+b(a'-t)) on [a,a'] give the required cutoffs.
The denominator has a positive compact minimum. All derivatives
at the zero extension edge vanish. This supplies their actual pairs,
with the deterioration as s decreases to one retained.

At f=0 choose the finite positive tensor basis of native91c §3:
at each point three equiangular unit vectors transformed by S_0^1/2
have linearly independent rank-one squares and a strictly positive
decomposition of S_0. Choose constant real q-covectors perpendicular
to those vectors in the actual metric. The tensors

  Q_kappa=|grad(kappa·w)|^-1(I-e_kappa tensor e_kappa)

then form a basis on a small neighborhood, with positive coefficients
for S_0. Take a finite subcover of the compact support of chi and
fixed Gevrey-s functions zeta_l with sum zeta_l²=1 there. Such a
partition is formed from bumps divided by the positive square root
of their squared sum. These choices depend only on the reference.

Shrink delta again, using the finite C1 q-chart and metric convergence,
so all the same three-tensor bases remain invertible and their
S_(0,f) coefficients are at least gamma>0 on their fixed compact sets.
Their inverse matrix norms are common. The coefficients representing
L_r have absolute value at most C_B M. Set

  lambda=1+2 C_B M/gamma.                                  (92)

The coefficients c_(lj)^tau of S_(0,f)+tau L_r/lambda in these bases
are at least gamma/2. Pair recipes for the basis matrix inverse and
positive square roots give common order-s pairs for
sqrt(lambda) chi zeta_l sqrt(c_(lj)^tau), divided by sqrt(lambda).
Their squared tensors sum to lambda K_0+tau L_r exactly.

Enumerate all these finitely many covectors. Rescale the j-th by a
positive c_j until its MINIMUM gradient norm over the entire family
and compact support exceeds twice the maximum of all earlier ones.
The uniform metric bounds make this a finite choice before f,rhat,N.
Multiply its amplitude by sqrt(c_j). Since Q_(c_j kappa)=Q_kappa/c_j,
the tensor identity is unchanged. All doubled and signed distinct
covector sums are now uniformly nonzero. Denote their Euclidean
minimum length by kappa_mix>0 and the individual minimum by
kappa_min>0. We have produced (S8) and common amplitude pairs

  ||D^m a_j^tau|| <= A_a sqrt(lambda) B_a^m(m!)^s,           (93)

in Cartesian q coordinates, including every zero-extension edge.
This constructs the carriers for the independent balls (S3),(S6).

We next give the uniform quadratic calculation explicitly. In the
actual q chart let u=w_1,v=w_2, j=(-w_2,w_1) and

  A_q h=Im(conj(q_f)Lambda_f(q_f h))=(C+R_op)h,
  C=M_u L_f M_v-M_v L_f M_u,
  R_op=M_u K_f M_u+M_v K_f M_v.                            (94)

These are exact operators. C^t=-C for physical area and R_op has
the full uniformly bounded radiative kernel from P.8. Thus for real
h and any complex test b,

  integral b h C h dS_f=(1/2)integral h [M_b,C]h dS_f.      (95)

Localize with fixed nested q-chart cutoffs equal to one at all supports.
The exact localized C symbol is c=-i j·partial_xi ell_f. By (87),

  c=c_0+c_-1, c_0=i J·xi/|xi|_g,
  p_(b,-1)=-|xi|_g^-1 grad b·(I-xihat tensor xihat)J,        (96)

where p_(b,-1) is the principal symbol of [M_b,C], even in xi.
The coordinate kernel already contains mu_f(y). These expressions
therefore use actual area, not Lebesgue symmetry of the scalar symbol.

For a fixed compact extension btilde, the EXACT commutator symbol is

  p_b(w,xi)=-(2pi)^-2 integral exp(iw·eta)
                       [c(w,xi+eta)-c(w,xi)] btilde_hat(eta)deta. (97)

Fourier integration by parts through order eight gives
integral(1+|eta|)^j|btilde_hat|<=C||b||_C8 for j<=5.
On |eta|<=|xi|/2 Taylor expansion of c leaves a bound
C|xi|^-2|eta|². On its complement use C(1+|eta|) and
|xi|²<=4|eta|². The derivative of c_-1 contributes order -2.
Using the COMMON bounds (87), at low and high xi this gives

  sup <xi>² |p_b-vartheta p_(b,-1)|+sup |p_b|
                                               <=C_*||b||_C8. (98)

No family-symbol norm is hidden in C_*. For a supported amplitude a,
the exact Fourier shift evaluates p_b at N kappa+eta. Split at
|eta|=N|kappa|/2, use (98) and homogeneity on the first part and
the tail weight N^-2(1+|eta|)² on the second. It follows that

  ||[b,C](a exp(±iN kappa·w))
       -N^-1 exp(±iN kappa·w)p_(b,-1)(w,±kappa)a||_L2
                              <=C_*||b||_C8||a||_C8 N^-2.  (99)

For outputs outside the localization, integrate twice in the supported
input direction. P.8's separated C2 kernels and the physical density
give the same bound over the entire wall. The radiative R_op has
the same O(N^-2) bound by two such integrations. Nothing from K_f
has been removed.

For h_N=sum a_j cos(N kappa_j·w), (95),(99) give the diagonal
average factor 1/2 from the cosine and 1/2 from the skew identity.
Every other leading product has phase N times a doubled covector
or one of ±kappa_i±kappa_j. Integrate once in that constant direction;
its positive kappa_mix and the outside factor N^-1 give O(N^-2).
The differentiated leading amplitude uses only b C2, a C1 and fixed
metric derivatives. Summing ALL ordered pairs gives

  |N integral b h_N A_q h_N dS_f
                   -(tau/4)integral b r_f dS_f|
       <= C_* (sum_j||a_j||_C8)^2 ||b||_C8/N.               (100)

The final integration by parts is div((lambda K_0+tau L_r)J)=tau r_f.
P.6–P.7 bound the entire test families omega P_f/conj(q_f) and
omega K_f^FF/conj(q_f) in C8, and (93) gives sum||a_j||_C8<=C sqrt(lambda).
For the exact compensated second jet

  W_N=-E_f[q_f h_N],
  Z_N=DO_f(0)g_N+D²O_f(0)[h_N,h_N],
  Z_N|Gamma_f=2i h_N A_q h_N/conj(q_f),                    (101)

we obtain the uniform ENTIRE observation estimate

  ||N Z_N-tau(i/2)E_f[r_f/conj(q_f)]||_X<=C_Z lambda/N.     (102)

The jet formula follows by differentiating the zero wall trace:
W=-h q_f and Z=2h Lambda_f(q_f h)+H_f h²q_f-g q_f on Gamma_f.
The equation gives partial_nu² U_f=-H_f q_f there. Substituting the
TOTAL compensator (S9) yields (101), including every mixed carrier.

## P.10. Uniform decay, full compensator growth, and chart losses

For the first jet use the actual kernel representations in P.6.
In q coordinates every near-field or FF4 value is a finite sum of
integrals of mu_f(w) q_f(w) a_j(w) times the corresponding full kernel
and exp(±iN kappa_j·w), with the cosine factors 1/2. Products and
composition with Z_f, using P.7, give one derivative bound
C_A sqrt(lambda)B_A^m(m!)^s for the supported integrand, uniform on
the ENTIRE fixed complex compacts. Include unit directional derivatives
in B_A. Integrating m times yields

  ||W_N||_X <= C sqrt(lambda)[B_A/(N kappa_min)]^m(m!)^s.

For x=(N kappa_min/(2B_A))^(1/s)>=2 take m=floor x. Since m!<=m^m,
the last factor is <=2^-m. Therefore

  ||W_N||_X<=C_1 sqrt(lambda)exp(-c N^(1/s)),
  c=(log 2)/2 (kappa_min/(2B_A))^(1/s)>0, N>=N_0.           (103)

This is actual PDE-derived Gevrey decay; the unknown radiative
smooth kernel is not assumed to have factorial bounds. The PDE
kernel estimate retained its full starting norm and K_*.

Let v=s_+, p_+=1/v. Choose

  r_h=min(1,(2B_a)^-1,rho_r,eta_ann/8)>0,
  b=v max_j(r_h||kappa_j||_1)^(1/v).                       (104)

The order-s amplitudes have bounded order-v norm at this width.
For x>=0, sum_n x^n/(n!)^v<=exp(v x^(1/v)), by comparing the
l^v and l^1 norms of x^(n/v)/n!. The multi-index exponential sum
is bounded by this expression with x=r_h N||kappa||_1. Hence

  |h_N|_(v,r_h;q chart)<=C_h sqrt(lambda)exp(b N^p_+).       (105)

Perform the physical chart composition before the DtN. Convert (105)
to the pair (C_h sqrt(lambda)exp(b N^p_+),r_h^-1) and compose with
the common pair (A_Q,B_Q) of Q_f on the slightly larger injective
reference patch, with its fixed support cutoff. Formula (17) gives
growth B_h=2B_Q(1+2A_Q/r_h), independent of N and lambda. Set

  r_in=min((2B_h)^-1,r_q,r_coeff,r_cutoff)>0.

Product with q_f and the cutoffs gives

  |(q_f h_N) composed X_f|_(v,r_in)
                          <=C_b sqrt(lambda)exp(b N^p_+).  (106)

Any extra fixed factor from the reference cutoff is included in C_b
and the width; every component conversion includes its dimension.
The complete trace is zero off this one patch. Thus its global H1/2
norm is bounded by C_tr(1+2/r_in) times (106), using the common
physical chart and area bounds. This pays the global term in (49).

Apply the FULL nonhomogeneous estimate P.5 at order v, input width
r_in. Its explicit forced recurrence (50)–(53) supplies a COMMON
r_Lambda>0 and

  |Lambda_f(q_f h_N) composed X_f|_(v,r_Lambda)
                       <=C_Lambda sqrt(lambda)exp(b N^p_+). (107)

C_Lambda includes C_E, K_*, the trace factor, and the nonzero starting
norm. The exact tangential boundary term in (53) remains. A Gevrey
cutoff times 1/q_f is constructed on a larger fixed annulus with
the reciprocal recipe and then composed with Q_f; denote its width
and bound by r_m,C_m. The physical H_f has a common pair from two
embedding derivatives, the metric inverse and the normal; denote
its width by r_H. Take

  rho_+=(1/2)min(r_in,r_Lambda,r_m,r_H,1).                  (108)

Algebra and real part give the WHOLE compensator bounds

  |h_N composed X_f|_(v,rho_+)<=C_h sqrt(lambda)e^(b N^p_+),
  |g_N composed X_f|_(v,rho_+)<=C_g lambda e^(2b N^p_+).    (109)

This is g_N=H_f h_N²+2h_N Re[(omega/q_f)Lambda_f(q_f h_N)]
with the total h_N. Its product factor makes its zero extension
Gevrey at the same supported edges, despite the nonlocal DtN.

The finite width losses, in order, are: local coefficient and
Dirichlet recurrence; real q inverse and physical density; polar
changes, integrations, cutoffs and positive tensor coefficients;
the q-to-reference composition giving B_h; multiplication by q_f;
the nonhomogeneous DtN forcing-width loss and boundary recurrence;
annular reciprocal and curvature; and the final minimum (108).
Their amplitudes can grow with the fixed full K_*, but none depends
on f,N,epsilon. The factor m in pair-to-summed-norm conversion is
included at each vector/matrix conversion.

## P.11. Common actual Taylor domain and every nonlinear term

There is one bounded linear extension, for each base f, of a normal
height rho on Gamma_f to an ambient vector field: transport the fixed
reference collar by Phi_f, multiply rho nu_f by a fixed transverse
cutoff, and extend by zero. Its C1 and C6 operator norms are common
by the finite G_j. It is supported away from the complete observer
and representation surfaces. For a common small C1 radius r_T,
I+V_(f,rho) is an actual ambient diffeomorphism. Pull back the new
problem first by this map and then Phi_f to the SAME reference domain.
The exact coefficients are determinant times inverse-Jacobian products
and the mass determinant, while the outer sphere DtN and load ell_p
are unchanged. A common perturbation bound C_pert||rho||_C1 and the
full inverse bound 2K_* give, for example, the additional requirement
4K_* C_pert r_T<=1/2. All geometric and complex-observation gaps impose
further positive finite upper bounds on r_T; take their minimum.

The coefficients extend analytically to the complex C1 ball and its
inverse is bounded by 4K_* there. Complete representation on the fixed
outer surfaces is a bounded linear map to X on O+ and Q_sigma's
enlargement. Consequently O_f(rho)=U_(D_(f,rho))-U_f is analytic
into X on one common ball. Cauchy on its concentric half ball gives
common first/second derivative bounds and the complete cubic remainder
C_T||rho||_C1³. This pays a genuine family of Taylor domains using
the actual full weak inverse, without assuming a quadratic model.

The finite estimates from (76),(93) give for every fixed m

  ||h_N||_C^m<=C_m sqrt(lambda)N^m,
  ||g_N||_C^m<=C_m lambda N^(m+3).                          (110)

For g, a product with j derivatives on h and m-j on Lambda(qh)
uses H^(m-j+3)->H^(m-j+2)->C^(m-j), so its power is N^(m+3).
These are used for Taylor control only; the entire norms are (109).
Put tau_t=sqrt(lambda)t and rho=t h_N+t²g_N/2. Subtract exactly
tW_N+t²Z_N/2 from O_f(rho). The remaining mixed Hessian term,
pure-g Hessian term, and full cubic remainder obey

  ||Rem||_X<=C[|tau_t|³N^5+|tau_t|^4N^8
                                +(|tau_t|N+|tau_t|²N^4)^3]. (111)

Choose c_T<=1 so |tau_t|N³<=c_T lies inside the common Taylor ball.
Then (111)<=C_R lambda^(3/2)|t|³N^5. No mixed term is omitted.
At t=sqrt(epsilon N), divide by epsilon and use (102),(103).
This proves (S13), with C_2=C_Z/2, C_3=C_R, provided

  sqrt(lambda epsilon)N^(7/2)<=c_T.                        (112)

## P.12. Fixed positive width, explicit threshold and lawful geometry

Fix alpha in (0,1/2), put a=s/s_+<1, delta_a=1/2-alpha,
A=max(1,2/c), L=log(1/epsilon), N=ceil((AL)^s). For L>=1,
(AL)^s<=N<=2(AL)^s. From (109), after increasing C_G,

  |rho composed X_f|_(v,rho_+)
       <=C_G lambda L^s exp(-L/2+B_0 L^a),
  B_0=2^(1+1/v)b A^a.                                    (113)

Since log L<=sqrt L for L>=1, choose

  L_G=max(1,(2B_0/delta_a)^(1/(1-a)),(2s/delta_a)^2).       (114)

Then (113)<=C_G lambda epsilon^alpha. In particular the explicit
order-gap exponent is 1/(1-a)=s_+/(s_+-s). There is no bound
independent of that gap or as s approaches one.

Let D_1=sqrt(2)C_1 A^(s/2),
D_3=2^(13/2)C_3 A^(13s/2), D_T=2^(7/2)A^(7s/2).
For L>=(26s)^2 the three terms of (S13) are bounded respectively by

  D_1 sqrt(lambda)e^-L,
  C_2 lambda/(AL)^s,
  D_3 lambda^(3/2)e^(-L/4).                               (115)

The same lower bound makes (112) follow from
D_T sqrt(lambda)e^(-L/4)<=c_T. Let T_6 be a common norm from
the scalar norm (108) to the C6 ambient extension. It is bounded
by the common extension/chart constant times
sum_(j=0)^6 (j+1)(j!)^v rho_+^-j.

Choose delta_geom>0 so that, in addition to the common Taylor
conditions, an ambient C6 perturbation of that size preserves half
the positive observer/representation gaps, a quarter of the common
collar thickness, and derivative norm less than 1/2. Use native
9c6765dbbdd8695f Part II on a fixed ambient C6 neighborhood of D_*.
Shrink the independent f-ball to occupy its inner half. The two
pulled maps Phi_f and (I+V_(f,rho))Phi_f then stay in this same ball.
The actual scalar-conormal C1 Lipschitz bound on it is common,
because its continuously differentiable map has locally bounded
derivative. Composition with the common q chart costs a fixed factor.
Thus on a fixed small |w|<=r_zero<a disk, where the new height
vanishes, the new actual conormal differs from w by at most
C_shape||V_(f,rho)||_C6 in C1. Include

  delta_geom<=min(r_zero/(4C_shape),1/(4C_shape))           (116)

and the radius of that C6 neighborhood. The boundary degree remains
one; the derivative remains invertible; a nearby transverse actual
zero exists. It is not prescribed to stay at the old point.

With log_+(x)=max(0,log x), take

  L_* = max {
    1, N_0^(1/s)/A, (26s)^2, L_G,
    log_+(3D_1 sqrt(lambda)/eta),
    A^-1(3C_2 lambda/eta)^(1/s),
    4log_+(3D_3 lambda^(3/2)/eta),
    4log_+(D_T sqrt(lambda)/c_T),
    alpha^-1 log_+(T_6 C_G lambda/delta_geom)
  },  epsilon_*=exp(-L_*).                                (117)

Further finite reference-chart smallness requirements in P.13 are
included in delta_geom: if P.13 requires |u|_(v,rho_+)<=u_0,
impose delta_geom<=T_6 u_0. The last condition in (117) then
supplies this Gevrey-norm smallness as well as the ambient C6 bound.
All these constants precede epsilon and
are common to f,rhat and both signs. Equations (115)–(117) prove
(S11),(S12) for EVERY sufficiently small prescribed epsilon.

The ambient map and its straight isotopy are globally one-to-one
by solving x=y-V(x) as a contraction. They carry the ENTIRE material,
boundary and own exterior to their entire images; all connectedness,
one-sidedness and topology conditions persist. They are the identity
near the observer and outside the supported collar, so the connected
shell and all prescribed observation sets persist. The actual plane
load remains exactly p. These facts are not conclusions from a formal
boundary jet: they hold for the exact finite graph and exact solution.

## P.13. Actual reference physical charts and regraphing

Multiplying the scalar pullback in (S12) by the common order-v pair
of nu_f composed X_f gives the full vector displacement at a fixed
minimum width rho_vec>0, with a fixed factor. The named reference
physical chart is X_0, its f-parametrization is X_f, and the actual
perturbed embedding is

  Y(z)=X_f(z)+u(z)nu_f(X_f(z)), u=rho composed X_f.          (118)

For a normal graph over Gamma_* let Pi and h_* be the reference
tubular projection and signed normal height on the analytic source
collar. In coordinates F_f(z)=Pi_coord(Y(z)). At u=0 this is exactly
z, and h_*(X_f(z))=f(X_0(z)). The analytic maps Pi_coord,h_* have
fixed complex neighborhoods in this local analytic collar, positive
tubular Jacobian and finite analytic bounds. Outside the support
the map is the identity; no remote analytic chart is needed.

Apply the real pair composition formula to their derivatives and
write the EXACT integral difference

  F_f(z)-z=u(z) integral_0^1
     D Pi_coord(X_f(z)+t u(z)nu_f(z))nu_f(z)dt.             (119)

The analogous formula holds for h_*(Y)-f. The arguments have a
common order-v bound once |u|_(v,rho_+) is below a fixed number.
Consequently the multiplier in (119) has a common pair and a
fixed-width norm; (119) has amplitude at most C|u|_(v,rho_+).
Its derivative is C1-small after a further fixed width loss, with
constants from (13). Take delta_geom small enough that this derivative
norm is <=1/4 and its displacement is below the protected chart gap.
The inverse T_f=F_f^-1 exists on the required chart by contraction,
is identity off the supported region, and has a COMMON positive
order-v width by the scalar majorant proof (67)–(70). All component
factors are included. This proof applies to these real Gevrey maps;
it does not continue them holomorphically.

Moreover T_f-id=-(F_f-id) composed T_f. The composition rule, whose
output growth is independent of the outer amplitude, bounds this
difference by C|u|_(v,rho_+) at another fixed positive width. The
new reference height is f_new=h_*(Y) composed T_f, and exactly

  f_new-f = [h_*(Y)-f] composed T_f + f composed T_f-f.       (120)

For the second term use
f(T_f(z))-f(z)=(T_f(z)-z)·integral_0^1
                 Df(z+t(T_f(z)-z))dt.
The independent base f has a common order-v bound since it is in
the stronger order-s ball. Products and the same composition rule
therefore give, at a common rho_ref>0,

  |(f_new-f) composed X_0|_(v,rho_ref)
                          <=C_ref |u|_(v,rho_+)
                          <=C_ref C_G lambda epsilon^alpha. (121)

In (120) f denotes its X_0-coordinate function. Finite atlas overlaps
use the analytic reference transitions on the support. All functions
are unchanged off the supported region, and their flat jets supply
the zero extensions. This proves the additional chart statement in S.

The output widths (108),rho_vec,rho_ref are positive and independent
of epsilon,f and the profile. The output is of order s_+; no assertion
places it back in (S3). The candidate does not pay actual target
membership or cost, seed smallness at this same fixed design, or a
convergent sequence of changing orders and widths. It proves only
the stated uniform one-step claim at AUTHOR_UNVERIFIED status.
For a real exponent alpha<=0, the requested estimate with that
alpha follows from any positive alpha'<1/2, since epsilon<=1 and
epsilon^alpha'<=epsilon^alpha. Thus every fixed alpha<1/2 is covered.
# R2A18 result and exact status

AUTHOR_UNVERIFIED. One complete candidate at the requested moving-base
scope is assembled in S.md and P.md. There is no new fact and no gate.

The proposed theorem covers the independently specified order-s,
positive-width graph ball around ONE finite actual body, and an
independently specified order-s physical-area-zero profile ball. It
uses the actual conormal, original coefficient-one plane, full outgoing
DtN and the same entire complex collar/FF4 observation norm for all
members. Both signs and every sufficiently small prescribed epsilon
are included. The whole compensated displacement has a common positive
order-s_plus width and C lambda epsilon^alpha bound, alpha<1/2.

The new carrying calculation is P.8: actual layer kernel expansions
have uniform finite bounds from the graph ball; a FORTY-TERM finite
left parametrix has the exact remainder R^40 Lambda; physical bilinear
transposition and the complete finite Dirichlet estimates bound that
remainder's kernel. The outgoing/incoming difference is retained by
an exact identity with the same remainder. This produces the finite
symbol, radiative-kernel and separated-kernel constants required by
the repaired native91c mixed-phase calculation. It does not posit
parameter-family symbol or smoothing bounds.

P.9 gives the common finite phase list, exact area transport, full
tensor lift and all mixed quadratic terms. P.10 compares actual
order-s first-variation decay with the entire order-s_plus compensator
growth, including the global H1/2 term in the DtN estimate. P.11–P.13
pay common actual Taylor domains, the full cubic and mixed Hessian
remainders, the explicit logarithmic schedule and threshold, actual
q-zero persistence, complete connectivity and reference regraphing.
The order-gap exponent s_plus/(s_plus-s) is explicit in (114).

The local PDE portion is reproduced inside the same proof with the
R16 output-dimension correction. The actual R16 verdict is
wrong/one critical/zero gaps, finding 5f04d18d9ca763ee. The frozen
R17 candidate separately received substantive-gap independent advice
for the same printed norm-conversion issue, finding d7ff4e0892cdab39;
that is advice, not a native R17 verdict. Both histories and frozen
packets remain unchanged. Neither R16 nor R17 is a predecessor here.

Route worth continuing: YES, at whole-object review scope. The most
important new place to check is the finite input-dependence construction
P.8, including chart conversion and the exact R^40 Lambda kernel,
followed by all component factors in P.1/P.7/P.13. This is an author
assessment, not acceptance. No new independent reader was launched.

This does not put outputs back in the order-s input ball, supply a
target right inverse or same-design control budget, or construct a
convergent changing-order sequence. Actual target supply/cost, seed
smallness at that same design and an entire second zero wall remain
unpaid. There is no original CB counterpair or general uniqueness
theorem. No automatic successor is started.
# R2A18 personal source and dependency record

Worker stage11r2a; execution_backend PHAROS; 2026-10-22 UTC.
No inherited reader credit is treated as a personal source read.

TASK.md was read first and copied to ASSIGNMENT.md. The full fixed
PROBLEM.md was read; the current top execution clauses of
expert_guidance/GUIDANCE.md and its do-not-cite section were read.
The initial large guidance output was truncated, so no complete
new reading of all historical guidance is claimed. Current original-
counterexample focus, fixed k/d/unit plane/full CB/full complex FF4,
advisory six, single gate and 2D stopped were retained.

Own local notes/events and prior R16/R17 source records were recalled.
The complete R16 proof P.0–P.8 was read in bounded ranges. Its technique
was reproduced internally with the dimension repair, rather than used
as a fact. The carrying R17 two-order sections were read for technique;
R17 is not a predecessor. The frozen R16 and R17 packets were not edited.

The actual R16 native verdict was retrieved through gm_search/gm_get:
5f04d18d9ca763ee, run20261022T080054Z_4f01f5c85aea, wrong/one critical/
zero gaps. The entire report names the induced-l1 versus component-
supremum-sum error. No sibling-private verifier directory was scanned.
The R17 independent outcome d7ff4e0892cdab39 was also retrieved in full:
substantive-gap advice for its own corresponding printed formula;
no second independent PDE/mixed-phase/schedule gap found is reported
there, but that is not partial acceptance. Exact retrieved records
are preserved in sources/.

fact_search preceded proof work. Accepted fact 91c17995419db195 is the
fixed-body N37 input. Its locally saved complete native source was
read through the full statement and integrated repaired proof §§1–9,
particularly every line of §§6a–6e and §7. The later historical source
appendix/C127 body was not newly read in full. The historical author
headers in the saved native object do not override its fact-graph
status. We use its exact physical identities and finite quadratic
calculation at their stated scope; NEW parameter uniformity is proved
in P.8 and not attributed to the fixed-body fact.

Native 9c6765dbbdd8695f was retrieved for its statement, and the exact
own saved Part II extract was read in full: fixed physical load/full
weak inverse, finite collar estimate, correct scalar normal factor,
C6-to-C1 conormal continuity and complete ambient isotopy. Its
genericity/rank proof is not used. Native 710f3a7e2925744b was retrieved
for its actual finite-body statement; only the fixed lawful example
and transverse zero on the unchanged analytic patch are used. Its
long transmission proof was not newly read in full. The Green/FF4
sign convention of edce6d1507222d53 is carried in the reproduced local
proof and the exact native9c kernel extracts from the preceding round;
no new complete reading of edce is claimed.

One arXiv-theorem search asked for finite-seminorm uniform composition
remainders. It returned 2301.06482 Theorem 2.12, 1806.01113 Theorem 4.7,
and 1708.01055 Lemma 2.4. None is used: none was needed after reading
the exact primary calculus sources. These search hits are not source
credit or a purported parameter-dependent boundary theorem.

Two exact primary sources were fetched once into this worker's
downloads/r18-calculus and each extracted once:

1. Gerd Grubb, Distributions and Operators, author Chapter 7,
   paper_id Grubb-dist7n,
   https://web.math.ku.dk/~grubb/dist7n.pdf.
   Read definitions/conventions and the full statements/proofs of
   Theorem 7.5, Theorem 7.13(1),(3), Theorem 7.18 and Corollary 7.19,
   printed pp.169–171,178–181,184–187. The paper's plus-i derivative
   shorthand in the composition theorem is converted to our D=-i
   convention. P.8 writes the needed finite Fourier remainder bound
   and finite geometric-series construction; its infinite asymptotic
   sum is not invoked for parameter uniformity.
2. Michael Taylor, The Dirichlet-to-Neumann Map and Fractal Variants,
   current 112-page author PDF, paper_id Taylor-dton,
   https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf.
   Read §2.2, (2.2.1)–(2.2.14), printed pp.12–13. This is a bounded
   interior Laplace convention. P.8 expands the actual positive
   Helmholtz kernel and retains the exterior radiation and correct
   negative principal symbol; no interior-self-adjoint DtN is imported.

Prior technique attribution for the internal local recursion:
M. K. Venkatesha Murthy, A remark on the regularity at the boundary
for solutions of elliptic equations, Annali SNS Pisa, series 3,
15(4) (1961), 355–370, paper_id ASNSP_1961_3_15_4_355_0,
https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/.
The original printed pp.356–370 were personally viewed in R16 and
the full cached recursion was reread in the present local proof.
No new Murthy download, extraction or page-image reading is claimed.
No arXiv identifier is invented for any of these classical sources.

Skills used: query-memory; obtain-immediate-conclusions for the finite
constant reduction; direct-proving for the complete moving-family
construction; search-math-results for exact finite calculus support;
construct-counterexamples for the norm and remainder stress checks.
No helpers, native gate, mathematical computation, external message,
upload, model/account/Goal change or automatic successor occurred.
# R2A18 self-audit — author assessment only

This is not verification or independent-reader advice. The whole
candidate remains AUTHOR_UNVERIFIED. No fact_submit is authorized.

1. Independent quantifiers: D_*, supports, collars and complete
   inverse are fixed first; the input ball is a full supported
   Gevrey-s norm ball; target profiles form a separate norm ball.
   Delta is shrunk by fixed geometry/PDE conditions, not by successful
   output membership. Mu_0 rhat/mu_f is the exact density transport.

2. The inherited norm issue was tested explicitly. For
   v(x)=((1+x)/2,(1-x)/2), the induced-l1 pair (1,1) does NOT give
   the component-summed bound (1-r)^-1: the actual norm is 2+r.
   The repaired m/(1-r) bound holds. P.1 retains that m, P.7 uses
   C_Z=8A_Z and 4m_i A_i, the real q-pair includes two components,
   and reference vector/matrix conversions retain their component
   counts. Z_0 is explicitly an l1 bound. The original R16/R17 texts
   are frozen; their wrong/advice records are not erased.

3. Central calculus: P.8 exposes the exact finite symbol/kernel list.
   The independent ball bounds each requested finite geometry
   derivative. Its finite principal-parametrix polynomial is exact,
   E_40 S=I-R^40. R^40 Lambda is retained by physical transposition
   and the complete finite T_j estimates. A weak or C6 neighborhood
   alone would not supply every high input G_j; the independent
   Gevrey bound does. No arbitrary asymptotic sum is claimed uniform.

4. Radiative remainder: replacing Lambda by its real principal symbol
   would omit a physical term. Formula (88) instead retains the full
   outgoing/incoming difference, including both R^40 Lambda terms.
   C12 is a finite uniform kernel bound, not a claim of uniform
   analyticity or Gevrey regularity of an arbitrary smooth kernel.
   Full first-variation Gevrey decay uses the actual local PDE kernel
   estimate, not the finite C12 estimate.

5. Moving charts: the source coordinate is actual q_f, with uniform
   inverse and physical metric/density. Formula (80) pays finite
   symbol conversion; (17) pays Gevrey composition. The proof keeps
   real source variables and complex observer variables distinct.
   No holomorphic continuation of a nonanalytic source graph is used.

6. Finite profiles: squared partitions, tensor coefficients and
   positive square roots have fixed margins. One finite covector
   list is chosen for all f/profiles. Every doubled and signed mixed
   phase is controlled. The compensator is formed from the TOTAL h,
   so all its cross terms remain. The sign and factors 1/2,1/2 give
   +i/4 or -i/4 relative to the same U_f, not a difference of outputs.

7. Strong norm and complete physics: both suprema of X use their
   entire prescribed compacts and observer enlargements. All actual
   source areas, full original plane load, complete outgoing inverse,
   distant wall and resonant constants remain. All three CB
   connectedness requirements follow from the actual ambient map.
   Q-zero persistence uses actual C6-to-C1 conormal continuity.

8. Full nonlinear domain: P.11 obtains a common C1 analytic radius
   from the full weak inverse. It includes both mixed Hessian terms
   and the cubic remainder. No frequency-dependent Taylor constant
   is assumed. The global H1/2 term is included in the Gevrey DtN
   estimate for the entire high-frequency trace.

9. Order gap and reference output: N=ceil((A log(1/epsilon))^s)
   applies to every small epsilon. N^(1/s_plus)=O(L^(s/s_plus))
   is sublinear in L; formula (114) displays the worsening gap
   exponent. The scalar displacement is pulled to X_f; its actual
   vector and regraph over X_0 use fixed further widths. Regraphing
   uses the exact integral difference and inverse majorant, so a
   uniform bound is not substituted for the required small difference.
   Required Gevrey smallness is imposed directly in (117), not
   inferred from C6 smallness. No same-order self-map is claimed.

10. What needs whole review: the new finite parametrix/coordinate
    conversion bounds, the complete remainder kernel estimate and
    all propagated component factors are the carrying new steps.
    Self-audit found no further gap, which is not a correctness verdict.
    No actual-target inverse/cost, seed smallness comparison, iteration,
    second zero wall or original equal-FF4 pair is concluded.
