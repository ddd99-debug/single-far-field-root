# Proof: complete retuned range and physical moment budget

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
All new deductions are internal to this one whole object. R4 and R36
receive method credit only; no AUTHOR result is a predecessor.
Native inputs are ac6edaca56e3ddfa, a29d2dae13ff679c,
edd0edcc980e8fcc at its complete prebranch construction,
91c17995419db195, and 9c6765dbbdd8695f at its full inverse/shape scope.
The exact source/optical formulas are available in the accepted a29
statement and proof. No external theorem is newly imported.

## 1. Actual source, full reference form, and the extension convention

The nativeac6 first step changes only the outer body. Thus D, its
moment-normalized lifts and original six roots are unchanged at the
frozen output. Nativea29 P1 records the exact complete source:
R=s² L_delta+epsilon0-integral V_u du, not just an approximation in
which epsilon0 could be selected. Its complete three-column expression is

 f_delta=(Re g_delta,Im g_delta,cos phi), c0=(1,i,0)^t,
 H_delta=E_Cdelta f_delta,
 D_delta=J_delta(theta_*+pi)P_Cdelta,y_delta
                                     f_delta(theta_*+pi,pi)^t,
 L_delta=Obs[D_delta c0+r_delta E_Cdelta g_delta],
 r_delta={-Im[c0* b_load(D_delta)]
       -2k Re<(H_delta)^infinity c0,(D_delta)^infinity c0>}
                               /(k||(H_delta)^infinity c0||²).

Here C_delta is the original inward parallel torus, g_delta is the
original paid continued field on it, J_delta its physical angular-area
factor, and b_load(H)=4pi H^infinity(-d). Infinity in this source
formula means ordinary far field. This is the full source of the
original unit plane, and alpha at finite h is not replaced by c0.
The observed F_R in every test below is FF4. In particular the third
coefficient in Z^-1 beta remains even when c0,3=0 in the leading formula.

Rebase the native pulled weak space at the actual body while transporting
its three native moment functionals. On the fixed truncated fluid the
form for a displacement Theta is

 B_Theta(u,v)=integral[A_Theta grad u·grad v-k² J_Theta uv]
                         -<Lambda_45 Tr u,Tr v>,
 A_Theta=J_Theta DTheta^-1 DTheta^-T, J_Theta=det DTheta.

It is complex bilinear. Lambda_45 is the complete outgoing sphere map.
All displacements vanish near that sphere, so the unit-plane load
Lp(v)=<partial_r p-Lambda_45 p,Tr v> is unchanged. At the base,

 B'[V](u,v)=integral[((div V)I-DV-DV^t)grad u·grad v
                                               -k²(div V)uv]. (P1)

All fields in this integral are complete fields; the expression does
not discard the complement or move its moment densities unnoticed.
Differentiating B(w_i,W0)=0 and ell(w_i)=e_i gives
dot w_i=-Q0(B'[V](w_i,.)|W0). Symmetry eliminates both lift-derivative
terms in dot Z, hence dot Z_ij=B'[V](w_i,w_j).
This proves the complete definition of C. If V is exposed, the
homogeneous local PDE and zero trace turn (P1) into the positive
Hadamard integral integral f kappa_i kappa_j, giving S(4).
The material normal is opposite to the outward fluid normal.

The actual native six tuning profiles t_a are linearly independent:
they are the normal speeds of the six independent quadratic forms
times the single protected cutoff on the native cavity patch.
On the open set where that cutoff is positive, a zero linear
combination would make the corresponding quadratic form zero on an
open part of the sphere, hence all six coefficients zero. Pullback by
the fixed actual radial tuning chart multiplies the pulled normal
profiles by a common nonzero normal-projection factor, so preserves
this independence. The native small chart has positive radial-normal
projection. The six tuning supports may overlap on that one patch.
Equivalently
the native six-profile Gram construction uses precisely these functions.

Here is a declared extension on ALL real complete-wall profiles that
matches that convention. Start with an ordinary normal collar extension
E0. Let Gt_ab=integral_Gamma t_a t_b dS, which is positive definite.
Put
 d(f)=Gt^-1 (integral t_b f)_b,
 Ef=E0f+sum_a d_a(f)(V_a-E0t_a).                            (P2)
Every correction has zero normal trace, so Ef·nu=f, and E(t_a)=V_a.
All supports stay in the stated common compact region. For each fixed j,
 ||Ef||Cj<=||E0||_j||f||Cj
   +sum_a||V_a-E0t_a||Cj ||Gt^-1||
                             (sum_b||t_b||L1²)^1/2||f||C0.
Exposed f misses all t_b supports, so (P2) equals the exposed E0f.
Thus both the global transport terms and the localized formulas refer
to one consistent, explicitly priced chart. In a local shape chart
whose native tuning coordinates are used as six coordinates, the
implicit retuning has exactly this first differential. Nonlinear chart
terms are retained in the finite derivative bounds below.

The native complete complement, root Jacobian and full Gram at this
specific h are inputs from ac6. The implicit branch used below only
shrinks a neighborhood at that same body; no unverified small-h
threshold from another design is imposed.

## 2. Reconstruct the compensated root Hessian

On the exposed patch the zero-moment Eulerian lift derivative is
-E^c(f kappa_j), where
 E^c z=E_D z-w Z^-1 integral kappa z,
 Lambda^c z=Lambda_D z-kappa^t Z^-1 integral kappa z.        (P3)
For this formula, Green's identity between E_D z and w_j gives
 Z ell(E_D z)=integral kappa z; their outgoing sphere Wronskian is
zero. The moment source in the lift equation supplies exactly Z.
There is no complex conjugation in this bilinear identity.

At a normal-graph base,
 kappa_j'[f]=-Lambda^c(f kappa_j)-H_Gamma f kappa_j,
 (dS)'=H_Gamma f dS.
Consequently
 Z_ff[f,f]_ij=-integral{
 f kappa_i Lambda^c(f kappa_j)+f kappa_j Lambda^c(f kappa_i)
                                      +H_Gamma f² kappa_i kappa_j}.
The total compensator
g_N=H_Gamma h_N²+2h_N Re[Lambda_D(qh_N)/q]
cancels precisely the curvature term. Expanding its real part gives
S(26). The second term is the incoming conjugation of the outgoing
operator, not its bilinear transpose. All smoothing corrections in
(P3), including the full Z inverse and all three columns, are present.

For clarity we reconstruct the average instead of citing R4 as a
theorem. Native91c P6b--P6e supplies the full localized DtN calculus:
Lambda_D=Lreal+i Krad, with Lreal real bilinearly symmetric,
principal symbol -|xi|, and Krad smoothing. The correction
Lambda^c-Lambda_D is also smooth on the exposed support. Integration
by parts against each noncritical carrier in both variables makes
these smooth-kernel quadratic forms O(N^-m) for any fixed m, with
their actual finite kernel seminorms. They are small terms, not zero.

For s=kappa_i kappa_j, symmetrize the remaining kernel of Lreal.
Its scalar multiplier is

 [s(x)q(y)/q(x)+s(y)q(x)/q(y)
  +s(x)bar q(y)/bar q(x)+s(y)bar q(x)/bar q(y)]/2
             -kappa_i(x)kappa_j(y)-kappa_j(x)kappa_i(y).

Its value and first y derivative on y=x vanish. Its second y
derivative is twice the complex tensor
 Rq² grad(kappa_i/Rq) symtensor grad(kappa_j/Rq)
                     -kappa_i kappa_j vtheta tensor vtheta.
One verifies this by writing grad q/q=grad log Rq+i vtheta
and expanding each product. In the native D=-i partial convention,
multiplication of the kernel by that quadratic difference contracts
with minus one half of the xi Hessian of -|xi|. The resulting
order-minus-one symbol is
 |xi|^-1 Bcomplex_ij:(I-xihat tensor xihat).                 (P4)
Lower diagonal symbols have order at most minus two. The native
Fourier-shift estimate, splitting |eta|<=N|dphi|/2 from its
complement, bounds the remainder by C_K N^-2. The finite constant
includes enough fixed derivatives of q, q^-1, kappa, the area density,
every amplitude, every phase and the entire smoothing kernel.
No bound uniform in the profile or across h is claimed.

The cosine diagonal contributes 1/2; every mixed or doubled phase
is noncritical and gains one further inverse power. Therefore
 N Re D_N=H(K)/2+O(C_K/N).
This proves S(5),(26). In particular there is no deletion of the
(3,3) Schur entry and no conclusion H(K)=0 from integral r_K=0.

For the field, the exact second trace of the same TOTAL compensated
profile is
 z_2,N=2i h_N Im(bar q Lambda_D(qh_N))/bar q.
Native91c's complete tested identity, also valid for complex tests,
gives its observed contribution S K at scale epsilon=sigma²/N.
The two calculations concern the same h_N and g_N. A separate
compensator for each carrier would not justify either conclusion.

## 3. Implicit root chain rule and the control projection

The complement inverse exists on a sufficiently small actual product
ball by its complete weak-form Neumann series. The form coefficients
are smooth functions of the actual real chart parameters. Thus Z and
its first three derivatives exist and have finite caps there.
At zero shape change, D_u Re Z=L is invertible by the frozen native
root construction. Choose a radius r_u with
 ||D_u Re Z-L||<=1/(2||L^-1||)
on that ball. If the root defect at u_h is at most d and
2||L^-1||d<=r_u, the map
z->z-L^-1(Re Z(f,u_h+z)-Re Z0)
is a contraction of that ball into itself. The branch is real.
This is a proof at the existing positive h, not a fresh seed choice.

Differentiating the complete implicit equation once and twice gives
S(27). The full physical field is smooth on the same ball by the
complete outgoing inverse, and its chain rule gives every term of U1
and U2 in S(27). For the pure phase,
eta_N=-L^-1 C h_N and the surviving second root coefficient is
-H(K)/4. For an order-epsilon ordinary f the root coefficient is
-Cf. This proves S(6). Mixed terms proportional to eta_N have not
been set to zero: section 8 below charges them.

Because c(I_t z)=Lz, direct substitution proves
Pctl²=Pctl, c(Pctl x)=0 and ker Pctl=image I_t.
If c(x)=0, Pctl x=x. This proves all of S(7).
The form estimate from (P1) and the integral in H give S(8), with
C_C bounded using the complete lift norms. On the exposed patch one
may display C_H=O(t_h²) from the native aperture representation and
the actual separated derivatives of kappa/t_h; its actual value
is retained. An h-uniform theorem is not needed for the projection.

We have A0x=Aret x+Vt L^-1 c(x), and Aret x belongs to image A0.
It follows that image A0=image Aret+image Vt.
The sum of a closed subspace and a finite-dimensional space is closed:
pass to the Hilbert quotient by the closed subspace, where the image
of a finite-dimensional space is finite-dimensional and closed.
Taking closures proves S(9).

Native91c's divergence lift supplies every supported mean-zero
profile in nativea29's phase slot from a signed tensor. Conversely
every tensor divergence has zero mean. Hence nativea29 supplies
the lower dense subspace of M0, and its optical identity supplies
the matching upper subspace. The signs of our ordinary f,g labels
do not change their real ranges. This proves both claimed codimension
bounds, with no assumption on a matrix rank of H.

## 4. The full physical annihilator and cone

We use nativea29 P3's representation of EVERY continuous real
master-X functional. The density eta_lambda is the pullback under the
complete B Poisson observation map; its incoming surface-source
solution on G_D has trace zero on Gamma and jumps prescribed at Sigma.
Green's identity gives S(10). Smoothness at Gamma follows by separation;
smoothness of eta_lambda follows by differentiating the separated
observation kernel in its B source variable. All needed kernel
seminorms are finite from the accepted complete inverse. No bounded
recovery of an interior trace from X is assumed.

The ordinary and tuning evaluations are
 lambda(W f)=-integral f Re(q bar a_lambda),
 lambda(-W_B g)=integral g Re(q_B bar eta_lambda),
 lambda(Vt L^-1 c)=s_lambda:c.
For the phase,
 lambda(S K)=(1/4) integral r_K Im(a_lambda/q).
Integrating its divergence by parts with PHYSICAL area gives
 lambda(Aret(f,g,K))
 = lambda(W f)-s_lambda:Cf+lambda(-W_B g)
                               +(1/4) integral K:Psi_lambda. (P5)
The smooth tensor in S(11) is thus not a guessed adjoint density.

Real f and g may be negated independently, so vanishing on every
signed triple is equivalent to the first two equations of S(12)
and integral K:Psi_lambda=0 for all signed tensors. The last
condition is exactly Psi_lambda=0 pointwise. Real Hilbert separation
gives S(13).

For completeness, all signed compact tensors are in the span of
admissible finite carriers. Around any point choose three affine
q-coordinate phases whose Q tensors form a basis of Sym²(TGamma),
as in native91c P3. On a sufficiently small chart their basis
matrix stays invertible. Use a finite smooth partition on the
tensor's compact support and express each localized tensor as
sum c_j Q(phi_j) with real smooth compact coefficients.
With a cutoff beta=1 on the coefficient support,
 c_j=[beta(c_j+1)/2]²-[beta(c_j-1)/2]².
Both terms are smooth squared amplitudes. A successive constant
rescaling of phases, together with the corresponding square-root
amplitude rescaling, makes every mixed gradient nonzero without
changing any Q-weighted tensor. This proves the span assertion and
closure under sums of the positive carrier cone.

For a polar functional of the physical cone, the ordinary terms
in (P5) must vanish. If Psi_lambda is negative semidefinite,
each positive tensor pairs nonpositively. Conversely, if at some
point Psi_lambda(v,v)>0 for a tangent v, choose an affine phase
whose gradient there is perpendicular to v and a nonzero amplitude
supported in a sufficiently small neighborhood. Its positive
rank-one tensor gives a positive integral in (P5), contradiction.
Thus S(14) is necessary and sufficient. Taking the strong closure
and separating a point from a closed convex cone gives S(15).
For the distance formula, the Hilbert projection onto the closed
cone has a residual in its polar, orthogonal to that projection;
normalizing this residual gives equality. The zero functional
covers zero distance.

For a PSD tensor, K:Psi<=tr(K) max(0,lambda_max Psi).
The ordinary dual norms and the error pairing now give S(16).
This proof permits arbitrary actual smooth profiles and tests;
it is not an arbitrary finite rank surrogate.

## 5. Evaluating the source and kernels

Nativea29's exact optical law uses the original unit plane:
ell_D(E_D z)=Im integral_Gamma z bar q,
ell_D(R)=gamma||F_R||²=Pi>0.
The first formula kills Wf and Vt z for real f,z. It gives
ell_D(S K)=integral r_K/4=0. At Sigma the exact current sensitivity
is b=2gamma Re(q_B bar(T_B*F_R)); the outer sign in our correction
map makes its contribution integral b g. This proves S(19).

In particular a retuning choice cannot secretly supply a scalar
outer correction. Applying the same functional to any approximation
gives the stated lower test, using the actual signed R in S(17).
For inner-only outputs, restrict the nonzero optical functional
to H_B; it is nonzero there because it takes value Pi on R.
This gives the stated positive lower distance. We do not infer
that this is the sharp distance for a further constrained map.

Here are the actual kernel evaluations. First q cannot vanish on
any nonempty open wall patch. Otherwise U_D has zero Cauchy data
there; zero extension through a smaller patch solves Helmholtz
distributionally, and continuation on the connected own exterior
forces U_D=0, contradicting its coefficient-one plane at infinity.
Thus {q!=0} is dense. If Wf=0 in X, the outgoing field is zero on
the observed annulus, hence everywhere in G_D, and qf=0 on the
complete wall. Density gives f=0. W is injective on real smooth
complete-wall profiles.

The native t_a are independent, so Vt=W T is injective. By the
identity Pctl I_t=0 every nonzero original tuning response is
annihilated as an input by retuning. Applying W's injectivity to
the direct control decomposition f=(I-TL^-1C)f+TL^-1Cf
proves the ordinary direct-sum assertion in S5(a).
No norm-closed direct-sum assertion has been made.

For the exposed first jet,
Wh_N+Vt eta_N=W(h_N+Teta_N).
If it vanished, injectivity would force h_N+Teta_N=0 as a wall
profile. The supports of h_N and of all t_a are disjoint, hence
h_N=0. This proves S(20) on the actual body. A nontrivial finite
carrier list satisfies
integral h_N² -> (1/2)sum_j integral a_j²>0
by the noncritical diagonal/mixed estimates. Thus it is nonzero
for every sufficiently large N. Separated observation kernels
give Wh_N=O_m(N^-m). The exposed C integral has the same decay,
so eta_N and Vt eta_N do as well. This proves both strict
positivity and superalgebraic smallness of m_N^obs.

Finally apply the exact single-body optical identity to Dnew and D,
both illuminated by the same unit p. Subtracting and completing the
square gives
ell_D(Obs(U_Dnew-U_D))=gamma||F_Dnew-F_D||².
A nonzero outgoing observed difference has nonzero full far field
by Rellich uniqueness. This proves S5(c). Effective balance is a
limit property; it is never used as an exact finite-carrier identity.

We next prove that the ACTUAL retuning tensor is not the zero map.
This uses the full third lift and is stronger than an arbitrary
matrix counterexample. Suppose all B_ij vanished on a nonempty
q-coordinate region. Shrink to a polar-coordinate rectangle with
coordinates (Rq,theta), and put
psi=(kappa_1,kappa_2,kappa_3)/Rq=a+i b, where a,b are real R3 vectors.
Multiplying the tensor equation by the coordinate metric inverses
and dividing by Rq² yields its three covariant coordinate identities:

 a_R a_R^t-b_R b_R^t=0,
 sym(a_R a_theta^t-b_R b_theta^t)=0,
 a_theta a_theta^t-b_theta b_theta^t=a a^t-b b^t.           (P5a)

Here R subscripts denote the Rq coordinate, not the residual.
If a_R is nonzero at a point, it remains nonzero on a smaller
rectangle. The first identity forces b_R=epsilon a_R for one
locally constant sign epsilon in {1,-1}. The second then says
sym(a_R(a_theta-epsilon b_theta)^t)=0. For real vectors u!=0,
sym(u v^t)=0 forces v=0: evaluate on u and on vectors perpendicular
to u, then on u itself. Thus a_theta=epsilon b_theta.
The left side of the last identity is zero, so b=plus or minus a
where a is nonzero. On a still smaller open set that sign must be
epsilon, since the opposite sign contradicts a_R!=0.
All kappa_j then have the SAME constant complex phase, pi/4 or
-pi/4 modulo pi, times real functions on an open wall set.

For any one lift this implies zero Cauchy data for
w_j-exp(2i phi)conjugate(w_j) on that set. The lift and its
conjugate solve homogeneous Helmholtz on the connected exterior of
the housing, which contains the exposed patch. Zero-extension
continuation makes them equal throughout that exterior. One side
is outgoing and the other incoming; the common field has zero far
field and vanishes there. The complete positive Gram excludes this
for every nonzero lift. This is a contradiction. If b_R were nonzero
and a_R zero, the first identity would already fail. Hence
a_R=b_R=0 everywhere on the rectangle.

Now a,b depend only on theta. Put V(theta)=[a(theta),b(theta)]
and J2=diag(1,-1). The remaining identity is
V' J2 V'^t=V J2 V^t. On any interval where V has rank two,
both sides have rank two and range span V; thus span V'=span V.
Consequently V'=V M(theta) for a smooth real 2-by-2 matrix M.
The column plane of V is constant on that interval: solve this
linear matrix ODE from an interior point, or apply its fundamental
matrix. Because it is a plane in R3, some fixed nonzero real c
annihilates both a and b throughout the interval. Then
sum c_j kappa_j=0 on an exposed open patch, so the outgoing lift
sum c_j w_j has zero Cauchy data there and zero far field.
This contradicts c^t G c>0.

There can therefore be no rank-two point. At a point where
V J2 V^t is nonzero, V has rank one. On a small interval this
symmetric matrix has rank one. Equality forces V' also to have
rank one and the same range; a rank-two V' would give rank two
after multiplication by the invertible J2. A nonzero column of V
has derivative in its own line, so that line is constant locally.
Again a fixed nonzero real c annihilates a and b, contradicting
the Gram. Thus V J2 V^t=0 everywhere. It follows that b=plus or
minus a wherever a is nonzero, giving the same constant-phase
contradiction locally. If a=b=0 on an interval, the lifts already
have zero Cauchy data there. All alternatives are impossible.
This proves that some B_ij is nonzero on every such region.

Choose a point and tangent vector v with v^t B_ij v!=0.
Perturb v if necessary so v·J!=0 while retaining the strict sign.
Choose one affine q-coordinate phase whose gradient at that point
is perpendicular to v. On a sufficiently small neighborhood,
Q(phi):B_ij has a fixed nonzero sign and Q(phi)J is nonzero.
Choose a nonzero compact smooth amplitude a there. Its value and
first derivative at an interior point may be selected so that
div(a² Q(phi)J) is nonzero there: the coefficient of grad(a)
is the nonzero vector 2a Q(phi)J. This choice can be realized by
a local affine jet times a cutoff. Then
K=a² Q(phi) is an actual positive single-carrier tensor,
r_K!=0, and H(K)_ij has the strict selected sign.
Injectivity of Vt and L^-1 gives S(20a). No lower numerical size,
rank-six conclusion, or divergence-free-kernel conclusion follows
from this construction.

## 6. Complete modal forcing and the actual finite-moment correction

Let u be the complete pulled total field. Along an actual ordinary
velocity Ef the fixed unit-plane load differentiates to zero, so
 B0(dot u,y)=-B'[Ef](u,y)=F_f(y).
The full complement/Schur solution is
 dot u=Q0(F_f|W0)+w Z^-1 N_f.                              (P6)
No derivative of beta, no lift derivative and no third coefficient
has been dropped: all are already present in F_f=-B'[Ef](v+w alpha,.).
For comparison,
 dot beta_j=-B'[Ef](w_j,v), dot Z_ij=B'[Ef](w_i,w_j).
Differentiating Z alpha=beta yields the same formula for
dot alpha=Z^-1 N_f because the complementary lift terms cancel
by their defining orthogonality.

The Eulerian derivative is E_D(-qf), whereas the material derivative
is that field plus Ef·grad U_D. Taking native transported moments
and applying (P3) proves
 N_f=integral kappa(-qf)+Z ell(Ef·grad U_D).                 (P7)
The second term is especially relevant to the actual six knobs.
It cannot be removed by treating them as exposed controls.

For the exposed effective phase, its moments are those of
(i/4)E_D(r_K/bar q). Its exposed ambient transport vanishes on
the reference moment support. The root displacement at this order
is -L^-1(Cf+H(K)/4), whose material moment numerator is the FULL
N_t times that displacement. Adding gives S(21).
For the pure phase, integration by parts gives
i integral kappa_j div(KJ)/bar q
=-i integral K:symtensor(J,grad(kappa_j/bar q)).
This proves S(22), including its sign and the factor 1/4.

There are at most six independent real tensor weights. If there
are none, the tensor modal map is zero and its projector is the
identity, with no inverse-Gram term. Otherwise choose an
open O and chi as in S6, take a basis of their restrictions to
{chi>0}, and require the corrected K's support to be compactly
contained there. The Gram G is positive definite: if a real
coefficient vector has zero quadratic form, its continuous tensor
combination is zero wherever chi>0, contradicting independence.
Direct multiplication proves all basis moments of Kperp vanish.
Every original Re/Im component is a fixed linear combination of
this basis on the supports of K and of the correction. Thus all
three complex components of mret(0,Kperp) vanish.
Leibniz differentiation of the explicit correction gives S(24).

For every fixed observation norm X or Yplus, the price of the
removed response is exactly bounded by
 ||Aret(0,0,K-Kperp)||
 <=||[Aret(0,0,chi psi_a)]_a||_(Rr->observation)
                   ||G^-1|| |(integral psi_b:K)_b|.       (P8)
The divergence profile price is
 ||r_(K-Kperp)||Cj
 <=C_j(J) ||chi psi||_(Rr->C(j+1))
                   ||G^-1|| |(integral psi_b:K)_b|.
These are forward fields of actual tensor weights. The matrix is
not a chosen abstract rank example, and neither its smallest
eigenvalue nor the subtraction's target alignment has been bounded
favorably. The correction generally has both signs; no positive
carrier is asserted for Kperp without a separate positive-margin test.

The observation-factorization test can also be decided exactly at
the algebraic level. If Wf+SK=0, outgoing uniqueness gives zero
complete inner boundary data. On P,
 -|q|² f+i r_K/4=0,
whose real and imaginary parts give f=r_K=0. Outside P, qf=0,
and the nonvanishing-dense argument in section 5 gives f=0.
This proves S(25). On this kernel,
Aret(0,0,K)=-Vt L^-1 H(K)/4.
Since Vt and L^-1 are injective, this vanishes iff H(K)=0.
A linear map factors through another iff it kills the other's
kernel: define the factor on an image by selecting a preimage,
and kernel vanishing is exactly independence of that selection.
This proves the stated equivalence. Idempotence follows from
Pctl²=Pctl. Extension to a bounded map on a strong closure
requires the displayed X bound; algebraic factorization alone
does not supply it.

There is also a finite target-compatibility form of S(13) without
choosing an arbitrary rank surrogate. By S(9), the annihilators
restricted to H_B have dimension at most seven. Choose an actual
X-orthonormal basis z_1,...,z_m of Mret-perpendicular inside H_B
and set lambda_j(Z)=(z_j,Z)_X,real. Every lambda_j must solve
the full incoming system (12). For the actual residual,

 dist_X(R,Mret)²=sum_j |lambda_j(R)|²,
 lambda_j(R)=s²lambda_j(L_delta)+lambda_j(epsilon0)
                                      -integral_0^a lambda_j(V_u)du. (P9)

This is an exact finite strong-X test with the complete original
source; it does not claim those incoming solutions or their values
have been computed. In the b=0 case the already evaluated optical
functional is one nonzero member of this obstruction space.
For the positive cone, the stronger inequality family (14)--(15)
still applies and cannot be replaced by (P9).

If zero modal forcing is required in addition to retuning, (21)
is its full six-real-moment test. For the signed controls its
additional strong-range loss is at most six: take a basis of the
finite-dimensional image of x->Re/Im mret(x), choose ACTUAL
smooth control preimages for that basis, and subtract those
preimages to project onto the kernel. This statement gives no
favorable cost or positive preimages. Formula (23) is the explicit
tensor-only correction when one chooses to pay the actual Gram.
The unresolved physical issue is the effect of this correction
on the same raw target and its positive carrier realization.

## 7. Complete inverse and the literal old cap

Here we reconstruct the constrained full inverse certificate so
the reader need not use the unaccepted R4 proposition.
Let t=t_h>0. From the SAME ac6 root choose finite caps

 ||Q0||<=q0, ||w0||_(C3->V)<=W0cap,
 ||w0||_(C3->H1(N))<=t L0,
 lambda_min((F0/t)*(F0/t))>=g0>0.

The exposed factor follows directly from the native complete aperture
representation
 w0,j(x)/t=integral_(all actual mouths) P_y^C(x)dmu_h,j(y).
The measures retain their true densities, masses, variation, diameter
and all three columns. On the separated exposed collar N, derivatives
of the complete housing Poisson kernel are bounded. Integrating them
against the native finite total variation gives L0 and every needed
fixed local kappa/t derivative. The full radiation Gram reserve is
nativeac6's already paid same-root reserve. No h is selected again.

Let a be the exposed ambient C1 displacement and b the remaining
ambient C1 displacement, INCLUDING knobs. On a fixed geometry ball
the exact coefficient differences satisfy
 |Delta_P B(x,y)|<=C_P a ||x||H1(N)||y||H1(N),
 |Delta_G B(x,y)|<=C_G b ||x||V||y||V.
For compositions use a telescoping coefficient difference and include
the actual coordinate comparison constants. Put
 D_P=2q0 C_P L0, D_G=2q0 C_G W0cap,
 delta=D_P a+D_G b/t, delta_*=min(1,sqrt(g0)/(2 C_F)).
Assume
 q0(C_P a+C_G b)<=1/2, delta<=delta_*.                      (P10)

The complement inverse Q then has norm at most 2q0.
The lift difference d_j=w_j-w0,j lies in W0 and solves
B(d_j,z)=-Delta B(w0,j,z), so ||w-w0||V<=t delta.
Consequently ||w||H1(N)<=t(L0+delta) and
||F/t-F0/t||L2<=C_F delta. Singular-value comparison yields
G=F*F >=g0 t² I/4. The complete real outgoing energy identity
gives Z=Re Z-ikG, hence ||Z^-1||<=4/(kg0 t²).
For every full load F,
 R_V F=Q(F|W0)+w Z^-1(F(w_j))_j.                           (P11)
This proves
 K_*=2q0+4W_*²/(kg0 t²), W_*=W0cap+t delta_*,
 ||R_V||<=K_*,
 ||R_V||_(V*->H1(N))<=Kloc
            =2q0+4W_*(L0+delta_*)/(kg0 t).                (P12)

These are caps for the ENTIRE inverse. Every complementary mode and
every sphere harmonic remains in (P11); positivity does not truncate
the real part of Z. It is the full complex Gram, not a mean-zero rule,
that supplies the nonvanishing inverse.

The old native class independently requires ||R_V||<=2K_D.
Here is a separate sufficient test, not an identification of K_* with
2K_D. Along a path satisfying (P10), use
dot R_V=-R_V dot B R_V.
B and its inverse are bilinearly symmetric. Duality on V and the
local form estimate, with (P12) for each of the two factors, gives
 ||R_V dot B_P R_V||<=C_P Kloc² ||dot V_P||C1,
 ||R_V dot B_G R_V||<=C_G K_*² ||dot V_G||C1.
Thus, writing A1 and B1tot for the respective TOTAL variations,
require

  C_P Kloc² A1+C_G K_*² B1tot <= K_D.                      (P13)

Since the old inverse has norm at most K_D, integration proves the
literal cap 2K_D all along the path. This is a sufficient upper
certificate; its failure is not an impossibility theorem.

For root restoration the complete two-sided Schur identity
Z-Z0=(Delta B(w_i,w0,j)) gives a defect
d(a,bother)<=C_rP t² a+C_rG bother before retuning.
The implicit-branch construction in section 3 uses
2||L^-1||d<=r_u and the full derivative ball. Differentiation along
the branch gives
 integral|dot z|<=C_root(t² A1+B1other).                    (P14)
Here C_root includes the actual inverse of the moving six-root
Jacobian and full chart derivative bounds. The total global debit is
B1tot=B1other+C_tune,1 C_root(t² A1+B1other).
Insert this number in (P10),(P13), and impose the actual root-radius
and geometry restrictions. Every condition holds on a positive
neighborhood of zero at the existing h. They are not known to hold
at a prescribed useful residual step.

For a pure exposed retuned path, (P13) has the sufficient coefficient
C_P Kloc²+C_G K_*² C_tune,1 C_root t² multiplying A1.
The displayed terms have scale t^-2 when the listed normalized caps
are fixed. This retains R4's mechanism for avoiding the generic
inverse-driven t^4 carrier penalty, while preserving the literal old
cap separately. No universal h-uniform constant or lower barrier
is inferred from this scale accounting.

## 8. One physical realization, all errors and fixed-order costs

Fix ONE positive carrier tensor and its finite representation, and
fixed real ordinary profiles f,g. All parameters n,h, roots, source
rows and physical operators were already frozen. For each N use the
TOTAL h_N and g_N, not separate compensators. By the native complete
DtN mapping and fixed smooth amplitudes,
 ||h_N||Cj<=H_j N^j, ||g_N||Cj<=G_j N^(j+3).                (P15)
The conservative exponent includes all necessary fixed derivatives
and the full outgoing operator. The constants depend on the chosen
profiles, q^-1 on P and this body's complete inverse.

Use exposed height tau sigma h_N+tau² sigma² g_N/2, add
tau² epsilon f on the complete inner wall and tau² epsilon g on the
outer wall in the declared charts, and solve the actual six roots.
Here epsilon=sigma²/N. Composition/regraph terms enter the same
finite smooth derivatives of the chart. For pure phase,
eta_N=-L^-1 C h_N. The first-jet observation norm
m_N^obs=||Wh_N+Vt eta_N||X is positive for large N by section 5.
Also put n_N=N_(h_N)+N_t eta_N and
m_N=max(m_N^obs,|Z^-1 n_N|). The exposed formula
N_(h_N)=-integral kappa q h_N shows that n_N and Z^-1 n_N
decay superalgebraically at this fixed body. The joint m_N is therefore
strictly positive and superalgebraically small. The inverse Z is fixed,
not silently treated as uniformly bounded across h.

The full normalized phase error is bounded by the following sum,
with finite constants on the actual common root/geometry ball:

 E1=sigma m_N^obs/epsilon,
 E2=C_K/N,
 E3=(sigma²/epsilon)
      [C_mix,1 ||h_N||C2 |eta_N|+C_mix,2 |eta_N|²],
 E4=C3 [sigma||h_N||C2+sigma²||g_N||C2]³/epsilon,
 E5=C2 [sigma³||h_N||C2||g_N||C2
                              +sigma^4||g_N||C2²]/epsilon. (P16)

C_mix,1 includes the complete U_fu and U_u L^-1 Re Z_fu caps;
C_mix,2 includes U_uu and U_u L^-1 Re Z_uu. The second line includes
the full U_u L^-1 multiple of the root average's remainder. C2,C3
belong to the ACTUAL implicit retuned map, not the fixed-knob map.
For nonzero f,g also use
delta_N=sigma||h_N||C2+sigma²||g_N||C2
                                      +epsilon(||f||C2+||g||C2)
in the cubic remainder. The quadratic cross terms with ordinary
motion, divided by epsilon, are bounded by
C[delta_phase(||f||C2+||g||C2)
                       +epsilon(||f||C2+||g||C2)²].
All outer conormals are the true q_B, and all observations are on
the fixed exterior master domains. No continuation into the moved
outer material is used.

Set epsilon_N=m_N and sigma_N=sqrt(Nm_N).
Superalgebraic decay gives E1<=sigma_N->0 and E2->0.
For E3, N||h_N||C2 |eta_N|->0 because eta_N decays faster
than any power. For E4 the worst displayed pure-carrier term is
O(sqrt(m_N)N^(15/2)); the compensator term is
O(m_N²N^18), and mixed terms obey the same vanishing.
For E5 the terms are O(sqrt(m_N)N^(17/2)) and
O(m_N N^12). They vanish as well. The ordinary cross and
pure terms vanish by the same decay.

The first material modal coefficient divided by epsilon_N is bounded
by sigma_N |Z^-1 n_N|/m_N<=sigma_N. The second coefficient follows
from the tested N37 identity with the three actual smooth tests
kappa_j/bar q, the complete root chain rule, and (P7).
Its finite remainders satisfy the analogues of E2--E5 with the actual
fixed material-moment derivative constants. Thus the normalized
pulled modal coefficient tends to Z^-1 mret(f,K). This implication
would not follow solely from an observation-norm choice of scale.

The full fixed-order exposed ambient cost is S(28).
The ordinary, tuning and outer costs stated there follow from the
chosen extension (P2), (P14), and the independent outer extension.
For every fixed j they tend to zero. Hence, for all sufficiently
large N, (P10), the actual root ball, (P13), and every fixed geometric
margin hold. Small C1 gives an ambient diffeomorphism; small C2
retains the fixed wall collars, separation, reach, positive channels
and all three connectedness conditions by isotopy. This uses the
same positive h, not channels tending to zero.

For each fixed j, the inverse ambient maps obey the derivative
recursion obtained from DTheta^-1=(DTheta)^-1 composed Theta^-1;
once ||DTheta-I||<1/2, their Cj displacement is bounded by a fixed
polynomial of the displacement seminorms through j. The complete
normal and area Cj changes have analogous bounds using seminorms
through j+1. All constants are evaluated in the fixed wall atlas;
none asserts one uniform bound over all j.

Full field costs follow by differentiating the complete weak
equation, with the K_* or literal 2K_D cap and the original load.
For example
 ||dot u||V<=2K_D ||dot B|| ||u||V,
 ||u||V<=2K_D ||Lp||,
so their integrated material H1 debit is at most
4K_D²||Lp||[C_P A1+C_G B1tot].
Separated exterior kernels give the corresponding X/Yplus debit
with their actual fixed extraction constants.
For each fixed wall derivative order j, the scalar physical
conormal differential is
 -Lambda(q f)-H_Gamma q f+Vtan·grad_Gamma q.
Local boundary regularity of the complete inverse supplies a finite
cap by C_q,j times the total ambient seminorms through j+3.
The tuning and outer contributions use their own full fields,
DtN and current conormals. Thus the same sequence has vanishing
full fixed-order conormal/normal/area/ambient costs, without an
unpaid identification of H1 convergence with strong wall convergence.

We have proved, for every fixed admissible positive triple,
 [Obs(U_D,N-U_D)-Obs(U_B,N-U_B)]/epsilon_N
                                      ->Aret(f,g,K) in X. (P17)
The entire root path and literal inverse cap hold for large N.
If K=0, use an ordinary small-parameter path with implicit roots;
no carrier sequence is needed. Finite sums of tensors are implemented
as one carrier with the total compensator, so this also justifies
the physical-effective cone used in section 4.

These are existence sequences with full costs. They do not permit
replacing epsilon_N by a useful prescribed theta e. For an actual
normalized triple with ||Aret(f,g,K)-R/e||X<=eta, a physical update
at epsilon=theta e would have residual bound
 (1-theta+theta(eta+E_N))e, 0<theta<=1,
only AFTER all of (P10),(P13)--(P16), both walls' geometry, profiles,
root radii and current conormals are paid at that same epsilon.
Neither such a useful normalized triple nor the simultaneous budget
has been supplied here.

## 9. Self-check of the unresolved alternatives

Two attempted shortcuts fail to establish the requested target consumer.

First, removing the six root coordinates does not establish an
observation projection: (25) requires H to annihilate all divergence-free
tensor controls, and even then X continuity is a separate condition.
The physical test is a differential/tensor identity in the actual
kappa and q, not a formal dimension count. The original tuning
directions and disjoint exposed carriers explicitly test this
distinction on the frozen body.

Second, zero resonant numerator is feasible as a signed finite-moment
constraint through (23), but its correction subtracts definite actual
fields (P8), and its inverse Gram may be expensive. The tensor may
lose positivity. There is no reason from the full complex radiation
Gram alone for the six real tensor weights in (22) to have a favorable
rank or for a positive compatible tensor to approximate R/e.
No counterexample to useful full control has been produced; neither
has its existence been proved.

The first successful source evaluation is the exact surviving optical
deficit (19), including the current true q_B and complete F_R.
The first still-unpaid arrow is a useful positive raw-target profile
satisfying the complete retuned adjoint/moment tests, with a compatible
old-cap and physical cost budget. Independent verification and any
further research assignment belong to main; this round has no gate
or automatic successor.
