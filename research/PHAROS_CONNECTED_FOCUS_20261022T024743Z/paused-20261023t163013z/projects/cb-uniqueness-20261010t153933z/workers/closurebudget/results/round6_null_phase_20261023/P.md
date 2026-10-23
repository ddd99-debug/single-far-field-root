# Proof of the actual null-phase tensor proposition

execution_backend: PHAROS. WHOLE AUTHOR / UNVERIFIED.
R5 ffc3263e117b5d7b is method credit, never a predecessor. The root
Hessian, effective map and physical realization used here are rebuilt.

## 1. Which actual chart is used, and its analytic regularity

There are two different zero constructions in the accepted dependency
chain. Fact be009316fe50f7a8 S3/P9 supplies protected spherical cavity
zeros. They are not the source of the present housing chart. Fact
affc6ad13adab66d S7 constructs source zeros on the housing Gamma_C;
P7(7.1)--(7.3) transfers them to the ACTUAL positive-h body using

 U_D=U_C+P_C nu_h,
 ||q_h-q_src||Cj(T)
       <=K_T,j,0 e_nu+K_T,j,1 d_ap M_nu=E_q,j(h).        (P1)

The neighborhoods T are separated from all mouths and reference
moments. The quantities e_nu and M_nu include all three actual lift
coefficients, every aperture density and the background. Its actual
zero/inverse margins are imposed in ac6edaca56e3ddfa P8.2(8.5) on
the same h*. The ac6 first update moves B alone. Thus this housing
zero and disk are unchanged at the first output. No h, endpoint,
root or geometry is selected again in this proof. The actual lift
representations and positive full Gram are those of the same root.

The entire chosen disk, including its q-zero center, is an unchanged
real analytic torus patch. The complete U_D and all three w_j satisfy
homogeneous Helmholtz with zero Dirichlet trace in a fluid collar
there: the lift moment sources are inside the remote cavity. Smooth
up-to-wall regularity is the full fixed-body elliptic machinery of
9c6765dbbdd8695f, Part I. The scalar analytic boundary input already
used in be009 P1 applies also to each lift on this separated patch.

For explicit literature grounding, use Ma--Qian--Wu--Zhang, *Symmetry
of hypersurfaces with symmetric boundary*, arXiv:2211.06836v2 (23 Dec
2023), Theorem 4.6 and Definitions 4.4--4.5. Its complete scalar
specialization is: a C^{2,alpha} solution of a uniformly elliptic
second-order equation with analytic coefficients and analytic
Dirichlet data on an analytic boundary portion extends real
analytically across that portion. Here the operator is -Delta-k²,
the principal symbol is |xi|², the boundary datum is zero, and the
actual torus patch is analytic. Apply it separately to real and
imaginary parts on a bounded fluid collar. Remote walls need not be
analytic. Consequently q and kappa_j are real analytic on the disk.
The analytic inverse function theorem makes its actual q coordinate
inverse analytic after restriction. This invocation is qualitative;
no analytic width or numerical price is extracted from it.

The paper and its definitions/theorem/application proof were read;
its theorem recalls Morrey's boundary theorem, rather than re-proving
it. The local factorial-estimate mechanism is also recorded in the
accepted be009 P1. No claim of a fresh full reading of Morrey's 1958
proof is made. This is the one external analytic result used here,
grounded by the native theorem-search hit and the exact v2 text.

All lifts are homogeneous and outgoing on connected G_C. In
particular no continuation of a cavity source as a homogeneous
solution is used. For every nonzero real c, the outgoing combination
w_c=sum c_j w_j has nonzero far field because

 ||F_lift c||L2²=c^T G c>0.                              (P2)

The Gram is the complete three-column radiation Gram at h*, including
all cross terms. The complement and original load enter the physical
q in (P1) and (S1); q is not a chosen boundary density.

## 2. A radial-homogeneity rigidity argument for actual conormals

Fix a nonzero real c and write kappa_c=sum c_j kappa_j,
psi_c=kappa_c/R on the punctured q disk. Suppose on a nonempty open
subset that Re[(partial_R psi_c)²]=0. Restrict to a connected polar
rectangle. Write partial_R psi_c=a+i b with real a,b. Then
(a-b)(a+b)=0. If a-b is identically zero, take epsilon=+1. Otherwise
there is a smaller nonempty open rectangle on which a-b is nonzero,
so a+b=0 there, and take epsilon=-1. This includes the case a=b=0.
In either case b=epsilon a on a nonempty open set. Hence

 partial_R[(kappa_c-i epsilon conjugate(kappa_c))/R]=0.   (P3)

Put f(u,v)=kappa_c-i epsilon conjugate(kappa_c), defined on the
ENTIRE q disk, including (0,0). It is real analytic. Equation (P3)
says (u partial_u+v partial_v)f=f on an open set. The difference
of the two sides is analytic, so it vanishes on the connected disk.
For clarity, analytic uniqueness follows by the convergent Taylor
series on each ball and a chain of overlapping balls: the set to
which the zero germ continues is both relatively open and relatively
closed along any compact path. Expanding at (0,0), every homogeneous
Taylor term of degree m satisfies (m-1)f_m=0. Therefore

 f(u,v)=A u+B v                                           (P4)

for two constant complex numbers A,B. The same Taylor identity
continues this equality to the whole disk.

Consider the ACTUAL field, only on G_C,

 V=w_c-i epsilon conjugate(w_c)-A Re U_D-B Im U_D.        (P5)

Every summand solves homogeneous Helmholtz there. On the chosen
housing disk its value and material normal derivative are zero,
by the actual sound-soft traces and (P4). Zero extension through a
smaller disk has no distributional Dirichlet or conormal jump and
solves Helmholtz across that disk. Interior unique continuation
then gives V=0 on the connected G_C. This use of unique continuation
is supported by the complete source/Green machinery of native9c;
for constant Helmholtz it also follows from harmonic analyticity
of exp(kt)V(x) in one additional real variable.

At infinity w_c and its conjugate are O(|x|^-1), while
U_D=exp(ik d·x)+O(|x|^-1). Thus (P5) implies
A cos(k d·x)+B sin(k d·x)=O(|x|^-1). Fix any real s and a unit
e perpendicular to d, and let x=s d+R0 e with R0 tending to infinity.
The left side is A cos(ks)+B sin(ks), so it is zero for every s.
Taking s=0 and s=pi/(2k) gives A=B=0. The coefficient-one plane,
with the original k,d, is essential at this step.

It follows that w_c=i epsilon conjugate(w_c) on G_C. The left side
is outgoing and the right side incoming. Both radiation conditions
force the full far field to vanish: subtract them to obtain
2ik w_c=o(r^-1), and compare its outgoing FF4 asymptotic. This
contradicts (P2). The supposition was false, proving (S3) for every c.

Notice that this argument does not deduce six-dimensional moment
rank from nonvanishing. It proves the particular actual transverse
weight is nonzero on every open testing region, and uses all three
columns through the definite Gram assertion (P2).

## 3. The supported pointwise-null tensor and its finite price

Take c=e3. By section 2 some point of the interior of A1 has
h_e3!=0. By continuity select a smaller polar rectangle O with
compact closure in that interior and |h_e3|>=delta>0 of one sign.
Choose any nonzero smooth real bump beta supported in O. This is
a selection using the actual function h_e3; no numeric alignment
or lower bound independent of this body is supplied.

Because J^flat=R² dtheta and dtheta(X_R)=0, (S4) gives
Kstar J=0 pointwise. It is symmetric and positive semidefinite.
Its extension by zero is smooth since beta vanishes in a whole
neighborhood of the edge of O. With the actual tensor contraction,

 (X_R tensor X_R):B_ij
       =R² Re[partial_R(kappa_i/R) partial_R(kappa_j/R)].

The term involving grad theta vanishes, and dS=mu R dR dtheta.
These identities give exactly (S5), including its lower bound for
the 33 entry. Leibniz differentiation in the fixed actual chart,
followed by the finite chart/covariant norm comparisons, gives (S6).
In particular neither curvature nor the area density was discarded.

A useful full coordinate check is the following. If K^{ab} are its
contravariant components in (R,theta), set T^{ab}=mu R³ K^{ab}.
Then

 r_K=(mu R)^-1[partial_R T^{R theta}+partial_theta T^{theta theta}],
 H(K)_ij=integral T^{ab} Re[psi_i,a psi_j,b
                             -psi_i psi_j delta_a,theta delta_b,theta].
                                                               (P6)

Our witness has only T^{RR}=beta². This is a direct kernel
calculation on the curved wall, not an annihilator assertion.

## 4. Complete shape and root identities used by this theorem

The weak form at a real complete-wall ambient displacement Theta is

 B_Theta(x,y)=integral[A_Theta grad x·grad y-k² J_Theta xy]
                         -<Lambda_45 Tr x,Tr y>,
 A_Theta=J_Theta DTheta^-1 DTheta^-T,
 J_Theta=det DTheta.                                     (P7)

It is complex bilinear. The sphere operator is complete. All our
maps are identity near the sphere, so Lp is unchanged. At identity,

 B'[V](x,y)=integral[((div V)I-DV-DV^t)grad x·grad y
                                          -k²(div V)xy]. (P8)

The native real moments remain fixed on the reference domain.
Differentiate B(w_i,W0)=0 and ell(w_i)=e_i. The lift derivatives lie
in W0, so symmetry and orthogonality give dot Z_ij=B'[V](w_i,w_j).
For exposed V=Ef this localizes by the divergence identity and
homogeneous lift equations to integral f kappa_i kappa_j. There is
no moment source on the entire support of V. For knobs retain (P8).

One extension convention for all complete-wall profiles is as follows.
Take any fixed normal collar extension E0. Let
Gt_ab=integral_Gamma t_a t_b dS. The t_a are independent: their
native profiles on the protected tuning patch are the six independent
quadratic forms with a common nonzero normal-projection/cutoff factor.
Thus Gt>0. Set

 d(f)=Gt^-1(integral t_b f)_b,
 Ef=E0f+sum_a d_a(f)(V_a-E0t_a).                         (P9)

This has normal trace f and E(t_a)=V_a. Each fixed Cj norm is at most
||E0||_j||f||Cj+sum_a||V_a-E0t_a||Cj ||Gt^-1||
times (sum_b||t_b||L1²)^(1/2)||f||C0. Exposed profiles miss every
t_a, so there (P9) is exactly E0f. This fixes the transport in C,Nf.

The complete exposed zero-moment Eulerian lift derivative is
-E^c(f kappa_j), where

 E^c z=E_D z-w Z^-1 integral kappa z,
 Lambda^c z=Lambda_D z-kappa^t Z^-1 integral kappa z.     (P10)

Green's identity gives Z ell(E_D z)=integral kappa z. The complete
outgoing sphere Wronskian vanishes. This proves (P10); it retains
the full Z inverse and all three lift columns. Differentiating the
normal traces and area in a normal graph gives

 kappa_j'[f]=-Lambda^c(f kappa_j)-H_Gamma f kappa_j,
 (dS)'=H_Gamma f dS,
 Z_ff[f,f]_ij=-integral[f kappa_i Lambda^c(f kappa_j)
                    +f kappa_j Lambda^c(f kappa_i)
                    +H_Gamma f² kappa_i kappa_j].        (P11)

Here the material normal is opposite the fluid outward normal; this
accounts for the plus sign in Z_f=integral f kappa_i kappa_j.

For one total h=h_N and the complete g=g_N of (S14), the curvature
terms in Z_f[g]+Z_ff[h,h] cancel exactly. Its complex ij entry is

 D_N,ij=integral h{
  (kappa_i kappa_j/q)Lambda_D(qh)
 +(kappa_i kappa_j/conjugate q)conjugate(Lambda_D)(conjugate q h)
 -kappa_i Lambda^c(kappa_j h)-kappa_j Lambda^c(kappa_i h)}dS.
                                                               (P12)

conjugate(Lambda_D) means incoming conjugation of the outgoing
operator. It is not its bilinear transpose. The original plane load
does not vary, and no third entry or complementary response is removed.

We detail the average in (P12), rather than taking it from R5. The
accepted localized calculus in native91c P6b--6e writes
Lambda_D=Lreal+i Krad, with Lreal real and bilinearly symmetric,
principal symbol -|xi|_g, and Krad smoothing on the fixed support.
Lambda^c-Lambda_D is also smooth there, by (P10). Repeated integration
by parts in each affine-q carrier variable makes the quadratic
contributions of these smooth kernels O_M(N^-M), with the actual
finite kernel/profile seminorms. They are estimated, never set to zero.

Write s=kappa_i kappa_j. After symmetry of the Lreal kernel, its
multiplier in (P12) is

 [s(x)q(y)/q(x)+s(y)q(x)/q(y)
  +s(x)bar q(y)/bar q(x)+s(y)bar q(x)/bar q(y)]/2
                  -kappa_i(x)kappa_j(y)-kappa_j(x)kappa_i(y).

Its diagonal value and first y derivative vanish. Its second
diagonal derivative is twice
R² grad(kappa_i/R) symtensor grad(kappa_j/R)
                     -kappa_i kappa_j grad theta tensor grad theta.
This follows by substituting grad q/q=grad log R+i grad theta in
each differentiated product; the derivatives of grad log R cancel
in the square completion. Multiplication by the quadratic kernel
difference contracts minus one half of the xi Hessian of -|xi|_g.
Thus the complete leading real symbol is

 |xi|_g^-1 B_ij:(I-xihat tensor xihat),                  (P13)

with remainder of order at most -2. All metric/density lower terms
enter that remainder, as in native91c's actual-area quantization.

For precision about the oscillatory limit, the localized real symbol
p=p_-1+p_rem has |p_rem(x,xi)|<=C<xi>^-2 and
|partial_xi p_-1|<=C|xi|^-2 away from zero. On each amplitude use

 e^-iNxi0·x Op(p)(a e^iNxi0·x)
  =(2pi)^-2 integral e^ix·eta p(x,Nxi0+eta) ahat(eta)deta.

On |eta|<=N|xi0|/2 the difference from N^-1 p_-1(x,xi0)a is
bounded by C N^-2(1+|eta|)|ahat(eta)|. On the complement the
weighted Fourier tail gives the same bound after integration,
using a finite number of amplitude derivatives. The separated
output kernel is bounded by two integrations by parts. Mixed and
doubled carrier phases have nonzero constant q covectors and gain
one extra inverse power by integration by parts. These are precisely
the checked mechanisms in native91c P6c--6e, applied to (P13).
The cosine diagonal contributes one half. Therefore, for the actual
finite list and uniformly on its compact amplitude family,

 N Re D_N=H(K)/2+O(C_K/N).                               (P14)

C_K contains finitely many actual q,q^-1,kappa,metric,cutoff,phase,
amplitude and complete-symbol/smoothing-kernel seminorms, including
Z^-1. No uniformity across h or arbitrary profile families is asserted.

The exact second boundary trace of the same compensated field is
2i h Im(bar q Lambda_D(qh))/bar q. Native91c's tested identity,
including complex tests and all separated observation kernels, is

 N integral b h Im(bar q Lambda_D(qh))dS
       =(1/4)integral b div(KJ)dS+O(C_K||b||C8/N).        (P15)

It holds for the complete master observation kernels by separation,
and for each actual moment test kappa_j/bar q. Thus its effective
field at epsilon=sigma²/N is SK, with all complex modal tests kept.

The actual implicit root branch exists on a positive neighborhood
of zero at the SAME body. Differentiate its full real equation. For
a shape jet rho(tau)=tau A+tau² B2/2 its first two root derivatives are

 eta=-L^-1 Re Z_f[A],
 zeta=-L^-1 Re{Z_f[B2]+Z_ff[A,A]
                         +2Z_fu[A,eta]+Z_uu[eta,eta]}.   (P16)

The complete material field has corresponding derivatives
U1=U_f[A]+U_u eta and
U2=U_f[B2]+U_ff[A,A]+2U_fu[A,eta]+U_uu[eta,eta]+U_u zeta.
P14 supplies the surviving root displacement -H(K)/4; an ordinary
order-epsilon f contributes -Cf. P15 and (P16) give the observed
map (S9), with the finite mixed terms paid in section 7 below.

For completeness, the pulled material derivative satisfies
B0(dot U,y)=-B'[Ef](U_D,y). Complete Schur elimination yields

 dot U=Q0((-B'[Ef](U_D,.))|W0)+w Z^-1 N_f.               (P17)

The Eulerian derivative is E_D(-qf); the material derivative adds
Ef·grad U_D. Taking actual moments and using (P10) gives (S8).
The exposed phase transport vanishes on the moment support, whereas
knob transport does not. This proves the complete mret in (S9).
Equivalently, differentiating beta_j=Lp(w_j), Z alpha=beta and
U_D=v+w alpha gives (P17). No beta derivative, background derivative
or third coefficient is silently dropped.

## 5. Failure of observation factorization and the precise root freedom

The ordinary map W is injective on real smooth complete-wall profiles.
Indeed zero X observation implies the outgoing field vanishes on
the observed open annulus and then throughout connected G_D.
Its boundary value gives qf=0. The actual q has no open zero patch:
zero value and conormal of U_D on such a patch would, by the same
zero-extension/continuation argument, contradict its unit plane at
infinity. Thus {q!=0} is dense, and continuity gives f=0.
The independent T profiles make Vt=WT injective.

If A0(f,K)=0, multiply its vanishing boundary datum by bar q on A:
-|q|² f+i r_K/4=0. Its real and imaginary parts give f=0 and r_K=0
there; outside A density of {q!=0} again gives f=0. Conversely these
conditions make the datum zero. Hence

 ker A0={(0,K):r_K=0}.                                 (P18)

S5 and the injectivity of Vt,L^-1 prove (S10). A map on observations
cannot assign both Aret(0,0)=0 and Aret(0,Kstar)!=0 to the same input
observation 0. This rules out even algebraic factorization, and a
fortiori any bounded observation projector. It does not contradict
Pctl²=Pctl, which follows directly from CT=L on the control space.

Linearity proves all statements concerning E in S3: the attainable
debit differences at fixed r are exactly E, with their indicated
linear images for roots, observations and modal numerators. The
nonzero witness gives dim E>=1; the six real root entries give the
upper bound six. A pointwise nonzero quadratic weight does not imply
six independent functionals. In particular this proof neither fills
helper77's complete annihilator problem nor supplies its target test.

## 6. Exact finite positive profiles with one neutral baseline

All formulas here use the physical metric. Since J^flat=R²dtheta,
b0·J=R²/mu>0. For any tangent v,

 v·S0v=(v·b0)²/(b0·J)+|v-(v·J)J/|J|²|².

If it is zero, v is parallel to J and orthogonal to b0, forcing
v=0. Hence S0 is positive definite on the compact support region.
Also S0J=b0. The actual divergence formula is
div V=(mu R)^-1[partial_R(mu R V^R)+partial_theta(mu R V^theta)].
It gives div(K0J)=(mu R)^-1 partial_theta(R chi²)=0.

Here is a finite constructive coefficient selection, including its
cost. At each point of supp chi choose three rank-one positive tensors
forming a basis of the symmetric tangent tensors and representing
S0 with strictly positive coefficients. One construction takes
v_j=S0^(1/2)e_j, where the three unit e_j have angles 0,2pi/3,4pi/3.
Then S0=(2/3)sum v_j tensor v_j. Select affine q covectors whose
metric gradients are perpendicular to v_j at that point; their Q
tensors give the same rank-one rays. On a small neighborhood O_l
these tensors remain a basis, and the coefficient functions c_lj
representing S0 remain positive. Take a finite cover of supp chi
and a smooth squared partition zeta_l with sum zeta_l²=1 there.

Let d_lj be the coefficients of Kstar in that local basis. They are
smooth, depend linearly on Kstar, and vanish off its support. Put

 cmin=min_lj inf_(relevant compact support) c_lj>0,
 D0=max_lj ||d_lj||C0,
 lambda>=max(1,2D0/cmin).                               (P19)

Then lambda c_lj+t d_lj>=lambda cmin/2 for |t|<=1. Since chi=1
on a neighborhood of supp Kstar, we have the global identity
K_t=chi²(lambda S0+tKstar). The amplitudes before phase rescaling are

 a_lj(t)=chi zeta_l sqrt(lambda c_lj+t d_lj).             (P20)

Their zero extensions are smooth. This avoids square roots of
arbitrary vanishing coefficients at a support edge. At a compact
parameter box for several fixed null tensors, replace D0 by the
sum of their coefficient bounds; all conclusions are unchanged.

Enumerate all the finitely many chosen phases. Multiply their
covectors by fixed positive factors gamma_l successively so that
min|grad phi_l|>2 max_{i<l}max|grad phi_i| on the fixed compact disk.
Multiply the corresponding amplitudes by sqrt(gamma_l). Since
Q(gamma phi)=gamma^-1 Q(phi), the represented tensor is unchanged.
The reverse triangle inequality now pays every mixed gradient
grad(phi_l+/-phi_i), as well as the nonzero single/doubled gradients.
There is one list for the entire |t|<=1 family, chosen before N.

For an explicit finite derivative ledger, set
C_j=max_lj||c_lj||Cj, D_j=max_lj||d_lj||Cj,
B_j=lambda C_j+D_j, and bmin=lambda cmin/2. Chain and product rules
give, for j>=1,

 sup_t sum_l ||a_l(t)||Cj
 <=A_j^fixed [sqrt(B0)+sum_(m=1)^j bmin^(1/2-m) B_j^m],  (P21)

with the j=0 version A_0^fixed sqrt(B0). A_j^fixed contains the
finite cutoff/partition/phase-rescaling and chart constants. Local
matrix inversion gives D_j<=D_j^basis||Kstar||Cj, with finite
derivatives of the basis inverse included. Thus S6,P19,P21 pay
every fixed tensor and amplitude profile seminorm. No inverse
moment Gram or favorable conditioning is assumed.

Linearity gives H(K_t)=lambda H(K0)+tH(Kstar), r_K_t=0 and (S13).
If h=H(Kstar)_33!=0 and b=lambda H(K0)_33, select t=+1 when bh>=0
and t=-1 otherwise. Then |b+th|=|b|+|h|>=|h|. This selected K_t
is one positive finite tensor with nonzero root debit. Both endpoints
may also be retained, with distinct outputs by injectivity of Vt.
These are separate updates from D. Their difference is an algebraic
comparison and never a physical implementation rule. In particular
neutrality div(K0J)=0 does not erase H(K0) or the common tuning drift.

There is also a precise limitation on representing Kstar itself.
Suppose K=sum_l a_l²Q(phi_l) is a finite positive carrier tensor with
affine-q phases and KJ=0 pointwise. Then
0=J·KJ=sum_l a_l² J·Q(phi_l)J, a sum of nonnegative terms. On any
open set where a_l!=0, Q(phi_l)J=0, so grad phi_l is parallel to J.
Writing phi_l=xi_1 u+xi_2 v, this means the constant covector xi is
parallel to (-v,u) throughout that open set. Pairing with (u,v)
gives xi_1 u+xi_2 v=0 on an open set, which is impossible for nonzero
xi. Thus every amplitude is zero. This proves that Kstar's positive
rank-one property alone cannot make it a native finite affine-q
carrier. S12 avoids this obstruction: K_t J=lambda K0J for every t,
with a common nonzero divergence-free circulation. It neither
approximates that circulation by zero nor subtracts two experiments.

## 7. One common finite-scale realization with every root and modal jet

We now implement the compact family P20. All constants are at the
same frozen positive h*. Native91c's complete DtN mapping, finite
phase list, and P21 imply the uniform bounds (S16). The conservative
g_N exponent includes the full outgoing operator and enough fixed
smooth derivatives; no small-h uniformity is used.

Put eta_N^t=-L^-1 C h_N^t and
n_N^t=N_(h_N^t)+Nt eta_N^t. Every exposed C coefficient and every
exposed N coefficient is an integral of h_N against an actual
smooth fixed weight. For N, N_h=-integral kappa q h because the
exposed extension misses the moment support. The separated observation
kernels give the same estimate for W h_N. Repeated integration by
parts in the affine q phases, uniformly in the compact t family, gives

 sup_t(|eta_N^t|+||Wh_N^t+Vt eta_N^t||X+|Z^-1 n_N^t|)
                                      =O_M(N^-M) for every M. (P22)

For sufficiently large N every h_N^t is nonzero. Indeed its squared
L2 norm tends uniformly to (1/2)sum_l integral a_l(t)², which has a
strictly positive uniform lower bound from the positive baseline.
If Wh_N^t+Vt eta_N^t were zero, injectivity of W would give
h_N^t+T eta_N^t=0. Their supports are disjoint, a contradiction.
Thus the following common number is positive and superalgebraically
small:

 m_N=max_(|t|<=1) max{||Wh_N^t+Vt eta_N^t||X, |Z^-1 n_N^t|},
 epsilon_N=m_N,  sigma_N=sqrt(Nm_N).                    (P23)

There is no monotonicity assertion. The whole material modal first
jet is included, rather than inferred from an observation norm.

Use the exposed path rho_tau= tau sigma_N h_N^t+
tau² sigma_N² g_N^t/2, 0<=tau<=1, and solve the actual six-root
equation on its local branch. The total path variation at each fixed
order j is at most

 A_j(N)=H_j sqrt(m_N)N^(j+1/2)+G_j m_N N^(j+4).           (P24)

Each tends to zero. At the finite endpoint, Taylor expansion of the
COMPLETE root-restored material field gives the following normalized
error components, uniformly in t:

 E1=sigma_N m_N/epsilon_N;
 E2=C_K/N;
 E3=(sigma_N²/epsilon_N)
             [Cmix1 ||h_N||C2 |eta_N|+Cmix2 |eta_N|²];
 E4=C3[sigma_N||h_N||C2+sigma_N²||g_N||C2]³/epsilon_N;
 E5=C2[sigma_N³||h_N||C2||g_N||C2
                           +sigma_N^4||g_N||C2²]/epsilon_N. (P25)

E1 includes both the observation first jet and, separately, the modal
coefficient first jet through P23. E2 is the full average remainder
in P14,P15. Cmix1 includes U_fu and U_u L^-1 Re Z_fu; Cmix2 includes
U_uu and U_u L^-1 Re Z_uu. E5 is the quadratic cross contribution
with the TOTAL compensator; E4 is the full cubic Taylor remainder.
All caps are on one actual root/geometry neighborhood. The analogous
material-moment caps apply to P17 and the three tests in P15.

For explicit vanishing: E1<=sigma_N. E3 is bounded by
C N^3 sup_t|eta_N|+C N sup_t|eta_N|². E4 is bounded by a fixed
multiple of sqrt(m_N)N^(15/2)+m_N²N^18, using (x+y)^3<=4(x³+y³).
E5 is at most C[sqrt(m_N)N^(17/2)+m_N N^12]. Every term tends to
zero by P22--P23. Thus P14--P17 yield exactly S15 with the full
root coefficient and every complex modal numerator in S13.

## 8. Literal old inverse cap and full physical costs

The complete reference inverse has the native bound K_D and the
complement inverse has bound Qcap at the frozen root. On a sufficiently
small real chart, exact coefficient differentiation of P7 gives

 ||Delta B||_(V to V*)<=C_B(||rho||C1+|u-u0|).             (P26)

Choose actual positive radii r_f,r_u on which the complement exists,
all third form/root/field derivatives used above are finite, and
||D_u Re Z-L||<=1/(2||L^-1||). Let C_Z bound the exposed defect
||Re Z(rho,u0)-Re Z(0,u0)||<=C_Z||rho||C2 there. The contraction
z -> z-L^-1[Re Z(rho,u0+z)-Re Z(0,u0)] gives a unique real root
if 2||L^-1||C_Z||rho||C2<=r_u. Differentiating the same equation
gives a finite Croot with

 |u(rho)-u0|<=Croot||rho||C2,
 integral_0^1 |dot u|d tau<=Croot A_2(N).                (P27)

These are estimates at the existing h, not a new asymptotic
threshold imposed on an already selected body. One sufficient
set of finite-N conditions is

 A_2(N)<=r_f,
 2||L^-1||C_Z A_2(N)<=r_u,
 C_B(1+Croot)A_2(N)<=min{1/(2K_D),1/(2Qcap)},
 Cgeo,2(1+Croot)A_2(N)<=rho_geo.                        (P28)

rho_geo is a fixed positive bound chosen below the native complete
collar, reach, channel/gap, chart and root-coordinate margins, and
Cgeo,2 includes both ambient extension maps. The actual coefficient
and derivative balls are also included in r_f,r_u. All are positive
finite numbers selected before N, so P24 makes their intersection
hold for every sufficiently large N.

The third inequality in P28 gives, by the COMPLETE Neumann inverse,
||(B0+Delta B)^-1||<=2K_D throughout the path. This is the literal
old cap in ac6's same reference/pulled weak-space convention, not a
replacement cap inferred from a different localized estimate.
When a physical-space norm is requested, the actual pullback and
inverse pullback norm factors are included as Cgeo factors; they
are not silently identified with one. The same inequality preserves
the whole complement, with all its modes.

For each fixed j the total ambient displacement/variation is at most

 Cext,j A_j(N)+Ctune,j Croot A_2(N),                     (P29)

with fixed chart composition constants. Inverting a map whose C1
distance from the identity is below 1/2, and differentiating its
identity with the original map, gives finite polynomials in the
displacement seminorms through j for its inverse Cj cost. Normal
and area Cj costs have analogous polynomials through j+1. Every
such cost tends to zero for fixed j. The maps are global ambient
isotopies equal to the identity off the exposed and tuning collars.
They fix every mouth/route and preserve complete topology. Small
C2 keeps the entire reach positive; small C0 preserves half the
initial D--B separation. Hence all materials remain legal CB, the
same positive channels remain, and B stays unchanged.

For full field costs, differentiate the entire pulled weak equation:
dot u=-B^-1 dot B u and ||u||V<=2K_D||Lp||. Consequently the total
material H1 debit is bounded by

 4K_D²||Lp|| C_B(1+Croot)A_2(N).                         (P30)

The exterior extraction kernels give X/Yplus bounds with their
actual finite fixed-body constants, including full FF4. For every
fixed wall order j the complete boundary regularity and the physical
shape formula
-Lambda_D(qf)-H_Gamma qf+Vtan·grad_Gamma q
give conormal costs bounded by a fixed constant times the ambient
variations through order j+4. Root and coordinate composition terms
are included in those variations. They tend to zero. These are
finite frozen-body costs, with no claimed uniformity in h,j or an
unknown residual-selected profile.

This completes the actual finite-carrier realization of S12--S15.
It supplies a common small sequence and one physical choice with
nonzero limiting retuned output. It is not helper82's stronger
prescribed-step price problem and does not resolve it.

## 9. Optical accounting and limits of the root freedom

Fact a29d2dae13ff679c supplies, with gamma=k/(16pi²), the actual
continuous optical functional
ell_D(Y)=Im F_Y(d)-2gamma Re integral F_Y conjugate(F_D),
ell_D(Rraw)=gamma||F_B-F_D||L2²>0.
For an outgoing E_D z, ell_D(E_D z)=Im integral z bar q.
It kills Wf for every real f, hence kills every Response_t, which
is an actual tuning response. This uses the full original plane,
the current full F_D,F_B, and the original master norm.

For every finite inner change Delta=Obs(U_Dnew-U_D), subtracting
the exact unit-plane optical identities gives
ell_D(Delta)=gamma||F_Delta||L2². A nonzero outgoing difference
has nonzero FF4 by Rellich. Thus no exact finite optical balance
or raw inner correction follows from its zero effective limit.

The affine family Response_t retains its common drift. Zero modal
forcing additionally requires Nt L^-1[lambda H(K0)+tH(Kstar)]=0
in THREE complex components; nothing in the above proof establishes
that equation or a favorable rank. For a more general raw-target
control every ordinary root debit, complex modal forcing, outer
optical term and physical price must still be paid. No arbitrary
signed root direction has been relabeled one positive physical update.

The theorem therefore settles the requested actual-kernel question
at AUTHOR scope, while leaving physical target occupancy, useful
step size, full rank, renewed input classes and the exact CB endpoint
open. Independent whole review and any gate belong to main.
