# R014 MAIN005 — actual range, exact adjoint, and the nonlinear norm boundary

2026-10-20 UTC. Same original main
`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`; same problem
`cb2d/CB2D-R001-20261016`. TERMINAL_DUAL_TRACK; RH_MODE=RETHLAS_ONLY.
Requested Astra/ultra; backend weights UNKNOWN. The original hard end
2026-10-20T21:03:52Z is unchanged.

**CHECKPOINT; grade D.** The complete C004 estimate survives this main's
personal reconstruction and an exact path-adapted replay. Its C003+C004
participating-nonauthor check by P005 has not been supplied at this
proof's initial write. No final independent acceptance is inferred.
The new calculation in §§5–6 is MAIN005 author work, not a previously
reviewed part of C004 or P004.

There is a precise new join: at a putative actual nonlinear same-data
endpoint in this disk graph chart, the complete nonlinear remainder
must have strictly nonzero exact-adjoint projection and a desmoothed
phase norm greater than 23.15. This is a necessary cost, not a
contradiction. I also compute an actual-source obstruction to obtaining
the needed remainder bound from the usual finite-smoothness shape norm.
It concerns the proposed functional-space bridge, not existence of
physical counterpairs.

## 1. Exact versions and mathematical scope

The carrying new versions, fully read in this stage, are:

| Object | SHA256 | Evidence used |
|---|---|---|
| C004 complete range proof, including §7.1 | `e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec` | Complete low/high estimate and exact adjoint; author proof |
| P004 MAIN003 reconstruction | `19c9ec40073f26c6b14ba8958c7e0e64dac951fa3237fe95428e3f00553ac7a4` | Scoped participating-nonauthor check of four MAIN003 statements |
| P004 first report | `9a25cafce21c764be0a0d48e975330a05070c21ff0656a2f4322756b3b6497fa` | Frozen before its separate new proof |
| P004 new full-function cancellation | `ede81f3bb81490e15ea5d36b2f64d7e3f722daa892cbc234357688ed3ff9a9c1` | Later P author proof; not inherited independent acceptance |
| R004 full symbol challenge | `65519d28578cfa7589928f3871732d5f64667f7e4716206300b88b58b9f74f74` | Scope check of coordinator010/012; separate R-authored endpoint audit |
| R004 first report | `b0e0af715f54eeacba3670f3c27529d8fa5d99973e3f8d27bac29179b4117ffd` | Initial checks explicitly unfinished at its own freeze |
| R005 full actual-RHS reconstruction | `2ac8c60162b0a500db615fdf13aaefae3c8dfebbd4e46752d15d6ad37d05467d` | Complete C003 cost proof, not C004 |
| R005 first report | `518c60abe64776ff795033bf020f8ae26d008b3fde74659b4462bf219cc9f831` | Initial scope, before reproduction |

All 257 entries in the four frozen packet manifests match their bytes
and hashes. That is version evidence, not a proof. The 232400 rational
low-matrix entries and 321 rational Laurent coefficients were parsed and
used in the exact replay; I do not claim to have manually read every
integer as prose.

Unchanged carrying own/source bodies are identity-checked, not newly
claimed full reads:

* MAIN003 `0b3ed383c7c935bfa4e1fc70eb305f4e2a6fbeb0614dd13e684201c38c873939`:
  actual Hessian, complete Hankel estimates and mean accelerations.
* MAIN004 `96fae0894abce3650cfcd54186255b8621c1c9e13c5480d25f25dc4a995c79c5`:
  full flux balances and the finite dual/source interpretation.
* C003 `3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4`:
  actual rational dual vector and all omitted-mode estimates; fully read
  and its exact script replayed in MAIN004.
* C001 `d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09`:
  §9 is newly reread completely here, for local physical differentiability
  with the full outgoing boundary condition and no removed resonance.

No global historical branch is a premise of the fixed-disk calculation.
R005 C retains only its inherited same-source/S/original-angular-mu
scope. This stage's boundary phase norm is a different object.

## 2. Original two-field Newton equation and its real phase operator

Rotate and scale by \(y=kO^Tx\), \(Oe_1=d\). The original coefficient-one
plane is exactly \(p=e^{iy_1}\). The physical disk radii are \(2/k,6/k\).
Everything until the physical-units paragraph uses dimensionless radii,
speeds and derivatives. Put \(H_n=H_n^{(1)}\).

\[
 U_r(\rho,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(\rho)-J_n(r)\frac{H_n(\rho)}{H_n(r)}\right]e^{in\theta},
 \qquad q_{r,n}=-\frac{2i\,i^n}{\pi rH_n(r)}.                 \tag{2.1}
\]

The negative sign follows from
\(J_n'H_n-J_nH_n'=-2i/(\pi r)\). The incident coefficients \(i^n\)
and the full regular \(J/Y/\log\) series are retained. No \(H_n(r)\)
vanishes at positive real r; this is a Wronskian fact, not an assumption
on an annular Dirichlet spectrum.

\[
 e_n=\frac{H_n(6)}{H_n(2)},\quad
 (Ea)_n=e_na_n,\quad T_n=i^n[J_n(6)-e_nJ_n(2)],\quad
 (\mathcal B_ra)_n=-\frac{4i(-i)^n}{H_n(r)}a_n.             \tag{2.2}
\]

Thus \(r_F:=F_2-F_6=\mathcal B_6T\). The two actual Eulerian
derivatives have complete traces \(-h q_2,-g q_6\), for real h,g.
Consequently

\[
 D\mathcal R_0(h,g)=-\mathcal B_6E(q_2h)+\mathcal B_6(q_6g),
 \qquad
 r_F+D\mathcal R_0(h,g)=0
 \iff E(q_2h)-q_6g=T.                                    \tag{2.3}
\]

Here \(\mathcal R\) is the difference of two actual full far fields.
It is not the moving evaluation of the inner total field on a trial
outer graph. With \(b=\partial_rU_2|_6\),
\[
 q_6=b-\Lambda_6T.                                      \tag{2.4}
\]
The corresponding trace Newton equation differs by the complete
\(\mathcal B_6(g\Lambda_6T)\) term. At a nonconstant graph, normal
speed \(g=r\dot r/\sqrt{r^2+r'^2}\) and tangential speed
\(t=r'\dot r/\sqrt{r^2+r'^2}\) also retain \(tT_s\).
Neither conversion is used to replace (2.3) off a root.

Use normalized angular measure \(\nu=d\theta/(2\pi)\), and define
\[
 P_n=3^{-|n|},\qquad
 Lh=P^{-1}\Im(\overline{q_6}E(q_2h)),\qquad
 f=P^{-1}\Im(\overline{q_6}T).                            \tag{2.5}
\]
Multiplication by \(\bar q_6\) followed by a function-level imaginary
part eliminates the real g term. There is no division by q6. Its zeros
still require the original complex equation and any eventual smooth
divisibility; a necessary phase equation need not recover them.

For real h, the true negative-index conjugation gives the real matrix
\[
 L_{nj}=\sum_\ell3^{|n|-|\ell|}
       \Im\{\bar q_{6,n-\ell}m_\ell q_{2,\ell-j}\},\qquad
 m_\ell=3^{|\ell|}e_\ell.                                \tag{2.6}
\]
Indeed \(q_{r,-n}=q_{r,n}\) and \(e_{-n}=e_n\); these are complex
evenness identities, not reality of q. Applying
\((a_n-\bar a_{-n})/(2i)\) before using real control conjugacy proves
(2.6). Both sine and cosine controls survive.

For \(W_s(q)=\sum_n s^{|n|}|q_n|\),
\[
 \|L\|\le12W_3(q_6)W_1(q_2),\qquad
 \sup_n\sum_j s^{|n-j|}|L_{nj}|,\
 \sup_j\sum_n s^{|n-j|}|L_{nj}|
 \le12W_{3s}(q_6)W_s(q_2).                              \tag{2.7}
\]
These Schur estimates prove boundedness of this **composite** operator.
They do not bound \(P^{-1}\) on arbitrary functions. Reflection commutes
with L and f is even, so a full real solution would have an even part
solving \(Lh_e=f\); odd controls cannot repair its even residual.

Physical q equals k times (2.1), and h_phys=h/k. If (2.5) is instead
formed directly with physical q, \(L_{\rm phys}=k^2L\) on h_phys and
\(f_{\rm phys}=kf\). The displayed normalized inequalities are therefore
not asserted without these factors in physical units. No frequency or
incident direction was changed as a physical input.

## 3. Complete C004 left bound: the finite and infinite joins

I reconstructed the following joins rather than infer the bound from
winding or QR. They also identify the exact computer-assisted premises.

### 3.1 Full transfer and source remainder

The full normalized Hankel expansion is
\[
 \widetilde H_n(z)=-iS_n((z/2)^2)+\epsilon_{z,n},\quad
 S_n(u)=\sum_{j=0}^{n-1}\frac{(n-j-1)!u^j}{(n-1)!j!}.
\]
For z=2,6 and n≥20,
\[
 1\le S_n\le1.9,\quad
 |\Re\epsilon_{z,n}|,|\Im\epsilon_{z,n}|
 \le 2(n+8)\frac{9^n}{n!(n-1)!}.
 \tag{3.1}
\]
The regular and logarithmic parts are included in this bound.
The base bound at n=20 decreases thereafter. Dividing the two
normalized Hankels gives
\[
 |m_n|<2,\quad \Re m_n>.99,\quad |\Im m_n|<10^{-12},
 \quad |m_{n+1}-m_n|<\frac{24}{n(n-1)}\ (n\ge21).         \tag{3.2}
\]
The last assertion follows by subtracting the exact recurrences
\(\widetilde H_{n+1}(z)=\widetilde H_n(z)
-z^2\widetilde H_{n-1}(z)/(4n(n-1))\), not by differentiating an
asymptotic big-O. Orders below 20 are included by interval arithmetic,
giving the global bound \(|m_n|<12\).

Truncate the **source multipliers only** at 60 for q6 and 40 for q2,
retaining every transfer \(m_\ell\). The full operator error is
\[
 \|L-L_b\|\le
 12[\tau(6,3,60)W_1(q_2)+W_3(q_6)\tau(2,1,40)]
 <1.523\,10^{-22},                                     \tag{3.3}
\]
where the complete two-sided tail after c is
\[
 \tau(z,s,c)\le\frac8z
 \frac{(zs/2)^{c+1}}{c!}
 \left(1-\frac{zs}{2(c+1)}\right)^{-1}.
\]
Thus the finite bandwidth of \(L_b\) is not a finite-band assertion
about L itself.

### 3.2 Low and high components of S

The exact rational low matrix has 400 rows and 581 columns. Its product
with the 581×681 band of \(L_b\) checks every input column through 680,
including columns 481–680 absent from the discovery solve. Above 680
the product is zero by the source bandwidth. The whole negative-frequency
folding and the zero-mode \(\sqrt2\) factors are included. Exact products,
entry interval errors and Frobenius bounds give
\[
 \|S_{\rm lo}\|<1.301454,\qquad
 \|S_{\rm lo}L_b-\Pi_{<400}\|<.001343912.                  \tag{3.4}
\]

For the high output rows, let the rational Laurent polynomial B have
support [-160,160], \(F_u=3^u\bar q_{6,u}\) on [-60,60],
Q=q2 on [-40,40], and C=B*F. Exact interval convolution gives
\[
 \|B\|_W<.328304,\quad \|C\|_W<22.330509,\quad
 \sum |j||Q_j|<5.900278,\quad
 \|B*\Im(F*Q)-1\|_W<3.513\,10^{-9}.                     \tag{3.5}
\]
Define
\[
 (S_{\rm hi}y)_n=\frac1{\Re m_n}\sum_{s=-160}^{160}B_s y_{n-s}
 \quad(n\ge400).
\]
Here \(n-s\ge240\), internal transfer order \(\ell\ge180\), and
input order j≥140. Thus the unwanted \(3^{\ell-|\ell|}\) is exactly
one in this high calculation; no sign-crossing block is deleted.

Commuting the real transfer diagonal through Q costs
\[
 \frac{24\|C\|_W\sum|j||Q_j|}{128\cdot127}<.194522.
\]
Adding the Laurent-product defect, the imaginary transfer term and
the conservative Fourier-to-cosine factor gives high error
less than .277875. Low and high output ranges are orthogonal, so
their squared error bounds add even though their input ranges overlap.
Finally (3.3) is paid. This yields
\[
 \|S\|<1.343039,\qquad \|SL-I\|<.277878,\qquad
 \frac{\|S\|}{1-\|SL-I\|}<1.859850<1.86.                 \tag{3.6}
\]
For every real even h,
\[
 \boxed{\ \|h\|_2\le1.86\|Lh\|_2.\ }                    \tag{3.7}
\]
No assertion that the low matrix alone is an inverse enters this proof.
No annular eigenfunction, source zero or regular Hankel term is dropped.

### 3.3 Actual replay and evidence limitation

I fully read `range_certificate_004.cjs` and `interval_core_004.cjs`.
The replay changes only input paths and a new exclusive-create output
path. The reverse adaptation recovers the original source exactly.
The 20 exact predicates passed with exit code 0; the complete tool
return is saved in `RANGE_REPLAY_FIRST_RETURN_005.json`.
The replay computes all 111731 band entries and all rational products,
not the floating QR. The output is compared byte-for-byte at finalization.

The exact rational trials are inputs, irrespective of how floating
discovery chose them. Source intervals and all omitted-mode lemmas,
not their discovery provenance, carry the bound. This is a reproduced
author computer-assisted proof, not formal verification or a substitute
for P005's pending reconstruction.

## 4. Exact adjoint and the actual RHS

Use the C003 exact rational cosine vector w, with the original-source
inequalities reconstructed by R005:
\[
 \|w\|<1,\quad \langle w,f\rangle<-71,\quad
 \|L^*w\|<1/32,\quad\|f\|<800.                           \tag{4.1}
\]
The finite w is not itself an adjoint kernel vector. Its nonzero
adjoint output is retained.

Set \(G=(SL)^{-1}S\). The inverse exists by the norm-geometric series
from (3.6), and \(GL=I\), \(\|G\|<1.86\). Therefore
\[
 v=w-G^*L^*w
 =w-S^*\sum_{j\ge0}(I-L^*S^*)^jL^*w,                    \tag{4.2}
\]
\[
 L^*v=0,\quad \|v-w\|<93/1600,\quad
 \|v\|<1693/1600,\quad \langle v,f\rangle<-24.5.          \tag{4.3}
\]
This is an exact vector on the real even Hilbert space. Extending it
as an even vector on the full real space also annihilates odd images.
Its tail after j=J is below \((1.86/32)(.278)^{J+1}\) in **L²**.
It does not follow that the tail is small after applying \(P^{-1}\).

For every full real h,
\[
 \|f-Lh\|_2>
 \frac{24.5}{1693/1600}=\frac{39200}{1693}>23.15.
 \tag{4.4}
\]
The infimum can safely be written ≥ that number. This proves the
author-level full linear range exclusion at this single nonroot seed,
including arbitrary-size real controls, provided the C003+C004 chain
is used at exactly its stated versions. The second actual wall enters
through q6, its phase projection and the exact finite/high source
factorization. The original coefficient-one plane enters through
every q coefficient, T and the nonzero pairing (4.1). It is not an
arbitrary analytic RHS or density.

### 4.1 Why MAIN004 flux and P004 cancellation are consistent

For a hypothetical solution of the exact linear equation, put
\(A=\mathcal B_2(q_2h)\), \(C=\mathcal B_6(q_6g)\). MAIN004 gives
\[
 A-C=r_F,\quad
 \Re(A,r_F)=\tfrac12\|r_F\|^2,\quad \|A\|^2=\|C\|^2,     \tag{4.5}
\]
with far-field measure dθ and all radiation factors
\(\gamma=1/(8\pi)\). In particular
\(A=r_F/2+Z,\ C=-r_F/2+Z,\ \Re(Z,r_F)=0\).
Those are necessary flux identities, not existence of real h,g
realizing A,C. The phase range obstruction supplies a different full
function requirement. Equal powers neither disprove nor establish it.

P004's new pure-band result, personally checked from its full
coefficient identity, is
\[
 \|D^2\mathcal R[(h,g)^2]+a\,DF_2(1)-c\,DF_6(1)\|_{\mathcal A_\rho}
 \le K_\rho S/N                                          \tag{4.6}
\]
for its stated pure bands and real constant accelerations, every fixed
finite \(\rho\), and \(N\ge256\).
Its proof cancels \(-|n\pm N|/r\) in low output modes and bounds
both shifted complete factorial tails; it retains O(NS) acceleration
and \(N^m\sqrt S\) shape cost. No error requiring a repair is found.
It remains P author work with MAIN's present author-side reconstruction,
not a new independent terminal review.

The coefficient multiplier of \(\mathcal B_6^{-1}\) has modulus
\(|H_n(6)|/4\sim (n-1)!3^{-n}/(4\pi)\). Hence no fixed exponential
far-field norm in (4.6) bounds the desmoothed phase norm in (4.4)
without a separate argument. The actual nonlinear test below makes
this failure concrete on the original q6, not just arbitrary data.

There is also an exact connection to the adjoint, not merely a norm
comparison. For a real acceleration pair \((a,c)\), its linear
contribution to the fixed phase projection is \(-La\): the complete
outer \(cq_6\) term has zero imaginary phase. Thus, whenever the
quadratic directional expression belongs to the stated phase space,
\[
 \langle v,\mathcal Q(\xi,\xi)-La\rangle
       =\langle v,\mathcal Q(\xi,\xi)\rangle.             \tag{4.7}
\]
Real constant accelerations can remove the whole leading far-field
response as in P004 without changing this exact adjoint projection.
Equation (4.7) does not assign the remaining projection a sign or a
size; neither is supplied by P004's weak output estimate.

## 5. Exact projected nonlinear equation: what can legally be paired

Let \(X_m=C^{m+2}(\mathbb S^1;\mathbb R)^2\), m≥2, with a small
norm ball of real graphs \(2+h,6+g\). A sup displacement <1 gives
whole smooth positive nested radial walls and gap >2. The actual
exterior solutions for each separate material define
\[
 \mathcal R(h,g)=F_{D_{2,h}}-F_{D_{6,g}},\qquad
 N_F(h,g)=\mathcal R(h,g)-r_F-D\mathcal R_0(h,g).          \tag{5.1}
\]
C001 §9 applies separately to both exteriors, with an exact outgoing
circle beyond all graph boundaries. Its Fredholm/injectivity argument
retains all interior/annular modes. It supplies
\[
 \|N_F(h,g)\|_{L^2_{\rm far}}
 \le C_m\|(h,g)\|_{X_m}^2                                \tag{5.2}
\]
in some fixed local ball. It supplies no estimate after unbounded
inverse radial continuation.

Define \(\mathcal B_6^{-1}\) coefficientwise on its domain. For general
graph perturbations, the continued difference at the old circle r=6
need not be an L² trace; if the outer graph moves outward, that
circle can lie inside its material. Thus it must not be declared a
physical trace there. Whenever
\[
 \Psi(h,g):=
 P^{-1}\Im\{\bar q_6\,\mathcal B_6^{-1}N_F(h,g)\}\in L^2, \tag{5.3}
\]
the exact projected full equation is
\[
 P^{-1}\Im\{\bar q_6\,\mathcal B_6^{-1}\mathcal R(h,g)\}
       =f-Lh+\Psi(h,g).                                  \tag{5.4}
\]
Both inverses in this display have explicit domain obligations.
This is a fixed reference projection of the two actual far fields,
not a claim that the moving outer normal still equals q6.

There is a useful stronger statement **at a hypothetical root**.
If \(\mathcal R(h,g)=0\), then by (5.1)
\[
 N_F(h,g)=\mathcal B_6[-T+E(q_2h)-q_6g].
\]
The right side has an ordinary reference trace and its projected
desmoothing equals \(Lh-f\in L^2\), by (2.7). Thus (5.3) is
automatically legitimate at such a root even if it was not defined
on a full surrounding open ball. Pairing with (4.2) is then legal:
\[
 \boxed{\quad
 \langle v,\Psi(h,g)\rangle=-\langle v,f\rangle>24.5,
 \qquad \|\Psi(h,g)\|_2>\frac{39200}{1693}.
 \quad}                                                  \tag{5.5}
\]
This is the precise source-dependent nonlinear remainder cost furnished
by the fixed-seed linear certificate. It does not require \(P^{-1}v\)
to be an ordinary boundary test, since both vectors paired in (5.5)
are already in L². It also does not prove \(\Psi\) small.

To exclude a specified neighborhood by this route one would need a
paid estimate such as
\[
 |\langle v,\Psi(h,g)\rangle|<24.5
 \quad\hbox{or}\quad
 \|\Psi(h,g)\|_2<39200/1693                               \tag{5.6}
\]
for all possible roots there, with a justified domain and geometry
cost. Formula (5.2) alone does not imply (5.6).

Nor may one move \(P^{-1}\) onto v without proving
\(\sum_n9^{|n|}|v_n|^2<\infty\), or an appropriately specified weaker
test-space duality. C004's norm-geometric L² series proves neither
this weighted condition nor its failure. Individual approximants can
have stronger decay while the L² limit has no supplied weighted bound.
The exact adjoint remains valid in the Hilbert space where it was built.

## 6. New actual-source calculation: failure of finite-smoothness C² control

The following is a MAIN005 author theorem about the particular
projection (5.3)–(5.4), not about existence or nonexistence of
original counterpairs. It supplies a precise failed implication in
the attempted nonlinear use of the certificate.

### 6.1 Statement and actual coefficient

Let \(q=q_6\), \(\Lambda=\Lambda_6\), and \(g_N=\cos N\theta\).
For straight outer radial motion the actual second Eulerian trace at
the reference circle is
\[
 Z_N=2g_N\Lambda(g_Nq)+g_N^2q/6.                          \tag{6.1}
\]
Every term includes the actual fixed-plane q. Set
\[
 A(\theta)=\Im(\bar q(\theta)q'(\theta)).
\]
An exact integer-interval computation with the full source tails gives
\[
 A_1=i\beta,\qquad 2.36762<\beta<2.36763.                 \tag{6.2}
\]
For the specific scalar phase coefficients,
\[
 [\Im(\bar q Z_N)]_{2N+1}\longrightarrow-\beta/12\ne0.
 \tag{6.3}
\]
Consequently for all sufficiently large N,
\[
 \|P^{-1}\Im(\bar q Z_N)\|_2
       \ge(\beta/24)\,3^{2N+1}.                          \tag{6.4}
\]
Each expression for a fixed N is defined: q has factorial Fourier
tails, multiplying by a trigonometric polynomial and applying Λ
preserves every finite exponential weight.

It follows that there is no twice continuously differentiable map
from an open neighborhood in any fixed finite \(C^{m+2}\) graph norm
to this L² desmoothed phase space which agrees with (5.4) on the
actual data and has the physically dictated directional derivatives.
The same obstruction holds for analytic control norms
\(\sum_n\rho^{|n|}(1+|n|)^s|g_n|\) with \(1\le\rho<3\)
and any fixed finite s. No sufficiency is claimed for \(\rho\ge3\).

### 6.2 Derive the complete large-band term

Put r=6 temporarily symbolically as r in the formulas below.
For all integers n,
\[
 \lambda_n=-|n|/r+\eta_n,\qquad
 \sup_n|\eta_n|=:K_r<\infty,\qquad
 |\eta_n|\le r/(|n|-1)\quad(|n|\ge128).                   \tag{6.5}
\]
These are exactly the full Hankel recurrence estimates in MAIN003
and P004. Define the finite actual sums
\[
 Q_0=\sum_m|q_m|,\qquad Q_2=\sum_m m^2|q_m|.
\]
No q coefficient is set to zero.

For the multiplier \(|D|e^{in\theta}=|n|e^{in\theta}\),
\[
 |D|(g_Nq)=Ng_Nq+\sin(N\theta)q'+R_N,\qquad
 \|R_N\|_{\mathcal A_1}\le2Q_2/N.                       \tag{6.6}
\]
This follows coefficientwise: the positive shift differs from
\((N+m)q_m\) only for m<−N, and the negative shift differs from
\((N-m)q_m\) only for m>N. Their absolute sum is bounded by
the complete \(\sum_{|m|>N}|m||q_m|\), with the displayed factor 2
conservative.

For the multiplier \(\eta(D)\), split q at \(|m|\le N/2\).
For N≥256, (6.5) bounds both shifted low pieces by \(3r/N\),
and the remaining q mass is at most \(4Q_2/N^2\). Thus
\[
 \|\eta(D)(g_Nq)\|_{\mathcal A_1}
       \le 3rQ_0/N+4K_rQ_2/N^2.
\]
Combining gives
\[
 \Lambda(g_Nq)=-(N/r)g_Nq-(1/r)\sin(N\theta)q'+\epsilon_N,
 \quad
 \|\epsilon_N\|_{\mathcal A_1}\le C_r/N,                 \tag{6.7}
\]
where \(C_r=3rQ_0+(4K_r+2/r)Q_2\) is a specified finite constant.
This derivation retains the sign-crossing tails and every bounded
low-order outgoing multiplier.

Substitute into (6.1):
\[
 Z_N=\frac{-2N+1}{r}g_N^2q
       -\frac1r\sin(2N\theta)q'+2g_N\epsilon_N.
\]
On the actual real circle \(\bar q q=|q|^2\), so precisely the
first term has zero imaginary phase. The next term does not:
\[
 \Im(\bar q Z_N)
 =-\frac1r\sin(2N\theta)A(\theta)+e_N,\quad
 \|e_N\|_{\mathcal A_1}\le2Q_0C_r/N.                     \tag{6.8}
\]
This is legitimate physical-circle conjugation; no complex mixed point,
reflected source arc or signed pairing has been replaced by a square.
Taking coefficient 2N+1 gives
\[
 [\Im(\bar qZ_N)]_{2N+1}
 =-\frac{A_1-A_{4N+1}}{2ir}+(e_N)_{2N+1}.
 \tag{6.9}
\]
Since A has every finite exponential Fourier weight,
\(|A_{4N+1}|\le2^{-(4N+1)}\|A\|_{\mathcal A_2}\).
Equations (6.2), (6.8) prove (6.3). Choose N large enough that
\[
 \frac{2^{-(4N+1)}\|A\|_{\mathcal A_2}}{12}
       +\frac{2Q_0C_6}{N}<\frac{\beta}{24}.
\]
This is a concrete finite-constant criterion, not an assumption
about the unknown nonlinear field. It proves (6.4).

### 6.3 Exact source computation and its tail

For the even complex q, direct Fourier differentiation gives
\[
 A_\ell
 =i\sum_{j\in\mathbb Z}(\ell-j)
              \Im(\bar q_j q_{\ell-j}).
 \tag{6.10}
\]
The saved script `ACTUAL_PHASE_COEFFICIENT_005.cjs` computes the
\(\ell=1\) sum for −80≤j≤80 with the fully read exact interval module.
All other indices are bounded, using \(\sup|q_n|<15833\), by
\[
 15833\,\frac86\,\frac{82\,3^{81}}{80!}
   \left(1-\frac{3\cdot83}{81\cdot82}\right)^{-1}.
 \tag{6.11}
\]
The factor 8/6 pays both signs; \(|1-j|\le |j|+1\).
The denominator is the complete decreasing ratio of this factorial
majorant. The retained q index extends through 81, within the
arithmetic module. The tail upper bound is less than \(1.125\,10^{-74}\).

The output encloses
\[
 \beta\in
 (2.3676210472093975586320720560056128,\
  2.3676210472093975586320720560056133).
 \tag{6.12}
\]
All shown decimals in this open interval are outward rounded from
the exact recorded endpoints. This is an actual-source coefficient,
not a selected free density. The exact execution returned exit code
0, saved with its complete public response. It is new MAIN author
computation, not independently reviewed.

### 6.4 What the failure proves, and what it does not

For the outer-only direction \((0,g_N)\), the second derivative of
(5.4), if this composite were C² into L² on an open shape neighborhood,
has to equal
\[
 -P^{-1}\Im(\bar q Z_N).                                 \tag{6.13}
\]
Fourier coefficient evaluations are continuous, so one cannot choose
different derivatives to evade the physical formula.
A bounded bilinear second derivative in \(X_m\) would be bounded
by a constant times \(N^{2(m+2)}\). Formula (6.4) contradicts this.
The order of the argument is first the actual derivative at t=0
for each fixed smooth band, then N→∞; no uniformly safe unit step
or rapidly oscillating endpoint is asserted.

In the stated analytic norm the analogous squared input cost is
\((1+N)^{2s}\rho^{2N}\). It cannot dominate (6.4) when \(\rho<3\).
This is why an analyticity-width or a more tailored scalar-functional
estimate would be a real new obligation, not a continuity footnote.

It does **not** prove that the particular scalar
\(\langle v,P^{-1}\Im(\bar qZ_N)\rangle\) is unbounded:
the high-frequency coefficients of v might make additional cancellations.
Nor does it prove \(P^{-1}v\notin L^2\); no such lower tail estimate
has been obtained. It rules out the generic norm-bound migration from
C001/P004 to (5.6), while retaining the possibility of a separately
proved sharper estimate on the actual correction family.

An outer real constant acceleration adds \(-cq\) to (6.1), whose
phase against q is identically zero. In P004's two-wall mean repair
an inner constant adds a multiple of \(L1\) after this projection.
Its coefficient is O(N) for the pure outer band; \(L1\) has every
fixed exponential weight by the actual source series. Hence its
coefficient at 2N+1 tends to zero even after O(N) multiplication,
and it cannot remove the unweighted limit (6.3).
This reconciles the actual high-output phase term with P004's small
**far-field** function. It does not contradict P004's theorem.

## 7. Evidence-based decision and exact remaining terminal debt

The proposed joins have been executed, not left as an unnamed inverse:

1. The original two-field Newton equation has been tied to the complete
   real L,f, including qplus, parity, all normal zeros and physical k.
2. The low/high parametrix and its complete omitted-mode errors give
   the claimed left bound on the author side, with an exact replay.
3. The corrected exact adjoint has a strictly nonzero actual-RHS pairing.
4. At an actual nonlinear root it imposes the exact remainder cost
   (5.5), with no unsupported boundary-test interpretation of \(P^{-1}v\).
5. The actual q6 coefficient (6.2) proves that ordinary smooth
   C² remainder control cannot be transferred to the certificate norm.
   P004's full-function cancellation and MAIN004's flux identities
   do not pay that missing step.

**One first unpaid terminal arrow:** obtain a legal, quantitatively
controlled full nonlinear original two-wall evolution (or an exclusion
of all its admissible evolutions) that pays the projected remainder
\(\Psi\) and the current-wall/source terms. The particular attempted
local exclusion would need (5.6); the supplied finite-smoothness
estimate and fixed-width far-field estimate do not imply it, as (6.4)
demonstrates. This is not a claim that no tailored analytic or scalar
argument can ever work.

**Single next decision:** provisionally DROP the exact 2/6 full-Newton
construction launch and its unproved generic nonlinear extrapolation;
retain C003+C004 for the already-running P005 scope reconstruction and
the ensuing final confluence. Do not launch a radius sweep or a renamed
flux/optical scalar iteration. The present reports supply no supported
new U/B construction or complete-branch exclusion beyond this
fixed-seed method result. The reason is the paid source-range margin
and the specific nonlinear norm failure, not author completion,
elapsed time or the absence of a supervisor formula.

This stage does not close the round. If P005 finds a concrete carrying
defect, the fixed-seed conclusion must be revised at that exact line;
it must not inherit this provisional use. No actual U/B/N endpoint,
new original class exclusion or full branch has been produced.
General N2, X2, X0, M and CB2D remain open. The fixed-seed linear
exclusion is D method evidence, not P under the R014 terminal grading.
All older limited scopes and the original hidden-fluid distinctions
remain unchanged.

## 8. Reproducibility and compact dependency map

* Frozen C003 all-tail dual/RHS proof → R005 scoped reconstruction.
* Frozen C004 full source/low matrix/high commutator proof + exact
  rational coefficient inputs → MAIN005 path-only replay → (3.7).
* (3.7) + C003 → exact v and actual pairing (4.2)–(4.4).
* Actual forward shape differentiability (C001 §9), independently
  reconstructed MAIN003 derivative/P004 scope → (5.1), (6.1).
* Actual complete q6 interval series + exact new coefficient/tail
  (6.10)–(6.12) + full Hankel ratio → (6.4).
* Root equality itself + (2.7) → legality of the endpoint pairing (5.5).
* No supplied arrow goes from these facts to a terminal U/B.

The carrying replay reads the frozen inputs and writes only new 005
files. Its protected output path refuses overwriting. The coefficient
test also uses exclusive creation. Read `RANGE_REPLAY_BINDING_005.json`
before reproducing either at another authorized fresh output path.
`READ_LEDGER_005.md` distinguishes full mathematical reads, reused
same-hash bodies, parsed integer arrays and hash-only evidence.
No provider, memory, verification or control receipt has been invented.
