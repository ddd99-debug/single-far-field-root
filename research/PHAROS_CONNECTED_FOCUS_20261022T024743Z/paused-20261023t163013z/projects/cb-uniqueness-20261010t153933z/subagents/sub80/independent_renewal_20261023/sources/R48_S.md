# R48 — Physical outer coupling on the actual radial-access cavity

execution_backend: PHAROS. Worker stage11r2b, 2026-10-23.
Status: AUTHOR_UNVERIFIED / PARTIAL ANSWER TO THE FULL ANALYTIC QUESTION.
No fact_submit is authorized or performed. All new arguments belong to
this one consumer. R47 and helper70 are method sources, not predecessors.

## 1. Fixed physical problem and the particular geometry

Fix k>0 and d in S² before choosing any geometry. Choose an orthonormal
frame (e1,e2,e3) with e3=d. The only incident field is p(x)=exp(ikx3),
with coefficient one. Put

 rho=sqrt(x1²+x2²), R0=32/k, x0=R0 e1,
 r=sqrt((rho-R0)²+x3²), C_b={r<b}, G_b={r>b},
 B=C_(8/k), Sigma=boundary B, K_*=B_(4/k)(x0).

The actual total field for a legal material A is U_A=p+s_A on its
complete connected exterior G_A=R³\closure(A), with U_A=0 on its whole
wall and s_A outgoing. Legal means nonempty bounded path-connected
material, compact connected embedded one-sided C-infinity boundary,
and connected complete exterior. FF4 means
s_A(R omega)=exp(ikR)F_A(omega)/(4pi R)+O(R^-2), on the entire sphere.
Material normals point into their own fluid.

Use the NEW initial R47 design, not the frozen first-H design. Its
housing is C=C_(8/k-delta), where delta=min(epsilon_B/4,1/(2k)) and
epsilon_B is the native be009 inward continuation width. Its reference
cavity is K0=B_(z1/k)(x0), with z1 the first positive zero of spherical
j1. One initially reserved row is lambda_* e1, lambda_*>0, at
y_*=(R0+8/k-delta)e1. Its route is the straight radial segment from
x0+(z1/k)e1 to y_*. All other finitely many rows/routes and the six
original controls are fixed before h. The controls miss K_* and this
radial segment. Select one strictly positive h in their common initial
qualification interval and freeze the complete actual D=D_h, including
all channels, rounded mouths, three modes and the six-control root.

The internal proof P1–P6 reconstructs, at this design and the exact
native scopes, both of the carrying inputs:

* U_B has a single-valued real-analytic continuation W_3 on ALL G_(3/k).
* K_* is fluid and the component Q_D of G_D intersect G_(3/k) containing
  G_B meets K_* (ACC). In fact x0+t e1, t>=7/(2k), is an actual fluid path.

This qualification allows any prescribed initial seed accuracy but is
not a modification or a certificate for the routes of ac6edaca56e3ddfa.
Accepted b0d83d237e1e7fff stops at 237/(50k); the new depth is proved
internally here, not inferred from that fact.

## 2. Both actual control lanes and exact compatibility

Let Gamma=boundary D, q_D=partial_nu U_D on Gamma, and
q_B=partial_N U_B on Sigma. Let E_D^+, E_B^+ be the complete outgoing
Dirichlet solvers, and let

 A g=Tr_Sigma E_D^+g, T=Tr_Sigma U_D,
 r_D=partial_N U_D on Sigma, R=U_B-U_D on G_B.

Both inverses contain the full exterior, all fluid branches and all
outgoing angular modes. In particular r_D is NOT substituted for q_B.
For real smooth inner normal velocity f_D and real analytic outer
normal velocity f_B, the actual residual derivative is

 L(f_D,f_B)=E_D^+(q_D f_D)-E_B^+(q_B f_B).

The exact linearized correction L=-R is equivalent to

             A(q_D f_D)-q_B f_B=T.                       (C1)

For definiteness an independent analytic outer space can be fixed in
the torus coordinates
Y(theta,phi)=((R0+a cos theta)cos phi,(R0+a cos theta)sin phi,a sin theta),
a=8/k. For rho_a>0 and integer m>=4 use real Fourier sequences with norm

 ||f||_(rho_a,m)=sum_(n,l in Z)|fhat_(n,l)|
                  exp(rho_a(|n|+|l|))(1+|n|+|l|)^m,
 fhat_(-n,-l)=conjugate(fhat_(n,l)).

This space is fixed independently of A and contains every real
trigonometric polynomial. General ordinary real analytic profiles are
covered by the union of such spaces. No finite azimuthal restriction
is imposed in (C1).

For an integer s>=4 put Y_s=A H^s(Gamma;C). A is injective. For each
outer profile define the actual exterior field and the affine datum

 H_f=U_B-E_B^+(q_B f_B) on G_B,
 b_f=-T-q_B f_B on Sigma.                               (C2)

Then (C1), with smooth real f_D, holds if and only if:

 (i) H_f continues single-valuedly to all G_D, locally H¹ up to the
     complete Gamma, with trace g in H^s(Gamma;C); equivalently b_f in Y_s;
 (ii) that unique trace g lies in -q_D C-infinity(Gamma;R).

In this case A g=b_f and g=-q_D f_D. Neither summand in b_f is required
separately to belong to Y_s. Condition (ii) includes actual smooth
division through every q_D zero; Im(conjugate(q_D)g)=0 alone does not
replace it. Equivalently, for a prescribed f_D the full outer module
condition is A(q_D f_D)-T in q_B A_(rho_a,m)^R, including every q_B zero.

Here is one explicit necessary physical flux condition. Let
Lambda^+=partial_N E_B^+, Lambda^-v=conjugate(Lambda^+ conjugate(v)),
C_rad=Lambda^+-Lambda^-, and define

 lambda_D=i(r_D-Lambda^-T)=i(q_B+C_rad T),
 ell_D(v)=Re integral_Sigma v conjugate(lambda_D),
 delta_B=Re(q_B conjugate(lambda_D))
        =Im(q_B conjugate(C_rad T)),
 Pi_D=k/(16pi²)||F_(E_B^+T)||_L2(S²)².

For the present design T is nonzero and Pi_D>0. Exactly

 ell_D(A(q_D f_D))=0, ell_D(T)=-Pi_D,
                 integral_Sigma f_B delta_B=Pi_D        (C3)

is necessary for (C1). If delta_B vanishes identically, ell_D separates
the actual target from BOTH complete ordinary real control lanes. On
an outgoing field w with trace v on Sigma it is also the explicit
continuous master-X functional

 ell_D(v)=Im F_w(d)-[k/(8pi²)] Re integral_S² F_w conjugate(F_D).

If delta_B does not vanish, a real trigonometric polynomial
can satisfy (C3) exactly. This dichotomy does NOT evaluate delta_B for
the unspecified R47 finite design, or prove (C1) in the latter case.
No ordinary-control cokernel classification is imported from the extra
balanced phase controls of native3079.

## 3. A coupled obstruction that is proved for a substantive outer class

The following is a restricted conclusion, not an answer for all analytic
f_B. Suppose f_B has finitely many azimuthal modes:

 f_B(theta,phi)=sum_(|l|<=M) f_l(theta) exp(il phi),
 f_(-l)=conjugate(f_l), f_0 real.                       (F1)

The meridian functions may be any analytic functions in the declared
outer space. Suppose the actual outgoing axisymmetric response
E_B^+(q_B f_0) has a single-valued homogeneous continuation on G_(3/k)
matching its exterior germ. Then (C1) is impossible, even if q_D f_D
is replaced by an arbitrary complex complete inner trace in H^s.

This continuation premise is explicitly paid for the family

                        f_0(theta)=c sin theta,
                             c in R.                   (F2)

Indeed sin theta=N·d and
E_B^+(q_B c N·d)=c(partial_d U_B-ik U_B), whose continuation is
c(partial_d W_3-ik W_3). Thus the restricted obstruction includes:

* every finite azimuthal Fourier profile of zero azimuthal mean, with
  arbitrary analytic meridian coefficients;
* all of those profiles plus any axial translation component c N·d;
* every rigid outer translation a_vec·N, with arbitrary inner controls.

The proof uses the finite differential operator

 J=x1 partial_x2-x2 partial_x1,
 P_M(J)=product_(l=1)^M(1+J²/l²), with P_0=I.          (F3)

If a full continuation H_f existed, P_M(J)H_f would be a homogeneous
field on the SAME actual G_D and would equal U_B-E_B^+(q_B f_0) on G_B.
It is rotationally invariant by differential unique continuation on
G_D. Its restriction to K_* therefore fills C_(4/k). The paid deep
zero-mode field and actual radial access glue this field to an entire
Helmholtz field with incident part p. It must equal p. The boundary
identity p=-q_B f_0 is impossible for real f_0 by the physical flux
calculation in P10. No rotation of the drilled domain is used.

For (F2) there is also a direct contradiction on the equatorial wall:
N·d=0 and p=1 there. This is a coupled test of the physical q_B lane,
not an inference from bare T notin Y_s.

## 4. Why this does not settle arbitrary analytic outer motion

Ordinary analyticity alone supplies neither the deep-response premise
for an arbitrary f_0 nor a permissible infinite-order replacement for
P_M(J). An actual solver countertest makes the second issue concrete.
If y is a material point whose rotational orbit meets K_*, the complete
outgoing field Phi_k(x-y) is E_D^+ of its smooth inner trace, but its
azimuthal mean on G_B cannot extend to G_D: the averaged point source
has a logarithmic singularity on that orbit, including its point in
the actual fluid K_*. Such y exist at every sufficiently small h of
the fixed R47 finite design; P11 gives the initial geometric threshold.
Consequently azimuthal averaging does not preserve A H^s on this actual
body. This is an auxiliary source counterexample, not a claim that U_B
has a prescribed source singularity or that the point source is the
physical incident field.

The other tempting cancellation, H_f=p, fails for the physical outer
control already: it would require q_B f_B=-p. The exact identity

 Im integral_Sigma conjugate(p) q_B
             =-k/(16pi²)||F_B||_L2(S²)²<0             (E1)

rules out every real f_B. Independently, the actual q_D zeros would
rule out the required inner trace p=-q_D f_D. These are failures of
that explicit candidate, not of all possible H_f.

The unresolved alternatives are now exact: a general analytic profile
must pass (C2) on the actual full domain and the complete inner divisor
condition, or one must produce and evaluate an actual coupled separator.
The zero/nonzero status of delta_B, deep continuation for a general f_0, and a possible
infinite-mode cancellation are NOT resolved by this packet.

## 5. Native scope, costs and status

Native predecessors: be009316fe50f7a8 (original seed and matched collar),
428d11a65fe08077 (supplied constant-path realization with full physical
source), 9c6765dbbdd8695f (complete fixed inverse, shape derivative and
regularity), edce6d1507222d53 (source, uniqueness and full FF4 flux), and
3079f11ab880c409 (ordinary-inner part of the exact transpose/flux only).
b0d83d237e1e7fff is context at its accepted depth, not a deeper premise.
The only external result used in the internally repeated reflection
proof is Savina, arXiv:1009.1262v1, Theorem 3.1, at its LOCAL scope.

Every result is at one fixed finite design and one positive h; no
uniformity as designs change is claimed. The complete master X remains
H²(50/k<|x|<52/k) plus H²(S²) of full FF4, with squared-sum norm;
Y_plus uses 46/k<|x|<54/k. No observer or physical data are altered.
The initial finite costs and normal-graph costs are recorded separately.
The operator (F3) is a proof device, not a free physical control or a
uniform estimate as M grows. There is no full analytic solution, full
analytic separating functional, renewal, nonlinear closure, new accepted
fact, or exact original CB pair. This bounded round returns without an
automatic successor.
