started_at_utc: 2026-10-22T10:16:30.060547+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

2026-10-22T10:16:35.204791Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
2026-10-22T10:16:35.234018Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1631c-d0a2-7663-9ef7-ab946fceef4c
--------
user
Run_id: 20261022T101630Z_b318ea0a53a6. Statement: # R2A18 — uniform prescribed response on an independent Gevrey ball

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts and papers, and write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'pwd && rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md .agents .. /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md
../materials/history-preservation-20261021/archive/AGENTS.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/materials/research_archive/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../subagents/sub61/review_binding/r2a16_revised_whole_20261022/context/GUIDANCE.md
../subagents/sub61/review_binding/r2a17_whole_order_loss_20261022/context/GUIDANCE.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../materials/pharos_reference/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/research_archive/AGENTS.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md

exec
/bin/bash -lc "cat ../expert_guidance/GUIDANCE.md && sed -n '1,210p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 新有界适用性筛查：固定原六旋钮能否直接使用已验前向输入

mainGMcd6429c012193d40。R35已验S7在选retunedbranch之前给独立(f,s)product估计；提出新HYPOTHESIS：在s=0固定原u_h，允许归一实Schur随f变化，完整Gram耗散能否仍给同Y C3，从而与N37/N46的UNRETUNEDmap对齐？目前非推论、非新fact。sub62只读新接受证明的完整承重部分，找精确可迁移接口或首未付估计，不构造证明、不代R36的carrier/common-drift计算。R36有价值在途保护，N47目标域及R19源余量不重复。此依据新已验product输入的独立screen使实际六份恢复；不是为问答/凑数重复任务。当前进展等级untested；若无真实新接口即结束。原10:15:31macro/control与止损保持。

---

# 当前：R35完整同步调谐预算已接受；实际目标的域／映射接口仍未闭合

09:45原控制在自然工具边界收束。人类原题反例、高强度动态约六、单gate、原模型账号、二维停止均不变；状态问答不改变策略。新完整事实edd0edcc980e8fcc（R35，run094059，correct0critical0gaps）与0344暴露seed均保留准确范围。main完整自然095309报告、native S、terminal及whole意见已读，fresh整个S/P只单末LF差异绑定；不继承作者/助手全部P阅读。

**前向预算子路线：substantial progress。** R35在一冻结be009设计、远离全部嘴/管/腔/调谐支撑的暴露片上，给h-independent C2形变球，真实六调谐增量和前三导数O(t_h²)，完整原O_eta/FF4的C3和cubic余项，gapδ/2。精确两侧Schur配对两个局部O(t_h)因子，完整complement/原p/Gram/receiver都保留。它真正去掉该局部通道的通用指数前向损失；不付targetinverse、retuned signedphase、跨design费用、zero persistence或第二整壁。

**实际目标子路线：modest but real作者认识，原fullY任务bounded failure。** N46完整093304报告main全读。294985fb2b6600fd以完整三列与原load建立UNRETUNED singularlimit的endpointadjoint、H1/2迹annihilator，并内部证明实际canonical scalarcorrectedtarget满足该迹相容；非零极限目标有fixeddesign/h-independent平滑控制选择。零目标分支只有absolute o(1)。但R2B33真实延拓只到小collar，原seedY向内δ/4，不能免费升级；auxiliary pointsource只否定genericupgrade，非实际pair。旧fullY消费者在这个接口停止，未宣布actualcontinuationfalse。

明确选择N47的辅助范数：在ACTUALtarget有延拓的区域内先固定一个正complex工作collar和更内观察面，保完整FF4，要求内部支付目标延拓/相容/控制/强域传递。这是新有界consumer，不是N46原Y成功或改变PROBLEM；若仍只条件性延拓便结束，不自动第三次缩norm。retuned与unretunedmap尚不能混用，R36独立承担完整actualretuned phase响应。跨设计的实际atomic source/phase/chart余量由R19承担，不能用正Gram或连续q_W替代。

R18整篇独立意见main全读：完整movingbase/profile球上全小指定epsilon物理响应，内部finitecalculus/R40Lambda及norm修正未见实质gap，仍AUTHOR1d0f5a6336c952f0。R16整修0bb5939a0c9f7a2b也获whole无gap ADVICE，main全卡读；旧R16wrong与R17gap不变。A48承担完整R18首次门禁，区别R16孤立修补、无重复gate；不另审R16以堆模块。Gevrey子路线目前modest but real作者推进，outputorder/width/reset价格和actualnexttarget没有闭合。

当前分配：N47实际目标workingcollar；R36同步调谐signedphase；R19atomic source跨设计余量；A48整个movingGevrey首次门禁；sub62整个N46正面及failure独立读；sub63为原18:15宏审独立比较四个映射的同设计相容和具体止损（非新证明）。sub61完整R16阅读已结束。任务先完整报告/卡读后单独native启动，不恢复旧数学，不把dispatch计进展。

原题终点仍lack of progress：尚无同一actualfulltarget的可支付实内外修正或精确收敛pair；新前向预算值得使用但不使缺口成为例行估计。原N/X与known-side、C043/C137及全部Rethlas信用保持，人类focus停放而非数学死亡。C093–095的真实双壁逆、原plane有限远照射和jointdegree/实际二次残差律为正面基线；当前尚未付CB里的对应闭合。

旧球目标、弱插值/三球费用拼接、高阶直接selfmap、fixedouter bounded-supportinverse及N46旧Y升级均保留明确止损。下一原control及macro同为10:15:31UTC（香港18:15:31），不重置。决定证据是同一实际映射与target/domain/cost相接，或证明当前具体组合失败；候选/新派工/待门禁都不是收敛证书。准确活进程仅见STATE。

10:05自然返回补充：sub62整个N46阅读main全文吸收，whole无实质gap仅ADVICE；TRACE正面与原Y失败均保留，未新gate。当前实际五份，sub62不计live。约六为动态建议；在N47/R36完整交付前不派重复证明或第二份同对象阅读来补整数。sub63独立宏审意见与四个workers继续。

---

# 09:28人类状态与路线评估：不改策略

用户逐字：“看看最新进展，我们在正轨上吗？”已append-only登记INSTRUCTIONS。按实际接受、作者候选、拒绝和完整返回回答human_report/ON_TRACK_PROGRESS_20261022_1728.md；方向合理与已有收敛证书严格分开。本次不是新战略／预算／截止／proof派工／上传或重复审核授权。既有自主高强度三维反例、动态约六、单gate、模型账号／原题、二维停止以及09:45:31control/10:15:31macro原锚保持。原C093–095信用和具体失败止损继续。

---

# 当前：暴露同体种子已接受，真实目标与同步调谐消费者接续

09:15控制／事件综合。人类原题反例、高强度动态约六、单gate、原模型账号及二维停止均不变；本次状态问答不新增方向。完整暴露seed0344a2af43a272ae已原生correct0critical0gaps，实际run084200，main完整S/terminal/N45自然085411报告读，完整S/P与提交仅单末LF差异绑定。原34关键条目全部继承，新第35项；A36closure、N37fixedbody/profile、be009buriedseed及全部Rethlas正面信用保持。不存在第二整壁或原题pair。

新事实解决的是同一实际合法有限体上强小残差与EXPOSED横截qzero/相位annulus同时存在；先选有限设计再取同一小positiveh，λ/r/路线常数依赖design。源beta条件与曲壁全核、真实同根trace传递已付，不是选自由入射；没有jointdesign残差/成本率。fixeddesign源输入为substantial progress，原题终点仍lack of progress，不能按新增节点判断近乎完成。

R35完整AUTHOR3b40def940d3f9b1及085715自然报告已main全读：一冻结设计/分离普通暴露支撑的h-independent C2球，真实六调谐差和3导数O(t_h²)、完整sameY C3及cubic余项，gapδ/2；全Schur/完整complement/源/receiver自洽保留。其作者级新机制是两次传输相抵消完整resonant放大，modest but real候选推进，不是targetinverse。sub61整篇独立读，未gate。
R18完整AUTHOR1d0f5a6336c952f0及085843自然报告已main全读：独立movingGevrey-s base/profile球上所有小指定epsilon的完整双向响应、common s_plus正宽与geometry；实际有限参数calculus/R40Lambda及全部范数修正内部支付的声称。modest but real作者候选，sub62 whole读；无accepteduniform、更无output回原inputorder。R16实际wrong1critical/0gaps和R17wholegap保持，不能摘未批评部分为真。

sub63强target卡全文吸收：整个内域对接和M<=CB e在AUTHOR范围有用，不再借旧弱迹插值否定；incoming/Gevrey价格支路依赖已拒绝R16，GM99b80d0cead15814明确纠正，B_G<=C_(m,h,kappa)e仍是条件证书。sub61升阶卡全文吸收：同域范数reset有真实factorial-sup价格，须分付physicalordergap与resetgap；实际epsilon=theta*B、完整混合/新目标/正域/累计几何未付，不是Newton或globalimpossibility。

实际新分工的数学理由：N46在新accepted exposed输入上核fixeddesign h-limit ACTUAL scalarcorrectedtarget的全反馈相容和uniformselectionprice，不再普通dense；R2B36直接核ACTUAL retuned map的完整signedphase/finitecolumns，不能把R35便宜budget装在N37unretuned方向上。sub61读R35全包、sub62读R18全包；sub63新筛查跨精度design的beta/phasegradient/chartreserve，区别N46 fixedm。A44修复任务的round45遇真实modelcapacity中断、无新自然报告；原生SAME TASK继续round46，非新派工/报告门禁绕过，不更换modelaccount。r2a18自然完成后由whole阅读承接，不重跑旧数学。新派工untested，不计进展；无新gate。

首独立缺口仍为同一actualtarget的有费用真实inner+outer控制，含相位/零点可除性/源反馈。其后是同design残差与controlwidth/geometry/fullTaylor共同可行，再是下一ACTUAL强目标和收敛全壁。旧球目标、弱插值传播拼接、高CS selfmap、fixedouter bounded supportinverse具体止损保持；一般N/X独立源限制按人类focus停放而非数学死亡，返回需新独立source，不重演旧模块。

下一原control09:45:31UTC，macro10:15:31UTC；完整返回/承重失败提前比较。原12:00和14:15止损已执行，不因作者候选重置。准确liveness见STATE，不以路线分工代活进程。以下旧pending/分工均历史，被本节覆盖。

---

# 08:45控制完成

全路线及实际六研究复核完成，任务保留且明确边界；唯一wholeexposedseed run084200在途，未接受。R16wrong/R17wholegap保持。下一原control09:15:31UTC、macro10:15:31UTC；关键完整返回提前处理。控制记录control/launch-20261021/CONTROL_BEAT_0845.md。

---

# 08:43完整阅读返回：R17的定量证书仍有具体缺口

sub61整个R17意见main全文读：WHOLE_OBJECT_SUBSTANTIVE_GAP_ADVICE_ONLY，原P1.4同样漏输出分量因子；扩大常数一句没有明示修好所印pair规则。没有native R17 verdict，也不反驳定性存在，不能把其余片段当通过。旧07019/意见冻结；不另派重复fixedbody修补，A45完整R16修复与R2A18自身完整movingbase证明各须付真实范数。GMd7ff4e0892cdab39记录准确结论。

sub61自然释放后新有界架构任务只核Gevrey增阶能否支付固定正宽重置及其真实代价，区别旧乘性宽度塌缩；不得免费令epsilon小于实际目标/控制成本，不证明抽象迭代。r2a18物理PDE、r2b35特定retunedforward、sub63实际target供应不重复。n45唯一wholeexposedseed gate保护，模型账号/二维停止/原08:45控制和10:15宏审不变。这个新计划未测试，不能算数学进展。

---

# 08:34自然交接：两个完整正面候选与定量修复

N44完整082446自然报告已main全文读，R16 wrong/1critical/0gaps终态全部绑定；无接受片段。R2B34完整S及sub62整个独立意见已main读，无实质缺口仅advice。唯一下一gate由n45承担整个原4dff1543e6c01f2d exposedseed，不重复be009，不缩小结论。a44任务完整修复R16范数和全部运输预算；其首执行round44因模型capacity在数学工作前退出，原生同模型自动恢复为实际round45，TASK未改，无旧数学重演或私有修改。只在新round确认后请求自然报告边界停止。原N41修订f8f418c363835203暂存待后续完整判断，不挤占当前正面物理输入的唯一gate。

当前有用六份为stage11a round45(R16整稿修复)、stage11n round45(整个exposedseed唯一gate)、r2a18(movingbase全响应)、r2b35(局部同步调谐全非线性预算)、sub61(整个R17独立读)、sub63(实际强target供应接口)。sub62已完成不计live。全部报告先读、新TASK单assign/cmp/start；没有为状态问答额外gate，门禁依据是完整新承重候选及全独立阅读。

R17固定base全小epsilon是作者级modest but real单步进展，未native；R16的critical转换错误在后继内证中须单独排查。A42整篇无gap意见仍非fact，其普通暴露q只有统一上界/有限极限，不是处处非零。R2B34同体exposedzero虽有全阅读支持仍非fact，没有廉价控制或第二整壁。首独立缺口仍是同一actualtarget的有费用实内外控制，再是共同误差/几何/余项预算和收敛终点。原题lack of progress不因模块/角色数量改变，原历史信用不减。

08:15控制已完成，下一08:45:31UTC、macro10:15:31UTC及所有原止损保持；2D停止。精确进程和gate阶段只看STATE。

---

# 当前08:15控制与R16实际拒绝（08:24更新）

R16 whole run20261022T080054Z_4f01f5c85aea已WRONG/1critical/0gaps，main完整terminal已读，N44正在自然绑定/报告。P(14)从induced ell1 tensor pair到分量范数求和漏输出维数，反例v=((1+x)/2,(1-x)/2)有pair(1,1)而norm2+r；后续C_Z/transport预算未获支持。原no-gap意见不能覆盖原生拒绝，不否定定性Gevrey，不影响A36/N37/be009。准确公开note R2A16_ACTUAL_NATIVE_REJECTION_0821.md和GMd2220f57a869c98a；所有后继仍须在自身完整证明中支付实际范数，修复建议非接受。旧packet/意见不改写，无重复gate。

R17完整作者07019ccdd80a48a8及081122报告main全读：固定实际body/解析保护片、独立Gevrey-s profile球、s<s_plus，对EVERY sufficientlysmall epsilon以N约log(1/epsilon)^s、t=sqrt(epsilon N)实现全X指定双向响应，完整形变Gevrey-s_plus正宽范数<=C lambda epsilon^alpha(alpha<1/2)。新完整补偿及ordergap预算为AUTHOR modest but real单步推进，未native；不是movingbase/可迭代/费用已付。sub61 whole独立读，须核上述范数转换是否在其独立内证中出现，不能预判全稿错或对。新r2a18独立movingGevrey输入球的统一指定幅度完整物理步骤，必须付全radiative/calculus remainder，不把固定N37或R16候选直接当uniform。

A42 whole独立意见main全文已读，无实质gap仅advice。order-one q是有限极限/上界，不是逐点非零下界；所有原fixedsupport/fixedouter/paidretuning限定保留。R2B34暴露seed完整候选仍sub62 whole读；r2b35全局部同步调谐非线性budget新probe继续，sub63 actualstrongtarget供应接口继续。原N/X/强解析/原源预算及R019双壁inverse/同plane照射/jointdegree信用保留，人类反例focus不变。

全局：原题整壁仍lack of progress；R17单步与R2B34源输入最多作者modest but real，不能用更多模块替代actualtarget可达/成本和收敛。旧失败组合及固定外目标支撑方案止损保持，R16定量错误须完整修补而非假装局部regularity已accepted。当前n44/r2a18/r2b35/sub61/sub62/sub63；实际父模型进程见STATE。下一原control08:45:31UTC，macro10:15:31UTC，关键返回提前消费；模型账号/Goal/2D停止不变。

---

# 08:13自然返回状态覆盖

方向不变。A43完整N41依赖修补和R2B34同体暴露零点seed均AUTHOR自然完成；旧N41wrong保持，未新gate。当前n44唯一whole R16 gate、r2a17两阶物理步骤、r2b35新局部同步调谐非线性费用、sub61 wholeA42、sub62 wholeR2B34、sub63强target/Gevrey供应接口。torus延拓来源没有实际不可去性证书，已结束而非证明成功。原题/模型账号/单gate/二维停止保持。下一08:15:31控制、macro10:15:31；准确范围ROUTES顶，运行只看STATE。

---

# 当前状态问答与07:45控制（方向不变）

用户逐字：“看看最新进展，暴露材料壁的真实响应和误差与控制成本的比较有没有突破？整张零边界的精确闭合现在主要卡在哪里？”已追加INSTRUCTIONS，是状态问答，不改配置或数学目标。回答在human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md。原高强度、严格三维原题反例、动态约六、模型账号/单gate/止损继续；二维停止。

当前覆盖旧pending：N41完整gate已wrong/0critical/3gaps，无成本fact，seed be009保持；A42全作者返回只排固定外目标的局部有界支撑消费者，realouter+inner联合条件未解。R2A16全作者/whole独立无gap已完成但未native，n44整个必要gate与r2a17新物理步骤分开；a43完整N41依赖修补无gate，r2b34同体exposedzero、sub61整读A42、sub63实际torus延拓源核查。逐壁卡消除多余共同h²限制但不消除真实逆费用；jointdesign源筛查无可用共同率已结束。以上全是既有自主研究的自然接续，不因状态报告添证明/审核。

原12:00、14:15及后续具体组合止损已执行。下一原control08:15:31UTC、macro10:15:31UTC，关键返回先判。旧分工和pending文字仅历史；当前准确ROUTES顶与STATE。

---

# 当前状态与07:08人类问答（不改方向）

用户逐字：“看看高强度攻坚后的最新进展，同体环面种子的审核结果出来了吗？整张零边界闭合有没有实质突破？”已append-only登记，是状态问答；不为问答另开proof/gate/upload。当前已授权高强度原题反例、动态约六、原模型账号/单gate/2D停止继续。

07:15控制以新seed accepted be009316fe50f7a8为准，旧AUTHOR状态只作冻结历史。N41完整独立读后n43唯一gate，N42实际phase未判已结束；r2b33相对scalar作者whole no-gap不当接受/收缩。a42普通暴露壁响应、r2b34一已有行同体暴露zero、r2a16 movingGevrey与sub62逐壁安全预算/sub63联合design源筛查实际接续，完整任务边界见ROUTES顶及STATE。已有6角色中的自然返回及时替换，不凑同义任务。

原组合止损已触发并执行，不等于放弃原题：小残差+方向响应+closure不能自动得到exactpair。下一原control07:45:31UTC、macro10:15:31UTC；有实质返回提前比较。状态报告human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md。
---

# 最新明确执行：高强度终点攻坚，保留六个实际在途份额

2026-10-22 06:36UTC记录，用户逐字：“我建议现在进入高强度攻坚。”完整materials/high-intensity-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已读，原话和执行转达append-only登记INSTRUCTIONS。立即在已授权三维原题反例campaign中执行；动态约六actual workers/helpers、main自主机制/派工、及时消费返回并补有用不同后继。不是改原题、增角色预算或放宽终点，不新增模型账号/费用预算，不恢复二维。

当下已运行a41全samebodyseed必要gate前置、n42同设计加入完整实外壁后实际相位余项（n41已自然交完整成本障碍并停止受限消费者）、r2b33近零scalar费用、sub61 L2adjointselection、sub62局部Gevrey PDE支持、sub63孔口cell量化来源。保留全部有价值在途与唯一冻结gate，不为此回执另开角色/审核/上传。现有tasks含精确来源、已付部分、真正缺口、兄弟边界及失败停止条件。main综合优先级为同一设计seed→实际response→同尺度费用→完整实零壁，不能靠更多条件模块宣称前进。

A36accepted3079与N37修订accepted91c17995419db195已main原生确认；后者仅固定body/profile的完整双向物理归一响应，原拒绝和成本发散保留，不自动给endpoint。samebodyseed仍AUTHOR、独立整读无gap并非接受。Rethlas原审正面/失败/实际阅读范围准确继承，禁止重复研究或整库重证。

下一既有控制06:45:31UTC（香港14:45:31），下一宏审10:15:31UTC（18:15:31）；完整返回/关键失败先到先判。高强度不顺延失败设计：若实际残差/safe尺度、全余项或独立PDE/选择输入仍无新证，停该具体拼接，不堆腔/口/模态或换名延长。原Goalactive，二维停止。实际回执human_report/HIGH_INTENSITY_ACK_20261022.md，旧并发/方向被后续命令覆盖的历史仅沿革。

06:50实际后继覆盖：n41自然交actualtail指数必要费用候选，n42已新TASK生效。三个helper自然返回全main读后，使用新Murthyprimary启r2a16完整movinglocalGevreyinput；sub61实际exposedphase入口迁移、sub63 N41wholecost独立读，sub62结束不重启。a41/r2b33在途保护，四工人＋两helper。下一control07:15:31、macro10:15:31UTC，均原锚。

---

# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

06:15:31UTC宏审当前决定：A36已验；N37原gate wrong/P5，完整同S修订cb022965b16d67ac经whole独立读后由a40作唯一在途gate，未当接受。r2b32同体torus小残差＋actual q零点作者候选a57548fcb044f7fd在sub63 whole读；n41直接核同体环带共振响应与真实残差。N40 adaptive/retained three-ball product费用仍不够，旧弱误差插值＋传播组合停放；R2A14直接高CS selfmap停放。R2A15已自然返回，fixed球片正面保留但moving-base Gevrey M1缺。后继r2b33只探actual nearseed相对scalar价格；sub61核L2 adjoint-range选择，sub62定向primary Gevrey boundary输入。未试成不能计进展，具体native启动以STATE为准。原题pair未得。下一control06:45:31UTC、macro10:15:31UTC，原12:00与06:15止损已执行，不重置；自然返回先判。用户13:29仅状态询问，报告更新不另增gate/上传。

06:32终态覆盖：N37修订已整包接受91c17995419db195，a40自然完成；固定body/profile/序列范围及实际归一几何cost发散保留，不当uniform。a41同体seed整包必要gate准备，sub63完成seedwhole no-gap advice后转精确cell误差率来源；sixactual任务见STATE。旧N37拒绝不改写，C127历史信用不减。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。
---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.

## proof
# Complete proof candidate: generic original-wall X exclusion

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. No native verification is authorized in this round.
The final statement is S.md. Every auxiliary step below belongs to this
single proof; no unverified auxiliary result is used as a predecessor.

The three direct native inputs, freshly retrieved, are:

1. **2c98210dc59fde04, part 1.** For the actual coefficient-one plane
   response on a smooth complete wall with connected exterior, the
   complex tangential Taylor jet of its conormal is nonzero to finite
   order at every wall point. In fact the accepted statement is stronger,
   but only this consequence is used here.
2. **edce6d1507222d53, part 1.** Complete smooth outgoing Dirichlet
   fields satisfy the FF4 skew Green pairing with coefficient
   \(ik/(8\pi^2)\), with the normal pointing from material into fluid.
   The actual solutions are smooth up to the wall. This input is used
   in the radiation identity, at its one-obstacle scope.
3. **e069ec44db95bf21, parts 1–3.** For two different original legal
   CB obstacles with equal complete FF4 data for this same plane,
   exactly strict nesting or a nonempty finite union of exposed smooth
   intersection circles occurs. Every such circle lies in both actual
   conormal zero sets. The final part of this proof checks the full
   original-pair hypotheses without restricting the competitor.

## I. Entire original-wall rank argument, internally incorporated

The next statement and proof are the complete stage11n round22 source,
copied byte for byte. They are mathematically internal to this proof;
GM 592ef5583cc08207 is an attribution and source locator, not a fact.
The source's own candidate-status and limited-scope paragraphs are
preserved verbatim as part of that historical module. They describe the
rank proposition alone. The generic theorem is proved in Parts II–IV
after the explicit end marker.

The source statement SHA256 is
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1.
The source proof SHA256 is
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
The complete source and its cited primary passages have been read in
this round. Part II strengthens the source's fixed-smooth-family
regularity to the finite-norm continuity needed for actual shape
openness; it also writes all difference and derivative remainders.

BEGIN VERBATIM N22 RANK STATEMENT

# Original-wall conormal shape evaluation has real rank two

execution_backend: PHAROS. Author: stage11n, continuation round22.
Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
This is a complete candidate proposition, not an accepted fact.

Fix \(k>0\) and \(d\in\mathbb S^2\), and set
\(p(x)=\exp(ikd\cdot x)\), with coefficient exactly one. Let
\(D\subset\mathbb R^3\) be a nonempty bounded open set whose material is
path connected, whose complete boundary \(\Gamma=\partial D\) is compact,
connected, smoothly embedded, one-sided and \(C^\infty\), and whose complete
exterior \(G=\mathbb R^3\setminus\overline D\) is connected. These are the
original legal CB hypotheses. Let \(\nu\) point from the material into \(G\).
Let \(U=p+s\) be the actual sound-soft solution on all of \(G\), with zero
trace on all of \(\Gamma\), and with \(s\) outgoing. Put
\(q=\partial_\nu U\), taking its actual fluid-side trace.

For any outgoing field \(v\), its far field \(F_v\) uses FF4:
\[
v(r\omega)=\frac{e^{ikr}}{4\pi r}F_v(\omega)+O(r^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Sphere and wall integrals use their ordinary induced area measures.

For smooth complex boundary data \(f\), let \(\mathcal P_Df\) be the full
outgoing Dirichlet solution on \(G\), and define the scalar operator
\(\Lambda_Df=\partial_\nu\mathcal P_Df\). Fix a point \(y_0\in\Gamma\)
with \(q(y_0)=0\).

For real \(h\in C^\infty(\Gamma)\), let \(\Phi_t\) be any smooth compactly

exec
/bin/bash -lc "sed -n '1,220p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.

exec
/bin/bash -lc "sed -n '1,190p' ../fact_graph/facts/edce6d1507222d53.md && sed -n '1,220p' ../fact_graph/facts/91c17995419db195.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
---
fact_id: 91c17995419db195
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [710f3a7e2925744b, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Grubb-dist7n", "authors": ["Gerd Grubb"], "title": "Distributions and Operators, Chapter 7: Pseudodifferential operators on open sets", "arxiv": null, "year": 2009, "cited_for": "Theorem 7.5; Theorem 7.13(1),(3); Theorem 7.18(1); Corollary 7.19(1): compactly localized Sobolev mapping, classical (1,0) composition with order remainder, and elliptic parametrices. Proofs read. Actual global surface and finite-family derivative bounds supplied in P sections 6a-6d.", "paper_id": "Grubb-dist7n", "url": "https://web.math.ku.dk/~grubb/dist7n.pdf", "version_sha256": "f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8"}, {"key": "Taylor-dton", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "arxiv": null, "cited_for": "Section 2.2, equations (2.2.1)-(2.2.9), printed pp.12-13: smooth Laplace layers and local DtN construction. The distinct exterior normal, fundamental-solution sign, Helmholtz correction, resonant single layer, and smoothing global exterior term are derived in P section 6b.", "paper_id": "Taylor-dton", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf", "version": "112-page current author PDF retrieved 2026-10-22; URL path is not a revision date", "version_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144"}, {"key": "Taylor-psidolect", "authors": ["Michael Taylor"], "title": "Short Course on Pseudodifferential Operators", "arxiv": null, "cited_for": "Chapter I section 8 equations (8.1)-(8.2), smooth coordinate and cotangent principal-symbol invariance; section 1 equations (1.21)-(1.24), off-diagonal smoothness. Supplementary composition/parametrix discussion read, with numbered carrying inputs from Grubb.", "paper_id": "Taylor-psidolect", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf", "version": "Current author download exactly matches shared project copy named 20220620", "version_sha256": "2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475"}, {"key": "local-C127-candidate002", "authors": ["Rethlas project, continuation_127 / CB_NEXT_05 / topology_T032"], "title": "Complete compensated response of one actual sound-soft wall", "year": 2026, "cited_for": "Original candidate002 PROOF sections 1-3 and 7-9: fixed actual original-plane forward inverse, complete X observation and Taylor ball, exact compensation, nonlinear costs, exact-image and moving-observer scope. The response strategy is historical. For this N37 use the new integrated P sections 6a-6e and 7 supply all former section 4/dependency item 4 calculus and uniform remainder appeals and section 5 full-observer transfer. The original generic-phase theorem is not separately asserted or promoted.", "commit": "821773b2f62ab669a6ceef19759acc3b1618e1f9", "proof_git_blob": "18f326cfaa658d1f9a440cbe4699fc4ec1fae317", "proof_path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/PROOF.md", "proof_sha256": "d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074", "repository": "materials/rethlas-history-20261021/repository.git", "review_scope": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/REVIEW_COVERAGE.md at the same commit; candidate002 separately bound R1/R2 addenda, service NOT_SUBMITTED, NOT_FORMALIZED. No original review accepts N37's new claims.", "source_type": "Unpublished historical mathematical manuscript, exact original source appended", "statement_git_blob": "ae1c02d21f836ab620811dbd27de411315c11718", "statement_path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/STATEMENT.md", "statement_sha256": "a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7"}]
---

## statement
# Annular phase-vortex control by one actual compensated wall

Worker stage11n, round N37. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED; no native gate is assigned or invoked.
The statement below is one complete candidate, not an accepted fact.

Fix arbitrary k>0 and d in S² before choosing geometry, and keep
p(x)=exp(ik d·x) with coefficient exactly one. A legal CB material D is a
nonempty bounded path-connected open subset of R³ whose entire boundary
Γ is compact, connected, C∞, embedded and one-sided, and whose own
exterior G=R³\closure(D) is connected. Its actual sound-soft total field
U_D=p+s_D has zero trace on all Γ, solves (Δ+k²)U_D=0 throughout G, and
has outgoing s_D. Write q=∂νU_D, with ν directed from material into G,
and H=div_Γν. All surface metrics, gradients, tensors and integrals below
are for the actual induced metric and area dS on Γ.

Let E_D denote the complete outgoing exterior Dirichlet solution map,
Λ_D its material-normal derivative, and T_D its FF4 map:
E_D[z](Rω)=exp(ikR)T_D[z](ω)/(4πR)+O(R^(-2)). These operators are on the
entire actual wall and own exterior. No angular or wall-mode truncation
is used. Let x* be an actual transverse zero of q: q(x*)=0 and the real
differential of (Re q,Im q):Γ→R² has rank two at x*. Such a fixed actual
body and zero exist for every preassigned k,d by accepted
fact_id 710f3a7e2925744b, part B/E. No free density is substituted for q.

Choose a small wall disk on which z=q=u+iv is a smooth coordinate,
mapping onto a Euclidean disk |z|<R*. Set R=|z| and θ=arg z on the
punctured disk, with θ interpreted periodically. Fix numbers
0<a<a0<a1<b1<b0<b<R*. Define the open annulus A={a<R<b}, the open
intermediate annulus A0={a0<R<b0}, and the closed annulus
A1={a1≤R≤b1}. Their preimages in Γ are intended throughout. In
particular q and J=Im(conj(q)∇_Γq) are nonzero on closure(A).

Define the real Fréchet space

    R_A={r∈C∞(Γ;R): supp r⊂A1, ∫Γ r dS=0},

with the C^m seminorms given by suprema of covariant derivatives through
order m. The integral condition is part of the allowed class. Tensor
positivity below means nonnegative self-adjointness for the induced
metric. For vectors v,w, (v⊗w)ξ=v(w·ξ).

Fix also any legal CB observer B with closure(D) compactly contained in
B and connected shell B\closure(D). It is held fixed. Choose a compact
real collar K of the entire ∂B in G, an outward offset Γ' of Γ lying
strictly inside B, and η>0 small enough that
dist(K,Γ')>2η and K_η^C={x+iy:x∈K, |y|≤η} has a complex neighborhood disjoint from the
source singularities on Γ'. Choose σ>0 and put
Q_σ={ζ∈C³:ζ·ζ=1, |Im ζ|≤σ}, using the bilinear dot product in this
constraint. For an outgoing field with its holomorphic extensions set

    ||v||_X=sup_(Q_σ)|F_v|+sup_(K_η^C)|v|,

where F_v is its FF4 far field. Shrink the real collar slightly when
taking Cauchy derivative estimates. This X controls every fixed C^m
seminorm of both the whole ∂B value and the same-normal derivative.

The candidate conclusion is as follows.

1. There is K0∈C∞_c(A;Sym² TΓ), positive semidefinite everywhere and
positive definite on A0, such that div_Γ(K0J)=0. Its associated
circulation w0=K0J is divergence-free and w0·J>0 on A0. There is a
continuous real-linear map r↦L_r from R_A into smooth symmetric tensors
supported in A1 such that

    div_Γ(L_rJ)=r,    ||L_r||_C^m≤C_m||r||_C^m.

Consequently K0±L_r are positive semidefinite for all ||r||_C0<δ,
where δ>0 is fixed. The cone {div_Γ(KJ):K≥0, K∈C∞_c(A;Sym² TΓ)} thus
contains this real neighborhood of zero in R_A. In fact every r∈R_A
and its negative lie in the cone after replacing K0 by λ(r)K0 with a
sufficiently large finite positive λ(r). There is no additional moment
or angular-period condition on this fixed annular class.

2. One finite list of real smooth local phases φ_1,…,φ_M can be chosen
from the fixed base data. They have nonzero gradients on the supports
used below, and all mixed gradients ∇(φ_i±φ_j), i≠j, are bounded away
from zero wherever the corresponding supports overlap. For every fixed
r∈R_A there are real smooth compactly supported amplitudes a_j^± in A
such that

    K_r^±=λ(r)K0±L_r
          =Σ_(j=1)^M (a_j^±)² |∇φ_j|^(-1)(I-e_j⊗e_j),
    e_j=∇φ_j/|∇φ_j|,       div_Γ(K_r^±J)=±r.

For the small C0 ball one may take λ(r)=1. This is a finite number of
carriers with smooth functional envelopes, not a finite-dimensional
response space. Constants in higher derivative estimates may depend on
the corresponding derivatives of the fixed r.

3. For each sign form the SINGLE real profile and its COMPLETE real
compensator

    h_N^±=Σ_j a_j^± cos(Nφ_j),
    g_N^±=H(h_N^±)²+2h_N^± Re[Λ_D(qh_N^±)/q],
    W_N^±=-E_D[qh_N^±].

All supported quotients are extended by zero; no division occurs at x*
or at any other zero of q. For all sufficiently large integers N set

    m_N=max(||W_N^+||_X,||W_N^-||_X)>0,
    t_N=sqrt(Nm_N),    ε_N=m_N=t_N²/N,
    ρ_N^±=t_Nh_N^±+(t_N²/2)g_N^±.

There are actual lawful materials D_N^± whose complete boundaries are
the normal graphs ρ_N^± of the SINGLE original wall Γ, preserving all
three connectedness conditions and its topology. They use precisely p
with coefficient one. The graph is identically zero off A, including a
whole neighborhood of x*. The fixed B remains separated and unchanged.
For every fixed m, ||ρ_N^±||_C^m→0, and

    (U_(D_N^±)-U_D)/ε_N → ±(i/4)E_D[r/conj(q)]    in X.             (S1)

Both signs are realized separately relative to U_D, not by subtracting
two physical responses to define a direction. For r≠0 the displayed
outgoing limit and its complete observer value/Cauchy pair are nonzero.
The actual perturbed conormal retains a nearby transverse zero; its
location need not equal x*. The original zero point and its neighboring
wall geometry are fixed, not an artificially prescribed conormal value.

For the fixed r the quantitative bounds furnished by the construction
are

    m_N=O_L(N^(-L)) for every fixed L,
    ||ρ_N^±||_C^m≤C_(m,r)[t_NN^m+t_N²N^(m+3)],
    ||(U_(D_N^±)-U_D)/ε_N ∓(i/4)E_D[r/conj(q)]||_X
          ≤C_r/N+t_N+C_r t_NN^6.                                  (S2)

The constants are fixed for this body, observer, annuli, finite phase
list and r; no lower decay rate or monotonicity of m_N is claimed.
Moreover ||ρ_N^±||_L²(Γ)/ε_N≥c_rN/t_N for all sufficiently large N,
so this normalized geometric cost diverges.

This is a two-sided functional class of actual normalized increments
at one fixed body and fixed observation wall. It does not put an actual
two-wall mismatch in that class, supply a bounded physical shape
inverse, allow a same-scale moving observer without its additional
transport term, or provide cumulative costs for an iteration. It gives
no second entire zero wall, equal-FF4 pair, or general CB uniqueness
claim. The native status is AUTHOR_UNVERIFIED pending any separately
authorized whole-object verification.

## proof
# Integrated author repair of the whole N37 physical response

Worker stage11a, continuation round 39. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. No fact_submit is authorized or invoked in this round.
S.md preserves the original complete N37 statement byte for byte; its
historical stage11n header is retained as source provenance.

The former whole N37 gate, run20261022T051406Z_210ac2666700, returned
wrong / one critical error / zero listed gaps. It is preserved. This new
proof replaces sections 6 and 7 with the precise primary calculus inputs,
complete outgoing/incoming layer specialization, direct Fourier remainder,
and the full observation-kernel estimate. No historical review is being
used to discharge the rejected analytic step, and no acceptance is claimed.

The sole native predecessors remain 710f3a7e2925744b, parts B/E (an actual
legal original-plane body with transverse q zeros), and c9b870abbc056ca4
(the endpoint countertest only). A36/A37, moving-base/cost candidates,
and the inspected 9c6765dbbdd8695f proof are not added premises.

The original C127 candidate002, archive
821773b2f62ab669a6ceef19759acc3b1618e1f9, remains the credited response
strategy at its reviewed single-carrier scope. Its complete frozen proof
and dependency list remain immutable in the old gate packet. For this
new use, sections 6a–6b below supply its section 4 / dependency item 4
parametrix, composition, and DtN appeals; sections 6c–6e supply the
commutator and finite-phase uniform remainder; section 7 supplies its
section 5 complete-observer test transfer. The historical text itself is
neither edited nor retroactively re-reviewed. Sections 1–5 and 8–9 below
are the original full argument, retained in their original order.

## 1. An exact circulation of the actual conormal

All objects are those of the statement. Smooth boundary regularity for
the fixed actual problem makes q smooth. At its transverse zero the
ordinary real inverse function theorem supplies a smooth coordinate
z=(u,v)=(Re q,Im q), after restricting the wall disk. Take its image to
contain |z|≤R*, reducing R* when necessary. The positive area density in
these coordinates is a smooth function μ(u,v)>0:

    dS=μ(u,v)du dv=μ(R,θ)R dR dθ.                                 (1.1)

This uses a positive density, so either orientation of the original
transverse Jacobian is allowed. The coordinate θ is periodic, not a
single-valued real phase on the whole annulus. The metric dual of J is
exactly

    J^flat=u dv-v du=R²dθ.                                      (1.2)

This is an identity for the actual q, not its linear approximation.
The vector field ∂θ means the coordinate vector at fixed R on the wall.
Put

    b=μ^(-1)∂θ,
    P_J=I-J⊗J/|J|²,
    S0=(b⊗b)/(b·J)+P_J.                                         (1.3)

On closure(A), b·J=R²/μ>0 by (1.2). In particular J is nonzero there.
For a tangent vector v,

    v·S0v=(v·b)²/(b·J)+|P_Jv|².                                (1.4)

If this vanishes, v is parallel to J and orthogonal to b, forcing v=0.
Thus S0 is positive definite, smooth, and has a positive smallest
eigenvalue on any compact subannulus. Also S0J=b.

Choose a nonnegative smooth radial χ(R), supported compactly in (a,b)
and equal to one on a neighborhood of [a0,b0]. Define, with zero

exec
/bin/bash -lc "rg -n -i -A 12 -B 3 'do not cite|不得引用|禁止引用' ../expert_guidance/GUIDANCE.md; sed -n '1,205p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
273-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
274-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
275-
276:## Do not cite / superseded
277-
278-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
279-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
280-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
281-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
282-
283-## 当前 main 已接收启动指令
284-
285-2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。
286-
287-## 扩容执行门禁核对（2026-10-21 12:15 UTC）
288-
---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.

## proof
# Complete proof candidate: generic original-wall X exclusion

execution_backend: PHAROS. stage11b, continuation round14.
AUTHOR_UNVERIFIED. No native verification is authorized in this round.
The final statement is S.md. Every auxiliary step below belongs to this
single proof; no unverified auxiliary result is used as a predecessor.

The three direct native inputs, freshly retrieved, are:

1. **2c98210dc59fde04, part 1.** For the actual coefficient-one plane
   response on a smooth complete wall with connected exterior, the
   complex tangential Taylor jet of its conormal is nonzero to finite
   order at every wall point. In fact the accepted statement is stronger,
   but only this consequence is used here.
2. **edce6d1507222d53, part 1.** Complete smooth outgoing Dirichlet
   fields satisfy the FF4 skew Green pairing with coefficient
   \(ik/(8\pi^2)\), with the normal pointing from material into fluid.
   The actual solutions are smooth up to the wall. This input is used
   in the radiation identity, at its one-obstacle scope.
3. **e069ec44db95bf21, parts 1–3.** For two different original legal
   CB obstacles with equal complete FF4 data for this same plane,
   exactly strict nesting or a nonempty finite union of exposed smooth
   intersection circles occurs. Every such circle lies in both actual
   conormal zero sets. The final part of this proof checks the full
   original-pair hypotheses without restricting the competitor.

## I. Entire original-wall rank argument, internally incorporated

The next statement and proof are the complete stage11n round22 source,
copied byte for byte. They are mathematically internal to this proof;
GM 592ef5583cc08207 is an attribution and source locator, not a fact.
The source's own candidate-status and limited-scope paragraphs are
preserved verbatim as part of that historical module. They describe the
rank proposition alone. The generic theorem is proved in Parts II–IV
after the explicit end marker.

The source statement SHA256 is
e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1.
The source proof SHA256 is
7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e.
The complete source and its cited primary passages have been read in
this round. Part II strengthens the source's fixed-smooth-family
regularity to the finite-norm continuity needed for actual shape
openness; it also writes all difference and derivative remainders.

BEGIN VERBATIM N22 RANK STATEMENT

# Original-wall conormal shape evaluation has real rank two

execution_backend: PHAROS. Author: stage11n, continuation round22.
Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
This is a complete candidate proposition, not an accepted fact.

Fix \(k>0\) and \(d\in\mathbb S^2\), and set
\(p(x)=\exp(ikd\cdot x)\), with coefficient exactly one. Let
\(D\subset\mathbb R^3\) be a nonempty bounded open set whose material is
path connected, whose complete boundary \(\Gamma=\partial D\) is compact,
connected, smoothly embedded, one-sided and \(C^\infty\), and whose complete
exterior \(G=\mathbb R^3\setminus\overline D\) is connected. These are the
original legal CB hypotheses. Let \(\nu\) point from the material into \(G\).
Let \(U=p+s\) be the actual sound-soft solution on all of \(G\), with zero
trace on all of \(\Gamma\), and with \(s\) outgoing. Put
\(q=\partial_\nu U\), taking its actual fluid-side trace.

For any outgoing field \(v\), its far field \(F_v\) uses FF4:
\[
v(r\omega)=\frac{e^{ikr}}{4\pi r}F_v(\omega)+O(r^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Sphere and wall integrals use their ordinary induced area measures.

For smooth complex boundary data \(f\), let \(\mathcal P_Df\) be the full

exec
/bin/bash -lc "sed -n '1,200p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,

exec
/bin/bash -lc "rg -n '"'^##|''^#|R8|R13|R14|R29|R31|2'"\\.1|2\\.6' ../fact_graph/facts/9c6765dbbdd8695f.md; rg -n '"'^##|''^#'"' ../fact_graph/facts/edce6d1507222d53.md ../fact_graph/facts/710f3a7e2925744b.md ../fact_graph/facts/91c17995419db195.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
10:## statement
11:# Generic original-wall conormal transversality excludes every exposed X competitor
18:## Physical objects and shape topology
71:## Theorem
115:## Scope and attribution
133:## proof
134:# Complete proof candidate: generic original-wall X exclusion
160:## I. Entire original-wall rank argument, internally incorporated
181:# Original-wall conormal shape evaluation has real rank two
296:# Complete author proof: original-wall conormal evaluation
302:## 0. Fixed outgoing inverse, regularity, and the exact inputs
393:## 1. Actual shape derivative and the scalar material pullback
472:## 2. Full Green kernel, transpose reciprocity, and the far-field kernel
477:\tag{2.1}
501:Green representation with (2.1) yields
518:any fixed number of boundary derivatives, (2.1) gives
522:\tag{2.6}
544:The other plane directions in (2.6)–(2.7) are only definitions used to
548:## 3. Smooth imaginary kernel and strict positivity at every wall point
633:## 4. The actual off-diagonal singularity, with its error estimate
638:Variants*, §2.2, equations (2.2.1)–(2.2.9), in the current author PDF
837:## 5. Real annihilators and the punctured support space
880:## 6. Finite Taylor order and the antipodal contradiction
953:## 7. Two genuine supported directions and the exact conclusion
997:## II. Uniform finite-norm material regularity and the physical conormal
1005:### II.1. One fixed ambient neighborhood and the unchanged physical load
1109: \tag{R8}
1139:### II.2. Uniform collar estimate with the coefficient norms specified
1164: \tag{R13}
1172:Here are the regularity details behind (R13). Flatten a boundary
1197: \tag{R14}
1206:second-derivative estimate. Differentiate (R14) in the normal
1217:Differentiating (R14) twice normally recovers the pure fourth
1223:boundary face. A finite covering yields (R13).
1232:resolvent has been assumed in (R13).
1269:### II.3. H4 differences, Fréchet remainder, and derivative continuity
1271:The equation \(L_bu_b=0\), (R10), and (R13) on \(W_2\subset W_3\)
1282:Combining (R5), (R10), (R13), (R15), and (R16), now on
1319:quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
1342:(R10), (R13) gives
1369:### II.4. Correct physical normal factor and joint parameter regularity
1425: \tag{R29}
1442:derivatives in (R29); its spatial derivatives are the
1448:### II.5. The usual smooth shape charts are covered
1454: \tag{R31}
1461:isotopy. Thus (R29) applies to a full shape neighborhood in the
1479:## III. A finite original-wall family and transversality on the whole wall
1481:### III.1. Compactness selects a single finite family
1495:and the same cutoff as in (R31). The extensions are real,
1549:Joint continuity on the compact wall, or (R29), allows one
1565:### III.2. Equal-dimensional projection and the exact Sard step
1673:### III.3. Density in every actual smooth shape neighborhood
1709:### III.4. Openness in the full shape topology
1733:The normal-graph realization (R31) and the shape-chart
1743:## IV. Full original-pair consumer and the exact remaining alternatives
1817:# Gate source-access appendix — original mathematical object unchanged
1832:## Complete source access
1869:# Exact source scope and access
1875:## Steering, retrieval, and the three native predecessors
1906:## Full rank module and advice status
1932:## C054 primary historical proof and real review
1965:## Taylor: exact local smooth-layer input
1975:- Actual text reading: L291–585, Chapter 2 setup, §2.1, and
1976:  complete §2.2, including (2.2.1)–(2.2.14), printed pp.8–13.
1997:## EIJH: exact nonlimiting material-field scope
2055:## Hirsch: projection, dimensions, and the printed formula
2093:## Preservation, publication, and operational identity
2132:# Complete proof
2134:## 1. Fixed-domain foundation, Green kernel and source maps
2150:## 2. Nonzero Poisson kernel at every wall point
2160:## 3. Actual real rank-two control from centers in any exterior open set
2170:## 4. Exact many-ball family and its full derivative
2193:## 5. No new complex zeros in the complete collars of the added balls
2222:## 6. Finite-dimensional transversality, including the old boundary
2236:## 7. Stability under actual smooth ambient changes
2248:## 8. Dense nowhere-analytic boundaries inside that physical neighborhood
2258:## 9. Actual two-obstacle uniqueness criterion
2266:## 10. Approximation near an arbitrary original obstacle and exact scope
2274:## 11. Dependencies, antecedents and reproduction
2278:Contextual primary reference only: N. Honda, G. Nakamura, M. Sini, *Analytic extention and reconstruction of obstacles from few measurements for elliptic second order operators*, RICAM report2008-05, February18,2008, https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf, Sections2.1-2.2, Theorem2.2 and Corollaries2.3-2.4. The report's nonanalytic-boundary local nonextension mechanism is an antecedent. Its proof was read. Its analytic critical-set stratification and reconstruction theorem are NOT invoked: for the smooth patch in Section9 the zero-Cauchy-data extension and implicit function theorem suffice. The later paper is Math. Ann.355(2013),401-427, DOI10.1007/s00208-012-0786-0; no claim of byte identity of versions is made. There is no worldwide priority assertion.
2283:# Appendix F: complete fixed-domain carrying proof
2285:## 2. Actual analytic dependence for a fixed smooth obstacle
2330:# Independent verification result
2338:## Theorem and hypotheses
2349:## Verdict and evidence
2355:## Sequential audit
2357:### 1. Fixed-domain foundation, Green kernel and source maps
2365:### 2. Nonzero Poisson kernel at every wall point
2373:### 3. Actual real rank-two control from centers in any exterior open set
2381:### 4. Exact many-ball family and its full derivative
2391:### 5. No new complex zeros in the complete collars of the added balls
2401:### 6. Finite-dimensional transversality, including the old boundary
2411:### 7. Stability under actual smooth ambient changes
2420:### 8. Dense nowhere-analytic boundaries inside that physical neighborhood
2429:### 9. Actual two-obstacle uniqueness criterion
2439:### 10. Approximation near an arbitrary original obstacle and exact scope
2448:### 11. Dependencies, antecedents and reproduction
2455:### Appendix F: complete fixed-domain carrying proof
2469:## External reference check
2472:Definition 2.1 allows an analytic-set defining function without regular-gradient assumptions. The submitted smooth-patch argument is proved directly and does not silently equate that definition with a regular analytic graph.
2475:## Scope limitations
2482:## Reproduction
2485:Repeat the reference search with the query recorded in the tool trace, then inspect the primary report at Definition 2.1, Theorem 2.2, and Corollaries 2.3–2.4. No runtime installation, numerical replay, paid API, or auxiliary illumination is required.
2490:## intuition
../fact_graph/facts/91c17995419db195.md:10:## statement
../fact_graph/facts/91c17995419db195.md:11:# Annular phase-vortex control by one actual compensated wall
../fact_graph/facts/91c17995419db195.md:153:## proof
../fact_graph/facts/91c17995419db195.md:154:# Integrated author repair of the whole N37 physical response
../fact_graph/facts/91c17995419db195.md:184:## 1. An exact circulation of the actual conormal
../fact_graph/facts/91c17995419db195.md:248:## 2. Compact divergence inversion and the exact compatible class
../fact_graph/facts/91c17995419db195.md:315:## 3. A fixed finite phase list with exact positive coefficients
../fact_graph/facts/91c17995419db195.md:389:## 4. Complete fixed-domain forward problem and observation norm
../fact_graph/facts/91c17995419db195.md:463:## 5. Exact compensation for the total finite profile
../fact_graph/facts/91c17995419db195.md:495:## 6. Complete operator construction and a quantitative finite-phase calculation
../fact_graph/facts/91c17995419db195.md:504:### 6a. Primary inputs, conventions, and localization
../fact_graph/facts/91c17995419db195.md:566:### 6b. The actual outgoing DtN, including all lower-order terms
../fact_graph/facts/91c17995419db195.md:690:### 6c. Exact double commutator in the single actual q chart
../fact_graph/facts/91c17995419db195.md:788:### 6d. The oscillatory remainder, with no rescaling assumption
../fact_graph/facts/91c17995419db195.md:854:### 6e. Every mixed phase, the exact coefficient, and the test budget
../fact_graph/facts/91c17995419db195.md:912:## 7. Complete observation kernels and the positive common scale
../fact_graph/facts/91c17995419db195.md:1011:## 8. Full nonlinear remainder and the actual two signs
../fact_graph/facts/91c17995419db195.md:1085:## 9. Costs, response range, and the precise endpoint boundary
../fact_graph/facts/91c17995419db195.md:1130:# Source-access appendix for the complete repaired N37 submission
../fact_graph/facts/91c17995419db195.md:1136:## Exact structured source metadata
../fact_graph/facts/91c17995419db195.md:1199:## Original C127 candidate002/STATEMENT.md
../fact_graph/facts/91c17995419db195.md:1204:# Complete compensated response of one actual sound-soft wall
../fact_graph/facts/91c17995419db195.md:1252:## Original C127 candidate002/PROOF.md
../fact_graph/facts/91c17995419db195.md:1257:# Proof of the scoped response statement
../fact_graph/facts/91c17995419db195.md:1261:## 1. Fixed actual forward problem and a lawful common chart
../fact_graph/facts/91c17995419db195.md:1284:## 2. Complete observation norms
../fact_graph/facts/91c17995419db195.md:1308:## 3. Exact real compensated boundary jets
../fact_graph/facts/91c17995419db195.md:1322:## 4. Complete fixed-geometry operator calculation
../fact_graph/facts/91c17995419db195.md:1366:## 5. Uniform all-output limit
../fact_graph/facts/91c17995419db195.md:1380:## 6. Actual original-plane nonvanishing
../fact_graph/facts/91c17995419db195.md:1386:## 7. Polynomial remainder and source-based amplitude
../fact_graph/facts/91c17995419db195.md:1410:## 8. Exact single-wall range distinction and fixed-B identification
../fact_graph/facts/91c17995419db195.md:1421:## 9. Limit of the conclusion
../fact_graph/facts/91c17995419db195.md:1427:## Original C127 candidate002/DEPENDENCIES.md
../fact_graph/facts/91c17995419db195.md:1432:# Exact dependency and comparison boundary
../fact_graph/facts/91c17995419db195.md:1436:## Analytic facts and their precise uses
../fact_graph/facts/91c17995419db195.md:1446:## Exact local predecessor extracts
../fact_graph/facts/91c17995419db195.md:1454:## Difference being put to independent scrutiny
../fact_graph/facts/91c17995419db195.md:1460:## Excluded applications
../fact_graph/facts/91c17995419db195.md:1466:## Original author source-version and reading record
../fact_graph/facts/91c17995419db195.md:1471:# Primary-source and reading record for the whole N37 repair
../fact_graph/facts/91c17995419db195.md:1476:## Frozen object and actual rejection
../fact_graph/facts/91c17995419db195.md:1504:## Primary sources actually read
../fact_graph/facts/91c17995419db195.md:1571:## Exact source versions
../fact_graph/facts/710f3a7e2925744b.md:10:## statement
../fact_graph/facts/710f3a7e2925744b.md:11:# Physical conormal transverse zeros and one complete residual descent
../fact_graph/facts/710f3a7e2925744b.md:20:## Definitions
../fact_graph/facts/710f3a7e2925744b.md:119:## A. Exact physical consumer
../fact_graph/facts/710f3a7e2925744b.md:135:## B. A specified one-port realization of A's source hypothesis
../fact_graph/facts/710f3a7e2925744b.md:222:## C. An independently paid non-spherical observation family
../fact_graph/facts/710f3a7e2925744b.md:234:## D. Endpoint scope, including accepted reference uniqueness
../fact_graph/facts/710f3a7e2925744b.md:275:## E. Combined physical conclusion
../fact_graph/facts/710f3a7e2925744b.md:296:## proof
../fact_graph/facts/710f3a7e2925744b.md:297:# Complete physical source and descent proof
../fact_graph/facts/710f3a7e2925744b.md:311:## 1. Fixed outgoing problems, notation, and the scalar cavity complement
../fact_graph/facts/710f3a7e2925744b.md:412:## 2. Exact Schur tuning and the same original load
../fact_graph/facts/710f3a7e2925744b.md:475:## 3. Relative transmission, all modes, and tuning stability
../fact_graph/facts/710f3a7e2925744b.md:622:## 4. Complete physical coefficients and actual wall convergence
../fact_graph/facts/710f3a7e2925744b.md:682:## 5. The local kernel, source regularity, and two scaled zeros
../fact_graph/facts/710f3a7e2925744b.md:815:## 6. Exact variations and the moving adjoint source
../fact_graph/facts/710f3a7e2925744b.md:881:## 7. The real Hessian symbol and division through the actual zero
../fact_graph/facts/710f3a7e2925744b.md:955:## 8. Connected fluid, the entire observation jump, and the contradiction
../fact_graph/facts/710f3a7e2925744b.md:997:## 9. A finite legal step and the non-spherical energy margin
../fact_graph/facts/710f3a7e2925744b.md:1063:## 10. Endpoint audit and exact local diagnostic
../fact_graph/facts/710f3a7e2925744b.md:1137:## intuition
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
../fact_graph/facts/edce6d1507222d53.md:292:## proof
../fact_graph/facts/edce6d1507222d53.md:293:# Proof
../fact_graph/facts/edce6d1507222d53.md:300:## 0. Analytic inputs and exact applicability
../fact_graph/facts/edce6d1507222d53.md:402:## 1. Complete objects and scope
../fact_graph/facts/edce6d1507222d53.md:530:## 2. Complete own-exterior Green pairing and original source representation
../fact_graph/facts/edce6d1507222d53.md:659:## 3. Nonaxial torque, its forward term, and center correction
../fact_graph/facts/edce6d1507222d53.md:776:## 4. The complete mixed boundary form, including its source terms
../fact_graph/facts/edce6d1507222d53.md:1019:## 5. A strict comparison with the original forward loss
../fact_graph/facts/edce6d1507222d53.md:1094:## 6. The physical equality case: no nonaxial scattered rotation character
../fact_graph/facts/edce6d1507222d53.md:1271:## 7. A quantified original-wall mismatch in the exact accepted collar
../fact_graph/facts/edce6d1507222d53.md:1478:## 8. A genuine physical-source bound for the rotational norm
../fact_graph/facts/edce6d1507222d53.md:1541:## 9. Use with the complete remainder and the exact first unpaid inequality
../fact_graph/facts/edce6d1507222d53.md:1700:## 10. Exact details for the local expansion and complete finite load
../fact_graph/facts/edce6d1507222d53.md:1795:## intuition

codex
I’m checking the local Gevrey estimates first, including the corrected component-summed norm conversion. The cited facts cover the fixed-body inverse and finite-order shape regularity; the uniform high-order estimates still need to follow from this proof.
exec
/bin/bash -lc "sed -n '997,1234p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## II. Uniform finite-norm material regularity and the physical conormal

We now prove the additional regularity needed in the actual shape
topology. The rank statement is no longer a hypothesis: Part I contains
its entire argument. The estimates in this part also give a precise
finite-order implementation of the smooth-family differentiation used
in Part I §1.

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives

exec
/bin/bash -lc "sed -n '1369,1478p' ../fact_graph/facts/9c6765dbbdd8695f.md && sed -n '472,546p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
### II.4. Correct physical normal factor and joint parameter regularity

The material-outward unit normal of \(\Phi_b(D)\) satisfies
\[
 \nu_{\Phi_b(D)}(\Phi_b(y))
       =\frac{F_b(y)^{-T}\nu(y)}{a_b(y)},\qquad
 a_b(y)=|F_b(y)^{-T}\nu(y)|>0 .
 \tag{R26}
\]
Since \(u_b|_\Gamma=0\), its tangential gradient on the reference
wall is zero, so \(\nabla u_b=(\partial_\nu u_b)\nu\) there.
The gradient transform and (R26) therefore give the exact identity
\[
 \begin{split}
 q_{\Phi_b(D)}(\Phi_b(y))
 &=\frac{F_b^{-T}\nu\cdot F_b^{-T}\nabla u_b}{a_b}\\
 &=a_b\,\partial_\nu u_b .
 \end{split}
 \tag{R27}
\]
This is a scalar material pullback. There is no surface-area
Jacobian or normalization by a phase.

On the fixed smooth wall, the trace theorem and the
two-dimensional Sobolev embedding give
\[
 H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
 H^{5/2}(\Gamma)
 \ \hookrightarrow\ C^{1,\alpha}(\Gamma),
               \qquad 0<\alpha<\tfrac12 .
 \tag{R28}
\]
One may obtain the first map by flattening to a half space:
the \(H^3\) trace of a first derivative is \(H^{5/2}\); a
partition of unity gives the global trace. In two tangential
dimensions the Fourier Sobolev inequality gives
\(H^{5/2}\hookrightarrow C^{1,\alpha}\) for every
\(\alpha<5/2-1-2/2=1/2\). The smooth fixed normal is a
bounded multiplier.

The map \(b\mapsto a_b\) is continuously Fréchet differentiable
into \(C^5(\Gamma)\), by (R26), the \(C^6\) matrix bounds, and
the lower bound on \(a_b\). Multiplication by \(C^5\) functions
is bounded on \(H^{5/2}(\Gamma)\): in local charts the integer
derivatives through order two use Leibniz, and the remaining
half derivative is controlled by the difference-quotient
seminorm and the bounded third derivatives of the multiplier.
This also gives continuous dependence of that multiplier
operator on its \(C^5\) argument.

Consequently (R25)–(R28) prove
\[
 \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
 \qquad
 \mathcal Q_D(b)=q_{\Phi_b(D)}\circ\Phi_b,
 \quad\text{is }C^1 .
 \tag{R29}
\]
For nonsmooth elements of \(\mathcal B\), the right side means
the extension \(a_b\partial_\nu u_b\); it agrees with the actual
physical quantity on every smooth displacement. This proves
continuity for arbitrary smooth ambient maps small in \(C^6\),
which is the needed topology assertion.

In particular, for any finite smooth fields \(V_1,\ldots,V_N\)
supported in \(K\), take \(b_t=\sum_jt_jV_j\) with \(t\) in a
small open ball in \(\mathbb R^N\). Then
\[
 Q(t,y)=\mathcal Q_D(b_t)(y)
 \tag{R30}
\]
is jointly \(C^1\) in \(t,y\). In local wall coordinates its
parameter derivatives are evaluation of the \(C^1\)-valued
derivatives in (R29); its spatial derivatives are the
continuous first derivatives of \(\mathcal Q_D(b_t)\).
Their joint continuity follows from the \(C^1\) norm, on the
compact reference wall. This is stronger than the existence
of separate directional derivatives.

### II.5. The usual smooth shape charts are covered

For a smooth real normal graph \(f\) on \(\Gamma\), use one fixed
two-sided tubular neighborhood and set
\[
 b_f(y+r\nu(y))=\chi(r)f(y)\nu(y),
 \tag{R31}
\]
where \(\chi\) is smooth, equals one near zero, and vanishes
strictly before the collar edges. Extend it by zero. This is a
bounded linear map \(C^6(\Gamma)\to E^6_K\), with bound depending
only on the reference collar. For sufficiently small \(C^6\)
norm it realizes the prescribed boundary graph by an ambient
isotopy. Thus (R29) applies to a full shape neighborhood in the
normal-graph chart, not just to finitely many directions.

These charts describe the topology specified in S.md. To see
the role of reparameterization, compose a sufficiently close
embedding with the nearest-point projection onto \(\Gamma\).
This is a \(C^6\)-close diffeomorphism of \(\Gamma\); after its
inverse reparameterization the embedding is exactly a normal
graph. The projection, composition, and inverse are continuous
in \(C^6\) near the fixed identity (the inverse derivative
formulas and compactness control every derivative through six).
The analogous assertion holds at any finite order and hence in
the smooth topology. Tangential reparameterization changes
the differential of a scalar map by composition with an
invertible tangent map, so it does not change transversality.
This proves that the continuity above descends to the actual
shape space.

## 2. Full Green kernel, transpose reciprocity, and the far-field kernel

Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For \(z\in G\), define
\[
G_D(x,z)=\Phi_k(x-z)-\mathcal P_D[\Phi_k(\cdot-z)|_\Gamma](x).
\tag{2.1}
\]
The fixed inverse and local boundary estimates show joint smoothness
away from pole collisions, including up to a smooth boundary in a
variable separated from the other variable. Bilinear Green's identity
on a truncated exterior with small pole balls removed gives
\[
G_D(x,z)=G_D(z,x).
\tag{2.2}
\]
The inner-wall values are zero. At the outer sphere the leading
\(ik\)-products of two outgoing fields cancel WITHOUT conjugation and
the remaining integral tends to zero. The pole terms have the same
coefficient because \((\Delta+k^2)\Phi_k=-\delta\).

The same calculation for two smooth outgoing Dirichlet fields gives
\[
\int_\Gamma f\Lambda_Dg\,dS
=\int_\Gamma g\Lambda_Df\,dS.
\tag{2.3}
\]
This is transpose symmetry, not self-adjointness. In particular the
distribution kernel \(K\), with respect to physical area, is symmetric.

Green representation with (2.1) yields
\[
\mathcal P_D f(x)=\int_\Gamma P_y(x)f(y)\,dS_y,
\qquad P_y(x)=\partial_{\nu_y}G_D(x,y).
\tag{2.4}
\]
The sign is positive: the outward fluid normal on the inner wall is
\(-\nu\), while the Green equation has right-hand side \(-\delta\).
If \(f\) is supported away from \(y\), the integration in (2.4) is
separated when taking the normal trace at \(y\). It follows that
\[
K(y,z)=\partial_{\nu_y}\partial_{\nu_z}G_D(y,z),\qquad y\ne z.
\tag{2.5}
\]
This formula does not specify the diagonal finite-part distribution.

For fixed \(x\) in a compact subset of the closed exterior, including
any fixed number of boundary derivatives, (2.1) gives
\[
G_D(x,R\omega)=\frac{e^{ikR}}{4\pi R}
 \{U_D(x;-\omega)+O(R^{-1})\}.
\tag{2.6}
\]
Indeed the free fundamental solution and its whole-wall trace have
the leading plane \(e^{-ik\omega\cdot x}\); the bounded correction
map takes its trace to the corresponding scattered correction. The
remainder is bounded in any chosen smooth data norm before applying
the inverse. Differentiating at \(x=y\in\Gamma\), and using (2.2),
gives the FF4 amplitude
\[
Q(\omega,y)=\partial_\nu U_D(y;-\omega),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}Q(\omega,y)+O(R^{-2}).
\tag{2.7}
\]
All mixed derivatives in \(\omega,y\) exist and are continuous, by
the fixed inverse applied to the smooth family of plane traces. Thus
\(Q\in C^\infty(\mathbb S^2\times\Gamma)\). Taking far fields in
(2.4), or taking the limit uniformly in its boundary variable, gives
\[
(\mathcal A_Df)(\omega):=F_{\mathcal P_Df}(\omega)
=\int_\Gamma Q(\omega,y)f(y)\,dS_y.
\tag{2.8}
\]
The other plane directions in (2.6)–(2.7) are only definitions used to
calculate the mathematical kernel. No observation or control beyond
the original \(p\) is introduced.

exec
/bin/bash -lc "sed -n '195,295p' ../fact_graph/facts/710f3a7e2925744b.md && sed -n '622,684p' ../fact_graph/facts/710f3a7e2925744b.md && sed -n '10,87p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.

## C. An independently paid non-spherical observation family

Fix one finite-h body from B. Choose a sphere S_ℛ sufficiently large that
|s_D|≤1/2 there. Set T0=U_D|S_ℛ and M0=∫S_ℛ|T0|²>0.
For all sufficiently small nonzero real δ, the full radial surfaces
Σδ={(ℛ+δ[(d·ω)²-1/3])ω:ω∈S²},
with bounded materials Eδ={rω:ω∈S², 0≤r<ℛ+δ[(d·ω)²-1/3]},
enclose D strictly, are legal non-spherical walls, and satisfy
E_(Σδ)(U_D|Σδ)<-M0/(2ℛ).
Thus A applies to this complete family. A remains valid for any other
legal enclosing Σ under its explicitly retained energy hypothesis.

## D. Endpoint scope, including accepted reference uniqueness

A gives one finite decrease with positive residual. It gives no lower
bound on the amount of decrease, no uniform inverse or Taylor remainder,
no summable geometric cost, and no convergent root construction.

Accepted fact_id c9b870abbc056ca4 states that for each fixed k>0,
d∈S², radius a0>0 and center c0∈R³ there are σ*>0 and η*>0
such that the material
{c0+rω:ω∈S², 0≤r<a0+F(ω)}
has singleton full same-p CB fiber among all legal competitors whenever
F is real on S², holomorphic on an open neighborhood in
Q={ω∈C³:ω·ω=1} of the closure of
Q_(σ*)={ω∈Q:|Im ω|<σ*},
and sup_(closure Q_(σ*))|F|<η*. The complex dot product here is bilinear;
vector absolute values use the Hermitian norm. Singleton fiber means
that equality of all complex FF4 values for the fixed coefficient-one
p forces equality of the two materials. We use a0=ℛ,c0=0.
This is a strong analytic norm, not the C∞ shape topology.

The polynomial Fδ(ω)=δ[(d·ω)²-1/3] is entire on that complex quadric and
satisfies sup|Fδ|≤|δ|(4/3+2σ*²). Hence δ in C can additionally be chosen
to place Eδ in this accepted neighborhood. For a fixed such Eδ there is
no distinct legal D compactly contained in Eδ with U_D|Σδ=0: exterior
uniqueness would imply the same full complex FF4 data and the accepted
fact would force D=Eδ. The competitor need not resemble a sphere.

More generally, a proposed convergent descent with legal limit bodies,
positive limiting separation, continuous convergence of the actual
fields at the limiting wall, residual tending to zero, and observation
limit in that covered strong analytic family is impossible. An arbitrary
smooth observation variation need not remain in the strong analytic
family. No claim is made about endpoints outside the accepted range.

On R² with real coordinates (x,y), the separate local diagnostic
functions g=(x²+y²)exp(ix), b=x, q=i b conjugate(g) have
Re(gq)=0 and db=d arg g away from its zero, but nonconstant b and zero
winding index. It is a smooth-function diagnostic only, with no claimed
Helmholtz or original-plane realization. It explains why nonflatness
cannot replace the real-rank-two source hypothesis.

## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.

## 4. Complete physical coefficients and actual wall convergence

For the filled ball, the full Poisson kernel and its ordinary far field,
in a real orthonormal harmonic basis on the unit sphere, are
P_(Lξ)(rω)=L^(-2)Σ_(l,m) h_l^(1)(kr)/h_l^(1)(kL) Y_lm(ω)Y_lm(ξ),
P_(Lξ)^∞(θ)=(kL²)^(-1)Σ_(l,m) (-i)^(l+1)/h_l^(1)(kL)
                                       Y_lm(θ)Y_lm(ξ).
The first series is smooth with all fixed derivatives on separated
exterior collars; the second converges factorially with all derivatives.
There is no finite angular truncation. Exterior uniqueness gives the
exact Poisson representation for every actual S_L trace.

The trace of the lift is supported in a cap of diameter O(h/k).
Equations (3.1), (3.3), and (3.4), followed by this complete kernel, imply
t_h^(-1)w_h^phys→mP_y on separated collars,
t_h^(-1)f_h→mP_y^∞ in every fixed C^j(S²),
t_h^(-2)G_h→m²J.
A zero J would give zero far field for P_y and hence zero field by its
full outgoing expansion and continuation, contradicting its boundary
distribution δ_y. Thus J>0.

The reciprocity constant can be checked without another physical input.
For the outgoing Dirichlet Green function of B_L, its far field in x is
(4π)^(-1) times the total field in y for the plane exp(-ikθ·y).
Differentiation in the material normal at y gives
4πP_y^∞(-d)=g0(y)=B.
This is a kernel identity, not an extra measured illumination. It follows
also by the full exterior Green representation and its bilinear symmetry.
It is consistent with the FF4 Green/source convention in accepted
fact_id edce6d1507222d53, part 1.

At the exact tuning root the finite scalar equation becomes
(Aε-ik t_h^(-2)G_h)(t_hα_h)=t_h^(-1)b_h.
Its limit is nonzero in the denominator because J>0. Hence
t_hα_h→c=(Aε-ikm²J)^(-1)mB,
mc=B/(aε-ikJ)=zε.
The background, column, load, and Gram are therefore linked as
H=mP_y, b=mB, G=m²J. The incident coefficient stayed one.
In the scalar case the elementary inverse bound is
|(A-ikG)^(-1)|≤1/(kG); no multidimensional Frobenius inequality enters.

Let μ_h be the actual trace U_h|S_L times physical surface measure,
extended by zero off the aperture. It satisfies
sup_h ||μ_h||_TV<∞, μ_h(S_L)→zε,
because |α_h|=O(t_h^(-1)), the lift trace has L¹ size O(t_h),
and the complementary trace has L¹ size O(h³). Its support has diameter
O(h/k) about y. It need not converge in total variation to a Dirac mass.
The exact representation outside S_L is
U_h=V+∫S_L P_ζ dμ_h(ζ).                                    (4.1)

For a compact K⊂S_L\{y}, the true fluid conormal of P_ζ and any fixed
tangential derivative in x are smooth on K times a sufficiently small
cap about y. The same holds after one ζ derivative. Thus (4.1), including
its boundary limit, gives for every fixed j
||∂n U_h-(g0+zε K_y)||_(C^j(K))
 ≤C_(K,j)|μ_h(S_L)-zε|+C_(K,j)(h/k)||μ_h||_TV→0,             (4.2)
where K_y(x)=∂_(r_x)P_y(x) on S_L away from y. This proves the actual
boundary derivative convergence. Convergence on a separated exterior
collar alone has not been used to infer (4.2).

## 5. The local kernel, source regularity, and two scaled zeros

Here is the precise analytic input and its normal convention.
## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,

codex
The physical-area transport, mixed-carrier calculation, and Taylor scaling are consistent on this pass, including the coefficients \(i/4\) and \(N^{13/2}\). I’m now checking the cited regularity and pseudodifferential sources against the uniform estimates used here.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: M. K. Venkatesha Murthy, A remark on the regularity at the boundary for solutions of elliptic equations (1961). For an elliptic operator A of order 2m in a half ball in R^nu and boundary operators B_j of order at most 2m-1-j, suppose the compactly supported L2 estimate (2) on page 359 controls all derivatives of order 2m by Au and the H^(j+1/2) norms of B_j u. Suppose coefficients satisfy |D^alpha a| <= H1 H2^|alpha| M_|alpha| and binomial(n,j) M_j M_(n-j) <= C M_n. A smooth solution Au=F, B_j u=g_j, with F in the same derivative class and g_j in the shifted class M_(n-j-1), belongs locally up to the boundary to the class with weights M_(n-2m+floor(nu/2)+1). Lemma 3.1 (8) is the tangential weighted recurrence; Lemma 3.2 (12) controls its solution. ...
web search: 
web search: 'Theorem 7.5'
web search: 
web search: 
web search: 
web search: 
web search: 
web search: 
mcp: codex_apps/search_service.web_run started
mcp: codex_apps/search_service.web_run (completed)
mcp: codex_apps/search_service.web_run started
mcp: codex_apps/search_service.web_run (completed)
web search: 
web search: 
mcp: codex_apps/search_service.web_run started
mcp: codex_apps/search_service.web_run (completed)
codex
The arXiv theorem search returned related results but no exact matches. I found the cited Grubb and Taylor passages in their primary PDFs and confirmed the mapping orders and sign conventions. Murthy’s scanned formulas are missing from the OCR, so I’m checking the page images.
mcp: codex_apps/search_service.web_run started
mcp: codex_apps/search_service.web_run (completed)
exec
/bin/bash -lc "curl -L --fail --silent --show-error 'https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf' -o /tmp/r2a18-murthy.pdf && pdftoppm -f 3 -l 3 -scale-to 1800 -singlefile -png /tmp/r2a18-murthy.pdf /tmp/r2a18-murthy-p356" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 1931ms:
exec
/bin/bash -lc "sed -n '1,118p' ../fact_graph/facts/710f3a7e2925744b.md && sed -n '135,194p' ../fact_graph/facts/710f3a7e2925744b.md && sed -n '315,388p' ../fact_graph/facts/91c17995419db195.md && sed -n '566,690p' ../fact_graph/facts/91c17995419db195.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
## 3. A fixed finite phase list with exact positive coefficients

We first work on the small C0 ball and then use (2.7). On the compact
support of χ the tensor S0 is smooth positive definite. At each point
x choose three noncollinear vectors t1,t2,t3 in an orthonormal tangent
frame with angles 0, 2π/3 and 4π/3 and length one. They obey
Σt_j⊗t_j=(3/2)I. Put v_j=S0(x)^(1/2)t_j. The three tensors v_j⊗v_j
are linearly independent in the three-dimensional real space of
symmetric tangent endomorphisms. Indeed the same property holds for
t_j⊗t_j by their entries, and invertible congruence preserves it.
Moreover S0(x)=(2/3)Σv_j⊗v_j with all coefficients positive.

For a nonzero local phase φ define

    Q(φ)=|∇φ|^(-1)(I-e_φ⊗e_φ),  e_φ=∇φ/|∇φ|.                 (3.1)

In dimension two this is a positive rank-one tensor in the line
perpendicular to ∇φ. Choose a constant covector ξ_j in the (u,v)
coordinate plane so that ∇(ξ_j·z)(x) is a quarter-turn of v_j. This
is possible because the differential of z is invertible. At x,
Q(ξ_j·z)=(v_j⊗v_j)/|v_j|³. Thus S0(x) is a strictly positive linear
combination of these three Q tensors.

On a sufficiently small coordinate neighborhood O_x the three Q
tensors remain a basis and the unique coefficients representing S0
remain strictly positive. All gradients are nonzero there. Smooth
matrix inversion of this basis makes the coefficients smooth in the
point and real-linear in the tensor being represented. Shrink O_x
once more so its closure lies in the same neighborhood. A finite set
of these neighborhoods covers supp χ. By reducing δ if necessary,
the same three coefficients for each S0±L_r stay uniformly positive
on the corresponding compact neighborhood for every ||r||_C0<δ.
This reduction only uses the already proved C0 bound for L_r.

Choose a finite real smooth squared partition ζ_l, with each ζ_l
compactly supported in its neighborhood and Σ_l ζ_l²=1 on a
neighborhood of supp χ. For example take smooth bumps b_l with their
squared sum positive there and set ζ_l=b_l/(Σ b_i²)^(1/2), with a
cutoff on a slightly larger covered set. Let c_(lj)^± be the positive
smooth coefficients solving

    S0±L_r=Σ_(j=1)^3 c_(lj)^± Q(ξ_(lj)·z)

on O_l. The amplitudes χζ_l sqrt(c_(lj)^±), extended by zero, then
give exactly K0±L_r when their squared Q tensors are summed. The
positive lower margin for c makes every square root smooth. The fixed
χ factor, not a square root of an arbitrary vanishing tensor, gives
smooth compact support. For general r multiply the amplitudes for
r/λ by sqrt(λ).

It remains to pay ALL cross-phase conditions. Enumerate the finite
covectors just obtained. On the fixed compact coordinate disk used for
all amplitude supports, each nonzero ξ_j·z has strictly positive
minimum gradient and finite maximum gradient. Choose fixed positive
numbers c_j successively so that

    min |∇(c_j ξ_j·z)| > 2 max_(i<j) max |∇(c_i ξ_i·z)|.          (3.2)

The first covector has any positive scaling. Set φ_j=c_j ξ_j·z.
Multiplication of each amplitude by sqrt(c_j) preserves its tensor,
because Q(c_jφ)=Q(φ)/c_j. For i≠j, the reverse triangle inequality
now gives a strictly positive lower bound for |∇(φ_i±φ_j)| on every
overlap; a minimum over the finitely many pairs is positive. Each
2φ_j is noncritical as well. These phases are defined on the original
q-coordinate disk; arbitrary smooth extensions beyond neighborhoods
of their amplitude supports play no role.

This proves the finite decomposition in the statement, with a fixed
number M and fixed phases for the small ball and, by scaling, for all
r∈R_A. All phase constants are selected before N. No limiting number
of carriers, changing wall, or generic noncollision assumption is used.
The coefficients retain all derivatives of the specified r; they are
not claimed uniformly bounded in C^m on a merely C0 bounded set.

### 6b. The actual outgoing DtN, including all lower-order terms

Write Φ_±(X)=exp(±ik|X|)/(4π|X|), so (Δ+k²)Φ_±=-δ. On Γ set

    S_± f(x)=∫Γ Φ_±(x-y)f(y)dS_y,
    C_± f(x)=∫Γ ∂ν_y Φ_±(x-y)f(y)dS_y.                        (6b.1)

C_± here denotes the locally integrable boundary double-layer kernel,
not the commutator C defined later. All integrals use physical area.

Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*, current
112-page author PDF, §2.2, equations (2.2.1)–(2.2.9), printed pp.12–13,
https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf
(paper_id Taylor-dton), gives the smooth Laplace layer construction:
single and double layers have order -1, the single layer is elliptic,
and the boundary representation plus its parametrix gives the DtN
principal symbol. Its fundamental solution has the opposite sign,
and its solution region is a bounded interior. The following local
calculation supplies the signs, Helmholtz correction, and complete
exterior specialization here; no positive interior DtN is substituted.

In a chart κ(x), let g=(Dκ)^T Dκ, μ=sqrt(det g), and w=x-y.
The leading coordinate kernel of S_± is

    μ(x)/(4π sqrt(w^T g(x)w)).                                  (6b.2)

The two-dimensional Fourier transform of 1/(4π|w|) is 1/(2|ξ|).
For example, use |w|^(-1)=π^(-1/2)∫_0^∞ t^(-1/2)exp(-t|w|²)dt,
the Gaussian transform πt^(-1)exp(-|ξ|²/(4t)), and then the change
t=|ξ|²/(4s). The identity is distributional at ξ=0 and pointwise
away from zero. A linear change by g^(1/2) in (6b.2) cancels μ and
therefore gives

    σ_-1(S_±)(x,ξ)=1/(2|ξ|_g).                                 (6b.3)

The full local classification can be seen without an exterior model.
For w=rθ, the chord length is r times a positive smooth function
of (x,r,θ). Expanding the embedding, density, normal and exp(±ikr)
to each finite order gives homogeneous kernel terms of degrees
-1,0,1,... . The double-layer numerator
ν(κ(x-w))·(κ(x)-κ(x-w)) is O(r²), while the radial gradient factor
starts with r^-3; hence its expansion also starts at degree -1.
Fourier transforms of the homogeneous terms have degrees -1,-2,...
off ξ=0; polynomial terms contribute only distributions at ξ=0 and
smooth localized kernels. To control a remainder of size r^M with
|∂x^α∂w^β R_M|≤C_(α,β) r^(M-|β|), split it into r≈2^-l pieces.
Integration by parts in w gives for each piece

 |∂x^α∂ξ^β Rhat_(M,l)(x,ξ)|
    ≤C_(α,β,L) 2^[-l(M+2+|β|)](1+2^-l|ξ|)^(-L).               (6b.4)

Choose L>M+2+|β| and sum on the two sides of 2^-l|ξ|=1. The result
is C<ξ>^(-M-2-|β|). Cutoffs away from w=0 have arbitrary Fourier
decay. This proves S_±,C_±∈Ψ^-1_cl, the complete symbol bounds and
(6b.3). It also shows directly that the Helmholtz terms do not alter
the leading symbol. This is the smooth-boundary input of Taylor §2.2
specialized to the actual fixed surface, not a flat physical field.

Let Λ_± be the complete outgoing/incoming Dirichlet maps. The fixed
inverse in §4 gives Λ_+:C∞→C∞ continuously; complex conjugation
gives the incoming map. Smoothness and continuity up to Γ follow by
flattening its fixed charts, taking tangential difference quotients
in the Dirichlet equation, and recovering the second normal derivative
from its nonzero normal principal coefficient; iteration controls
every finite collar Sobolev norm by the boundary data and the fixed
H1 solution. These estimates concern this one smooth body.

For smooth f,g, bilinear Green's formula for their two outgoing
solutions on G∩B_R gives

    ∫Γ f Λ_+g dS = ∫Γ g Λ_+f dS.                               (6b.5)

The outer bilinear Wronskian tends to zero: the leading ik products
of two outgoing fields cancel, and the remaining surface integral is
O(R^-1). The incoming identity is the conjugate statement. Thus the
bilinear transpose relative to dS is Λ_±^t=Λ_±; the Hermitian
adjoint of Λ_+ is Λ_-, since Λ_-f=overline(Λ_+ overline f).
These are distinct notions of adjoint and are used accordingly below.

The complete exterior representation is

    E_±[f]=D_± f-S_±^pot Λ_± f in the whole own exterior,
    S_±Λ_±=-I/2+C_± on Γ.                                     (6b.6)

For the trace sign, flatten at a point with fluid t>0 and normal
+∂t. The leading kernel ∂ν_y(4π|x-y|)^(-1), integrated on the
tangent plane, has limit +1/2 from t>0. The curvature correction is
the integrable C_± kernel; the continuous single-layer trace and the
identity E_±[f]|Γ=f give (6b.6). Outgoing/incoming Green representation
follows by retaining the exterior sphere and taking its corresponding
radiation limit. Thus these formulas have the material normal of S.md.

Use the global left parametrix E of S_+ from 6a. Then

    Λ_+=E(-I/2+C_+)-R∞Λ_+,
    σ_1(Λ_+)=-|ξ|_g.                                          (6b.7)

The last term has a smooth kernel, with no assumption of nonresonance.
Indeed (6b.5) moves Λ_+ onto the second variable of the smooth kernel
of R∞. Continuity C∞→C∞ implies joint smoothness: derivatives in
the first variable are passed through this continuous map, and each
requested output seminorm is bounded by finitely many input seminorms.
Thus Λ_+∈Ψ^1_cl, with the complete global exterior correction retained.

Both S_+-S_- and C_+-C_- are smoothing: their free kernels come from
sin(k|x-y|)/|x-y|, a convergent smooth function of |x-y|², and its
normal derivative. Subtracting (6b.6) gives

 S_+(Λ_+-Λ_-)=(C_+-C_-)-(S_+-S_-)Λ_-.                         (6b.8)

The right side is smoothing by the same transpose argument. Apply E;
the additional R∞(Λ_+-Λ_-) term is smoothing as well. Consequently,
with entrywise conjugation understood,

    Λ_D=Λ_+=L+iK,
    L=(Λ_++Λ_-)/2∈Ψ^1_cl,   σ_1(L)=-|ξ|_g,
    K=(Λ_+-Λ_-)/(2i)∈Ψ^-∞.                                   (6b.9)

L and K are real operators, symmetric under the bilinear dS transpose.
They are also formally Hermitian on complex L2 because they are real.
No assertion that Λ_D itself is real or Hermitian is made. In particular
all radiative terms remain in K. Grubb Theorem 7.5 and the finite atlas
now give the H^(m+3)→H^(m+2) map used in §8.

### 6c. Exact double commutator in the single actual q chart

exec
/bin/bash -lc "pdftoppm -f 5 -l 7 -scale-to 1800 -png /tmp/r2a18-murthy.pdf /tmp/r2a18-murthy && sed -n '88,291p' ../fact_graph/facts/edce6d1507222d53.md && sed -n '119,134p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 713ms:
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.


exec
/bin/bash -lc 'pdftoppm -f 8 -l 17 -scale-to 1800 -png /tmp/r2a18-murthy.pdf /tmp/r2a18-murthy' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n 'B_\\*|\\\\mathcal B|weak|FF4|Gevrey|transverse|q_D' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

 succeeded in 2358ms:
codex
The reference checks are complete. I found no critical errors or gaps in the stated one-step theorem, including its output Gevrey order and uniform threshold. I’m using the report synthesis skill to write the final verification JSON.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0dacbebf755f905648df962b61b7d3f7d1645d58
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0dacbebf755f905648df962b61b7d3f7d1645d58
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0dacbebf755f905648df962b61b7d3f7d1645d58
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..0dacbebf755f905648df962b61b7d3f7d1645d58
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T101630Z_b318ea0a53a6/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
225,579
{
  "verification_report": {
    "summary": "Verified the statement and P.0–P.13 sequentially. No critical errors or gaps were found. The argument establishes the stated uniform one-step response for the independently fixed base and profile balls, with output Gevrey order s_+ and constants depending on the fixed physical data.\n\nP.1–P.5: The component-summed norm conversion includes the output dimension. The coefficient bounds, finite-order Dirichlet estimate, tangential factorial recurrence, and normal induction retain the solution's starting norm and all coefficient derivatives. The complete nonhomogeneous solver estimate includes the global trace load; the local DtN formula retains its tangential boundary contribution. These steps supply uniform local Gevrey bounds without assuming analytic moving walls or high-order solution bounds as input.\n\nP.6–P.8: The complete Green and FF4 kernels retain the full exterior inverse and the prescribed observer compacts. The real inverse-chart majorant and metric/area calculations provide common positive widths and lower bounds. The finite layer construction, coordinate changes, and forty corrections retain the exact remainder R^40 Lambda. The stated derivative budgets suffice for the required localized symbols, separated kernels, and radiative kernel.\n\nP.9–P.10: Physical-area transport gives exactly the required zero mean. The annular divergence construction and positive tensor decomposition supply one finite carrier list with uniform mixed-frequency separation. The skew-transpose identity and cosine averages give the stated quadratic coefficient, with every mixed carrier and the radiative contribution included. The complete compensated boundary jet consequently yields the response coefficient tau(i/4). The source Gevrey estimates give the uniform exponential first-jet decay; the full compensator has the claimed fixed-width order-s_+ bounds.\n\nP.11–P.13: The common analytic Taylor domain follows from the complete weak inverse. The mixed Hessian terms and cubic remainder give the epsilon^(1/2) N^(13/2) contribution in S13. The logarithmic frequency choice and threshold make all three error terms small for every sufficiently small prescribed epsilon. The order-gap threshold has exponent s_+/(s_+-s). The ambient isotopy, transverse-zero persistence, displacement-vector estimate, and reference regraphing preserve the claimed geometry and uniform widths.\n\nThe cited facts 710f3a7e2925744b, 9c6765dbbdd8695f, edce6d1507222d53, and 91c17995419db195 were checked against their stated scopes; no inherited unproven narrowing premise was found. R16 is not used as an accepted predecessor. External theorem searches were performed first and returned no exact matches. Primary-source checks then confirmed the cited boundary-regularity theorem and recurrences in [Murthy, pp.356–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf), the mapping/composition/parametrix inputs in [Grubb, Theorems 7.5, 7.13 and 7.18](https://web.math.ku.dk/~grubb/dist7n.pdf), and the smooth-layer mechanism in [Taylor, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof supplies the exterior Helmholtz sign adaptation and uniform quantitative bounds internally. No P1, P3, P5, or P6 violation was identified.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
