# R49 — Actual flux qualification and the missing ordinary adjoint

execution_backend: PHAROS. Worker stage11r2b, 2026-10-23.
AUTHOR_UNVERIFIED. One bounded result/diagnosis. No fact_submit.

## Scope of the answer

For an arbitrary previously frozen R47 member, its existing qualifications
do NOT evaluate the quantity below: this packet supplies an exact complete
source test, not an asserted zero or nonzero answer for unspecified frozen
data. It does prove that the NONZERO branch is occupied by a single actual
positive-scale radial member, with an additional explicit INITIAL row/error
qualification. All choices precede that member's freeze. This is not a
modification or certification of ac6edaca56e3ddfa, nor permission to reduce
an already frozen h. The new initial qualification is the principal result.

## Fixed objects and full physical operators

Fix k>0 and d in S² before geometry; use p(x)=exp(ik d·x), coefficient one.
Choose e3=d. A legal CB material is nonempty, bounded and path connected,
with connected compact embedded one-sided C-infinity complete boundary and
connected own exterior. For any such A, U_A=p+s_A is its actual sound-soft
field on G_A=R³\closure A, zero on the whole wall, with s_A outgoing. FF4 is
s_A(r omega)=exp(ikr)F_A(omega)/(4pi r)+O(r^-2).

Put rho=sqrt(x1²+x2²), r=sqrt((rho-32/k)²+x3²),
B={r<8/k}, Sigma=boundary B, x0=(32/k)e1. Native be009316fe50f7a8 fixes
an inward analytic width epsilon_B, delta=min(epsilon_B/4,1/(2k)),
C={r<8/k-delta}, and the actual continuation W of U_B on all G_C.
Let Gamma_C=boundary C, V=U_C, g=W|Gamma_C and P_C be the complete
outgoing Dirichlet solver, with PHYSICAL AREA kernel P_y.

The radial design is the constant-family realization of native
428d11a65fe08077 with one cavity K0=B_(z1/k)(x0), where z1 is the first
positive zero of spherical j1; its complete three-dimensional k² kernel
and all six original real cavity controls are retained. A reserved row
lambda_* e1, lambda_*>0, at y_*=(32/k+8/k-delta)e1 has the straight radial
route from x0+(z1/k)e1 to y_*. All other finitely many real rows, routes,
rounded mouths and full coefficients are retained. Controls fix
K_*=B_(4/k)(x0) and this radial route. P5 supplies the complete inputs,
including full Gram, original load and physical background, for ONE
finite design and ONE positive h. The resulting D is the actual material,
Gamma=boundary D, with closure D compactly contained in B and gap>=delta.

Normals nu on Gamma and N on Sigma point from material into its own fluid.
Define
 q_D=partial_nu U_D, q_B=partial_N U_B,
 T=U_D|Sigma, r_D=partial_N U_D|Sigma,
 A_D g_D=Tr_Sigma E_D^+g_D, F_T=F_D-F_B,
 Lambda^+=partial_N E_B^+, Lambda^-v=conjugate(Lambda^+ conjugate(v)),
 C_rad=Lambda^+-Lambda^-, gamma=k/(16pi²), beta=2gamma.
E_D^+, E_B^+ are COMPLETE outgoing exterior Dirichlet solvers; incoming
ones are obtained by conjugation. No interior or annular Dirichlet
inverse is assumed. The notation Lambda^- denotes the INCOMING EXTERIOR
map, never an interior map.

The fixed master observer is
 X=H²(50/k<|x|<52/k;C) direct-sum H²(S²;C),
with squared-sum norm and full FF4 in the second entry. Y_plus uses the
annulus 46/k<|x|<54/k and the same far-field norm. All actual geometry
lies inside 44/k; the complete weak sphere may be 45/k. The stronger
auxiliary source norm N is the maximum of Y_plus and the native be009
fixed complex-collar/FF4 norm. It is used only to qualify both original
source and master observations; X is unchanged.

## 1. Exact fixed-member test, valid also at interior resonance

For every actual member, set
 lambda_D=i(r_D-Lambda^-T)=i(q_B+C_rad T),
 ell_D(v)=Re integral_Sigma v conjugate(lambda_D),
 delta_B=Re(q_B conjugate(lambda_D))
        =Im(q_B conjugate(C_rad T)),
 Pi=gamma ||F_T||_L2(S²)².
For an outgoing w on G_B with trace v,
ell_D(v)=Im F_w(d)-beta Re integral_S² F_w conjugate(F_D).       (S1)
Thus ell_D is directly continuous in master X. Define ell_B by replacing
F_D with F_B in (S1); on Sigma its density is i q_B.
When a functional is applied to a field below, it means its Sigma trace,
or equivalently its master observation under (S1).

The actual ordinary derivative of R=U_B-U_D is
 L(f_D,f_B)=E_D^+(q_D f_D)-E_B^+(q_B f_B),
where both normal velocities are REAL. Exact correction L=-R requires
 A_D(q_D f_D)-q_B f_B=T.                                      (S2)
The complete Green identities give
 ell_D(A_D(q_D f_D))=0, ell_D(T)=-Pi, ell_B(T)=Pi,
 integral_Sigma f_B delta_B
 =-beta Re integral_S² F_(E_B^+(q_B f_B)) conjugate(F_T).         (S3)
In particular the scalar necessity is integral f_B delta_B=Pi.

Use the real analytic physical translation profile
 f0=N·d=sin(theta), w0=E_B^+(q_B f0)=(partial_d-ik)U_B,
 F0=ik(omega·d-1)F_B, a=||F0||_L2(S²)>0.                       (S4)
Then the ACTUAL control moment is
 M=integral_Sigma f0 delta_B
  =-beta Re integral F0 conjugate(F_T)
  =beta k Im integral (omega·d-1)F_B conjugate(F_D).             (S5)

Here is a fully original-source version. Put
 J(z)=4pi sin(k|z|)/(k|z|), with its smooth value at z=0. Then
 M=beta k Im integral_(Sigma x Gamma) q_B(x)conjugate(q_D(y))
       [(1/(ik)) d·grad J(y-x)-J(y-x)] dS_x dS_y.               (S6)
All inner channels, hidden fluid, all three resonant coefficients and the
full original plane enter q_D; q_B is its own physical outer conormal.
No free density is substituted in (S6).

For a fixed finite physical source H_m=sum_p P_(y_p) a_p^t, let
 F_m^src=F_C+F_(H_m c_m), where c_m=(A_m-ikG_m)^(-1)b_m uses the
same full G_m and original b_m. If the native full physical bound is
 ||U_D-[V+H_m c_m]||_N<=E_N(h),
define M_m=-beta Re integral F0 conjugate(F_m^src-F_B). Then
 |M-M_m|<=beta a E_N(h).                                     (S7)
Thus |M_m|>beta a E_N(h) certifies the sign and the nonzero lower
bound |M|>=|M_m|-beta a E_N(h). This must be tested at the frozen h.
An interval containing zero is inconclusive, and M=0 alone does not
imply delta_B identically zero.

## 2. A simultaneous physical INITIAL qualification of the nonzero branch

For every requested initial accuracy eta>0 there is a choice within the
R47 radial finite-row construction and one positive h, with ALL its
physical source, geometry and conormal-chart requirements, for which
there is an epsilon>0 fixed BEFORE the rows, routes and h satisfying
 ||F_T-epsilon F0||_L2(S²)<=epsilon a/4,
 ||U_D-W||_N<eta.                                            (S8)
The construction uses permitted small perturbations of the ORIGINAL
continuum rows (Re g, Im g, cos phi); it does not replace p or apply
a freely assigned outer complex boundary density. The exact passive
calculation is in P3 and the finite/physical qualification in P4-P5.

On this ONE actual fixed D, the evaluated moment obeys
 -(5/4)beta epsilon a² <= M <= -(3/4)beta epsilon a² <0,
 (9/16)gamma epsilon²a² <= Pi <= (25/16)gamma epsilon²a².        (S9)
In particular delta_B is not identically zero and ell_D does not
annihilate the physical outer lane.

The real analytic scalar profile
 f_B=c f0, c=Pi/M<0,
satisfies the flux equation exactly and has
 (9/40)epsilon <= |c| <= (25/24)epsilon.                       (S10)
For the independent real Fourier norm
 ||f||_(rho_a,m)=sum_(n,l) |fhat_(n,l)|
          exp(rho_a(|n|+|l|))(1+|n|+|l|)^m,
rho_a>0 and integer m>=4, its norm is exactly
|c| exp(rho_a)2^m. All fixed C^j geometric extensions have finite
cost at most C_(B,j)|c|. This pays one scalar only.
Since the actual master residual e=||Obs(U_B-U_D)||_X is at least
3 epsilon a/4, also |c|<=25e/(18a); this is a scalar price, not a
price for solving (S2).

There is also a concrete test of the second natural optical candidate.
Let f_D0=nu·d and w_D0=E_D^+(q_D f_D0)=(partial_d-ik)U_D. Exactly
 ell_D(w_D0)=0, ell_B(w0)=0,
 ell_D(w0)=M, ell_B(w_D0)=-M.                                (S11)
Therefore no NONZERO real linear combination of ell_D and ell_B
annihilates both full ordinary lanes at this qualified member.
This rules out that two-dimensional optical ansatz only; it is not a
classification of all ordinary annihilators.

The scalar correction has a concrete, independently tested PDE failure
on this SAME body. For every real c, in particular c=Pi/M, the field
 U_B-c w0
has no single-valued homogeneous continuation to all G_D. Equivalently,
 -T-c q_B f0 is not in A_D H^s(Gamma;C), for every integer s>=4. (S11a)
Thus (S10) passes flux but fails continuation even with arbitrary complex
inner trace data. P8 proves this from the now accepted stationary-depth
fact 16b7be00bddb7233 and the actual radial access; it uses no Fourier
projector limit and no moving-outer continuation.

## 3. The independent PDE obligation for a general separator

Let lambda in H^(-1/2)(Sigma;C). Define, on the COMPLETE G_D,
 v_lambda=S^-_Sigma lambda
          -E_D^-[Tr_Gamma S^-_Sigma lambda],
 S^-_Sigma lambda(x)=integral_Sigma exp(-ik|x-y|)/(4pi|x-y|)
                                  lambda(y)dS_y,
with the weak layer interpretation for a distributional density.
Then v_lambda is incoming, zero on Gamma, continuous across Sigma,
and its same-normal derivative has out-minus-in jump -lambda.
Put a_lambda=partial_nu v_lambda|Gamma, which is smooth.

The boundary functional ell_lambda(v)=Re integral v conjugate(lambda)
annihilates BOTH ordinary lanes exactly when
 Re(q_D conjugate(a_lambda))=0 on all Gamma,
 Re(q_B conjugate(lambda))=0 on all Sigma                      (S12)
(the second equation distributionally). A master-X separator must in
addition satisfy
 |ell_lambda(v)|<=C ||Obs E_B^+v||_X for all smooth v,
 ell_lambda(T) != 0.                                         (S13)
Equivalently lambda must be the pullback of a continuous real master
functional; a boundary-continuous functional alone need not satisfy it.

For lambda_D, v_lambda=i U_D in Omega=B\closure D, so the first
equation is satisfied and the second is precisely delta_B=0.
For the qualified member it fails quantitatively by (S9). For i q_B
the outer equation holds, but the inner equation fails by (S11).
Any new separator must solve the independent ordinary phase PDE
(S12), with (S13); no constant-lock or two-optical combination suffices.

No ordinary annular DtN is used to formulate this. If
 K_Omega={phi in H_0^1(Omega):(Delta+k²)phi=0},
a proposed annular field v with traces 0 on Gamma and t on Sigma
must satisfy the ENTIRE kernel compatibility
 integral_Sigma t partial_N conjugate(phi)=0
                      for every phi in K_Omega.              (S14)
Solutions, when they exist, are nonunique by K_Omega; both wall
conormals retain all those modes. The actual incoming transmission
problem above is unique and does not require K_Omega={0}.

This is tested concretely in the actual fluid, not just cautioned
abstractly. K_*=B_(4/k)(x0) contains the ball Q=B_(pi/k)(x0). The
nonzero phi(x)=sin(k|x-x0|)/(k|x-x0|) lies in the k² Dirichlet kernel
of Q and has constant outward derivative -k/pi. Thus a homogeneous
solution in Q must have zero mean of its boundary trace. The proposed
interior Dirichlet datum 1 has no solution. This auxiliary diagnostic
does not prescribe a physical outer density, and the resonance of Q
is NOT asserted to imply resonance of the full Omega.

## Limits retained

The full fixed-member dichotomy for an arbitrary old R47 D remains
unevaluated without (S7) or an equivalent exact-data certificate.
The new (S8) qualification occupies the nonzero branch but may not be
retroactively attached to a previously frozen instance.

The first independent exact-correction condition for a general profile is that
 H_f=U_B-E_B^+(q_B f_B)
continue single-valuedly to all G_D with complete trace in
-q_D C-infinity(Gamma;R), including smooth real division at every zero.
For the scalar profile (S10), (S11a) explicitly refutes continuation.
For general real analytic outer profiles, both obligations remain open.

The R48 finite-azimuthal result and its averaging counterexample remain
preserved AUTHOR objects, not accepted premises here. This packet neither
extends their scope nor takes limits of differential projectors, averages
the drilled domain, rotates G_D, or proves moving-outer deep continuation.
No general ordinary two-wall separator, absence of one, nonlinear update,
renewal, physical correction, or exact original CB pair is claimed.

Native inputs used at their exact scopes are 16b7be00bddb7233,
be009316fe50f7a8,
428d11a65fe08077, 9c6765dbbdd8695f, edce6d1507222d53 and
3079f11ab880c409. Source/parameter/cost ledger and self-audit accompany P.
