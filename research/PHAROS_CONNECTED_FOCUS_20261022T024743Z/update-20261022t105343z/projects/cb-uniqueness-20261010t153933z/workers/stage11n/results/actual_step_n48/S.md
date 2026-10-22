# One actual unretuned strong-residual step for the exposed toroidal seed

execution_backend: PHAROS. Worker stage11n, continuation round48.
AUTHOR_UNVERIFIED. This is one complete author proposition, not a fact.
TASK.md prohibits a gate in this round.

## Physical family and conventions, fixed before estimates

Fix k>0 and d in S² before geometry, and keep p(x)=exp(ik d·x)
with coefficient exactly one. A legal CB material is a nonempty bounded
path-connected open subset of R³ with connected compact embedded
one-sided C∞ complete boundary and connected own exterior. Its actual
total field U_D=p+s_D solves (Δ+k²)U_D=0 on the whole own exterior,
has zero trace on the entire material wall, and has outgoing s_D.
For every outgoing field v use the complete FF4 normalization
v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^-2).

Use the accepted exposed family 0344a2af43a272ae, with its complete
predecessor be009316fe50f7a8. In coordinates with e3=d set R0=32/k,
R1=8/k, and
B={ (sqrt(x1²+x2²)-R0)²+x3²<R1² }, Σ=∂B.
The fixed inner housing C has minor radius R1-δ, where δ>0 is the
accepted gap, and W is the actual continuation of U_B on G_C.
Let N point out of B. The accepted finite designs have one cavity,
all three kernel modes, finitely many positive channels and the
original six real tuning parameters u_h. The actual positive-h
materials are D_h. All six parameters will remain exactly u_h during
the step constructed below. Only exposed wall patches are moved.

The original seed norm is retained with its original name:
K={dist(x,Σ)≤δ/4}, O_η={dist(z,K)<η},
||v||_Y=max(sup_(O_η)|v|,sup_(ω∈S²)|F_v(ω)|).
The accepted bias and error satisfy
||U_(D_h)-W||_Y≤Q_des+E_des(h), E_des(h)→0.
The final design may first make Q_des arbitrarily small.

Write u(x)=sqrt((sqrt(x1²+x2²)-R0)²+x3²)-R1 in the fixed toroidal
tube. The parallel outer body B_t has wall Σ_t={y+tN(y):y∈Σ},
with normal N_t(y+tN(y))=N(y) and physical area dS_t.
On a complete exterior, E_t^± and Λ_t^± denote the outgoing/incoming
Dirichlet and material-normal DtN operators of B_t. Incoming means
E_t^-g=conjugate(E_t^+conjugate(g)).

For one actual D=D_h put
T=U_D|Σ_t, Q=∂_(N_t)U_D|Σ_t, q_o=∂_(N_t)U_(B_t)|Σ_t,
Δ=Im(conjugate(Q)Λ_t^-T),
Π=k||F_(E_t^+T)||²_L²(S²)/(16π²),
σ=ΠΔ/∫_(Σ_t)Δ²dS_t.                                      (S1)
The actual canonical target and residual are
R=U_(B_t)-U_D,
Z=R-E_t^+(Qσ)=E_t^+(-T-Qσ).                              (S2)
The scalar is the N47 scalar on the physical Σ_t, with its actual
area and incident work. It is never recomputed on a deeper surface.

## Predeclared strong domains

Fix an integer m≥2 and a finite v>0. The proof constructs outer
constants, independent of design and h, in the following finite order.
For these constructions A_ρ denotes the maximum holomorphic supremum
norm on a fixed finite compatible, conjugation-invariant analytic
chart atlas of Σ, with complex chart radius ρ>0. Scalar pullback
along y↦y+tN(y) defines the corresponding norm on Σ_t. The atlas
and positive radius are selected from the outer reference alone.

First construct the N47 outer analytic lifts. They give b>0, τ_B>0
and a preliminary t_pre>0, so the canonical fields continue through
the complete collar |u|<2b and its τ_B complex neighborhood.
Set a=b/32, and retain the N47 domains and norm:
S_t={u=t-3a}, K_47(t)={t-a/2≤u≤t+a/2},
τ_47=min{a,η,τ_B}/64, O_47(t)={dist(z,K_47(t))<τ_47},
||w||_47=Σ_(|α|≤m)sup_(O_47(t))|∂^αw|
                         +sup_(ζ∈Q_v)|F_w(ζ)|,
Q_v={ζ∈C³:ζ·ζ=1, |Im ζ|≤v}.
Here the dot in the quadric is bilinear.

The density-error lift in P§2 and the real-analytic nonconstant
outer-graph family in P§3 give additional positive constants L_s,τ_s
and a finite C_out. The family’s graph
profiles range over one bounded analytic chart ball containing every
σ in (S1) under the eligibility test below. Its continued actual
fields cover |u-t|<L_s and a fixed τ_s complex neighborhood of a
smaller closed collar, uniformly for a small complex step parameter.

Declare ONCE
a_out=min{a/8,L_s/16},
η_ph=min{τ_47/8,a/128,δ/128},
τ_out=min{τ_47/16,τ_s/16,a_out/128,η_ph/64},
K_out(t)={t-a_out/2≤u≤t+a_out/2},
O_out(t)={dist(z,K_out(t))<τ_out}.                         (S3)
The constants L_s,τ_s are chosen so that the tube in (S3), with
four times its displayed margins, belongs to the common outer-family
continuation. No subsequent shrinking is allowed.

For a consistently continued outgoing field define
||w||_out=Σ_(|α|≤m)sup_(O_out(t))|∂^αw|
                         +sup_(ζ∈Q_v)|F_w(ζ)|.           (S4)
This includes the entire complex collar on both sides of Σ_t and
all FF4 directions, as well as all complex directions in Q_v.
It is a newly named smaller norm; the original Y and N47 norm keep
their definitions.

Each actual outer total field in the theorem has a single homogeneous
holomorphic continuation to O_out(t), agreeing with its actual field
on the real exterior portion. Each actual inner total field is
already homogeneous on a real neighborhood of K_47(t) and has the
representation-induced continuation used in (S4). Differences of
these total fields are outgoing. No physical field is declared inside
an unspecified material region by zero extension.

## Quantified eligibility and choice order

There are fixed constants C_seed,c_elig,c_L>0, C_mis<∞ and t_0>0,
chosen from the outer geometry, original plane, m,v and the above
analytic radii, before the design, such that t_0≤min{t_pre,b/4} and
the following construction is possible.

Choose t∈(0,t_0]. Choose one finite accepted exposed design satisfying
C_seed Q_des<c_elig t/2, then one strictly positive h sufficiently
small that
C_seed E_des(h)≤c_elig t/2
and all accepted geometric and exposed-zero conclusions hold.
Freeze that design, h, u_h and the actual fields. These choices yield
∫_(Σ_t)Δ²>0, ||σ||_(fixed analytic chart norm)≤C_σ t,
||R||_out≥c_L t>0,
||E_t^+((Q-q_o)σ)||_out≤C_mis t²≤||R||_out/8.             (S5)
The last comparison is paid by the pre-design choice of t_0.
It is not obtained by taking the physical step smaller.

Choose an actual q-coordinate disk about an exposed transverse zero
of q_D=∂_(ν_D)U_D, wholly within the same untouched exposed wall chart.
Choose the nested annuli of accepted 91c17995419db195 inside this disk.
A nonempty open P compactly contained in its closed middle annulus
supports real f,r∈C∞_c(P), with ∫_(∂D)r dS=0, such that
A=E_D^+[-q_D f+i r/(4conjugate(q_D))]
satisfies
||A-Z||_out≤||R||_out/8.                                  (S6)
The proof uses the accepted finite-body adjoint and its explicitly
proved supported-control restriction at the deeper surface S_t.
Thus f,r may depend on the fixed positive h. No h-uniform profile
price or unverified limiting response theorem is a premise.

## Actual admissible sequence and conclusion

Freeze f,r and their N37 finite phase/amplitude lists before choosing
frequency. For each sign let
H_N^±=Σ_l a_l^± cos(Nφ_l),
G_N^±=H_D(H_N^±)²+
              2H_N^± Re[Λ_D^+(q_D H_N^±)/q_D],
W_N^±=-E_D^+(q_D H_N^±),                                  (S7)
where H_D=div_(∂D)ν_D is the mean-curvature convention.
All quotients are taken on the supported nonzero-q_D annulus and
extended smoothly by zero elsewhere. In particular G_N is the
compensator of the TOTAL carrier, including all mixed carriers.

Use exactly the fixed-body N37 observation norm
||w||_Xph=sup_{x∈K_47(t), |y|≤η_ph}|w(x+iy)|
                            +sup_(ζ∈Q_v)|F_w(ζ)|,
whose complete representation is justified in P§7. Set
m_N=max{||W_N^+||_Xph,||W_N^-||_Xph}>0,
t_N=sqrt(Nm_N), θ_N=m_N=t_N²/N,
ρ_N=t_N H_N^++(t_N²/2)G_N^++θ_N f.                       (S8)
For r=0 the nonzero baseline circulation in N37 is retained; its
normalized phase response is zero. Hence (S8) remains defined.

Let D'_N be the material whose complete boundary is the normal graph
ρ_N over ∂D, and let B'_N have the complete outer wall
{x+θ_Nσ(x)N_t(x):x∈Σ_t}.                                 (S9)
The normal graphs are realized by compactly supported ambient
diffeomorphisms in disjoint collars. They keep the original six
knobs at u_h and use precisely the original unit plane.

For every sufficiently large integer N, θ_N>0, θ_N→0, θ_N<1/4,
the two materials in (S9) are actual legal CB materials,
closure(D'_N) is compactly contained in B'_N, their complete
boundaries have distance at least δ/2, and their shell is connected.
Both materials actually change. Their continued actual-field
difference R'_N=U_(B'_N)-U_(D'_N) obeys
||R'_N-(1-θ_N)R||_out≤(1/2)θ_N||R||_out.                 (S10)
In particular
0<(1-3θ_N/2)||R||_out≤||R'_N||_out
                           ≤(1-θ_N/2)||R||_out<||R||_out. (S11)
All field and FF4 terms in these inequalities are complete.

The constants in the inner physical inverse, profile norms, mixed
Taylor bounds, and admissible frequency threshold may depend on the
already fixed design and strictly positive h. They are finite and
are fixed before N. No prescribed step size is needed.

If the fixed design has N47's Z_*=0, the actual convergence Z_h→0
together with the independent lower bound in (S5) allows the choice
f=r=0 after decreasing h before freezing it. The neutral circulation
sequence in (S8) still yields (S10). Nonzero R is not inferred from
Z_*; it is proved independently. The main construction also works
without deciding this limiting branch.

This is a nonconditional existence statement for one actual strong
decrease in the specified eligible family. It does not establish an
iteration, summability, a second exact zero wall, or an original
equal-FF4 CB counterexample. The original problem remains open.
