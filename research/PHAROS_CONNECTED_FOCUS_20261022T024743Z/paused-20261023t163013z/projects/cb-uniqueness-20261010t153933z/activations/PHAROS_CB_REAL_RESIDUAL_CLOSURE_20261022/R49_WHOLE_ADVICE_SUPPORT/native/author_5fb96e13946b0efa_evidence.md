# Complete R49 flux qualification and frozen-member diagnosis

AUTHOR_UNVERIFIED. One whole candidate; no fact_submit.
Plan fac75ec91a70be0e. Native predecessors only; no author brick.

===== BEGIN S.md =====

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

===== END S.md =====


===== BEGIN P.md =====

# Proof of the R49 source-qualified flux result

execution_backend: PHAROS. AUTHOR_UNVERIFIED. All new steps belong to this
one complete consumer. Symbols are defined in S.md. R47/R48 are method and
scope sources only; no unverified statement from them is a predecessor.

## P1. Operator domains and exact physical Green pairings

Native 9c6765dbbdd8695f, proof I.0-I.1 and its complete fixed-domain
appendix, constructs the outgoing inverse on a truncation at an enclosing
sphere. It uses every multiplier
 k (h_l^(1))'(kR)/h_l^(1)(kR), l=0,1,...,
whose imaginary part is 1/(kR²|h_l^(1)(kR)|²)>0. The radial Wronskian
prevents a denominator zero at real k>0. The weak form is Fredholm of
index zero, and its imaginary identity, full outgoing extension and
unique continuation kill its kernel. Trace lifting therefore solves all
H^(1/2) exterior Dirichlet data; local boundary estimates give smooth
solutions for smooth data. Conjugation gives the incoming problem.
Apply these COMPLETE inverses separately to D, B and C. None requires
nonresonance of the material interior or of B\closure D.

For B, bilinear Green reciprocity for two outgoing solutions gives
 integral f Lambda^+g=integral g Lambda^+f.
The outgoing/outgoing bilinear Wronskian at infinity vanishes. With
Lambda^-g=conjugate(Lambda^+ conjugate(g)), the sesquilinear adjoint
of Lambda^+ is Lambda^-. Native edce6d1507222d53 part 1 gives the
full skew pairing, in the present FF4 convention:
 integral [conjugate(f)Lambda^+g-g conjugate(Lambda^+f)]
       =i beta integral F_g conjugate(F_f).                    (P1.1)
In particular Im integral conjugate(f)Lambda^+f
=gamma||F_f||². Every integral is over the complete stated surface.

On G_B, E_B^+T=U_D-U_B, by outgoing uniqueness and the complete trace.
Consequently r_D=q_B+Lambda^+T. Since U_D has zero trace on Gamma,
the bounded Green identity on Omega=B\closure D gives
 Im integral_Sigma conjugate(T)r_D=0.                          (P1.2)
It is an identity of the already existing physical field, not a solve
with a hypothesized annular inverse. Equations (P1.1)-(P1.2) give
ell_D(T)=-gamma||F_T||²=-Pi.

For an outgoing w on G_B with trace v, native edce part 1, proof §2,
with the original coefficient-one plane gives
 integral_Sigma v conjugate(q_B)
       =F_w(d)-i beta integral F_w conjugate(F_B).              (P1.3)
By (P1.1) and the adjoint relation,
 integral v conjugate(C_rad T)
       =-i beta integral F_w conjugate(F_T).                   (P1.4)
Indeed the left side is the negative of (P1.1) with f=T,g=v.
Taking imaginary parts in (P1.3)+(P1.4) proves (S1).
Point evaluation is bounded on H²(S²), so its master-X norm is at most
C_ev+beta||F_D||_L2. No reverse observation-to-wall estimate is used.

For the inner identity, native 3079f11ab880c409 may be applied with
its additional balanced imaginary control set to zero. To check the
convention directly, the incoming transmission field of density
lambda_D equals iU_D in Omega and iE_B^-T in G_B. These pieces have
the same trace iT, zero complete inner trace, and jump
iLambda^-T-i r_D=-lambda_D. Its inner normal derivative is i q_D.
The full transpose Green identity is
 integral_Sigma A_D g_D conjugate(lambda_D)
       =integral_Gamma g_D conjugate(iq_D).                   (P1.5)
It follows by integrating the outgoing w and the conjugate of this
incoming field on both regions; their bilinear outer Wronskian is zero.
For g_D=q_D f_D and real f_D the right side is purely imaginary.
Thus ell_D annihilates the full ordinary inner lane. This use imports
none of native3079's enlarged-control annihilator classification.

Likewise ell_B with density i q_B annihilates q_B f_B for every real
f_B. Subtracting its version of (S1) from ell_D proves (S3).
Subtracting these two functionals at T gives -2Pi, so ell_B(T)=Pi.
Differentiating the complete physical Dirichlet problem by native9c
gives dot U_A[f]=-E_A^+(q_A f). This proves the derivative and trace
equation (S2) with both actual conormals and its stated sign.
Applying ell_D proves the scalar necessity.

## P2. A real physical moment with an exact complete-source formula

The field w0=(partial_d-ik)U_B has zero incident part, because
(partial_d-ik)p=0. It is outgoing; its trace on Sigma is q_B N·d,
since all tangential derivatives of U_B vanish there. Outgoing
uniqueness proves (S4). Differentiation of the fixed-surface far-field
representation of native edce, rather than of a pointwise remainder,
gives F0=ik(omega·d-1)F_B.

If a=0, continuity implies F_B vanishes off the single point d and
therefore everywhere. Rellich makes s_B=0, so the physical boundary
condition would give p=0 on Sigma, contradicting |p|=1. Hence a>0.
The field w0 continues to all G_C as (partial_d-ik)W. The continuation
is single valued, homogeneous and outgoing, and P_C(h)=w0 for
h=w0|Gamma_C. Only native be009's original collar is used; no deep
or moving-wall continuation is an input.

Equations (S3)-(S4) give the first formula of (S5). The term
integral (omega·d-1)|F_B|² is real, so its multiple by ik has zero
real part. This gives the last formula of (S5).

The exact source identity of native edce is
 F_A(omega)=-integral_(boundary A)
                  exp(-ik omega·y)q_A(y)dS_y.
Insert it for both physical fields in (S5). Fubini is legitimate
because the walls are compact and their actual conormals smooth.
The elementary sphere integral
 integral_S² exp(ik omega·z)domega=4pi sin(k|z|)/(k|z|)
follows by polar integration about z; its Taylor series supplies its
value and derivatives at zero. Differentiating this compact integral
gives integral (omega·d)exp(ik omega·z)=(1/(ik))d·grad J(z).
This proves (S6), including the source conjugation and sign.
The walls are positively separated, though J is smooth even at zero.

For (S7), the same fixed observer contains the complete L² far field.
The difference between the actual and source moments is the real
pairing with F0 of the actual complete transfer error. Cauchy-Schwarz
gives exactly beta a E_N(h). No model discrepancy is discarded.
This is the promised test for a genuinely frozen member. Its inputs
are actual finite rows, the same-root A_m, all complete errors and h;
an eventual h-to-zero statement is not their evaluation.

## P3. The permitted source bias and its exact passive correction

First construct the original sealed source using native be009:
 f1=Re g, f2=Im g, f3=cos phi,
 H0=(P_C f1,P_C f2,P_C f3), c0=(1,i,0)^t.
Thus H0c0=P_Cg=W-V. An ordinary far field is FF4/(4pi).
For a real three-column source H, write
 G(H)=(H^infinity)*H^infinity,
 b(H)=4pi H^infinity(-d), E(H)=c0*G(H)c0.

For completeness, the relevant initial margins do not depend on a
real-frequency material inverse. Along the thin normal shell B\closure C,
the toroidal area/volume weights have minimum-to-maximum ratio at least
21/40. Applying the one-dimensional Dirichlet inequality on each normal
segment and retaining the nonnegative tangential energy gives
 integral |grad z|² >= (21/40)pi² delta^-2 integral |z|²
                       > k² integral |z|² for z in H_0^1.
Here delta<=1/(2k), so the final strict inequality is explicit.
The inequality on a segment follows by sine expansion with lowest
frequency pi/delta, and extends by density to H_0^1.

If Re g and Im g were real dependent, a constant phase rotation would
make the imaginary part of W zero on both shell walls. The preceding
inequality would make that imaginary part zero throughout the shell,
then throughout G_B by interior analyticity. Along x=t d at infinity it
is sin(kt-chi)+O(t^-1), a contradiction. Thus f1,f2 are independent.
The field W is axisymmetric by uniqueness for the rotationally invariant
B and original p. The nonzero azimuthal orders of f3 show that all three
real profiles are independent. Complex independence follows by separating
real and imaginary coefficients.

An outgoing Poisson field with zero full far field vanishes, so the
complete Gram G0=G(H0) is positive definite. It is REAL symmetric:
for real f_i,f_j, bilinear reciprocity makes
integral f_i Lambda_C f_j symmetric, while its conjugate skew pairing is
2ik times the full ordinary far-field Gram entry. This skew quantity
is twice i times a real number. All cross terms are included.
Set g_*=min spectrum(G0)>0 and E0=E(H0)>0.
The source load is linked to the same physical plane:
 b(H)_j=integral_GammaC f_j q_C=4pi(H_j)^infinity(-d).
The identity follows from the plane/outgoing bilinear Green form,
with the normal convention already fixed.

Let h=w0|Gamma_C and define the AUXILIARY real columns
 K=(P_C Re h,P_C Im h,0), H_epsilon=H0+epsilon K,
epsilon>0. Their combination is
 H_epsilon c0=P_Cg+epsilon w0.
They will be approximated by real rows and then physically realized;
they are not imposed as new incident data or a free outer density.

The field
 Z_epsilon=V+H_epsilon c0=W+epsilon w0
is homogeneous on the whole thin shell. At Sigma its trace is
epsilon q_B f0 and its normal derivative is q_B+epsilon Lambda^+(q_B f0).
Its imaginary outer flux is therefore
 epsilon Im integral f0|q_B|²
 +epsilon² Im integral conjugate(q_B f0)Lambda^+(q_B f0)
       =gamma epsilon² a².                                (P3.1)
The bounded-shell Green identity equates this with its inner flux.
On Gamma_C this flux is
 Im(c0*b_epsilon)+k E_epsilon,
where b_epsilon=b(H_epsilon) and E_epsilon=E(H_epsilon).
With s=a²/(16pi²), (P3.1) is the EXACT relation
 Im(c0*b_epsilon)+k E_epsilon=k epsilon² s.                  (P3.2)
In particular the first-order passive defect is zero because f0 is a
REAL physical shape profile. No small-residual heuristic is used.

Let b=||F_(H0c0)||_L2=4pi sqrt(E0)>0. Choose epsilon with
 epsilon a<=b/16. Then
 ||F_(H_epsilon c0)||>=b-epsilon a>=15b/16.
The same passive normalization as the original source construction is
 rho_epsilon=-Im(c0*b_epsilon)/(k E_epsilon)
             =1-epsilon²s/E_epsilon,                       (P3.3)
so 224/225<=rho_epsilon<=1. In particular it is real and positive.
Define the passive auxiliary field
 Z_epsilon^pass=V+rho_epsilon H_epsilon c0.
Its full FF4 difference from F_B is
 epsilon F0-epsilon²[a²/||F_(H_epsilon c0)||²]
                                      F_(H_epsilon c0).    (P3.4)
The correction term has L² norm at most epsilon a/15, and its N norm
is bounded by
 Q_pass(epsilon)=epsilon² a²/(b-epsilon a)²
                   (||H0c0||_N+epsilon||w0||_N).            (P3.5)
This tends quadratically to zero.

This calculation preserves the original g, original housing, original
unit plane and all three real columns. It specifies a deliberate small
allowed error in the finite approximation of those original rows.
It does not assert that an arbitrary old quadrature had this error.

## P4. Finite real rows, the linked source map, and explicit budgets

All constants in this section are fixed before the finite discretization
and h. For a column operator H use its Euclidean-C³-to-N norm. Let C_F
bound the ordinary-L² far-field map and let C_b bound the complete
vector map H -> 4pi H^infinity(-d) in that norm. These constants are
finite because N contains H²(S²). Put Hbar=||H0||+r0, with r0 chosen
positive below 1 so that whenever ||H-H0||<=r0,
 D_G(r0)=(2||H0^infinity||+C_F r0)C_F r0
                      <min(g_*/2,E0/4),
 sqrt(2) C_b r0+2k D_G(r0)<kE0/4.                          (P4.1)
For example decreasing r0 in these explicit continuous inequalities
works, since their left sides vanish at zero and their right sides
are fixed positive numbers. No h-dependent or residual-dependent
inverse appears in this selection.

Every such real-column source has G>=g_*I/2, E>=E0/2 and
 rho(H)=-Im(c0*b(H))/(kE(H)) in (1/2,3/2).
For H,H' in this ball,
 |E(H)-E(H')|<=4 C_F² Hbar ||H-H'||.
Subtracting the two fractions for rho, with the stated positive
denominators, gives
 |rho(H)-rho(H')|<=C_rho ||H-H'||,
 C_rho=2sqrt(2) C_b/(kE0)+12 C_F² Hbar/E0.                 (P4.2)
Indeed the first numerator difference is at most sqrt(2)C_b times
the source error, and the second contributes at most
(3/E0)|E(H)-E(H')|. Hence
 ||rho(H)Hc0-rho(H')H'c0||_N<=C_pass||H-H'||,
 C_pass=3sqrt(2)/2+sqrt(2)Hbar C_rho.                      (P4.3)

In addition to epsilon a<=b/16, choose the positive epsilon so that
 epsilon||K||<=r0/2,
 epsilon||w0||_N+Q_pass(epsilon)+epsilon a/8<eta.           (P4.4)
All constants in these inequalities precede epsilon, and their left
sides tend to zero. They therefore have a common positive interval.
If K=0, then w0=Kc0=0, contrary to a>0; no zero denominator is used.

Choose a finite source tolerance
 0<zeta<min(r0/2, epsilon a/(16 C_pass)).                  (P4.5)
Partition Gamma_C into finitely many positive-area cells of diameter
at most tau, choose distinct sample points y_p different from y_*,
and start with the ORIGINAL cell rows
 v_p=integral_(cell p)(Re g,Im g,cos phi)^t dS.
Put
 u_p=integral_(cell p)(Re h,Im h,0)^t dS,
 a_p=v_p+epsilon u_p+e_p.
Choose the real perturbations e_p arbitrarily small in total norm so
each a_p is nonzero, its direction is distinct from every other one,
and none equals the reserved e1 or the two protected polar directions.
At each step the excluded zero/rays/lines have empty interior, so
this finite successive choice is possible. Add the reserved row
a_*=lambda_*e1 with lambda_*>0 at y_*.

Let K0src,K1src be N bounds for the whole physical Poisson kernel and
its first source derivative. They exist on the separated original
complex collar by native be009, and on the master annulus/far field
by the complete fixed exterior inverse and fixed-surface representation.
Set f=(Re g,Im g,cos phi), hvec=(Re h,Im h,0).
Choosing tau, sum|e_p| and lambda_* positive and small so that
 K1src tau integral_GammaC |f+epsilon hvec|
   +K0src sum|e_p|+K0src lambda_*<zeta                      (P4.6)
gives
 H_m=sum_(all p)P_(y_p)a_p^t,
 ||H_m-H_epsilon||<zeta.                                 (P4.7)
The first term follows by subtracting the point kernel on each cell;
the physical area is retained. In particular all original-row changes
are finite, real and as small as desired by first decreasing epsilon.
There is no arbitrary complex exterior density and no angular cutoff.

The Gram G_m of these real point columns is real symmetric. Approximate
each point measure by real smooth bumps on Gamma_C. The separated
far-field kernels converge in full L² and uniformly on the sphere,
so their real symmetric Gram matrices converge to G_m. This argument
never pairs two boundary delta distributions with a singular DtN.

By (P4.1), G_m>=g_*I/2. Define b_m from the same complete columns,
rho_m=rho(H_m), c_m=rho_m c0. Passive compatibility is exact:
 Im(c_m*b_m)+k c_m*G_m c_m=0.
For explicit real symmetric A_m, write c_m=x+iy, b_m=u+iv,
 X2=[x,y], Y2=[u-kG_m y,v+kG_m x],
 Q=X2(X2^t X2)^(-1/2), Z2=Y2(X2^t X2)^(-1/2).
Compatibility makes Q^tZ2 symmetric. Then
 A_m=Z2Q^t+QZ2^t-Q(Q^tZ2)Q^t                            (P4.8)
satisfies A_mX2=Y2 and
 (A_m-ikG_m)c_m=b_m.
Since G_m>=g_*I/2, its full inverse has norm <=2/(kg_*).
The third equation and every cross Gram entry remain, despite
c_m,3=0; no claim is made that the actual third coefficient at h is zero.
By (P4.3)-(P4.7),
 ||V+H_m c_m-Z_epsilon^pass||_N<epsilon a/16.              (P4.9)

## P5. Complete constant-path physical realization at one positive h

We check native428 inputs rather than inferring them from the radial
label. The housing C and original K0 have positive clearance >2/k,
fixed smooth charts and fixed sealed exterior inverse. I1 and I6 hold
with the original B and gap delta. The original three cavity modes are
exactly those specified in native be009/428. Their multiplicity is kept.

The elementary formula j1(z)=(sin z-z cos z)/z² shows z1>4:
sin z-z cos z is positive up to pi, decreases on (pi,3pi/2), and at 4
equals 4cos(4-pi)-sin(4-pi)>1, since 0<4-pi<1. Its value at 3pi/2 is
-1. Thus K_* has positive clearance inside K0. Fix the reserved
straight normal radial route. Choose the two protected polar patches
after all finite directions are fixed, and select a nonempty spherical
control patch avoiding them and every mouth. Its six original profiles
are chi(omega)Y(omega)^t T_alpha Y(omega), with chi nonnegative and
positive on an open subset and T_alpha a basis of real symmetric 3x3
matrices. Their Gram is positive: a vanishing quadratic form on an open
sphere patch vanishes analytically everywhere; testing coordinate axes
and their pairwise sums kills every coefficient. Choose the radial
control cutoff with inner edge strictly above 4/k, and with support
away from the radial route.

Join the other endpoint pairs by short disjoint normal end collars
and finite smooth routes in C\closure K0 avoiding the reserved route
and protected controls. This open material region is connected:
a path hitting the cavity ball can be diverted along a small surrounding
spherical collar lying inside C. Finite prescribed arcs in three
dimensions can be avoided by local transverse path perturbations.
A finite polygonal construction, followed by smoothing corners in
disjoint balls, therefore gives disjoint embedded routes, fixed straight
ends, finite derivatives and positive mutual/nonlocal/wall clearances.
All lengths, tubular radii, chart bounds and clearances are fixed now.
This supplies I2 on a CONSTANT parameter path.

Use the literal dimensionless distance-tube functions and original
even smoothed minimum at width h²/100. In tube p its defining function
is (dist(z,k gamma_p)²-r_p²)/(2r_p). The straight normal ends keep the
two wall/tube gradients uniformly independent. Only the declared
wall/tube pairs meet. Choose the same defining-function extensions and
mollifier as native be009/428; this supplies I3. The minimum smoothing
is no greater than the ordinary minimum and therefore enlarges fluid.

With the positive complete cell constant gamma_cell of native428,
the actual radii are prescribed by its exact formula
 beta_p=mu^(-1)log(|a_p|/[gamma_cell sqrt(3/(4pi))ell_p³]),
 r_p(h)=ell_p h(1+beta_p h), t_h=h³exp(-mu/h).
Every row, including the reserved one, is nonzero, so each beta_p is
finite. The threshold 1+beta_p h>=1/2 is imposed for every p.
The full kernel bounds, conormal and sealed inverse provide I4.
The actual G_m,b_m,A_m from P4 provide I5 with every third-mode
entry present. No source derivative along a moving family is needed;
all path parameter derivatives are zero.

Native428 now gives the complete complementary inverse, the SAME
six-real-equation root u_h=O(h³), full physical lifts w_j^phys, full
background v_h^phys, all aperture measures and the actual equations
 U_D=v_h^phys+w^phys alpha_h,
 Z=t_h² A_m-ik F_h*F_h, b_h=4pi F_h(-d), Z alpha_h=b_h,     (P5.1)
where F_h denotes the ordinary far-field lift columns.
The whole original-plane homogeneous equation follows from cancellation
of the opposite volume forcings of the lifts and background, as in
native be009 proof §5. It is not an independently prescribed source.

Here are the complete source errors in the stronger N norm. Let
 H_h=t_h^(-1)w^phys on G_C,
 e_H(h)=sqrt(3)[K0src e_mass(h)+K1src d_ap(h)M_TV].
The native aperture mass errors tend to zero, total variations are
bounded, and d_ap(h)<=C_ap h/k. Subtraction of each point kernel,
including its source derivative on the separated observation sets,
gives ||H_h-H_m||<=e_H(h). This is weak concentration with bounded
total variation, not total-variation convergence to atoms.
Put
 Delta_b=C_b e_H,
 Delta_G=(2||H_m^infinity||+C_F e_H)C_F e_H,
 g_m=min spectrum(G_m),
 e_c=2[Delta_b+k Delta_G||c_m||]/(k g_m).
For Delta_G<=g_m/2, (P5.1) gives
 ||t_h alpha_h-c_m||<=e_c.                                (P5.2)

The background estimate also holds in N, not just an outer weak norm.
Extend V by zero into C. Its residual on the complete complementary
test space is the actual outer-aperture trace against the smooth q_C.
The fixed housing H¹-to-L⁴ trace bound and aperture area O(h²) give
dual norm O(h^(3/2)). The complementary inverse gives an H¹ background
error O(h^(3/2)); the same trace estimate followed by Holder on the
apertures gives L¹ trace O(h³). Outside C the difference is P_C of
that COMPLETE trace. Thus the N kernel bound yields
 ||v_h^phys-V||_N<=C_bg K0src h³.
This is precisely the complete background mechanism of native be009
proof §5, applied with the maximum of its native observation norm and
the master Y_plus norm.

Consequently the actual full transfer error is
 E_N(h)=C_bg K0src h³+e_H||c_m||
                   +(||H_m||+e_H)e_c ->0.                 (P5.3)
Select h such that E_N(h)<epsilon a/16.

The polar conormal qualification uses the same root and full field.
The native complementary estimate for the zero-extended cavity modes
is ||w_j-phi_j||_H¹<=C h^(3/2); its residual is the smooth cavity
conormal paired with complete inner-aperture traces plus the O(h³)
pulled coefficient perturbation. Combining this with (P5.2) and the
bounded background gives
 ||t_h U_D composed T_(u_h)-sum_j c_m,j phi_j||_H¹
                         <=C(h^(3/2)+e_c+t_h).
In the protected spherical collars the control is identity and both
fields are homogeneous with zero trace on the same fixed wall.
Fixed-chart Dirichlet estimates on nested patches and Sobolev embedding
therefore upgrade this bound to C¹ conormal convergence. Exactly as in
native be009 proof §9, in polar coordinates s=(s1,s2),
 ||t_h q_D(Psi_±s)-a_m(s1+i s2)||_C¹<=e_q(h)->0,
 a_m=-q0 rho_m sqrt(3/(4pi))>0.
Choose e_q(h)<=a_m r_m/16. The error map divided by -a_m is a contraction
on the closed radius-r_m/4 disk, and its derivative norm is <1/16.
The actual zero is unique; the derivative's least singular value is
at least a_m/2. The annulus lower conormal bound and positive winding
follow from the same error inequality. These are actual conormals
on this D, not ones attached to the ideal source.

Intersect, ONCE before freeze, the finite conditions:
the native root and complementary-inverse thresholds; all tube radius
positivity/clearance bounds; control diffeomorphism and protected-chart
bounds; Delta_G<=g_m/2; (P5.3)<epsilon a/16; and the preceding C¹
conormal bound. All have a common positive initial interval at this
fixed finite design, because their errors tend to zero. Pick a single
h there. Native428 supplies legal material, complete connected wall,
connected exterior, positive channel radii >=c_m h/k, reach>=c_m h²/k,
gap>=delta and full weak inverse <=C_data[1+2/(kg_m t_h²)].

The original radial access is retained: the smoothing enlarges fluid,
the control fixes the radial route and K_*, and a diffeomorphism fixing
K_* pointwise cannot send another point into it. The ray x0+t e1,
t>=7/(2k), lies successively in cavity, reserved channel and exterior C,
and stays r>3/k. Every compact part has positive fluid clearance at
this fixed h. This checks the same geometric access; no deep outer
continuation is asserted or needed here.

Finally combine (P3.4), (P4.9) and (P5.3). In complete L² FF4 their
errors relative to epsilon F0 sum to at most
 epsilon a(1/15+1/16+1/16)=23 epsilon a/120<epsilon a/4.
In N the total difference from W is at most
epsilon||w0||_N+Q_pass(epsilon)+epsilon a/8<eta.
This proves (S8) on one simultaneous actual member.

## P6. Quantitative moment, scalar price and two optical failures

By (S8) and Cauchy-Schwarz,
 (3/4)epsilon a² <= Re integral F0 conjugate(F_T)
                                      <= (5/4)epsilon a².
Together with (S5) this proves the two-sided signed moment in (S9).
The norm triangle inequality gives
3epsilon a/4<=||F_T||<=5epsilon a/4, proving its Pi bounds.

Set c=Pi/M. Then c is strictly negative and c M=Pi, so c f0 solves
the scalar flux equation exactly. Since beta=2gamma, division of the
two bounds gives
 (9/40)epsilon<=|c|<= (25/24)epsilon.
In the torus coordinates, sin(theta) has exactly two coefficients
of modulus 1/2 and indices (1,0),(-1,0); the displayed analytic norm
therefore equals |c|exp(rho_a)2^m for every rho_a>0 and m>=4.
The unchanged master norm dominates ||F_T||_L2, so e>=3epsilon a/4.
Combining this with |c|<=25epsilon/24 gives |c|<=25e/(18a).

These are real ordinary profiles. A fixed smooth cutoff in the complete
outer normal collar extends c f0 N to a compactly supported real ambient
vector field. Product and chain rules bound its every fixed C^j norm
by C_(B,j)|c|. For a sufficiently small actual path parameter, the usual
conditions ||t DV||<1/2 and displacement below a quarter of the fixed
reach/gap/support margins make I+tV a legal map. This records the finite
geometric costs of a velocity; it does not assert that the unit step
is an actual correction, a net decrease, or a reusable update.

The corresponding COMPLETE inner translation field is
w_D0=(partial_d-ik)U_D=E_D^+(q_D nu·d). Its far field is
F_D0=ik(omega·d-1)F_D. For this field and w0, the forward far-field
value at d is zero. Hence
 ell_B(w_D0)=-beta Re integral ik(omega·d-1)F_D conjugate(F_B),
 ell_D(w0)=-beta Re integral ik(omega·d-1)F_B conjugate(F_D).
The two real parts are opposites, since omega·d-1 is real.
Thus ell_B(w_D0)=-M. The self terms are zero; equivalently they
are their own ordinary optical annihilation. This proves (S11).

If a real combination u ell_D+v ell_B annihilates both ordinary
lanes, its inner translation test is -v M=0 and its outer translation
test is u M=0 (the residual lane sign does not affect vanishing).
Since M!=0, u=v=0. The argument uses actual full physical translation
responses and original far fields; it is not a dimension count of a
truncated control system or a classification of general separators.

## P7. The independent full adjoint condition and the resonance test

Native3079 proof §§1-2 constructs the incoming layer and transpose on
the complete domain; its construction can also be checked directly.
The kernel Phi^-=exp(-ik|x-y|)/(4pi|x-y|) has
(Delta+k²)Phi^-=-delta_y. Its single layer is continuous and has
out-minus-in derivative jump -lambda on Sigma. The separated trace on
Gamma is smooth for any H^(-1/2) density. Subtracting its complete
incoming exterior Dirichlet solution on D creates zero Gamma trace and
no extra source at Sigma. This gives v_lambda and its smooth inner
conormal a_lambda. A difference of two such fields would be a
homogeneous incoming Dirichlet solution on the entire G_D, hence zero.
Weak layer mapping follows equivalently by solving the full incoming
truncated weak inverse with the bounded interior-surface trace source.
No real-frequency layer operator or annular inverse is inverted.

For any smooth inner datum g_D, split the bilinear Green identity for
E_D^+g_D and conjugate(v_lambda) across Sigma. The outer Wronskian is
zero because both fields in that bilinear pairing are outgoing. The
Gamma term is -integral g_D conjugate(a_lambda), and the jump term is
integral A_Dg_D conjugate(lambda). Therefore
 integral A_Dg_D conjugate(lambda)
            =integral g_D conjugate(a_lambda).             (P7.1)
For g_D=q_D f_D and arbitrary smooth real f_D, vanishing of the real
part is equivalent to the first undivided condition in (S12).
The direct outer lane yields the second. If only real analytic outer
profiles are allowed, their real sine/cosine tests on the full torus
still kill every distributional Fourier coefficient of the weighted
real density, hence give the same condition. The positive physical
area factor is included. No division by q_D or q_B is made at zeros.

A continuous master functional ell pulls back by the bounded map
v -> Obs E_B^+v to a boundary dual density lambda. The
boundedness of this map follows from the full H¹ exterior inverse,
interior estimates on the separated fixed annulus, and the differentiated
fixed-sphere far-field kernel. Thus both components of X are controlled.
Conversely the wall functional extends continuously to the observed outgoing space
exactly when the bound in (S13) holds; real Hahn-Banach then extends it
to all X. Thus a wall annihilator is a master separator only with this
bound and nonzero target pairing. This is a functional-analytic
compatibility in addition to the physical PDE conditions.

Writing t=Tr_Sigma v_lambda and r=partial_N v_lambda from inside
Omega gives lambda=r-Lambda^-t. The pair (t,r) belongs to the ACTUAL
annular Cauchy relation, not necessarily to the graph of a single-valued
Dirichlet-to-Neumann map. If phi belongs to the entire Dirichlet kernel
K_Omega, Green applied to v_lambda and conjugate(phi) gives (S14);
Gamma contributes zero and phi has zero trace on both walls. If v is
one such solution, v+phi has the same Dirichlet data and changes both
conormals by the corresponding full eigenmode traces. This is why a
formula replacing r by an unqualified annular inverse loses information.
The actual PDE construction in this proof never makes that replacement.

For the optical candidate t=iT, r=i r_D, so lambda=lambda_D and
a_lambda=i q_D: its inner condition holds, while its outer condition
is delta_B=0. Equations (S9) and (S11) concretely refute both this
candidate and the outer optical candidate i q_B as common annihilators
on the qualified member. They also refute every nonzero combination
of these two candidates. For a general candidate, the unproved problem
is finding a homogeneous shell field with the required undivided
ordinary phase traces, the complete incoming jump and master bound.
No conclusion about existence or nonexistence of such a field follows
from the scalar flux correction.

Finally Q=B_(pi/k)(x0) lies in K_* and hence in this actual G_D.
The radial function phi(r)=sin(kr)/(kr), extended at r=0 by its series,
is smooth and homogeneous there. At r=pi/k it vanishes and has derivative
-k/pi, so it is a nonzero Dirichlet eigenfunction at the ACTUAL k.
If z were any homogeneous H¹ field in Q with trace t, Green with phi
would give
 0=integral_(boundary Q) t partial_n conjugate(phi)
   =-(k/pi)integral_(boundary Q)t.
For t=1 this is impossible. This is an explicit failed interior solve,
not an assertion about the eigenvalues of the whole annular Omega and
not a replacement for the physical plane. The actual U_D and every
legitimate full continuation automatically pass this sphere mean test.
It illustrates a concrete independent Green condition which a proposed
interior reconstruction must retain.

## P8. Flux-passing scalar correction fails actual whole continuation

The R47 whole consumer became accepted during this round as native
fact_id 16b7be00bddb7233. Its statement item 1 supplies the actual
single-valued homogeneous W_3 on all G_(3/k), equal to U_B on G_B.
We use that accepted depth, not the earlier shallower b0 fact and not
an unverified R48 extension. Its proof P4's core-filling technique is
read and reconstructed below for the actual scalar profile.

Fix any real c and put H_c=U_B-c w0 on G_B,
 W_c=W_3-c(partial_d-ik)W_3 on G_(3/k).
This is a well-defined homogeneous stationary field with the same
exterior germ and original incident part p. Rotations about d leave
W_3 invariant, by uniqueness of its analytic continuation from the
axisymmetric U_B. Hence H_c and W_c are axisymmetric.

Suppose H_c had a homogeneous locally H¹ continuation H on all G_D.
Interior regularity makes it analytic. The LOCAL differential operator
J=x1 partial_x2-x2 partial_x1 commutes with Delta+k², so JH solves
that homogeneous equation and vanishes on G_B. Connectedness of G_D
and analytic unique continuation give JH=0 everywhere on G_D.
No domain rotation or angular integration of H is made.

For every (rho,z) in the disk
 (rho-32/k)²+z²<(4/k)²,
the meridian point (rho,0,z) is in K_*. Put v(rho,z)=H(rho,0,z).
At fixed rho,z, the portion of its azimuthal circle in K_* is one
connected arc containing this meridian point: its defining inequality is
 (rho-32/k)²+z²+2rho(32/k)(1-cos phi)<(4/k)².
Along that arc JH=partial_phi H=0. Therefore the axisymmetric field
V_core(x)=v(rho(x),x3) on the whole solid torus C_(4/k) agrees with H
on K_*. Its cylindrical equation is
v_rhorho+rho^(-1)v_rho+v_zz+k²v=0, obtained from H at the meridian,
so V_core is homogeneous. It is smooth since rho>28/k on this torus.

P5 paid the actual radial access in G_D intersect G_(3/k), from G_B
to an open subset of K_* with 3/k<r<4/k. On the connected component
containing G_B, H and W_c agree by analytic continuation. Thus
V_core=W_c on a nonempty open subset of their overlap. The entire
overlap {3/k<r<4/k} is a connected annular solid torus; both fields
are homogeneous and analytic there, so they agree on all of it.
Their union C_(4/k) union G_(3/k) is all R³. They glue to an entire
homogeneous field Z, with Z-p outgoing outside B.

An entire homogeneous outgoing field Z-p has zero far field: integrate
its imaginary Green identity over a large ball, whose interior has
no boundary/source, and use the full FF4 flux. Rellich and analytic
continuation then give Z=p. On Sigma, however,
 Z=H_c=-c q_B f0.
At the outer equatorial point y=(32/k+8/k)e1, f0=N·d=0 and p(y)=1.
This gives 1=0, a contradiction. This proves noncontinuation for every
real c, without a q_B division or any inner boundary phase assumption.

If -T-c q_B f0=A_D g_D with g_D in H^s, the actual field
U_D+E_D^+g_D on all G_D would have incident part p and agree with H_c
on G_B by the complete exterior Dirichlet uniqueness. It would be the
forbidden continuation. This proves (S11a), and tests the actual
flux-passing c from (S10). It is the existing axial-profile test at
the precise scalar profile constructed here, not a new finite-mode
approximation of the unrestricted outer problem.

## P9. Exact logical boundary of the result

The original R47/R48 packet chose no numerical row list, route list,
or h, and imposed no inequality of the form (S7). Its original
qualifications control a magnitude of the source discrepancy and a
passive scalar; they do not specify its signed projection onto F0.
The new proof demonstrates this distinction constructively: choosing
the allowed source bias along +epsilon w0 gives the sign in (S9);
the identical construction with -epsilon w0 gives its opposite, with
the same original unit plane, complete source mechanism, passive identity
and positive-scale qualifications
after replacing epsilon by its absolute value in every error bound.
Thus no fixed SIGN of this moment is forced by the original radial
geometric qualifications. This does not construct a delta_B==0 member
and does not prove that every radial member has delta_B!=0.

Accordingly the frozen-member question remains open unless its exact
data pass (S7) or another full test. The present actual existence
qualification may not be applied retrospectively by shrinking h,
changing a row or silently rotating/translating a frozen material.

For an exact correction, equality on G_B would imply
H_f=U_B-E_B^+(q_B f_B)=U_D-E_D^+(q_D f_D) throughout G_D by continuation,
with trace -q_D f_D. Conversely such a single-valued continuation with
that complete smooth real trace yields (S2) by exterior uniqueness.
That is the independent continuation/divisor obligation for a general
outer profile. P8 explicitly refutes its continuation part for the
flux-passing scalar profile (S10).
It includes every q_D zero and is not supplied by (S12)'s undivided
phase equation or by the scalar moment.

The preserved R48 finite-spectrum obstruction is not enlarged, and its
averaging counterexample still prevents inferring an infinite projector
limit from Fourier density. Neither claim is used as an unverified
building block in this proof. The new initial nonzero-moment result
requires only the original be009 collar, complete source realization
and exact actual Green identities. The final scalar-profile test also
uses the now accepted stationary depth of fact16b7be00bddb7233. Deep
moving-outer continuation remains on the separately assigned branch.

===== END P.md =====


===== BEGIN RESULT.md =====

# R49 result and exact limitation

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
One bounded whole result/diagnosis. No fact_submit.

The physical optical flux is not automatically a full ordinary two-wall
separator. P3-P6 constructively qualify one actual finite radial member,
at one positive h, for which the real outer translation moment is strictly
negative:
 -(5/4) beta epsilon a² <= integral (N·d)delta_B
                             <= -(3/4) beta epsilon a².
Here a=||ik(omega·d-1)F_B||_L2>0 is actual fixed outer data and epsilon
is an explicit small INITIAL bias chosen before rows/routes/h.
Every original source, full Gram entry, third coefficient, six root
equations, background, channel and wall is retained.

The mechanism is the exact linked passive identity
 rho_epsilon=1-epsilon²s/E_epsilon.
It retains a physical translation tangent at first order. Actual finite
quadrature and complete same-root transmission errors are then paid
against epsilon a BEFORE selecting h. This is an existence qualification
inside the original radial family, not an update of a frozen body.

The scalar real profile c N·d, c=Pi/M, passes flux with
 9 epsilon/40 <= |c| <=25 epsilon/24, c<0.
Its profile norm is explicit, and |c|<=25e/(18a) in the unchanged master
residual. The actual inner translation tests show that no nonzero real
combination of the two physical optical functionals ell_D and ell_B
annihilates both ordinary lanes.

The newly accepted native fact16b7be00bddb7233 supplies stationary W_3.
Using its paid depth and the SAME actual radial access, P8 tests this
specific scalar correction: U_B-c(partial_d-ik)U_B cannot continue to
all G_D, even with arbitrary complex inner traces. Thus scalar
compatibility and actual continuation are decisively different at this
same qualified positive-scale member. General analytic profiles are
not covered by that failure.

For a genuinely fixed older member, the exact source formula and
certificate are:
 M=-beta Re <F0,F_D-F_B>,
 |M-M_m|<=beta a E_N(h).
The source/parameter data in the R47 existence packet do not numerically
fix M_m and E_N(h), and no zero/nonzero answer for an arbitrary already
frozen member is asserted. No delta_B==0 member is constructed.
The opposite initial bias gives the opposite moment sign, showing that
the original radial qualifications alone do not fix that sign.

A general full ordinary separator still requires an incoming transmission
field with both UNDIVIDED physical phase conditions, a nonzero target
pairing and a master-X bound. P7 formulates these on the complete domain.
It retains every annular Dirichlet kernel compatibility and makes no
annular inverse assumption. The actual fluid ball B_(pi/k)(x0) supplies
an explicit resonance countertest: boundary datum 1 fails its Green
compatibility. This does not assert resonance of the entire shell.

Worth continuing: YES for independent whole review of the new initial
qualification and its scalar-continuation test; UNCERTAIN for the
unrestricted separator question. The arbitrary frozen-member evaluation
remains open until its exact source data pass the stated test.
No gate, computation, new actor, automatic successor, nonlinear update,
renewal or original exact CB counterpair was produced.

===== END RESULT.md =====


===== BEGIN SOURCE_PARAMETER_COST_LEDGER.md =====

# R49 source, parameter, operator and cost ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

## Direction and retrieval actually read

TASK.md was read at entry and reread before final assembly. It remains
the R49 full-lane flux assignment, with no fact_submit, actors or
automatic successor. Current PARALLEL24_COMMON.md was read completely.
PROBLEM.md was read completely. OPERATOR.md lines1-40 and current
GUIDANCE.md lines1-70 were read; their historical bulk is not claimed
as newly reviewed. The pinned long-term task was read, with the final
190-251 lines reread after a large combined display. SOURCE_INDEX.md's
current source/native scope through75 was read; its long fact inventory
was discovery, not proof review. READING_LEDGER.json was read completely.
INTERFACE.md's fixed observer/physical derivative/geometry contract and
current scope openings were read. No private memory of another worker
was accessed.

Own events were recalled, indexed gm_search located the R48 source,
diagnostic, obstacle and main receipt, and gm_get recovered exact
e03749ae2ad8acc4, bdf8a938727df9c7 and df92a34a275d38a8.
The complete R48 S/P are copied unchanged into sources/. Relevant
original P6.1-P6.5 and P7-P8 were read completely this invocation.
The large native source was retrieved in full; this is not a claim of
new whole-P1-P12 reading. Needed finite construction arguments are
reproduced inside the new P3-P5, rather than cited as author facts.

Native fact_search was used before the flux/adjoint work and again for
the source-qualified translation mechanism. No accepted duplicate of
that qualification was found in the targeted results. General real
shape stationarity was not inferred from absence of a search hit.
The existing optical transpose and source facts were used directly.

## Native facts and exact current use

| fact_id | Current fresh reading | Scope used, and excluded upgrade |
|---|---|---|
| be009316fe50f7a8 | Full statement; proof §5, §8, and §9 through actual chart/geometry mechanism | Original B,C,W,g, full cavity/source law and passive construction; complete background and source-error mechanism, actual polar charts. Its explicit original norm is strengthened by separated kernel bounds to the maximum N. No infinite iteration or uniform changing-design price. |
| 428d11a65fe08077 | Full statement I1-I6 and every conclusion; complete object retrieved and saved | Constant-path supplied literal radial construction after P4-P5 verify every input, full three-mode/root/Gram/load/aperture/TV/background transfer and whole inverse. No unproved parameter derivative or controller rectangle. |
| 9c6765dbbdd8695f | Full statement; proof I.0-I.1 (known fact lines302-471) | Complete outgoing/incoming fixed inverse, physical ordinary derivative, finite smooth regularity and ambient normal costs. Its generic uniqueness conclusion is unused. Remaining proof retrieved, not newly whole-read. |
| edce6d1507222d53 | Full native object retrieved; statement part1 and exact proof §0 and §2 read | Full original source, optical plane-work and FF4 Green identities, actual outgoing uniqueness/analyticity. Special geometric exclusions unused. |
| 3079f11ab880c409 | Full statement and proof §§1-2, ordinary transpose, optical identity §7 read | Corrected incoming layer and ordinary-inner annihilation only. Its extra balanced phase controls and one-dimensional classification are NOT applied to ordinary lanes. |
| 16b7be00bddb7233 | Newly accepted mid-round; full statement and proof P4-P5 read through native fact_get/known fact file | Only its stationary actual W_3 depth is a new carrying premise for P8. Actual radial geometry independently paid in P5; core filling is repeated for U_B-cw0. No claim that the bare-target theorem itself implies coupled cancellation failure. |

Complete fresh native fact_get records, including proofs, are saved as
sources/fact_<id>.json. Historical AUTHOR wording inside accepted fact
texts is source text; truth status comes from the native fact graph.
R47 whole acceptance was discovered by indexed verification search,
entry6c0557b4586d1422, and then read from fact16b7be00bddb7233.
Our worker made no submission. No direct external theorem is newly
invoked: literature underlying those native predecessors is not recited
as a newly reviewed external source. external_refs.json is empty.

## Fixed-member versus initial quantifiers

For EVERY specified already fixed D the exact identities (S1)-(S7) and
adjoint conditions hold. The moment certificate requires that actual
M_m and E_N(h) satisfy its STRICT inequality at the SAME h. No supplied
numerical row list, complete routes or positive h is invented from the
R47 existence assertion. A failure to compute these data does not imply
that either delta_B==0 or delta_B!=0 is false.

The existential qualification has the distinct order:
1. Fix k,d,p, B,C, delta, old matched W, master X/Y_plus, and auxiliary N.
   Set f0=N·d, actual w0=(partial_d-ik)U_B, F0, a>0, H0 and G0>0.
   Fix all sealed kernel/point evaluation bounds.
2. Choose r0 from P4.1. It controls full source Gram/load normalization
   independently of the thin-channel h. Fix C_rho,C_pass.
3. Given initial tolerance eta, choose epsilon>0 by P4.4 and
   epsilon a<=b/16. Thus the passive correction is quadratic. This
   epsilon is a design qualifier, not the current frozen residual and
   not a permissible change after first-H or after this member freezes.
4. Choose zeta<min(r0/2,epsilon a/(16C_pass)); choose finite original
   cells, real bias rows, tiny separating perturbations and one positive
   radial sentinel so P4.6 holds. These are real permitted finite row
   perturbations of the original source, with fixed unit p throughout.
5. Compute SAME complete G_m,b_m,rho_m,c_m,A_m by P4.8. No third
   coefficient equation or cross Gram entry is removed.
6. Fix actual finite routes, all positive clearances/lengths and all
   charts, protected patches, six control profiles and literal
   defining functions. Reserve the straight radial route and K_*.
   Fix beta_p from those SAME rows and route lengths.
7. Choose one positive h satisfying ALL P5 final inequalities, including
   complete transfer E_N(h)<epsilon a/16 and actual polar C¹ error.
   The aperture mass modulus is qualitative but proved to tend to zero
   at this fixed finite design, so this is a positive initial existence
   interval. There is no claim of a numerical h or algebraic mass rate.
8. Freeze everything. M, Pi, c=Pi/M and physical conormals are now
   evaluated for this SAME complete physical body. The inequalities
   S8-S11 hold there. No further parameter refinement is used.
9. Choose an independent analytic outer norm rho_a>0,m>=4 if desired.
   The scalar profile c sin(theta) belongs to every such space.
   It is a proposed velocity; no successful finite correction path is
   asserted. The rejected continuation is tested at this actual c.

For the opposite-sign diagnostic only, one makes a SEPARATE initial
choice with -epsilon in the row bias and the same absolute inequalities.
It does not change the qualified member after freeze, does not assert
a continuous same-design path connecting the choices, and does not
supply a zero-density example.

## Every operator used

| Operator/domain | Definition and fixed-k validity |
|---|---|
| E_D^+, E_B^+, P_C | Full smooth connected exterior solves, no material-interior nonresonance condition; native9c complete sphere inverse with all harmonics |
| E_D^-, Lambda^- | Conjugate incoming exterior operators; minus is never an interior sign convention |
| Lambda^+ | Complete B exterior normal derivative, material-to-fluid N |
| C_rad | Exact difference of these exterior DtNs; no angular truncation |
| H_epsilon and H_m | Auxiliary outgoing columns of the SEALED housing C; actual realization is independently supplied via native428 after full input checks |
| v_lambda | Incoming full-G_D layer source at Sigma corrected by full inner exterior solver; complete weak trace source handles H^-1/2 lambda |
| Annular relation | Actual homogeneous solutions with zero Gamma trace and Cauchy pair (t,r) on Sigma; no single-valued inverse is declared |
| Interior ball Q | Explicit resonant diagnostic only; no inverse, no claim that the full Omega has the same eigenvalue |
| W_3 and W_c in P8 | Accepted stationary field on all G_(3/k) and its fixed directional derivative; no moving B, no rotation of G_D |

The sole thin-shell coercivity used in P3 is proved with its actual
width delta and toroidal weights. It is not transported to the large
drilled shell Omega.

## Paid and unpaid costs

| Quantity | Paid cost/scope | Limit |
|---|---|---|
| Fixed exterior inverses | Finite complete inverse for each body; D can cost C_data[1+2/(kg_m t_h²)] | No h-uniform full inverse |
| Finite physical source | Real full Gram/load, all source derivatives used, positive row/routing margins, original six-root law | No frozen-state renewal |
| Actual transfer | Explicit E_N in P5.3, all aperture masses/TV, exact coefficients and full background | Qualitative eventual modulus, no numerical forward solve |
| Initial geometry | Channel radii>=c_m h/k, reach>=c_m h²/k, gap>=delta, all finite route/control/normal derivatives | Constants depend on this finite design/h |
| Outer scalar | |c|<=25epsilon/24<=25e/(18a), analytic norm=|c|exp(rho_a)2^m, all C^j extensions<=C_(B,j)|c| | ONE flux condition only; its whole continuation actually fails |
| Optical separator | Direct master-X bound C_ev+beta||F_D||_L2, actual signed defect M | Does not classify arbitrary ordinary master duals |
| General adjoint | Exact complete transmission and undivided two-wall phase tests | Existence, quantitative bound and nonzero target pairing unproved |
| Scalar continuation test | Existing accepted stationary depth plus actual cavity/radial access and local differential symmetry | No general analytic outer result |

## Restrictions and unresolved output

No fact_submit, new actor, Goal/account/model change, mathematical
computation, external publication, protected-state mutation or automatic
successor occurred. File copying, JSON serialization, hashing and source
comparisons are documentary operations only.

The assigned arbitrary frozen-member dichotomy is not marked solved.
The new theorem supplies an explicit compatible initial nonzero branch
and a decisive scalar-versus-continuation test. A general ordinary
two-wall separator, real inner division and nonlinear closure remain
unproved. Original full complex FF4 and all physical data are unchanged.


===== END SOURCE_PARAMETER_COST_LEDGER.md =====


===== BEGIN SELF_AUDIT.md =====

# R49 author self-audit

This is not independent verification. Status remains AUTHOR_UNVERIFIED.

1. Domain audit: Lambda^- is incoming exterior. The incoming transmission
   operator uses the full G_D inverse; no annular or material Dirichlet
   inverse is assumed. The only nonresonant shell is the thin original
   B\C, with its explicit coercive width bound. The actual fluid contains
   a resonant pi/k ball, so unqualified interior inversion is explicitly
   false. Its resonance is not projected onto the full Omega.
2. Physical signs: R=U_B-U_D, L=E_D(q_D f_D)-E_B(q_B f_B), target -R.
   ell_D(T)=-Pi, so a scalar outer correction obeys c M=Pi.
   F0=ik(mu-1)F_B, hence FT≈+epsilon F0 gives M<0 and c<0.
3. Passive source: the real wall trace epsilon q_B f0 gives zero
   first-order imaginary flux; the exact remaining flux is
   gamma epsilon²a². Thus rho=1-epsilon²s/E, with no missing first-order
   normalization. All current load and Gram terms use the same columns.
4. Error budget: passive L² error<=epsilon a/15, finite source error
   <epsilon a/16, complete physical error<epsilon a/16; total23/120<1/4.
   Full N accuracy has its independent P4.4 inequality.
   M bounds3/4 and5/4; Pi bounds9/16 and25/16; beta=2gamma gives
   c bounds9/40 and25/24 and scalar price25e/(18a).
5. Finite physical realization: epsilon and source tolerance precede the
   finite rows, routes, full A_m and h. Native428 I1-I6 are checked;
   no asymptotic column is substituted for the actual U_D without E_N.
   Full third coefficient, background, all channels and zeros retained.
6. Frozen scope: no existing h was decreased and no previously frozen
   member was certified. The construction adds an explicit INITIAL
   qualification. Opposite sign is a separate initial choice, not a
   same-design path or proof of delta_B==0 somewhere.
7. Two optical functionals: the cross translation identities have
   opposite signs, so a nonzero M excludes their entire real span
   from the ordinary annihilator. This is not the A36 enlarged-space
   classification transplanted to real shape controls.
8. Exact scalar PDE test: after native16b7 acceptance, W_c is defined
   from paid stationary W_3. JH=0 follows by local differentiation and
   connected-domain uniqueness; K_* arcs fill the core; actual radial
   access pays the overlap; connected annulus pays complete gluing.
   The equatorial contradiction uses f0=0 and p=1. No infinite
   projector, rotated drilled domain, free density or moving depth.
9. General adjoint: wall-density continuity is distinguished from
   master-X continuity. The undivided phase equations include every
   conormal zero; no smooth real quotient is inferred for correction
   data from a pointwise phase condition.
10. Prior packets remain unchanged. R48's restricted theorem and its
    averaging diagnostic remain AUTHOR, with no new claim about
    arbitrary analytic outer profiles. Only the now accepted R47 depth
    is cited in the scalar test.
11. No external result is newly imported: direct arguments use accepted
    native predecessors. No numerical/mathematical symbolic check or
    native verifier was run. Documentary source/hash checks certify
    bytes and provenance, not mathematical correctness.

Audit outcome: coherent complete AUTHOR candidate with a substantial
new initial qualification. Arbitrary fixed-member flux classification
and general full ordinary separator remain unresolved.


===== END SELF_AUDIT.md =====


===== BEGIN STATE_DELTA.json =====

{
  "execution_backend": "PHAROS",
  "worker": "stage11r2b",
  "round": 49,
  "status": "AUTHOR_UNVERIFIED_INITIAL_FLUX_QUALIFICATION_WITH_FROZEN_MEMBER_LIMIT",
  "plan_id": "fac75ec91a70be0e",
  "assigned_arbitrary_frozen_member_dichotomy": "UNRESOLVED",
  "new_author_result": "Explicit additional INITIAL radial source qualification gives a quantitatively nonzero physical real outer translation moment at one finite design and positive h; two-optical span fails as common separator; scalar compatibility passes but complete continuation fails on same body.",
  "native_predecessors": [
    "be009316fe50f7a8",
    "428d11a65fe08077",
    "9c6765dbbdd8695f",
    "edce6d1507222d53",
    "3079f11ab880c409",
    "16b7be00bddb7233"
  ],
  "new_native_fact_this_worker": false,
  "new_other_worker_fact_consumed": "16b7be00bddb7233",
  "unresolved": [
    "Exact delta_B status for an arbitrary previously frozen R47 member without its actual strict source certificate",
    "General ordinary two-wall master separator beyond optical span",
    "General analytic outer cancellation and smooth real inner division",
    "Nonlinear renewal and exact original CB pair"
  ],
  "fact_submit_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0,
  "automatic_successor": false,
  "goal_changed": false,
  "protected_state_changed": false,
  "route_worth_continuing": "uncertain",
  "review_recommendation": "yes: whole initial qualification; do not substitute it for frozen-member evaluation"
}


===== END STATE_DELTA.json =====


===== BEGIN DEPENDENCY_GRAPH.mmd =====

flowchart TD
  nbe["Native be009: original source/collar/cavity"] --> passive["P3: exact quadratic passive correction"]
  ned["Native edce: complete source/FF4 Green"] --> flux["P1-P2: physical flux and fixed-data test"]
  n9c["Native9c: full inverse and ordinary derivative"] --> flux
  n3079["Native3079: ordinary transpose only"] --> adj["P7: complete ordinary adjoint"]
  passive --> rows["P4: full real rows/Gram/load"]
  n428["Native428: supplied whole realization"] --> actual["P5: same complete D at one positive h"]
  rows --> actual
  actual --> moment["P6: nonzero moment and two optical failures"]
  flux --> moment
  moment --> scalar["Scalar profile c N dot d passes flux"]
  n16["Native16b7: stationary W3"] --> fail["P8: same scalar profile fails continuation"]
  actual --> fail
  scalar --> fail
  adj --> open["OPEN: general ordinary master separator / general real correction"]
  fail --> open


===== END DEPENDENCY_GRAPH.mmd =====


===== BEGIN external_refs.json =====

[]


===== END external_refs.json =====

