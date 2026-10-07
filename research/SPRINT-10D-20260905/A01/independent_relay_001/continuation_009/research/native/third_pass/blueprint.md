# Third-pass working research blueprint

Terminal verdict: **CHECKPOINT**. This is an incomplete original-target research packet, not a verified proof. Neither alternative A nor B is established. The four complete scoped arguments below retain their hypotheses and limitations. Author-side reviews do not replace a fresh service check. No whole-original verifier was called.

RH_MODE=RETHLAS_ONLY; problem_id=relay001/continuation_009_third_pass.

Read RESULT.md and RETAINED_COMPARISON.md for the retained-proof comparison. The original target is reproduced verbatim in the last theorem section.



---

<!-- Complete source packet: BOREL_FLAT_FAMILY.md -->

# One smooth flat two-boundary family from compatible formal data

RH_MODE = RETHLAS_ONLY. Mathematical role: GPT-6 Astra / ultra, inherited.
Problem id: `relay001/continuation_009_third_pass`.
History: the third-pass input, its direct new references, M51 sections 1–7,
and the main retained all-finite-orders proof through section 7. These are
mathematical inputs, not certification verdicts. This is a complete **scoped
conditional candidate**, for a fresh controller check. It is not a proof of
either original alternative. No whole-original verifier has been called.

The construction below proves the optional Borel proposal with one necessary
precision: the correction to the prescribed affine incidence has a finite
smooth harmonic density at nonzero parameters; the full incidence includes
the prescribed plane-wave Dirac density and is distribution-Herglotz.

## Conventions and the exact dependency boundary

Fix any real k>0 and d in S2, and write p(x)=exp(ik x·d). Complex distribution
pairings are linear in the test function, and

    E_k mu(z)=<mu(omega), exp(ik z·omega)>.

Let 0<r_*<a<b. Write X={x in R3: |x|>r_*}. All outgoing coefficients below
are actual smooth Helmholtz solutions on this common X, not merely formal
outgoing germs. Far fields use one fixed normalization.

The formal-data hypotheses are:

1. U0 is an entire Helmholtz field, U0=E_k mu0 for some distribution mu0,
   and U0(a theta)=U0(b theta)=0. Its outgoing part is zero.
2. v1=p-U0. For every n>=2, vn is a globally smooth solution of
   (Delta+k^2)vn=0 on R3. Lemma 1 supplies its entire complex extension.
3. For n>=1, sn is smooth on X, solves Helmholtz, is outgoing, and has its
   actual smooth far field sn^infinity. Set Un=vn+sn.
4. For R=a,b and n>=1, f_(R,n) is a real-valued C-infinity function on S2.
5. Every coefficient of the following two formal traces is zero:

       [sum_(j>=0) t^j Uj]((R+sum_(n>=1)t^n f_(R,n))theta), R=a,b.       (H)

Here U0 is as in item 1. At any fixed coefficient order, (H) means only
the finite chain-rule expression built from the indicated spatial derivatives
and graph coefficients. No convergence of either formal series is assumed.

The relevant retained allorder proof gives a method for obtaining such data
from its specified seed, with stronger angular estimates. This packet does
not reconstruct the upstream first-order numerical inverse/certificate, and
does not declare that optional seed certified. Items 1–5 are explicit
hypotheses of the scoped theorem. They are not assumptions inserted into the
original fixed-plane uniqueness problem.

The auxiliary dipole application has k=1, U0=j1(r)(theta_x+i theta_y), and
a,b the first two positive roots of j1. Then item 1 holds with a finite smooth
density. On a<r<b, Re U0 and Im U0 are orthogonal in L2 and have the same
strictly positive norm: their cross angular integral is zero, their squared
angular integrals equal 4pi/3, and j1 is not identically zero there.

# lemma lem:finite_regular_approximation

## statement

Every globally smooth solution v of (Delta+k^2)v=0 on R3 extends holomorphically
to C3 and is the limit, with all complex derivatives on each complex compact,
of finite spherical regular-wave sums. Each finite sum is E_k of a smooth
finite spherical-harmonic density.

## proof

Choose an orthonormal complex spherical-harmonic basis Y_lm. The angular
coefficient of v(r theta) solves the radial Helmholtz equation. Smoothness
at the origin excludes the singular solution y_l, so it is c_lm j_l(kr)
with a constant c_lm. Completeness of the spherical harmonics recovers v
from these coefficients on every real sphere; smooth angular Fourier
convergence follows by repeatedly applying the spherical Laplacian.

Put E_l=(2l+1)!!. The full defining regular series is

    j_l(w)=w^l/E_l * sum_(q>=0) (-w^2/2)^q /
                         [q! product_(s=1)^q (2l+2s+1)].              (1)

For each fixed positive R, its factor after (kR)^l/E_l differs from one
in absolute value by at most exp((kR)^2/[2(2l+3)])-1. This is <=1/2 for
all sufficiently large l. Thus angular L2 projection on |x|=R gives

    |c_lm| <= 2 ||v(R·)||_(L2(S2)) E_l/(kR)^l                         (2)

in that tail, uniformly in m. Only finitely many smaller l are excluded.

The solid harmonic H_lm(z), restricting to r^l Y_lm(theta), has the integral

    H_lm(z)=E_l/(4pi l!) int_S2 (z·omega)^l Y_lm(omega) dOmega.        (3)

One checks the constant by the degree-l harmonic projection of
(z·omega)^l on real z; both sides are polynomials, so the equality extends
to complex z. Cauchy–Schwarz gives
|H_lm(z)| <= E_l |z|^l/(sqrt(4pi) l!). Multiplying by the entire series
in z·z obtained from (1) therefore bounds the regular wave on |z|<=M by

    |j_l(kr)Y_lm(theta)| <= (kM)^l/(sqrt(4pi) l!)
                                  exp(k^2 M^2/[2(2l+3)]).          (4)

This notation at complex z means its polynomial-times-entire-series
extension, so there is no choice of a complex square root or polar angle.
Moreover

    E_l/l! = (2l+1) binom(2l,l)/2^l <= (2l+1)2^l.

Choose the real radius R>2M in (2). Equations (2)–(4), summed over the
2l+1 values of m, give a geometric majorant times a fixed polynomial in l.
There is therefore normal convergence on every complex ball. Cauchy
estimates on larger balls give normal convergence of each fixed complex
derivative. The limit equals v on real spheres by the original angular
expansion and extends through the origin. Each summand is Helmholtz, so
the limit is too.

Finally the Funk–Hecke/plane-wave identity, with these conventions, is

    int_S2 exp(ik x·omega)Y_lm(omega)dOmega
                           =4pi i^l j_l(k|x|)Y_lm(x/|x|).           (5)

It follows either by angular projection of the exponential or by its
power series and the harmonic projection used in (3). Hence a finite sum
with coefficients c_lm has density
(4pi)^(-1) sum i^(-l)c_lm Y_lm. This proves the assertion. ∎

# lemma lem:flat_finite_wave_interpolation

## statement

For each entire Helmholtz field v there is a smooth curve V(t) in the
compact-open holomorphic topology, for |t|<1/4, with V(0)=v, such that
V(t)-v is flat at zero after every fixed number of parameter and complex
spatial derivatives. For every t!=0, V(t) is a finite regular-wave sum.

## proof

Use increasing seminorms

    p_j(w)=max_(|alpha|<=j) sup_(|z|<=j) |partial_z^alpha w(z)|,
    j>=1.

By Lemma 1 choose a finite sum P_j with p_j(P_j-v)<=2^(-j^2).
Choose a nonnegative smooth eta supported in [1/2,2], positive in the
interior, and flat at both endpoints. For 0<|t|<1/4 define

    w_j(t)=eta(2^j |t|)/sum_(i>=1)eta(2^i |t|),
    V(t)=sum_(j>=1)w_j(t)P_j.                                         (6)

The denominator is positive. At every nonzero t only at most three
indices occur, and the sums are locally finite away from zero. An active
index satisfies |j-log2(1/|t|)|<=1. On each dyadic fundamental interval,
rescale t by its dyadic length. The denominator becomes a finite smooth
positive function on a fixed compact interval; its minimum is positive.
Differentiating the quotient then gives, for each fixed q,

    |partial_t^q w_j(t)| <= C_q |t|^(-q)                              (7)

on its support, uniformly in j. The same calculation holds on the
negative half-line. The endpoint flatness makes all joins smooth.

Since sum w_j=1, for every fixed p_m, q and L, for sufficiently small |t|
all active j>=m and

    p_m(partial_t^q(V(t)-v))
           <=3 C_q |t|^(-q) max_active_j 2^(-j^2)
           <=C_(m,q,L)|t|^L.                                        (8)

For q>0 use sum partial_t^q w_j=0; for q=0 subtract v directly. The last
bound holds because j=log2(1/|t|)+O(1). Define V(0)=v. Difference quotients
and (8), inductively in q, show differentiability in every seminorm and
V^(q)(0)=0 for q>=1. This proves the full curve assertion, including
complex compact topology, without any uniform bound on the density. ∎

# lemma lem:simultaneous_borel_estimate

## statement

The data in items 1–4 have a simultaneous smooth Borel realization with
the exact affine incident part U0+t(p-U0), the given outgoing/graph first
coefficients, the prescribed higher jets, and finite-harmonic incident
correction at every nonzero parameter. It is smooth on common field
collars and in the actual outgoing far-field topology.

## proof

For n>=2 apply Lemma 2 to vn and call the curve Vn(t). Fix T=1/8.
For the outgoing coefficient space use the increasing seminorms

    q_j(s)=||s||_(C^j(K_j)) + ||s^infinity||_(C^j(S2)),
    K_j={r_*+1/(j+1)<=|x|<=r_*+j+1}.

These compact annuli exhaust X. They include, eventually, any chosen
fixed inward and outward collars of the two spheres. Real graph seminorms
are the usual C^j norms on S2. On the product of incident, outgoing and
the two graph spaces put

    P_j(v,s,f_a,f_b)=p_j(v)+q_j(s)+||f_a||_(C^j)+||f_b||_(C^j).

Define the smooth product curve

    F_n(t)=(Vn(t),sn,f_(a,n),f_(b,n)).

For each n>=2 the finite number

    M_n=1+max_(1<=j<=n, 0<=h<=n) sup_(|t|<=T) P_j(F_n^(h)(t))        (9)

exists. This is where each coefficient's own constants enter. No
uniform-in-n analytic majorant is assumed.

Choose a real smooth chi with chi=1 on [-1/2,1/2] and chi=0 outside
[-1,1]. For 0<delta<=min(T,1), Leibniz's formula gives, for j<=n and
q<=n-1,

    sup_t P_j(partial_t^q[t^n chi(t/delta)F_n(t)])
                                      <=C_n M_n delta^(n-q).        (10)

Indeed a summand with a derivatives on t^n, b on chi, and c on F_n has
a+b+c=q and is bounded on |t|<=delta by

    q!/(a!b!c!) * n!/(n-a)! * ||chi^(b)||_infinity
                       * M_n delta^(n-a-b)
    <=that constant * M_n delta^(n-q).

The last inequality uses delta<=1 and c>=0. Sum the finitely many
constants and maximize over q<=n-1 to obtain an explicit finite C_n.
Outside the support the summand and all derivatives are zero. Choose
successively

    0<delta_n<min(T/2,2^(-n),delta_(n-1)/2),
    C_n M_n delta_n <=2^(-n).                                      (11)

For n=2 omit the previous delta. Equations (10)–(11) ensure

    sup_t P_j(partial_t^q[t^n chi(t/delta_n)F_n(t)])<=2^(-n)
                     whenever j<=n and q<=n-1.                     (12)

Now set

    I(t)=U0+t(p-U0)+sum_(n>=2)t^n chi(t/delta_n)Vn(t),
    S(t)=t s1+sum_(n>=2)t^n chi(t/delta_n)sn,
    h_R(t)=t f_(R,1)+sum_(n>=2)t^n chi(t/delta_n)f_(R,n).             (13)

For fixed j,q, all terms n>=max(j,q+1,2) obey the summable bound (12).
The omitted terms are finite smooth curves. Thus every parameter
derivative converges uniformly in every fixed field, graph and far-field
seminorm on [-T,T]. Uniform convergence of a function and its successive
derivatives gives a C-infinity curve: this follows successively by the
fundamental theorem of calculus in each complete ambient Banach space
of derivatives on a compact. The compatible limits give the asserted
Fréchet smoothness. Restricting holomorphic curves to real compacts
also gives all mixed real spatial and parameter derivatives.

At any t!=0, only finitely many n have |t|<delta_n. Consequently I(t)
is an actual entire Helmholtz field, S(t) is a finite sum of actual
outgoing fields on the common X, and its actual far field is the same
finite sum of sn^infinity. At zero I(0)=U0 and S(0)=0. Hence outgoingness
holds at every parameter; it has not been inferred from coefficientwise
Sommerfeld asymptotics. The uniform sums in q_j prove smoothness of
the actual farfield curve as well as of its common collar fields.

For a fixed n, chi(t/delta_n)=1 near zero, and Vn(t)=vn plus a flat
curve. Thus t^n chi(t/delta_n)F_n(t) has just its prescribed degree-n
jet: its q-th derivative at zero is zero unless q=n, and at q=n it is
n! times (vn,sn,f_(a,n),f_(b,n)). Termwise differentiation at zero is
legitimate by (12), for every fixed q. Therefore

    I^(n)(0)=n!vn, S^(n)(0)=n!sn,
    partial_t^n h_R(0)=n!f_(R,n), n>=1,                             (14)

with I(0)=U0, and the defined v1=p-U0.

For t!=0, each active Vn(t) is itself a finite sum from Lemma 2.
Its finite sum in (13) has a smooth finite-harmonic density lambda_t.
Thus

    I(t)=E_k[(1-t)mu0+t delta_d+lambda_t], t!=0;
    I(0)=E_k mu0.                                                   (15)

This proves pointwise distribution-Herglotz membership. It does not
assert smoothness or boundedness of these densities in D'(S2).
For a finite-harmonic mu0, the full density in (15) generally is not
smooth, owing to t delta_d. The finite-harmonic claim applies to the
correction lambda_t. ∎

# lemma lem:flat_boundary_and_graphs

## statement

For the construction (13), there is a common epsilon>0 on which
Gamma_R(t)={(R+h_R(t,theta))theta} bound distinct strictly nested
admissible smooth obstacles D_R(t). If (H) holds, then

    r_R(t,theta)=[I(t)+S(t)]((R+h_R(t,theta))theta)

is C-infinity and flat at zero in every C^m(S2), after every fixed
number of parameter derivatives.

## proof

The real curves h_R are C-infinity and h_R(0)=0. Choose eta>0 smaller
than (a-r_*)/3 and (b-a)/4. Decrease epsilon so that
||h_a(t)||_infinity+||h_b(t)||_infinity<eta for |t|<=epsilon.
Then both radii remain above r_*, stay in fixed disjoint collars,
and their pointwise gap is at least b-a-eta>0.

For any positive smooth radius rho(theta), the map theta->rho(theta)
theta is an embedding: radial projection gives its inverse on the image,
and for tangent xi its differential has norm squared
rho^2|xi|^2+(d rho[xi])^2>0 when xi!=0. The set consisting of the origin
and 0<r<rho(theta) is open (it contains the minimum-radius ball), bounded,
has exactly this smooth boundary, and has connected exterior. Indeed
every exterior point can be moved radially to a sphere beyond the maximum
radius, and that sphere is connected. The positive gap gives strict
inclusion of the inner closure in the outer obstacle. Hence both satisfy
the original admissibility definition, for these auxiliary incidences.

Put U(t)=I(t)+S(t). Lemma 3 gives joint C-infinity regularity of U on
the common real collars. The composition with the jointly smooth graph
is therefore jointly C-infinity. More explicitly, any mixed derivative
of fixed finite order is a finite chain-rule sum of spatial derivatives
of U and parameter/angular derivatives of h_R, all on fixed compact
sets. The uniform seminorm convergence in Lemma 3 justifies each such
operation.

Its n-th parameter derivative at zero is precisely n! times the finite
formal coefficient in (H), because (14) gives the same finite jets.
It is therefore zero for every n. Taylor's theorem in C^m(S2), applied
to partial_t^q r_R, gives, for every fixed q,m,L>=0,

    ||partial_t^q r_R(t)||_(C^m)<=C_(q,m,L)|t|^L,
                                     |t|<=epsilon_(q,m,L).         (16)

For L>=1 use the integral remainder of order L; for L=0 use continuity.
This is one fixed family on one common epsilon interval. The constants
and smaller estimate intervals may depend on the displayed finite
indices; there is no limit in truncation order. ∎

# lemma lem:actual_smooth_scattering_transfer

## statement

For the smooth positive radial graphs above, the outgoing
Dirichlet-to-far-field operator L_R(t) is a C-infinity operator curve
from C^(1,alpha)(S2) to C^m(S2), for every fixed m and 0<alpha<1,
on one sufficiently small interval. Its derivatives of each fixed
order are bounded on compact parameter subintervals. Consequently
flat pulled-back boundary data give flat actual far fields, including
all fixed parameter and observation derivatives.

## dependency, exact imported theorem and applicability

Source: Dalla Riva, Luzzini and Musolino, *Multi-parameter analysis of the
obstacle scattering problem*, paper_id `DLM2022_PertHelm`, theorem_id
`Theorem 4.1`, arXiv `2110.05393v2`.
[Primary paper](https://arxiv.org/abs/2110.05393).

Its complete applicable statement is: fix 0<alpha<1 and a bounded
connected C^(1,alpha) reference domain Omega with connected exterior.
Let A consist of injective C^(1,alpha) boundary maps with injective
differential. For bounded open Omega0 and maps whose exterior contains
closure(Omega0), the unique outgoing exterior Dirichlet solution with
boundary datum g composed with the inverse boundary map, restricted to
closure(Omega0), is jointly real analytic in that map, k with Im k>=0,
and g in C^(1,alpha), with values in C2(closure(Omega0)). Analyticity at
the closed k-half-plane means local analytic continuation.

Here choose Omega=B_R, phi_t(R theta)=(R+h_R(t,theta))theta, fixed real
k>0, and a fixed annulus surrounding a sphere beyond both graphs.
The lemma above verifies all geometry assumptions. This connected-domain
theorem is used only for these balls, not to restrict the original target.

The downloaded PDF and extracted text are in the new `refs/borel`
directory. The proof was read, including its layer-potential inverse
(Propositions 3.1–3.4) and Theorem 4.1. It works by an invertible combined
layer operator and analytic inversion, without excluding interior
Dirichlet eigenfrequencies. It is a direct-problem theorem and supplies
no injectivity for the inverse obstacle problem.

## proof

Identify g on the reference sphere with g(theta). Apply the imported
theorem to a fixed closed annulus A containing a sphere S_M of radius
M>b+1, with a slight exterior margin. Its solution map

    B(phi,g)=u[phi,k,g]|A

is real analytic into C2(A), and is linear in g. Its derivative with
respect to g is thus the bounded operator B(phi,·) itself, independent
of g. Differentiation of the analytic map shows that phi->B(phi,·)
is real analytic in operator norm from C^(1,alpha) to C2(A).
Composing with the smooth phi_t proves C-infinity operator dependence
on t and locally bounded derivatives. Smoothness of phi_t in that
Banach norm follows from its C-infinity sphere seminorms (C2 embeds
continuously into C^(1,alpha)).

For an outgoing Helmholtz solution, Green's representation at S_M
gives its far field in the usual exp(ikr)/r normalization:

    Fw(hat x)=1/(4pi) int_(S_M)
       [w(y) partial_(nu_y) exp(-ik hat x·y)
                      -partial_nu w(y) exp(-ik hat x·y)] dS_y.      (17)

This follows from Green's identity with exp(ik|x-y|)/(4pi|x-y|)
in the exterior, then its uniform large-|x| expansion for bounded y.
The outgoing outer-sphere term vanishes in that identity. Every
observation derivative of the two kernels in (17) is bounded on
S2 times S_M; hence (17) defines a bounded map F:C2(A)->C^m(S2)
for each m. A different common normalization changes just a fixed
nonzero factor. Therefore L_R(t)=F B(phi_t,·) has all the asserted
operator properties, including every finite observation norm.

If g(t) is flat in C^(1,alpha), Leibniz's formula gives

    partial_t^q[L_R(t)g(t)]
          =sum_(j=0)^q binom(q,j)L_R^(j)(t)g^(q-j)(t).              (18)

Each fixed operator factor is bounded and each datum factor is flat.
Thus the result is O(|t|^L) in C^m for arbitrary fixed L. Formula
(18) proves flatness of parameter derivatives as well; a bound only
on undifferentiated scattering would not establish that assertion. ∎

# lemma lem:physical_flatness_does_not_mean_equality

## statement

There is an explicit auxiliary smooth family with distinct admissible
constant nested obstacles, pointwise distribution-Herglotz incidence,
and full complex far-field difference flat at zero but nonzero at
every nonzero parameter. This tests the flatness-to-equality inference;
it does not meet the prescribed nonzero first jet v1=p-U0.

## proof

Take k=1, U0=j1(r)(theta_x+i theta_y), p=exp(ix_z), and the constant
balls B_a and B_b at the first two positive roots of j1. Define

    tau(t)=exp(-1/t^2) for t!=0, tau(0)=0,
    I(t)=U0+tau(t)p.

Both balls have zero scattered field under U0. The incidence is
entire, distribution-Herglotz, and smooth with all higher jets zero.
Scattering is linear, so its actual far-field contrast is

    tau(t) [F_(B_a)(p)-F_(B_b)(p)].                                 (19)

This bracket is nonzero. The plane wave's degree-zero radial term is
j0(r). For B_R its scattered degree-zero radial coefficient is
-j0(R)/h0(R), where h0=j0+i y0 never vanishes on R>0. Thus equality
of the two degree-zero far fields would imply

    j0(a)y0(b)-j0(b)y0(a)=0.

The left side is sin(b-a)/(ab). Write a=pi+delta1,
b=2pi+delta2, with tan(delta_i)=i pi+delta_i and 0<delta_i<pi/2.
Since tan(delta)-delta is strictly increasing, delta2>delta1;
therefore pi<b-a<3pi/2 and the sine is nonzero. The degree-zero
far-field multiplier from h0's outgoing asymptotic is also nonzero.
This proves (19) is nonzero for every t!=0, while it and all its
parameter/observation derivatives are flat. ∎

## Scope, first open arrow, and reproducibility

This packet proves a formal-to-smooth-flat realization statement.
It cannot promote a smooth flat residual to zero: the preceding exact
auxiliary countertest makes that inference false. It neither proves
nor refutes an exact correction theorem with additional assumptions.
Even exact two-boundary zeros under the varying incidence would leave
the original coefficient-one fixed plane wave to be reached while
retaining distinct admissible boundaries. No such endpoint is asserted.

The first open arrow for this route is exactly:

    one smooth compatible auxiliary family with flat boundary residual
        => an exact two-boundary zero family with the required incidence control.

The original target is still alternative A or B in
`data/relay001/continuation_009_third_pass.md`; its hypotheses have not
been narrowed. A scoped statement must not replace that final target.

To reproduce: read the input and the named complete proofs; follow
(1)–(18) and the formal data items 1–5. The construction chooses finite
partial sums and positive cutoffs by proved existence inequalities,
not by a claimed numerical computation. The source acquisition script
and log are in `logs/.../borel`. Existing Poppler produced the extracted
paper text. No computational certificate, runtime installation, formal
proof, native whole-problem verification or final independent audit is
claimed. A fresh scoped review remains a controller action.

# theorem thm:borel_flat_actual_family

## statement

Assume precisely formal-data items 1–5 above. Then there are epsilon>0,
one C-infinity entire incident-field curve I(t), one C-infinity curve
S(t) of actual outgoing Helmholtz fields on the common X, and two real
C-infinity radial graph curves Gamma_a(t), Gamma_b(t), for
|t|<epsilon, with the following properties:

* I(t) has exactly the prescribed jets n!vn, with I(0)=U0 and
  I'(0)=p-U0; it is smooth on all complex spatial compacts. The affine
  part U0+t(p-U0) is retained exactly.
* I(t) is distribution-Herglotz at every parameter. For t!=0 the
  correction I(t)-U0-t(p-U0) has a finite smooth harmonic density.
* S(t) has exactly jets n!sn and is smooth both on every real compact
  of X and in its actual C-infinity far-field topology; outgoingness
  holds at each parameter.
* The graphs have exactly jets n!f_(R,n), and bound bounded smooth
  strictly nested obstacles with connected exteriors on this one
  parameter interval. U(t)=I(t)+S(t) is smooth on fixed collars of
  both moving boundaries. Its two boundary residuals are flat.
* Let u_(R,t)^s be the actual physical outgoing scattered field for
  D_R(t) under this common auxiliary incident I(t). For every fixed
  q,m,L>=0 its full complex far-field contrast satisfies

      ||partial_t^q[(u_(a,t)^s)^infinity
                    -(u_(b,t)^s)^infinity]||_(C^m(S2))
                                      <=C_(q,m,L)|t|^L             (20)

  for sufficiently small |t|. This is one family flat to all orders,
  not a separate family for each finite order.

No exact equality at a nonzero parameter, no analytic parameter
dependence, no smooth density-distribution curve, and no realization
of the original fixed-plane alternative are conclusions of this theorem.

## proof

Lemmas 1–3 produce the actual fields, all topologies and exact jets;
Lemma 4 supplies the admissible graphs and residuals r_R. By Lemma 5
let e_R(t) be the unique outgoing solution exterior to D_R(t) with
boundary datum -r_R(t). Then

    I(t)+S(t)+e_R(t)

solves Helmholtz, has zero total boundary value, has entire incident
part I(t), and has outgoing scattered part S(t)+e_R(t). Uniqueness
of the exterior Dirichlet problem therefore identifies it with the
actual total scattering field. The two actual scattered fields
share the same S(t). Their far-field difference is exactly

    L_a(t)[-r_a(t)]-L_b(t)[-r_b(t)].                                (21)

Flatness (16), the continuous inclusion C2(S2)->C^(1,alpha)(S2),
and the differentiated estimate (18) prove (20). This completes
the conditional scoped proof. ∎

Terminal verdict for the original problem: **CHECKPOINT**.


---

<!-- Complete source packet: FLAT_CORRECTION_ATTACK.md -->

# Flat correction at the dipole shell: an exact range test and two parameter countertests

RH_MODE = RETHLAS_ONLY. Model policy: gpt-6-astra / ultra. Visibility: the current third-pass input, its direct references, and the explicitly supplied complete proofs. This is an independent, bounded auxiliary investigation. It is not a proof of either original fixed-plane alternative. No whole-problem verifier was called.

The new result is a necessary and sufficient range criterion for a block of the **full linearized operator with arbitrary real shape corrections and arbitrary entire incident corrections**. It gives (i) analytic, resonance-compatible flat data outside the range; (ii) a smooth-flat family whose every value has a finite-Herglotz preimage but which has no continuous preimage family in the required global-entire topology. A separate construction exactly removes an actual flat boundary defect in a phase-aligned subclass. These statements distinguish failure of a universal inverse from failure of the particular correlated residual in the proposed Borel construction.

## Scope and definitions

Use auxiliary frequency one. Let a<b be the first two positive zeros of j_1, let Ψ(θ)=θ_x+iθ_y, z=θ_z, and let U_0(x)=j_1(r)Ψ(θ). Write κ_R=j_1'(R)=cos R, R=a,b. Let j_l,y_l be spherical Bessel functions and h_l=j_l+i y_l. Let E_l=(2l+1)!! and D_l=(2l-1)!!.

Let E be the space of globally smooth entire Helmholtz solutions v on R^3, with the C-infinity compact-open topology. Let O_a be the space of outgoing Helmholtz solutions s for r>a, smooth up to r=a. In the parameter statements we require at least continuity of s|_{r=a} in L^2; the usual smooth outgoing topology is stronger. Let H be the subspace of E consisting of distribution-Herglotz fields

    v(x)=<g(ω), exp(i x·ω)>,  g in D'(S^2).

The linearization of the two pulled-back boundary traces at (U_0,a,b) is

    L(v,s,f_a,f_b)_R = (v+s)(Rθ)+κ_R Ψ(θ)f_R(θ),       (1)

where each f_R is an arbitrary real C-infinity function. The freedom in f is not restricted to a finite-dimensional class. All range statements below refer to (1); none asserts a nonlinear inverse near a deformed shell.

## Dependencies inspected and used

1. The direct reference `YOUR_FROZEN_SECOND_PASS_FORMAL_EXTENSION.md`, lemma `shell_resonances`, gives Δ_l=j_l(a)y_l(b)-j_l(b)y_l(a)≠0 exactly for l≠1. Its complete phase proof was read. For clarity, a<b obey π<b−a<3π/2. If α_l is a continuous argument of h_l, then α_l'=1/(r²|h_l|²)>0. The finite formula r²|h_l|²=Σ_{m=0}^l c_{lm}r^{-2m}, c_{l0}=1 and c_{l,m+1}/c_{lm}=(2m+1)(l(l+1)−m(m+1))/(2m+2), shows α_l'<α_1' for l≥2. The α_1 increment between its successive j_1 zeros is π; the α_l increment is strictly between 0 and π for l≥2; the l=0 increment is b−a. This proves the claim without a finite spectral cutoff.
2. Primary source `paper_id=NIST_DLMF_10_19`, `theorem_id=10.19.1–10.19.2`, no arXiv id, [large positive order at fixed nonzero argument](https://dlmf.nist.gov/10.19): J_ν(R)~(2πν)^(-1/2)(eR/(2ν))^ν and Y_ν(R)~−(2/(πν))^(1/2)(eR/(2ν))^(−ν). With j_l(R)=sqrt(π/(2R))J_{l+1/2}(R), and similarly y_l, the exact instance used is

       j_l(R)=R^l/E_l (1+o(1)),
       y_l(R)=−D_l R^(−l−1)(1+o(1)),
       Δ_l=(b/a)^l/[a(2l+1)](1+o(1)).                 (2)

   Only fixed positive radii are used in these asymptotics. Their derivation from the defining series and connection formulas is the source's indicated derivation; the elementary regular-wave series also gives all upper bounds on fixed spatial compacts used below.
3. Primary source `paper_id=Barcelo_FolchGabayet_Luque_PerezEsteva_Vilela_2020`, `arXiv_id=2004.01508`, `theorem_id=Section 1.1, equations (21),(22),(25)`; [paper](https://arxiv.org/abs/2004.01508). The complete used statement is: a spherical harmonic series is a distribution on S^(d−1) iff its coefficients have at most polynomial growth; its Fourier extension has the corresponding regular Bessel expansion. Here d=3 and the extension uses the plus sign exp(i x·ω); changing the paper's Fourier sign only changes unit complex factors and does not affect coefficient growth. The paper and extracted text are retained under the permitted reference directory; Section 1.1, the proof of Theorem 1.2, and the proof of Corollary 1.11 were read. A short direct proof of the precise coefficient consequence is included below. The paper's additional weighted integral characterizations are not used.
4. Primary source `paper_id=NIST_DLMF_14_7`, `theorem_id=14.7.19`, no arXiv id: Σ_{l≥0}η^l P_l(z)=(1−2ηz+η²)^(-1/2) for |η|<1 and −1≤z≤1; differentiation is legitimate locally uniformly. [Source](https://dlmf.nist.gov/14.7). The counterexamples could instead be defined by their convergent series, so this identity is only an explicit closed form.

The retained all-order proof's fixed-trace interpolation obstruction was inspected. The result here adds arbitrary real graph freedom, gives an exact range equivalence, and tests parameter continuity even when every parameter value is in the range. No prior audit verdict is used as a premise.

# lemma FC1: coefficient criteria

## statement

Put Y_l(θ)=Ψ(θ)P_l'(z), l≥1, so Y_l is a degree-l, azimuthal m=1 spherical harmonic, and

    N_l=||Y_l||²_L²(S²)=4π l(l+1)/(2l+1).

A regular m=1 field v=Σ z_l j_l(r)Y_l has an entire realization iff z_l/E_l decreases faster than every geometric sequence. It is distribution-Herglotz iff z_l has at most polynomial growth. For s=Σ d_l h_l(r)Y_l in O_a, its coefficients d_l h_l(a) are rapidly decreasing. The last assertion is a necessary condition, and the usual outgoing Dirichlet spherical series gives its converse.

Here `supergeometric` means sup_l T^l|c_l|<∞ for every T>0. Polynomial normalization factors such as sqrt(N_l) do not change any of these classes.

## proof

The associated Legendre identity and its differential equation show that Y_l has degree l. Integration by parts in the Legendre equation gives ∫_{−1}^1(1−z²)(P_l')² dz=2l(l+1)/(2l+1), hence the norm formula.

Projecting a Helmholtz field onto Y_l gives the radial spherical-Bessel ODE. Smoothness at the origin excludes y_l and leaves z_l j_l; the outgoing condition leaves d_l h_l in the exterior. Orthogonality implies, on any fixed radius r,

    |z_l j_l(r)|sqrt(N_l)≤||v(r·)||_L².

For all large l, (2) bounds |j_l(r)| below by r^l/(2E_l). Since r is arbitrary, z_l/E_l is supergeometric. Conversely the regular solid-harmonic series for j_l(r)Y_l has, on any fixed real or complex spatial compact, a bound C_K^l/E_l times a fixed polynomial in l. One obtains this directly by inserting the defining series of j_l and the homogeneous harmonic polynomial r^lY_l; its degree-l polynomial on a complex compact has at most geometric growth relative to its real-sphere norm. Supergeometric z_l/E_l therefore gives normal convergence with all spatial derivatives on each compact, including at the origin.

For a distribution g on the compact sphere, finite distribution order gives |<g,Y_l/||Y_l||>| bounded by a polynomial in l, because every fixed derivative norm of normalized spherical harmonics has polynomial growth. Conversely any polynomially bounded coefficients act continuously on C-infinity test functions, whose coefficients decay faster than any power; summing degree multiplicities still converges. The plane-wave integral identity

    ∫_S² exp(i x·ω)Y_l(ω)dω=4π i^l j_l(r)Y_l(θ)

then proves the Herglotz assertion. This also derives the precise paper consequence being used.

Finally, smoothness of s(a·) gives rapid decrease of its spherical coefficients. For the converse, the outgoing series is the exterior solution of its smooth Dirichlet data; equivalently h_l(r)/h_l(a) and each fixed radial derivative are bounded by a polynomial in l on a fixed annulus a≤r≤M, and decrease geometrically on annuli bounded away from a. The estimates follow from the Bessel recurrence and (2), uniformly on such compact radial intervals, or from the finite formula for h_l. Thus all local derivatives converge and the outgoing solution has the stated trace. ∎

# theorem FC2: exact range of a shape-invariant phase block

## statement

Let q_l be real and rapidly decreasing, l≥2, and prescribe

    Q_a=0,  Q_b=iΣ_{l≥2}q_l Y_l.                       (3)

Then Q belongs to the range of L with v∈E, s∈O_a, and arbitrary real smooth f_a,f_b **iff q_l is supergeometric**. It belongs to that range with v∈H **iff E_l b^(−l)q_l has at most polynomial growth**.

These data have zero degree-one projection at both boundaries, so they satisfy the entire degree-one shell resonance condition before using shape freedom. They therefore satisfy also the weaker weighted-current compatibility after real shape freedom.

## proof

Project (1) onto azimuthal m=1. Since multiplication by Ψ raises azimuthal index by one, the m=1 projection of Ψ f_R is Ψ times the azimuthal average of f_R. That average is real. Expansion in the real polynomial basis P_l'(z) consequently has real coefficients. **Thus arbitrary real shape corrections do not affect the imaginary m=1 coefficients.** Other angular sectors cannot change this conclusion.

Write the m=1 coefficients of the incident and outgoing fields as z_l and d_l. Since j_l,y_l are real on positive radii,

    Im[z_l j_l+d_l h_l]
      =(Im z_l+Im d_l)j_l+(Re d_l)y_l.

The two imaginary trace equations in (3), for l≥2, force

    Im z_l+Im d_l=A_l:=−q_l y_l(a)/Δ_l,
    Re d_l=B_l:=q_l j_l(a)/Δ_l.                        (4)

The determinant is nonzero by the inspected all-degree phase proof. Formula (2) gives

    A_l=E_l b^(−l)q_l(1+o(1)),
    B_l=q_l a^(2l+1)/(D_l b^l)(1+o(1)).               (5)

The error multipliers in (5) tend to one independently of q_l and are bounded above and away from zero for all sufficiently large l; zeros of q_l cause no difficulty.

Necessity for E: FC1 gives supergeometric z_l/E_l. Smooth outgoing data give |d_l h_l(a)| rapidly decreasing. Because |h_l(a)|~D_l a^(−l−1), d_l/E_l is supergeometric: the double factorial product D_lE_l grows faster than any fixed exponential. By (4), A_l/E_l is supergeometric. By (5), so is q_l b^(−l), equivalently q_l.

Necessity for H: z_l is polynomially bounded. The same outgoing estimate makes d_l bounded, indeed rapidly decreasing for large l. Hence A_l is polynomially bounded; (5) gives exactly the asserted condition.

For sufficiency put

    z_l=iA_l,  d_l=B_l,
    v=Σ iA_l j_lY_l,   s=Σ B_l h_lY_l,
    f_R=−κ_R^(-1)Σ B_l j_l(R)P_l'(z).                 (6)

All A_l,B_l are real. Equations (4) imply that the imaginary part of v+s is zero at a and Σq_lY_l at b. Its real part at R is ΣB_l j_l(R)Y_l, exactly cancelled by the real f_R in (6).

If q_l is supergeometric, (5) and FC1 show v entire. The coefficients of s(a·) satisfy B_l h_l(a)=O(q_l(a/b)^l), apart from a bounded multiplier, so s∈O_a. The coefficients B_l j_l(R) decrease rapidly; the polynomial derivative bounds for P_l' therefore make f_R real smooth. The same estimates give convergence of s on any positive-radius compact when q is supergeometric, although only r≥a was required. If the weighted q sequence in the statement is polynomially bounded, A_l is polynomially bounded, and the same construction gives v∈H. This proves both equivalences.

Finally (3) has only degrees l≥2. Hence P_1(Q_a)=P_1(Q_b)=0 and ∫conj(Ψ)Q_R=0. ∎

## Consequence FC2a: analytic and entire-angular countertests

Fix 0<η<1 and set q_l=η^l, l≥2. Then

    Q_b=iΨ[η(1−2ηz+η²)^(-3/2)−η].                   (7)

The branch singularity lies at z=(η+η^(-1))/2>1, so this is real analytic on a neighborhood of S². It is smooth, satisfies all the stated resonance conditions, and is outside even the E range by FC2. Multiplication by ε(t)=exp(−1/t²), ε(0)=0, gives a C-infinity-flat parameter family in every smooth boundary norm; at each t≠0 it still has no preimage. This is stronger than a generic nonanalyticity countertest.

For a different test choose q_l=(2b)^l/E_l. This sequence is supergeometric, so (3) is in the entire range, with globally convergent angular series. But E_lb^(−l)q_l=2^l is not polynomially bounded, so no distribution-Herglotz correction exists. Multiplying by the same scalar flat function preserves this distinction for every nonzero t.

Neither example has been identified with the actual residual generated by the proposed Borel assembly. It would be incorrect to infer that that special residual fails from these data.

# theorem FC3: pointwise finite-Herglotz range does not imply a continuous correction family

## statement

There is a boundary family Q(t) which is C-infinity and flat at t=0 with values in C-infinity(S²)^2, with zero degree-one projections, such that every Q(t) lies in the range of L with a finite-harmonic smooth-Herglotz incident correction. Nevertheless there is no family of preimages with v(t) continuous at zero in the entire compact-open topology and s(t,a·) continuous at zero in L²(S²). This remains true if the shape corrections are arbitrary and are not themselves assumed continuous.

## proof

Fix η∈(0,1), a real smooth bump ρ supported in [−1,1] with ρ(0)=1, and for n≥2 put

    t_n=2^(−n),  δ_n=t_n/8,  L_n=n².

The closed support intervals [t_n−δ_n,t_n+δ_n] are pairwise disjoint. Define Q(t)=0 for t≤0, Q_a(t)=0, and for t>0

    Q_b(t)=i Σ_{n≥2}ρ((t−t_n)/δ_n)η^(L_n)Y_(L_n).    (8)

At any nonzero t at most one summand is present. For any fixed parameter derivative k and sphere derivative order m, the summand is bounded by

    C_(k,m) 2^(nk) n^M η^(n²),                       (9)

where M is finite and depends on m; fixed derivatives of Y_l have polynomial growth in l. For every further integer p, multiplying (9) by 2^(np) still tends to zero. Since t is comparable to 2^(−n) on the support, all the derivatives extend by zero at t=0 and vanish faster than t^p for every p. This proves smoothness and flatness in each C-infinity seminorm. Each nonzero value is one finite harmonic, so (6) gives a finite-harmonic Herglotz preimage.

Suppose a continuous preimage family existed. Fix a real radius r>b/η. At t=t_n the forced identity (4) for l=L_n gives

    |A_l j_l(r)|sqrt(N_l)
      ≤ ||v(t_n,r·)||_L²
        + ||s(t_n,a·)||_L² |j_l(r)|/|h_l(a)|.          (10)

This follows directly by multiplying |A_l|≤|z_l|+|d_l| by |j_l(r)|sqrt(N_l) and using orthogonality on both spheres. It does not require continuity or any bound for the f_R.

Continuity at zero makes the two L² norms on the right uniformly bounded. By (2), j_l(r)/h_l(a) tends to zero in magnitude, since its size is comparable to a^(l+1)r^l/(D_lE_l). The right side of (10) is thus bounded. On the other hand (2),(5) give

    |A_l j_l(r)|sqrt(N_l)
       ≥ c sqrt(N_l)(ηr/b)^l →∞.

This is a contradiction. ∎

## Interpretation for correction schemes

The data in (8) lie pointwise in the strongest finite-harmonic class. Their inverse coefficients escape every sufficiently large fixed spatial compact as t→0. Thus pointwise membership, density, and flatness in boundary C-infinity norms do not supply a continuous inverse into global entire fields. In particular a Nash–Moser or Banach implicit-function invocation must specify a stronger compatible data scale and prove estimates there; no finite loss of boundary derivatives can repair (10) on the unrestricted smooth range.

This statement is about the fixed base linearization. A nonlinear correction adapted to the particular Borel residual could exploit additional correlations or a stronger topology. FC3 does not rule out such a correction or any exact solution manifold.

# theorem FC4: exact nonlinear removal of an actual flat defect in a restricted auxiliary sector

## statement

There are nonconstant auxiliary entire smooth-Herglotz incidences V(t), approximate nested real analytic graph obstacles with a nonzero flat boundary defect, and real C-infinity-flat graph corrections that remove that defect exactly. The corrected obstacles are distinct and admissible, and have identical complex far fields equal to zero for their common auxiliary incidence. This construction does not have the prescribed first coefficient p−U_0 and does not reach a coefficient-one plane wave.

## proof

For a real scalar e define the finite regular-wave field

    V_e(x)=j_1(r)Ψ+e j_2(r)ΨP_2'(z)
          =Ψ[j_1(r)+3ez j_2(r)].                     (11)

Each summand is an entire Helmholtz field. Its smooth Herglotz density, under the convention in FC1, is

    g_e(ω)=(4π)^(-1)[i^(-1)Ψ(ω)+e i^(-2)Ψ(ω)P_2'(ω_z)].

For R=a,b, consider F_R(g,e,z)=j_1(R+g)+3ez j_2(R+g). At e=g=0 its g derivative is κ_R≠0, uniformly for z∈[−1,1]. The scalar real analytic implicit-function theorem on a neighborhood of this compact interval gives a unique small real analytic g_R(e,z), for one common |e|<e_0, with F_R(g_R,e,z)=0 and g_R(0,z)=0. This use of the theorem is finite dimensional, and its nonzero derivative hypothesis is explicit. Compactness gives uniform derivative bounds of every fixed order in z and e.

The Bessel recurrence and radial ODE give, at a j_1 root,

    j_2(R)=−κ_R, j_2'(R)=3κ_R/R, j_1''(R)=−2κ_R/R.

Substitution into F_R yields

    g_R(e,z)=3ez−18e²z²/R+O(e³),                      (12)

with remainders bounded in each fixed C^m([−1,1]) norm. The approximate graph r=R+3ez therefore has actual trace

    V_e((R+3ez)θ)=(18κ_R/R)e²z²Ψ+O(e³).              (13)

At any θ with z≠0 and Ψ≠0 the leading coefficient is nonzero, so for small nonzero e this defect is not identically zero. The exact graph correction is g_R−3ez=O(e²), and it cancels the full trace, not merely a finite truncation.

After decreasing e_0, both radii stay positive and their separation stays at least (b−a)/2. The sets

    D_R(e)={rθ: 0≤r<R+g_R(e,θ_z)}

are bounded open star-shaped sets (including their common origin), with real analytic boundaries and connected exteriors. They are strictly nested and distinct. Equation (11) vanishes on both exact boundaries. The scattered field s=0 is outgoing and is a valid sound-soft exterior solution for each obstacle under incidence V_e. Uniqueness of the exterior outgoing Dirichlet problem therefore makes it the physical scattered field; both far fields are exactly zero, in every common normalization.

Now set e=ε(t)=exp(−1/t²) for t≠0 and ε(0)=0. The incidence, graphs, and correction are jointly C-infinity in t and spatial variables on each relevant compact. Composition of the analytic maps above with ε is smooth. By (12), each fixed C^m norm of the graph correction is O(exp(−2/t²)), and each parameter derivative has at worst a finite polynomial factor in 1/t multiplying such an exponential. All correction jets vanish at zero. Equation (13) gives a genuine nonzero flat boundary defect which has been removed exactly.

The special hypothesis enabling this repair is visible in (11): both complex components share the phase Ψ, leaving one real scalar zero equation. The construction has vanishing first t derivative instead of p−U_0. Moreover V_e vanishes on the whole z axis, whereas a coefficient-one plane wave is nowhere zero. No e in this family is the original plane incidence. This is solely an auxiliary positive example. ∎

## First unsupported arrow and original scope

The first unresolved implication for the selected nontrivial formal/Borel route is:

    the particular flat, correlated two-boundary defect generated by the
    prescribed formal jets
      => a jet-preserving nonlinear correction in the global-entire,
         pointwise distribution-Herglotz incidence class.

The present range theorems disprove unrestricted replacements for that implication. They do not determine the range membership or the needed estimates for that particular defect. Even if this arrow were proved, reaching the originally specified coefficient-one plane at the fixed k,d while preserving distinct admissible obstacles would still need a separate proof. No claim about alternative A or B is promoted here.

## Reproducibility and verification boundary

The arguments FC1–FC4 are analytic proofs, not conclusions from floating-point experiments. The accompanying `flat_correction/reproduce.py` performs only exact rational checks of the harmonic moment identity and the scalar second-order algebra, and extracts the retained primary HTML into readable text. Its real output is retained in the unique log directory. It does not certify the infinite-dimensional claims. The downloaded paper, extracted text, primary HTML, source manifest, lane output metadata, dependency graph and checksums are retained inside the permitted third-pass directories. An attempted `pymupdf` import failed because the installed interpreter lacks that package; existing Poppler `pdftotext` succeeded, with no installation or runtime modification.

No whole-original candidate exists in this packet, so the whole-original verifier was not invoked. This complete scoped packet is provided to the root for fresh independent review.

Terminal verdict: **CHECKPOINT**.


---

<!-- Complete source packet: SPECTRAL_REPAIR_ATTACK.md -->

# Flat spectral repair on actual shells, and the remaining global field condition

RH_MODE=RETHLAS_ONLY; problem_id=`relay001/continuation_009_third_pass`.
This is a scoped candidate proof, not a solution of original alternative A or B. Its purpose is to test and partly implement exact removal of the new Borel family's flat defect. No whole-original verifier has been called.

## 1. Precise setting and definitions

For the construction use frequency 1, the first two positive zeros a<b of j_1, and

`Omega_0={a<|x|<b}`, `U_0(x)=j_1(|x|)(theta_x+i theta_y)`.

A real parameter family is smooth in a local spatial topology if every fixed spatial seminorm, with every parameter derivative, is continuous on one common parameter interval. A family is flat at zero if every parameter derivative at zero vanishes in all those seminorms. Taylor's theorem then gives O(|t|^N) for every fixed derivative, seminorm and N. Flatness does not assert zero at a nonzero t.

Assume the following concrete output of a Borel construction, or any other construction, is given on a common interval around zero:

* Two real smooth radial graphs `r=r_a(t,theta)` and `r=r_b(t,theta)`, smooth in t and theta, with initial radii a,b. They remain positive and strictly separated. Let Omega_t be the shell between them.
* A complex Helmholtz family U(t,x), smooth jointly in t and x on a fixed real neighborhood of the closed base shell large enough to contain every Omega_t. Its base value is U_0.
* Both composed traces `U(t,r_R(t,theta)theta)` are flat at t=0 in every smooth sphere norm, R=a,b.

No convergence of its formal series is assumed. The separate `BOREL_FLAT_FAMILY.md` is intended to establish this input from explicitly compatible formal data; this proof does not revalidate an optional upstream seed. The global entire-plus-outgoing split is not needed for the spectral repair theorem, and crucially is not asserted for its repaired field.

Use the smooth reference maps

`T_t(r theta)=[r+(1-s(r))(r_a(t,theta)-a)+s(r)(r_b(t,theta)-b)]theta`,

where s(a)=0,s(b)=1 and s is fixed smooth. For small t these are diffeomorphisms from the closed reference annulus to the new closed shells. They extend smoothly a little beyond each boundary. Similar maps with additional inner displacements will be used below. Their Jacobians are positive. The two enclosed radial obstacles separately have connected exteriors; no claim about a connected exterior for the shell as an obstacle is made.

## 2. Dependencies and source interpretation

The elementary spectral facts used are these: on a bounded smooth domain the real Dirichlet Laplacian, with domain `H^2 intersect H^1_0` in L2, is self-adjoint with compact resolvent, has a discrete positive spectrum of finite multiplicities tending to infinity, and has smooth eigenfunctions. On such domains the Dirichlet elliptic estimate gives `||u||_(H^(s+2)) <= C_s(||(-Delta-z)u||_(H^s)+||u||_(L2))` for fixed z and integers s>=0. These follow from the Dirichlet variational inverse after a positive shift, Rellich compactness, the compact self-adjoint spectral theorem, and smooth boundary elliptic regularity. The statements require neither simple eigenvalues nor a connected boundary.

For the concentric base, the complete retained all-order proof, sections 3–4, proves that `j_l(a)y_l(b)-j_l(b)y_l(a)` vanishes only at l=1. Separation of variables then shows that eigenvalue 1 has exactly the three-dimensional real eigenspace

`span{j_1(r)theta_x,j_1(r)theta_y,j_1(r)theta_z}`.

In degree 1 the inner zero of j_1 and nonzero y_1 force the irregular coefficient to vanish. The normalized real basis is `phi_i=c j_1(r)theta_i`, where

`c=[(4pi/3) integral_a^b j_1(r)^2 r^2 dr]^(-1/2)>0`.

No finite-dimensional seed certificate is needed for this base eigenspace statement. The retained phase proof accounts for every angular degree.

Primary literature was consulted before using domain-variation ideas: J. Haddad and M. Montenegro, *The C^r dependence problem of eigenvalues of the Laplace operator on domains in the plane*, paper_id=`HaddadMontenegro2016`, arXiv_id=`1505.02453v4`, theorem_id=`Theorem 1; proof via Theorem 3`. The full relevant theorem says: if a bounded domain in R^n admits the divergence theorem, a C^(r+1) curve of C1 embeddings starts at the identity, lambda_0 is a multiple Dirichlet eigenvalue with C1-up-to-boundary basis u_i, and the polynomial det(A-mu B) has a simple real root mu, where `A_ij=integral_boundary (partial_nu u_i)(partial_nu u_j)(V dot nu)` and `B_ij=integral_domain u_i u_j`, then a C^r eigenpair branch exists with derivative lambda'(0)=-mu. [Source](https://arxiv.org/abs/1505.02453).

The definition of embeddings, the complete theorem and its proof's pulled-back form/boundary integration were read in the downloaded extraction. Its simple-root hypothesis is unsuitable for maintaining a double eigenvalue. Thus that eigenbranch theorem is not applied to our family. Instead the entire isolated cluster is represented by a smooth matrix; we prove the smoothness and the bilinear Hadamard identity required here. Individual ordered eigenvalues need not be selected differentiably. This distinction avoids adding an unproved spectral-simplicity assumption.

# lemma lem:smooth_cluster

## statement

For smooth finite-parameter perturbations of the base shell, the isolated cluster near eigenvalue 1 has a smooth real rank-three orthogonal spectral projection after unitary pullback to L2(Omega_0). It has local smooth real orthonormal frames, smooth in every fixed spatial Sobolev norm. In such a frame the compressed operator L-1 is a smooth real symmetric 3 by 3 matrix. At the base its derivative in an outward boundary normal displacement h is

`H_ij=-integral_(boundary Omega_0) h (partial_nu phi_i)(partial_nu phi_j) dS`.

## proof

For a perturbation map T with Jacobian J, use the unitary pullback `u -> J^(1/2)(u composed with T)`. The transformed Dirichlet operator L has common domain `H^2(Omega_0) intersect H^1_0(Omega_0)`. Its differential coefficients depend smoothly on the parameters, so L varies smoothly as a bounded map from that domain with H2 norm to L2. This is a finite-parameter assertion; no inverse function theorem on an unqualified Frechet space is used.

Choose a small circle in the complex plane around 1 containing no other base eigenvalue. The base resolvent maps L2 boundedly to the common H2 domain. The resolvent identity and its Neumann series give a smooth uniformly bounded perturbed resolvent all along this circle for parameters sufficiently small. Integrating it gives a smooth finite-rank spectral projection P. Since it is the projection of a self-adjoint real operator onto a real spectral cluster, P is orthogonal and preserves real functions. Its rank stays three, for projections within operator norm less than one have the same finite rank.

The elliptic estimate and the same resolvent identity in higher Sobolev spaces yield smoothness in each fixed Sobolev norm. Explicitly, for every positive integer N and any fixed scalar c_0, the same projection equals `(2pi i)^(-1) integral_contour (z-c_0)^(N-1)(z-L)^(-N) dz`. The scalar residue at every enclosed eigenvalue is one. Repeated resolvents and elliptic regularity therefore give arbitrary finite smoothing order and its parameter derivatives. Apply P to the initial basis and orthonormalize by a smooth positive Gram-matrix inverse square root. This gives the stated frame and smooth compressed matrix. This construction does not diagonalize that matrix.

For its derivative, let u_i(s) be the corresponding physical orthonormal frame. At s=0 every u_i is an eigenfunction at 1, and its Eulerian derivative has boundary value `u_i'=-h partial_nu phi_i`, obtained by differentiating the zero boundary trace. Differentiate the bilinear expression

`integral_(Omega_s) [grad u_i(s) dot grad u_j(s)-u_i(s)u_j(s)]`.

Integration by parts using `-Delta phi_i=phi_i` converts the two interior differentiated terms to boundary terms `u_i' partial_nu phi_j` and `u_j' partial_nu phi_i`. The moving-domain term is `h partial_nu phi_i partial_nu phi_j`, since both zero traces make the gradients normal at the boundary. Substitution gives `-2h product+h product=-h product`. Changes of frame within the eigenspace do not add a term: the undifferentiated compressed L-1 is zero. This proves the formula with the claimed sign. ∎

# lemma lem:flat_quasimodes

## statement

Under the input hypotheses, there is a smooth real orthonormal frame q_1(t),q_2(t),q_3(t) of the above cluster for Omega_t such that the first two columns of its compressed L_t-1 are flat. Its first two vectors span projections of two Dirichlet quasimodes that agree, to every parameter order, with the pulled-back real and imaginary parts of U(t).

## proof

Pull U(t) back to the fixed annulus, including the unitary Jacobian factor. Its two boundary traces remain flat, since multiplication by the smooth Jacobian preserves flatness. On the reference annulus, fix collar cutoffs and extend a pair of sphere functions inward as a function constant in the normal collar coordinate times the cutoff. This is a continuous linear extension `C^infinity(boundary Omega_0) -> C^infinity(closure Omega_0)` with the prescribed boundary values. Subtract this extension from each of the pulled-back real and imaginary parts. The results w_1,w_2 have zero Dirichlet trace, differ from the original fields by flat functions, and satisfy

`(L_t-1)w_i(t)=flat` in every fixed Sobolev norm.

The equation follows because the original U solves Helmholtz exactly and the subtracted function, together with every derivative, is flat. At zero, w_1,w_2 are `j_1(r)theta_x` and `j_1(r)theta_y`, hence linearly independent.

Let P_t be the cluster projection. The complement spectrum stays a positive distance from 1. The operator `L_t-1+P_t` is invertible for small t, including on the cluster where its eigenvalues are close to 1. Thus

`(1-P_t)w_i=(L_t-1+P_t)^(-1)(1-P_t)(L_t-1)w_i`.

The elliptic estimates show this is flat in every Sobolev norm. Therefore v_i=P_t w_i remain independent and have `(L_t-1)v_i` flat. Gram-Schmidt on v_1,v_2 gives q_1,q_2 with the same property, and completion using the projection of phi_z gives q_3. Smoothness and realness follow from smooth projection and ordinary nondegenerate Gram-Schmidt. At zero this is exactly the ordered normalized x,y,z basis. The matrix entries against q_1 or q_2 of L_t-1 are flat; symmetry gives both columns and rows. ∎

# lemma lem:five_controls

## statement

At the concentric shell, inner radial quadratic displacements can independently control the five entries `(11,22,12,13,23)` of the compressed L-1 matrix. Five fixed real quadratic functions give the identity as the derivative on these entries.

## proof

For an inner radial displacement h(theta), the outward normal displacement of the shell is -h. Also `partial_nu phi_i=-c kappa_a theta_i` there, with kappa_a=j_1'(a) nonzero. The preceding lemma gives

`H_ij=c^2 a^2 kappa_a^2 integral_(S2) h(theta) theta_i theta_j dOmega`.

For a real symmetric matrix M define

`h_M(theta)=theta^T [(5M-(tr M)I)/2] theta`.

The sphere fourth moment `integral theta_i theta_j theta_p theta_q=(4pi/15)(delta_ij delta_pq+delta_ip delta_jq+delta_iq delta_jp)` implies

`integral h_M theta_i theta_j=(4pi/3) M_ij`.

Consequently the derivative equals gamma M, where `gamma=(4pi/3)c^2 a^2 kappa_a^2>0`. Take M to be the five symmetric matrices with respectively sole diagonal entry 11 or 22, or the symmetric pair of entries 12,13,23 equal to one. The five displacements h_M/gamma have exactly the claimed independent derivatives. This calculation is exact; no approximate rank test is used. ∎

# theorem thm:flat_spectral_repair

## statement

For every family satisfying the hypotheses of Section 1, there are five smooth real scalar functions eta_j(t), all flat at zero, and five fixed real quadratic sphere functions h_j, such that replacing only the inner graph by

`r_a^*(t,theta)=r_a(t,theta)+sum_(j=1)^5 eta_j(t)h_j(theta)`

produces the following properties on one common small parameter interval:

1. The two radial obstacles remain smooth, bounded, positive, strictly nested, and individually have connected exteriors. Every original graph Taylor coefficient is unchanged.
2. The Dirichlet Laplacian on the corrected shell has an eigensubspace of real dimension two at eigenvalue 1. Its total multiplicity may be three; exact multiplicity two is not claimed.
3. A smooth complex field W(t) solves `(Delta+1)W=0` exactly on the corrected shell, has zero trace on both boundaries exactly, and agrees to every parameter order, after reference pullback, with the original U(t). Its real and imaginary parts remain independent for small t.

The statement does not assert a globally entire incident field plus outgoing extension for W(t).

## proof

Add the five inner controls of lem:five_controls to the given graphs and use the resulting unitary reference maps to form L_(t,eta) and its cluster projection P_(t,eta). Starting with the frame q_i(t) from lem:flat_quasimodes, project it into this new cluster and orthonormalize smoothly. Call the result e_i(t,eta). At eta=0 it is exactly q_i(t). For the compressed real symmetric matrix

`A_ij(t,eta)=<e_i(t,eta),(L_(t,eta)-1)e_j(t,eta)>`,

let F(t,eta) list entries `(11,22,12,13,23)`. Then F(0,0)=0, F(t,0) is flat, and its eta derivative at (0,0) is the identity by lem:five_controls. Derivatives of the chosen frame introduce no additional base term because A(0,0)=0.

The ordinary finite-dimensional smooth implicit-function theorem gives a unique small smooth eta(t) with eta(0)=0 and F(t,eta(t))=0. This use of the theorem has a proved invertible Jacobian, not merely a dense infinite-dimensional range. To verify flatness without assuming analyticity, write

`0=F(t,0)+B(t)eta(t)`,

`B(t)=integral_0^1 D_eta F(t,s eta(t)) ds`.

B(t) is smooth and invertible near zero. Hence `eta(t)=-B(t)^(-1)F(t,0)` is flat in every parameter derivative.

After this correction the compressed matrix has the form diag(0,0,A_33). The cluster is an invariant subspace of L, so e_1 and e_2 are exact eigenfunctions with eigenvalue 1, not just vectors with two zero Rayleigh quotients. Positivity/separation of the radial graphs follow by continuity and smallness; the extra correction is real and quadratic spatially. It is flat in t, so all graph jets are preserved.

For the field statement, the two projected quasimodes v_i=P_t w_i can be written `v_i=sum_(j=1)^2 q_j(t) C_ji(t)` with a smooth real invertible 2 by 2 matrix C(t). Replace q_j by e_j(t,eta(t)) in this formula and undo the corrected unitary pullback. Each result is an exact real Dirichlet eigenfunction on the corrected shell. Since eta is flat, e_j(t,eta(t))-q_j(t) is flat in every fixed Sobolev norm. Since v_i-w_i and the boundary lifting are flat, these exact fields agree to every parameter order with Re U and Im U under their respective reference maps. Combine them as real part plus i times imaginary part to obtain W. Independence persists from the base and invertibility of C. ∎

## 3. Why the theorem does not remove the physical far-field defect

This corrects the bounded-shell equation and its two zero traces exactly, including all the original formal jets. It gives no prescribed Cauchy data at infinity. Even with real-analytic spatial graphs at each nonzero t, a local continuation across a boundary need not continue globally as an entire incident field plus an outgoing field. The Dirichlet eigenfunction was obtained from a bounded-domain spectral projection, not from a global Helmholtz function space.

The retained `LINEAR_SCALE_DIAGNOSTIC.md` supplies an explicit relevant distinction: fully analytic, resonance-compatible two-sphere traces can have normalized regular coefficients with only geometric decay. At a sufficiently large real radius their forced incident coefficients fail even to tend to zero. Hence analytic shell solvability alone does not imply global entire incidence. That retained example is about prescribed nonzero traces; it is not a counterexample to global realization of the particular repaired zero-boundary eigenfield above. The latter remains an unproved implication, not a falsified claim.

Nor has the original fixed coefficient-one plane been recovered. The variable incident family before this spectral repair was auxiliary, and this repair has not even supplied a global incident for W(t). The exact original problem is unchanged.

# lemma lem:incidence_kernel

## statement

Let D_- and D_+ be smooth admissible obstacles with closure(D_-) contained in D_+. Assume their shell Omega=D_+\closure(D_-) is connected. At a fixed k>0, the vector space of globally entire Helmholtz incidences whose scattered far fields agree for these two obstacles embeds linearly into the complex Dirichlet eigenspace of the shell at k^2. In particular its dimension is finite and no nonzero incidence works when k^2 is not a shell eigenvalue.

## proof

For such an incidence v, let U_- be the inner-obstacle total field. Rellich's lemma and exterior unique continuation make U_-=U_+ on the connected exterior of D_+. Thus U_- vanishes on both shell boundaries, solves Helmholtz in the shell, and belongs to H^1_0 there by ordinary smooth boundary regularity. It gives the stated eigenfunction.

If that eigenfunction is zero, unique continuation in the connected inner exterior gives U_-=0 throughout. Thus v equals the negative of an outgoing scattered field outside a ball. A globally regular Helmholtz field cannot also be outgoing unless it is zero: apply Green's imaginary flux identity in a large ball, the outgoing far-field identity, Rellich, and then global unique continuation. Equivalently each global regular j_l mode contains an incoming part, so an outgoing regular expansion is zero. Therefore the restriction map is injective. Compact-resolvent Dirichlet spectral theory proves the dimension and nonresonance conclusions. ∎

# theorem thm:flat_nonresonant_realizations

## statement

Suppose one has any smooth nested radial family and a smooth nonzero entire incident family near t=0 with actual flat far-field difference. The full collection of its graph and incident Taylor jets does not force incidence-only exact solvability of those realized graphs. There is a flat common dilation of the two graphs preserving every jet and the flat far-field difference, and a sequence t_n decreasing to zero, such that at each t_n no nonzero entire incident field produces equal scattered far fields for the dilated obstacles.

## proof

Take t_n=2^(-n) for n>=n_0, with n_0 sufficiently large that all bump intervals below lie inside the common parameter interval, and radii delta_n=t_n/8 so their positive bump intervals are disjoint. Let beta be a fixed real smooth compactly supported function in (-1,1), equal to one at zero. Write lambda_j(t_n), j>=1, for the positive Dirichlet eigenvalues of the actual undilated shell at t_n, repeated with multiplicity. Under common spatial dilation by c>0 its eigenvalues become c^(-2)lambda_j(t_n). The forbidden scale factors for retaining k^2 in the spectrum are the countable set `{sqrt(lambda_j(t_n))/k:j>=1}`. This set cannot fill any nonempty open interval.

Choose real a_n, as small as necessary, with `1+a_n>0`, `1+a_n` outside that set, and

`0<|a_n|<=2^(-n^2) delta_n^n t_n^n`.

Define `c(t)=1+sum_n a_n beta((t-t_n)/delta_n)` for positive t and c(t)=1 on t<=0, with c=1 also off the bump supports. For each fixed derivative order q and power N, on the n-th support

`|partial_t^q(c-1)|/|t|^N <= C_q |a_n| delta_n^(-q) t_n^(-N)`.

The right side tends to zero faster than a geometric sequence. Disjointness gives smooth extension and flatness at zero. Multiplying both graph radii by c(t) preserves all their jets, positivity, nesting and connected exteriors. Keep the incident family unchanged.

The direct exterior solution operator and its far-field map depend smoothly on the graph and incident traces in fixed local norms, by `lem:actual_smooth_scattering_transfer` in the Borel packet (the primary analytic direct-solution theorem followed by the outer Green representation). Composition with a flat perturbation changes every parameter jet by zero. The actual far-field difference therefore remains flat. At t_n, however, the corrected shell has no eigenvalue k^2 by construction. Lemma incidence_kernel shows that no nonzero entire incidence can give exact equality there. The original incident remains nonzero for small t because its value at zero is nonzero on some fixed compact. ∎

This is an exact countertest involving genuine obstacles and the Helmholtz scattering problem, not a floating-point residual. It refutes a universal inference from the formal jets, or a universal incidence-only repair for arbitrary smooth Borel realizations. It does not rule out specially chosen flat graph corrections, as the preceding spectral-repair theorem itself demonstrates on the shell. It does not assert that the particular Borel construction supplied by another worker has the deliberately inserted nonresonances.

## 4. Exact transformation to the original fixed k,d

Let Q be an orthogonal matrix with Q e_z=d and use y=k Q^T x. If the normalized auxiliary graphs enclose D, the physical graphs enclose `(1/k)QD`. Smoothness, boundedness, nesting, and connected exterior are preserved. A normalized Helmholtz field V gives `V_phys(x)=V(k Q^T x)`, solving `(Delta_x+k^2)V_phys=0`. The normalized plane exp(i y_z) becomes exactly exp(i k x dot d), with coefficient one. If a normalized outgoing field has convention `s(y)=e^(i|y|)s^infinity(yhat)/|y|+O(|y|^(-2))`, then

`s_phys^infinity(xhat)=(1/k)s^infinity(Q^T xhat)`.

Thus exact equality and flatness transform with the same fixed factor for both obstacles. This normalizes only the auxiliary constructions; no nonexistent terminal pair is being claimed.

## 5. Verification and first open arrow

The positive result is a complete candidate proof of flat spectral repair on bounded shells under its stated Borel-family hypotheses. The negative result is an exact countertest to incidence-only repair from arbitrary realized jets. No approximate eigenvalue computation, numerical rank determination, or native proof-verifier run is claimed. The finite-dimensional control rank was derived from the exact fourth moment; the spectral projection and implicit function theorem were applied with their hypotheses stated and checked.

The first unresolved implication after the positive spectral repair is:

**The repaired exact complex Dirichlet shell field, with all retained formal jets, admits a globally entire incident plus outgoing exterior realization compatible with the required incidence class.**

Even that would not establish an admissible exact endpoint for the coefficient-one plane, nor alternative A for all arbitrary nonnested obstacles. Those original requirements remain unproved. All results here are scoped author-side work for a separate controller fresh check.

Terminal verdict: **CHECKPOINT**.


---

<!-- Complete source packet: CAUCHY_REALIZATION_BOUNDARY.md -->

# Exact Cauchy criterion for realizing the repaired shell field globally

RH_MODE=RETHLAS_ONLY; problem_id=`relay001/continuation_009_third_pass`.
This is a complete scoped reduction and range countertest. It is not an original-target proof and has no whole-original verifier verdict.

## Definitions and dependencies

Fix the original k>0. Let D_a and D_b be bounded smooth admissible obstacles with closure(D_a) contained in D_b and connected shell Omega=D_b\closure(D_a). On Gamma=boundary(D_b), use the unit normal pointing out of D_b. Let T_b be the exterior outgoing Dirichlet-to-Neumann map: for a smooth boundary function g, solve the unique outgoing Helmholtz exterior problem with trace g, and put T_b g equal to its normal derivative. Smooth boundary regularity and exterior Dirichlet well-posedness make this a continuous map C-infinity(Gamma) to itself, with the usual one-derivative loss in Sobolev estimates.

For a globally smooth entire Helmholtz incident v, define

`C_b v=partial_nu v-T_b(v|Gamma)`.

This is exactly the normal derivative of its physical total field on Gamma: its scattered trace is -v, so the scattered normal derivative is -T_b v. No far-field normalization enters this map. The exterior well-posedness and dependence on smooth boundaries are the direct-problem dependencies stated in full in `BOREL_FLAT_FAMILY.md`. The sphere calculations below use the regular-wave/distribution coefficient identities proved there and in `FLAT_CORRECTION_ATTACK.md`; they are also explicitly derived below.

# theorem thm:cauchy_realization_criterion

## statement

Let W be a smooth Helmholtz field on the closed shell, with W=0 on both boundary components, and q=partial_nu W on Gamma, using the outward radial side of the shell at Gamma. Then W admits a common entire-incident plus outgoing realization on the exterior of D_a, and hence equal scattered far fields for D_a,D_b, if and only if

`q belongs to range(C_b)`

on the chosen class of entire incidents. The same equivalence holds after restricting that class to distribution-Herglotz fields, or to the single specified plane p_d. The realizing incident, if it exists, is unique. If W is nonzero, that incident is nonzero.

## proof

If W is the shell restriction of a common physical total field with incident v, its outer Cauchy data give q=C_b v by definition. Conversely suppose q=C_b v. Let U_b=v+s_b be the physical total field exterior to D_b. Its trace is zero and its normal derivative on Gamma is q. Glue U_b outside D_b to W in the shell. Their Dirichlet and normal traces agree. Green's identity against test functions crossing Gamma shows that the glued function solves Helmholtz weakly across that interface: the possible interface terms cancel exactly. Local elliptic regularity then gives a smooth Helmholtz function on the full connected exterior of D_a. The boundary condition on D_a is zero. Its difference from v is outgoing at infinity because it agrees there with s_b. Exterior uniqueness therefore identifies it with the physical field for D_a. Its outgoing far field is the same as for D_b.

If C_b v=0, the corresponding exterior total field has zero Dirichlet and Neumann traces. Extend by zero across a boundary patch; Green's identity and unique continuation give zero total field throughout the exterior. The entire v then equals an outgoing field outside a ball and must vanish. To see the last assertion, the imaginary part of the whole-ball Green identity has zero flux; the outgoing far-field identity forces zero far field, and Rellich and unique continuation give v=0. Thus C_b is injective. If W is nonzero, an incident zero would instead give the zero outgoing Dirichlet solution and then zero W by Cauchy uniqueness, a contradiction. ∎

The plane endpoint is therefore the exact equality `q=C_b p_d`, not just unrestricted range membership. One cannot replace it by an arbitrary entire incident and call the original problem solved.

# lemma lem:spherical_cauchy_range

## statement

At normalized k=1 with D_b=B_R, expand a smooth q on the sphere as `sum q_lm Y_lm(theta)` in an orthonormal basis. The unique possible entire incident has regular coefficients

`c_lm=i R^2 h_l(R) q_lm`, where `h_l=j_l+i y_l`.

An entire realization exists if and only if q's coefficients are supergeometric:

`for every A>0, sup_(l,m) A^l |q_lm| < infinity`.

A distribution-Herglotz realization exists if and only if `h_l(R)q_lm` is polynomially bounded in l uniformly in m. These are different conditions.

## proof

For regular incident coefficient c_lm, the outgoing spherical Dirichlet multiplier is h_l'(R)/h_l(R), so the normal total-field coefficient is

`c_lm [j_l'(R)-j_l(R)h_l'(R)/h_l(R)]`

`= -i c_lm/[R^2 h_l(R)]`.

Here the Wronskian `j_l y_l'-j_l' y_l=1/R^2` fixes the sign. h_l(R) never vanishes for positive real R. Solving gives the displayed forced coefficients.

Put E_l=(2l+1)!! and D_l=(2l-1)!!. For a global smooth Helmholtz field, regularity at the origin eliminates y_l. At every positive real radius M, the fixed-radius estimate `j_l(M) ~ M^l/E_l` then forces `|c_lm|/E_l` to decrease faster than every geometric sequence. Conversely that condition and the solid-harmonic regular-series bound prove normal convergence on every complex compact, with all derivatives. The detailed regular-series proof is Lemma finite_regular_approximation of the Borel packet: its extra geometric factor from complex solid harmonics is absorbed by the quantifier 'every'.

The full finite Hankel polynomial, or the fixed-radius limits proved in the retained allorder proof, gives

`|h_l(R)|=(1+o(1))D_l R^(-l-1)`.

Since E_l=(2l+1)D_l,

`|c_lm|/E_l=(1+o(1)) R^(1-l)|q_lm|/(2l+1)`.

Multiplication by a fixed geometric sequence and a polynomial does not change supergeometric decay. This proves the first criterion.

Finally `E_1 mu=sum 4pi i^l mu_lm j_l(r)Y_lm` under the fixed convention. A distribution on the compact sphere has polynomially bounded harmonic coefficients, and every polynomially bounded coefficient sequence defines a distribution: repeated spherical-Laplacian integration by parts makes coefficients of a smooth test function decrease faster than every power, giving a continuous pairing. Thus distribution-Herglotz incidence is equivalent to polynomial growth of c_lm. The forced formula proves the second criterion. ∎

# lemma lem:local_analytic_cauchy_data_are_insufficient

## statement

There are real-analytic q on a sphere for which the zero-Dirichlet Cauchy problem has a Helmholtz solution on a real annular neighborhood of the sphere but no global entire-incident plus outgoing realization. There are also q satisfying the entire-realization criterion but not the distribution-Herglotz criterion.

## proof

Choose one normalized real zonal harmonic Y_l at each degree. For the first assertion fix 0<eta<1 and let `q=sum_(l>=2) eta^l Y_l`. The geometric decay gives a real-analytic sphere function. The explicit local field

`W(r,theta)=R^2 sum_(l>=2) eta^l [j_l(R)y_l(r)-y_l(R)j_l(r)]Y_l(theta)`

has W(R)=0 and partial_r W(R)=q. The fixed-radius estimates give locally uniform convergence with all derivatives for `eta R<r<R/eta`, shrinking the annulus slightly to control any fixed derivatives. Thus it is an actual smooth Helmholtz Cauchy solution near the sphere. Its q coefficients are not supergeometric, so the preceding lemma forbids entire realization.

For the second assertion put `q_l=(2R)^l/D_l`, l>=2, on those same harmonics. The factorial denominator gives supergeometric decay. But `|h_l(R)q_l|=(1+o(1))2^l/R`, which is not polynomially bounded. It therefore has an entire realization and no distribution-Herglotz realization. Both conclusions concern exact infinite series, not finite-mode tests. ∎

These hostile Cauchy data do not include a second zero boundary, so they are not counterexamples to the global realization of the specific shell eigenfield constructed by spectral repair. They demonstrate the genuine missing range condition. Likewise the parameter-flat range countertest in `FLAT_CORRECTION_ATTACK.md` does not automatically apply to that correlated eigenfield.

## Original-target boundary and reproduction

The combined constructive route now reaches an exact bounded-shell eigenfield after flat shape changes. Its first open arrow is specifically membership of its outer normal derivative in `range(C_b)` with the required global incidence control. No proof or counterexample for that particular membership has been obtained. Reaching `C_b p_d` at a parameter endpoint, with two distinct admissible obstacles, is a further original condition. The positive spectral result is not substituted for that condition.

All calculations above are analytic and reproducible from the displayed radial Wronskian, regular series, Hankel asymptotics and gluing argument. No numerical data, exterior runtime modification, formal build or whole-original verification is claimed. The original alternatives remain unresolved.

Terminal verdict: **CHECKPOINT**.


---

# theorem thm:original_target_unresolved

## statement
# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No complete proof of either original alternative has been obtained. On the selected constructive route, the first open arrow is that the outer normal derivative q(t) of the exactly repaired shell eigenfield lies in the range of C_b(t)v = partial_nu v - T_ext,b(t)(v|Gamma_b(t)), with the required global incidence class and smooth parameter control. The preceding Cauchy criterion establishes the precise equivalence; it does not establish range membership for that field.

Even this membership would leave the exact coefficient-one plane endpoint q=C_b p_d to construct. The work provides neither such a distinct admissible pair nor uniqueness for all original obstacles. Flatness has not been equated with exact equality.
