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
