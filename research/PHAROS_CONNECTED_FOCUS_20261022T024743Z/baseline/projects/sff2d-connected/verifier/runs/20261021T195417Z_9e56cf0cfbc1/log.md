started_at_utc: 2026-10-21T19:54:17.270264+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a16007-5eed-79e0-8c6f-e62e20aa3dee
--------
user
Run_id: 20261021T195417Z_9e56cf0cfbc1. Statement: ## 10. Main candidate theorem, with full quantifiers

Fix \(k>0\), \(d\in S^1\), its counterclockwise quarter-turn \(e\),
\(\epsilon=1/1000\), and any \(0<\delta\le\epsilon/40000\).
For \(\theta\in\mathbb R\) let

\[
\begin{gathered}
 n(\theta)=-\cos\theta\,d+\sin\theta\,e,
 \quad T(\theta)=\sin\theta\,d+\cos\theta\,e,\\
 h(\theta)=1+(89/24)\cos^4\theta-(81/40)\cos^6\theta,\\
 p(\theta)=-(5/3)\sin2\theta+(28/15)\sin4\theta+(9/5)\sin6\theta,\\
 H_+=1+\epsilon h,\quad H_-=1+\delta p,\quad
 X_j=H_jn+H_j'T,\quad \rho_j=H_j+H_j'',\quad j=+,-.
\end{gathered}
\]

Primes denote \(\theta\) derivatives. Let \(B_j\) be the bounded
interiors of these analytic strictly convex curves. Choose ONCE any
entire exact balanced sequence supplied by fact_id 459d8bd60c5aab79
for these data. For every sufficiently large integer \(m\), write
\(K=K_m>0\), \(L=K/k\), \(N=K^{1/3}\), and
\(E_K=\log(2+K)/K\). The fixed sequence has a constant \(C_*>0\)
and real parameters \(s_K>0,\phi_K,\psi_K\) satisfying

\[
 |K_m-\pi m/(161\epsilon/60)|\le C_*\log(2+\pi m/(161\epsilon/60)),
 \qquad |s_K-1|+|\phi_K|+|\psi_K|\le C_*E_K.
\]

For counterclockwise rotation \(R_\omega\), set

\[
 A_+=Ls_KR_{\phi_K}B_+,\quad A_-=LR_{\psi_K}B_-,\quad
 Y_+(\theta)=s_KR_{\phi_K}X_+(\theta+\phi_K),\quad
 Y_-(\theta)=R_{\psi_K}X_-(\theta+\psi_K).
\]

Let \(U_j=e^{ikd\cdot x}+s_j\) be the independently solved total
sound-soft field in the complete exterior of \(A_j\), satisfying
\((\Delta+k^2)U_j=0\), zero trace on the entire boundary, and the
outgoing two-dimensional Sommerfeld condition for \(s_j\). Both
incident coefficients are exactly one. Let \(\nu_j\) point from
material into exterior and let \(q_j=\partial_{\nu_j}U_j\).
For \(Q(v)=(\Re v,\Im v)^T\), \(\tau\ge0\), and \(a\in S^1\), define

\[
 P_j(\tau,a)=\int_{\partial A_j}e^{2\tau a\cdot x}(a\cdot\nu_j)
                        Q(q_j)Q(q_j)^Tds,
 \qquad \Pi_j(\sigma,a)=P_j(\sigma/L,a)/(k^2L),
 \qquad D_K=\Pi_+-\Pi_-.
\]

Here \(ds\) is exact positive physical arclength and \(I_2\) is the
real two-by-two identity. The fixed sequence has strict nesting and
\(P_+(0,a)=P_-(0,a)\) for every \(a\).

**Candidate conclusion.** There exist fixed constants
\(S_*\ge1\), \(t_*>0\), \(K_*>0\), and \(c_*>0\), depending only
on the preceding fixed data and sequence, such that

\[
 \boxed{\quad D_K(\sigma,a)\succeq c_*\sigma^{-4}I_2
 \quad\text{for every selected }K_m\ge K_*,
 \quad S_*\le\sigma\le t_*K_m^{1/3},\quad a\in S^1.\quad}       \tag{69}
\]

Equivalently,
\(P_+(\sigma/L,a)-P_-(\sigma/L,a)
 \succeq c_*k^2L\sigma^{-4}I_2\) in that full range.
The matrix inequality means inequality of quadratic forms for every
real phase vector, simultaneously. Directions and phase vectors may
depend on \(K\). No part of the geometry, sequence, original incidence,
or phase is chosen again after the constants are selected.

. Proof:
# Same-sequence complete all-angle low-Airy bridge

Original author: max2. Independent whole-proof adopter: max3.
Project: sff2d-connected. 2026-10-21 UTC.
Source: GM f8682eb1a636b997, complete 1227-line manuscript embedded in
worker_report/max2/20261021T191552Z.md; source SHA256
`d8ea992585d151e15ddd0dd74c51c81cdd11e0f07b2d335781de12c8d74acfed`.

**Status: complete independently adopted proof attempt, UNVERIFIED.**
max3 read the whole source report and manuscript and independently checked
every new estimate against the cited accepted inputs. No substantive defect
was found. The separate audit records the checks and exact changes. This is
an adoption judgment, not a verifier verdict or a new fact. The assignment
authorizes the full shared-memory/report handoff, but no `fact_submit`.
Every new estimate below stays inside this single candidate. Only the
explicitly cited native facts are accepted inputs.

## 1. Fixed objects and normalization

Fix the original physical frequency \(k>0\), incidence \(d\in S^1\), and
its counterclockwise quarter-turn \(e\). Fix

\[
 \epsilon=1/1000,\qquad 0<\delta\le\epsilon/40000.
\]

For real normal angle \(\theta\), set

\[
\begin{split}
 C&=\cos\theta,\quad n=-\cos\theta\,d+\sin\theta\,e,
 \quad T=\sin\theta\,d+\cos\theta\,e,\\
 h&=1+\frac{89}{24}C^4-\frac{81}{40}C^6,\\
 p&=-\frac53\sin2\theta+\frac{28}{15}\sin4\theta
       +\frac95\sin6\theta,\\
 H_+&=1+\epsilon h,\quad H_-=1+\delta p,\quad
 X_j=H_jn+H_j'T,\quad \rho_j=H_j+H_j'',\quad j\in\{+,-\}.
\end{split}                                                    \tag{1}
\]

Primes denote \(\theta\) derivatives. The interiors \(B_j\) of these
curves are analytic strictly convex bodies. Choose ONCE any entire exact
balanced sequence from **fact_id 459d8bd60c5aab79**. Write its parameters as

\[
\begin{gathered}
 K=K_m,\quad L=K/k,\quad N=K^{1/3},\quad E_K=\log(2+K)/K,\\
 |K_m-\pi m/(161\epsilon/60)|\le C_*\log(2+\pi m/(161\epsilon/60)),\\
 |s_K-1|+|\phi_K|+|\psi_K|\le C_*E_K,\\
 A_+=Ls_KR_{\phi_K}B_+,\qquad A_-=LR_{\psi_K}B_-,\\
 Y_+(\theta)=s_KR_{\phi_K}X_+(\theta+\phi_K),\qquad
 Y_-(\theta)=R_{\psi_K}X_-(\theta+\psi_K).
\end{gathered}                                                   \tag{2}
\]

Here \(R_\omega\) is counterclockwise spatial rotation, \(C_*\) is
fixed, and the sequence is indexed by every sufficiently large integer
\(m\). In laboratory normal angle,

\[
 \rho_{K,+}=s_K\rho_+(\theta+\phi_K),\qquad
 \rho_{K,-}=\rho_-(\theta+\psi_K),\qquad
 Y_j'=\rho_{K,j}T,\quad ds_Y=\rho_{K,j}\,d\theta>0.
\]

Let \(U_j\) be the independently solved total sound-soft field on the
complete exterior of \(A_j\), with incident wave exactly
\(e^{ikd\cdot x}\), zero boundary value on the complete wall, and outgoing
scattered field in the two-dimensional Sommerfeld sense. The normal
\(\nu_j\) points from material to exterior, so
\(\nu_j(LY_j(\theta))=n(\theta)\). Define

\[
\begin{split}
 q_j&=\partial_{\nu_j}U_j,\quad
 w_j(\theta)=q_j(LY_j(\theta))/k,\quad
 W_j=(\Re w_j,\Im w_j)^T,\\
 V_j&=e^{-iKd\cdot Y_j}w_j,\\
 P_j(\tau,a)&=\int_{\partial A_j}e^{2\tau a\cdot x}
       (a\cdot\nu_j)Q(q_j)Q(q_j)^T\,ds,\qquad
 Q(v)=(\Re v,\Im v)^T,\\
 \Pi_j(\sigma,a)&=P_j(\sigma/L,a)/(k^2L)
   =\int e^{2\sigma a\cdot Y_j}(a\cdot n)W_jW_j^T\,ds_Y,\\
 D_K(\sigma,a)&=\Pi_+(\sigma,a)-\Pi_-(\sigma,a).
\end{split}                                                     \tag{3}
\]

All walls, signs, and arclengths in (3) are complete physical ones.
Demodulation is only an identity; the factors \(e^{iKd\cdot Y_j}\)
are retained wherever a complex square occurs. The accepted sequence has
strict nesting and \(P_+(0,a)=P_-(0,a)\) for every \(a\).

Put \(I=[-\pi/2,\pi/2]\), the illuminated arc. For \(\sigma>0\) and
\(a\in S^1\), define the reference signed scalars

\[
 J_j(\sigma,a)=\int_I e^{2\sigma a\cdot X_j}
                   (a\cdot n)C^2\rho_j\,d\theta,
 \qquad \Delta J=J_+-J_- .                              \tag{4}
\]

The analogous scalars with \(X_j,\rho_j\) replaced by
\(Y_j,\rho_{K,j}\) are denoted \(J_j^{\rm act}\).
For a real symmetric two-by-two matrix \(B\), set

\[
 \chi(B)=B_{11}-B_{22}+2iB_{12},\qquad
 \lambda_{\min}(B)=\frac{\operatorname{tr}B-|\chi(B)|}{2}.
                                                               \tag{5}
\]

The two encodings of \(Q(w)Q(w)^T\) are \(|w|^2\) and \(w^2\).

## 2. Accepted inputs, with their consumer scopes

No new external theorem is invoked. The following consequences are read
from the indicated native statements and proofs, including their physical
normalization and incidence-uniform scope.

**Geometry, fact_id 459d8bd60c5aab79.** All fixed finite support/radius jets
of (2) are \(O(E_K)\) perturbations of (1). At
\(\theta_\nu=\nu\pi/2\), \(\nu\in\{+1,-1\}\), put
\(r_+=1+\epsilon\), \(r_-=1\). Then

\[
 X_j(\theta_\nu)=\nu r_je,\quad
 Y_j(\theta_\nu)=\nu r_je+O(E_K),\quad
 d\cdot Y_j(\theta_\nu)=O(E_K^2).                       \tag{6}
\]

The outer longitudinal bound is in fact \(O(E_K^3)\), but (6) suffices.

**Exact positive signed model, fact_id e0460bad3d8c889a, proof §2.**
Let \(f=H_+-H_-=\epsilon h-\delta p\),
\(H_\xi=H_-+\xi f\), \(X_\xi=H_\xi n+H_\xi'T\), and
\(\rho_\xi=H_\xi+H_\xi''\), for \(0\le\xi\le1\).
The accepted tensor \(T_f\), expressed in the orthonormal basis \((n,T)\),
obeys

\[
 T_f\succeq\frac{\epsilon}{800}
                       \operatorname{diag}(C^2,C^4),\qquad
 \frac{\Delta J}{\sigma}
  =2\int_0^1\!\int_I e^{2\sigma a\cdot X_\xi}
                         \rho_\xi a^TT_fa\,d\theta\,d\xi.       \tag{7}
\]

In that proof \(T_f=C^2\operatorname{sym}(n(f n+f'T)^T)
-\operatorname{sym}(A_fT^T)\),
\(A_f(\theta)=\int_{-\pi/2}^{\theta}\cos^2u\,n(u)(f+f'')(u)du\),
and \(\operatorname{sym}(B)=(B+B^T)/2\). Thus the tensor and its
identity have exactly the signed scalars (4) as consumer. Also
\(\rho_\xi\ge3/4\). The polynomial positivity and the larger-allowed-
\(\delta\) negative certificate in e046 are not recomputed or altered.

**Actual current estimates, fact_ids 0cd40f0fda527b7d and
4a6b18fc73ef4082.** Their proofs, respectively (22)--(26) and §2.1/§2.4,
give the following on the two actual similarities (2). All arclengths in
these normalized current estimates are measured on the rescaled wall
\(Y_j\). If \(\ell_g\) is boundary arclength distance to the nearer tangency and
\(V_0=2i\min(d\cdot n,0)\), then on all illumination

\[
 |V_j-V_0|\le C\left[K^{-1}
              +N^{-1}(1+N\ell_g)^{-2}\right].           \tag{8}
\]

There is a fixed \(\lambda_0>0\) with this further property. For every
prescribed finite \(M>0\), a finite actual Airy truncation
\(V_{{\rm app},j}\) can be chosen on fixed shadow tangency charts so that

\[
 |V_{{\rm app},j}|\le C_MN^{-1}e^{-\lambda_0N\ell},\qquad
 |V_j-V_{{\rm app},j}|\le C_MK^{-M}.                    \tag{9}
\]

Here \(\ell\) is distance through shadow to its nearer tangency. To
recall the order/rate distinction in these accepted inputs, the finite
sum has terms
\(K^{-1/3-2l/3-m}b_{lm}\Psi^{(l)}(N\zeta)\);
\(\zeta<0\) on shadow and has a simple tangency zero. Each fixed
derivative of \(\Psi\) has a polynomial times a common exponential
decay bound. Reduce that exponential rate once; its finite polynomials
are then absorbed in constants depending on the finite truncation.
This gives \(\lambda_0\) before \(M\), exactly as in 0cd proof (26).
The additive remainder can have any fixed power \(K^{-M}\). There is
no uniform assertion in the truncation order.

All constants are uniform over the two reference bodies, incidence, and
the compact scale interval \([1/2,2]\). Exact similarity reduces the
actual source to frequency and incidence on those fixed bodies. Neither
(8) nor (9) asserts an independently chosen boundary density, a relative
error after cancellation, or nonvanishing of the current.

**Complete shadow upper bound, fact_id 16c7be934476f547 (A).**
Let \(a_1>0\) be the modulus of the first negative zero of the standard
Airy function \(\operatorname{Ai}\), let
\(\lambda=(\sqrt3 a_1/2)/2^{1/3}\). Here the standard Airy function
satisfies \(\operatorname{Ai}''(x)=x\operatorname{Ai}(x)\) and
\(\operatorname{Ai}(x)\sim x^{-1/4}e^{-2x^{3/2}/3}/(2\sqrt\pi)\)
as real \(x\to+\infty\). Let \(\Gamma_j\) be
\(\lambda\) times the minimum of the two integrals
\(\int \rho_{K,j}^{-2/3}ds_Y\) along the two shadow paths from tangency.
Set \(\Gamma_j=0\) on illumination. For every FIXED \(0<\eta<1\),

\[
 \int e^{2(1-\eta)N\Gamma_j}|w_j|^2ds_Y\le C_\eta K^{7/3}.
                                                               \tag{10}
\]

This applies to the entire actual current and both paths, including
their interference. Only (A), not a fixed-positive-\(t\) tightness
limit, is used for the estimates below.

**Complete norm and fixed illumination, fact_id 51d952a7eaff5c6e (2)
and proof §1.** Uniformly in this family,

\[
 \int |w_j|^2ds_Y\le M_0,\qquad
 w_j=e^{iKd\cdot Y_j}[2i\,d\cdot n+O_\mu(K^{-1})]
       \quad\text{on }d\cdot n\le-\mu<0.                \tag{11}
\]

Its coarse \(e^{-CK}\) cap lower bound is not used.

**Bounded transverse variable, fact_id 0cd40f0fda527b7d (T).** Apply it
ONCE with \(Z=2\). It supplies fixed \(S_{\rm bd}\ge5\),
\(t_{\rm bd}>0\), \(K_{\rm bd}>0\), such that on this same sequence

\[
 D_K\left(\sigma,\sqrt{1-z^2/\sigma^2}d+(z/\sigma)e\right)
  \succeq c_{\rm bd}\sigma^{-4}I_2,
 \quad S_{\rm bd}\le\sigma\le t_{\rm bd}N,\quad |z|\le2,
 \quad c_{\rm bd}=\frac{11\epsilon}{16(1+\epsilon)^4}.    \tag{12}
\]

The proof of (12) is not repeated. The new forward estimate will be
used only for \(|z|\ge1\), leaving the fixed overlap \(1\le|z|\le2\).

## 3. Uniform geometry and the comparison norm

After one preliminary threshold on the fixed sequence, choose
\(0<\rho_*\le\rho^*<\infty\) bounding all actual radii and all
interpolated reference radii above and below, and bounding the needed
finite jets. All thresholds below may be increased from this one.

The support of \(Y_j\) in direction \(a\) is denoted \(h_{K,j}(a)\).
Since \(h\ge1\), \(|p|\le16/3\), and all support perturbations are
\(O(E_K)\), we can fix

\[
 g=\epsilon/2>0,\qquad h_{K,+}(a)-h_{K,-}(a)\ge g,
 \qquad h_{K,+}(a)\ge3/4                               \tag{13}
\]

for every direction and all sufficiently large selected \(K\).

For later signed comparisons, the exact curvature-height bounds are

\[
 \rho_*(1-a\cdot n(\theta))
 \le h_{K,j}(a)-a\cdot Y_j(\theta)
 \le\rho^*(1-a\cdot n(\theta)).                         \tag{14}
\]

To prove them, let \(n(\theta_a)=a\) and take the shorter normal-angle
arc between \(\theta\) and \(\theta_a\), of length \(u\in[0,\pi]\).
The height difference is the integral of \(\rho\sin v\) along this
arc from \(v=0\) to \(v=u\). Integrating the radius bounds gives
\(\rho_*(1-\cos u)\) and \(\rho^*(1-\cos u)\); here
\(\cos u=a\cdot n(\theta)\). This proves (14) on the entire wall.

Choose a fixed sufficiently small \(0<\kappa<1/8\) as specified in
§8. For the forward region set

\[
 c=a\cdot d\ge\kappa,\quad s=a\cdot e,\quad q=|s|,
 \quad z=\sigma s,\quad x=|z|,\quad t=\sigma/N,
 \quad d_\sigma=q\sigma^{-3}+\sigma^{-4}.
\]

Define the reference and actual positive comparison quantities

\[
\begin{split}
 \mathcal R(\sigma,a)
   &=d_\sigma\sum_{j=\pm}\sum_{\nu=\pm1}e^{2\nu r_jz},\\
 \mathsf E_{j,\nu}&=e^{2\sigma a\cdot Y_j(\theta_\nu)},\qquad
 \mathcal R_K=d_\sigma\sum_{j,\nu}\mathsf E_{j,\nu}.
\end{split}                                                     \tag{15}
\]

In particular \(d_\sigma=\sigma^{-4}(1+x)\), and
\(\mathcal R\ge\sigma^{-4}\). Equation (6) gives

\[
 e^{-C\sigma E_K}\mathcal R\le\mathcal R_K
      \le e^{C\sigma E_K}\mathcal R.                    \tag{16}
\]

For any fixed \(T_0\), \(\sup_{\sigma\le T_0N}\sigma E_K\to0\).
This comparison concerns real spatial weights only.

Let \(\nu_f\) have \(\nu_fs=q\); when \(s=0\), choose \(\nu_f=1\).
Put \(b_{j,f}=a\cdot Y_j(\theta_{\nu_f})\) and
\(\mathsf E_{j,f}=e^{2\sigma b_{j,f}}\).
The points with normals \(\pm e\) are the exact transverse extrema
of every actual wall. Hence, at every boundary point,

\[
 s\,e\cdot Y_j\le s\,e\cdot Y_j(\theta_{\nu_f}).       \tag{17}
\]

For an illuminated point let \(v\in[0,\pi/2]\) be its angular
distance to the nearer endpoint of \(I\). On the corresponding half
arc,
\(d\cdot Y_j=d\cdot Y_j(\theta_\nu)
-\int_0^v\rho_{K,j}(\theta_\nu-\nu u)\cos u\,du\).
Using (6), (17), and \(\sin v\ge2v/\pi\), we obtain

\[
 a\cdot Y_j\le b_{j,f}+CE_K^2-(2\kappa\rho_*/\pi)v.
                                                               \tag{18}
\]

Also \(|a\cdot n|\le q+v\), \(|V_0|=2\sin v\le2v\),
and \(\ell_g\ge\rho_*v\). Thus, for a fixed \(a_\kappa>0\),
uniformly on the ENTIRE illuminated arc and \(\sigma\le T_0N\),

\[
 e^{2\sigma a\cdot Y_j}\le C\mathsf E_{j,f}e^{-a_\kappa\sigma v},
 \quad |a\cdot n|\le q+v,\quad |V_0|\le2v.             \tag{19}
\]

Here \(\sigma E_K^2=o(1)\) was absorbed in a uniform constant.
For a shadow point, follow its nearer shadow arclength path, of length
\(\ell\), from endpoint \(\theta_\nu\). The longitudinal displacement
has absolute value at most \(\ell\). Equations (6) and (17) yield

\[
 a\cdot Y_j\le b_{j,f}+CE_K^2+\ell.                    \tag{20}
\]

Both (19) and (20) use the favorable transverse extremum to avoid any
uncontrolled factor \(e^{C|z|}\). They cover both endpoints; they do not
identify the actual optical phases at the two endpoints.

## 4. The new weighted positive-model margin

Define the nonnegative quantity

\[
 \mathcal W=\sigma\int_0^1\!\int_I e^{2\sigma a\cdot X_\xi}
 \rho_\xi\{C^2(a\cdot n)^2+C^4(a\cdot T)^2\}\,d\theta\,d\xi.
                                                               \tag{21}
\]

We prove the uniform estimate

\[
 \mathcal W\ge b_\kappa\mathcal R\quad
 (\sigma\ge4,\ c\ge\kappa),\qquad b_\kappa>0.          \tag{22}
\]

Take only the favorable illuminated segment
\(\theta=\theta_{\nu_f}-\nu_fv\),
\(1/\sigma\le v\le2/\sigma\). At its endpoint
\(X_\xi(\theta_{\nu_f})=\nu_f(1+\xi\epsilon)e\); this follows from
the exact endpoint values and first derivatives of the supports in (1).
The height along this segment is at least
\((1+\xi\epsilon)q-\rho^*v\). Consequently

\[
 e^{2\sigma a\cdot X_\xi}\ge
       e^{-4\rho^*}e^{2(1+\xi\epsilon)x}.              \tag{23}
\]

On the same segment the quadratic expression in braces in (21) is

\[
 F=\sin^2v\{(q\cos v-c\sin v)^2
                       +\sin^2v(c\cos v+q\sin v)^2\}. \tag{24}
\]

There is no division by the signed normal factor. The two expressions
inside the squared norm arise from applying

\[
 \begin{pmatrix}\cos v&-1\\ \sin^2v&\cos v\end{pmatrix}
 \quad\text{to}\quad \begin{pmatrix}q\\c\sin v\end{pmatrix}.
\]

This matrix has determinant one and Frobenius norm at most \(\sqrt3<2\).
Its smallest singular value is therefore at least \(1/2\). Since
\(v\le1/2\) and \(\sin v\ge v/2\),

\[
 F\ge\frac14\sin^2v(q^2+c^2\sin^2v)
   \ge\frac{q^2v^2}{16}+\frac{\kappa^2v^4}{64}.        \tag{25}
\]

Multiply (23)--(25) by \(\sigma\rho_*\) and integrate over the
segment, whose length is \(1/\sigma\). With
\(B_\kappa=\rho_*\kappa^2e^{-4\rho^*}/64>0\), this gives

\[
 \mathcal W\ge B_\kappa\sigma^{-4}(1+x^2)
                         \int_0^1 e^{2(1+\xi\epsilon)x}d\xi.
                                                               \tag{26}
\]

For \(y\ge0\), \((1-e^{-y})/y\ge1/(1+y)\), with continuous
interpretation at zero; this follows from \(e^y\ge1+y\). Hence

\[
 \int_0^1e^{2(1+\xi\epsilon)x}d\xi
      \ge\frac{e^{2r_+x}}{1+2\epsilon x}.
\]

As \(2\epsilon\le1\),
\((1+x^2)/[(1+2\epsilon x)(1+x)]\ge1/2\).
On the other hand \(\mathcal R\le4e^{2r_+x}\sigma^{-4}(1+x)\).
Equation (22) follows with \(b_\kappa=B_\kappa/8\).

Now (7) gives the COMPLETE signed margin

\[
 2\Delta J\ge\frac\epsilon{200}\mathcal W
       \ge m_\kappa\mathcal R,\qquad
 m_\kappa=\epsilon b_\kappa/200>0.                     \tag{27}
\]

The interpolation in \(\xi\) is essential in (26); replacing it by a
fixed-weight lower bound would discard the large-\(|z|\) endpoint mass.
Both signed endpoints and both bodies already occur in the exact identity
(7). Only its nonnegative tensor integral was restricted in proving (22).

## 5. Entire illuminated arc: actual source error at scale 1/sigma

Use the positive measure

\[
 d\mu_j=e^{2\sigma a\cdot Y_j}|a\cdot n|ds_Y.
\]

On illumination write \(\mathfrak r_j=V_j-V_0\). Both square errors
are bounded pointwise by the same expression:

\[
 \big||V_j|^2-|V_0|^2\big|,
 \ |V_j^2-V_0^2|
       \le2|V_0||\mathfrak r_j|+|\mathfrak r_j|^2.      \tag{28}
\]

From (8), (19), and uniform arclength/angular comparability, the integral
of (28) over each complete illuminated arc, divided by
\(C\mathsf E_{j,f}\), is bounded by the sum of the following four
integrals, with \(a_\kappa\) fixed:

\[
\begin{split}
 A_1&=K^{-1}\int_0^\infty e^{-a_\kappa\sigma v}(q+v)v\,dv,\\
 A_2&=N^{-1}\int_0^\infty e^{-a_\kappa\sigma v}
                          (q+v)v(1+Nv)^{-2}\,dv,\\
 A_3&=K^{-2}\int_0^\infty e^{-a_\kappa\sigma v}(q+v)\,dv,\\
 A_4&=N^{-2}\int_0^\infty e^{-a_\kappa\sigma v}
                          (q+v)(1+Nv)^{-4}\,dv.
\end{split}                                                     \tag{29}
\]

The upper endpoint was extended to infinity only after taking positive
absolute bounds. The square of the sum in (8) was bounded by twice the
sum of squares, so no missing mixed source term is being omitted.

Direct exponential integration gives

\[
 A_1\le C K^{-1}(q\sigma^{-2}+\sigma^{-3}),\qquad
 A_3\le C K^{-2}(q\sigma^{-1}+\sigma^{-2}).             \tag{30}
\]

For \(0<t=\sigma/N\le1\), put \(u=Nv\) in \(A_2\).
The integral of \(e^{-a_\kappa tu}u/(1+u)^2\) is bounded by
\(C\log(2+1/t)\): split at \(u=1\) and \(u=1/t\), use \(1/u\)
in the middle and the substitution \(y=tu\) in the tail.
The integral with \(u^2/(1+u)^2\) is at most \(C/t\). Therefore

\[
 A_2\le C[qN^{-3}\log(2+1/t)+N^{-4}/t],\qquad
 A_4\le C(qN^{-3}+N^{-4}).                              \tag{31}
\]

The last estimate uses the finite integrals of \((1+u)^{-4}\) and
\(u(1+u)^{-4}\). Since \(d_\sigma=\sigma^{-4}(1+x)\) and
\(x=q\sigma\), (30)--(31) give, respectively,

\[
\begin{array}{c|c}
 \text{term}&\text{bound after division by }d_\sigma\\ \hline
 A_1&C\sigma/K\\
 A_2&C[t^3\log(2+1/t)+t^3]\\
 A_3&C(\sigma/K)^2\\
 A_4&C(t^3+t^4).
\end{array}                                                     \tag{32}
\]

For example \(qN^{-3}/d_\sigma=t^3x/(1+x)\), and
\((N^{-4}/t)/d_\sigma=t^3/(1+x)\). These are uniform also when
\(q\) or \(x\) varies with \(K\).

Define \(b(t)=t^3\log(2+1/t)+t^4\). If

\[
 \mathcal E_{\rm ill}=
  \sum_j\int_I(2|V_0||\mathfrak r_j|+|\mathfrak r_j|^2)d\mu_j,
\]

then (16), (29)--(32) imply, for \(1\le\sigma\le T_0N\) and
\(T_0\le1\),

\[
 \mathcal E_{\rm ill}/\mathcal R
    \le C_\kappa b(t)+C_\kappa[\sigma/K+(\sigma/K)^2].  \tag{33}
\]

The bounded factor from (16) has been included in \(C_\kappa\).
The integration in (29) retains the full \(1/\sigma\) illuminated
scale, including the part outside every \(D\log K/N\) strip.

## 6. Entire shadow: fixed high order near the endpoints and full tail

For the actual geometry, each path action is at least
\(\lambda(\rho^*)^{-2/3}\) times its arclength. Thus

\[
 \Gamma_j\ge\gamma_0\ell,\qquad
 \gamma_0=\lambda(\rho^*)^{-2/3}>0.                     \tag{34}
\]

This uses both paths: the smaller action is still at least
\(\gamma_0\) times the shorter arclength. Fix \(\eta=1/2\), then choose

\[
 0<T_0\le\min(1,\gamma_0/4,\lambda_0/4),\quad
 \alpha=(1-\eta)\gamma_0-T_0>0.
\]

Next choose a fixed \(D>0\) with \(2\alpha D\ge8\), and finally a
fixed finite \(M>T_0D+3\). These choices precede \(S,t_*,K\).
Put \(\ell_0=D\log K/N\). At large \(K\), the two shadow pieces
with \(\ell\le\ell_0\) lie within the fixed charts of (9).

For the ENTIRE farther shadow, (10), (20), and (34) give

\[
\begin{split}
 \int_{\ell>\ell_0}e^{2\sigma a\cdot Y_j}
               |a\cdot n|\,|w_j|^2ds_Y
 &\le C\mathsf E_{j,f}K^{7/3-2\alpha D},\\
 \frac{1}{\mathsf E_{j,f}d_\sigma}
 \int_{\ell>\ell_0}e^{2\sigma a\cdot Y_j}
               |a\cdot n|\,|w_j|^2ds_Y
 &\le C K^{11/3-2\alpha D}\le C K^{-13/3}.             \tag{35}
\end{split}
\]

Indeed \(d_\sigma^{-1}\le\sigma^4\le T_0^4N^4\), which explains
the exponent \(11/3=7/3+4/3\). No angular restriction is placed on
this farther shadow, and the switching of the minimizing path in
\(\Gamma_j\) causes no omitted interval.

Define the shadow comparison current by

\[
 w_{{\rm app},j}=e^{iKd\cdot Y_j}V_{{\rm app},j}
       \quad(\ell\le\ell_0),\qquad
 w_{{\rm app},j}=0\quad(\ell>\ell_0).                 \tag{36}
\]

No PDE property is assigned to (36). Near either endpoint,
\(|a\cdot n|\le q+C\ell\). Equations (9), (20), and
\(T_0\le\lambda_0/4\) show that

\[
 \mathsf A_j:=\|w_{{\rm app},j}\|_{L^2(d\mu_j;\,\mathrm{shadow})}^2
   \le C\mathsf E_{j,f}(qN^{-3}+N^{-4}).                \tag{37}
\]

This follows by integrating
\(N^{-2}(q+C\ell)e^{-2(\lambda_0-T_0)N\ell}\) from zero to
infinity on each of the two endpoint pieces.

Let \(r_j^{\rm sh}=w_j-w_{{\rm app},j}\) on shadow. On the near
part, its pointwise bound is \(C_MK^{-M}\). Using (20) and
\(e^{2\sigma\ell_0}\le K^{2T_0D}\), its squared positive norm obeys

\[
 \frac{\|r_j^{\rm sh}\|_{L^2(d\mu_j;\,\ell\le\ell_0)}^2}
      {\mathsf E_{j,f}d_\sigma}
   \le C_MK^{-2M+2T_0D+4/3}\le C_MK^{-14/3}.          \tag{38}
\]

The last power may be weakened to the displayed exponent because
\(M>T_0D+3\). The length and \(|a\cdot n|\) were bounded above
by fixed constants. On the far part \(r_j^{\rm sh}=w_j\), so (35)
and (38) give

\[
 \mathsf B_j:=\|r_j^{\rm sh}\|_{L^2(d\mu_j;\,\mathrm{shadow})}^2,
 \qquad \mathsf B_j/(\mathsf E_{j,f}d_\sigma)\le C_MK^{-13/3}.  \tag{39}
\]

The squared remainder in (39) is not misidentified with a linear
pressure error. Cauchy--Schwarz gives, for either square encoding,

\[
 \int\big||w_j|^2-|w_{{\rm app},j}|^2\big|d\mu_j,
 \quad\int|w_j^2-w_{{\rm app},j}^2|d\mu_j
       \le2\sqrt{\mathsf A_j\mathsf B_j}+\mathsf B_j.    \tag{40}
\]

By (37), \(\mathsf A_j/(\mathsf E_{j,f}d_\sigma)\le C(t^3+t^4)\),
which is bounded on \(0<t\le T_0\). Thus the normalized right-hand
side of (40) is \(O(K^{-13/6})+O(K^{-13/3})=O(K^{-2})\).
In particular the COMPLETE shadow mass satisfies

\[
 \mathcal E_{\rm sh}:=\sum_j\int_{\rm shadow}|w_j|^2d\mu_j,
 \qquad \mathcal E_{\rm sh}/\mathcal R
                \le C_\kappa(t^3+t^4)+C_\kappa K^{-2}. \tag{41}
\]

All signed shadow trace and \(\chi\) terms are bounded by this positive
mass. This includes inner contributions, negative outer contributions,
and nonoscillating products between the two physical propagation paths.
No shadow lower bound or relative phase estimate has been assumed.

## 7. Original-phase chi, scalar root transport, and the relative estimate

The illuminated GO complex square for body \(j\), with its original
phase, is

\[
 \mathcal C_j=-4\int_I e^{2\sigma a\cdot Y_j}(a\cdot n)
                   C^2\rho_{K,j}e^{2iKd\cdot Y_j}\,d\theta.
                                                               \tag{42}
\]

Choose fixed smooth endpoint cutoffs supported in
\(0\le v<2v_0<\pi/4\), equal to one for \(v\le v_0\).
Complete them by a middle cutoff on \(I\). These cutoffs are fixed
before any asymptotic parameters. At each endpoint put \(u=\sigma v\).
After division by \(\mathsf E_{j,f}d_\sigma\), the amplitude including
the positive change-of-variable factor \(dv=du/\sigma\) is

\[
 A(u)=-4\frac{\sigma^3}{1+q\sigma}
  e^{2\sigma(a\cdot Y_j(v)-b_{j,f})}
       (a\cdot n(v))\sin^2v\,\rho_{K,j}(v)\zeta(v),
 \qquad v=u/\sigma,                                    \tag{43}
\]

where \(\zeta\) is the chosen endpoint cutoff. The same formula applies
to the lower endpoint after using positive \(dv\) in the integral.
Equations (18)--(19), \(|a\cdot n|\le q+v\), and
\(\sin v\le v\) give

\[
 |A(u)|\le C_\kappa(1+u)^3e^{-a_\kappa u}.
\]

The derivative of the exponential in (43) with respect to \(u\) is
its value times \(2a\cdot\partial_vY_j\), a bounded factor. Also
\(|\partial_u(a\cdot n)|\le C/\sigma\),
\(|\partial_u\sin^2v|\le2u/\sigma^2\), and the radius and cutoff
derivatives have factors \(1/\sigma\). It follows term by term from
(43) that

\[
 \int_0^\infty(|A(u)|+|A'(u)|)du\le C_\kappa.           \tag{44}
\]

For example the undifferentiated polynomial factor is bounded by
\(C u^2(q\sigma+u)/(1+q\sigma)\); its differentiated factors are
bounded by polynomials of degree at most three with the same
exponential envelope. This proves (44) uniformly as \(q\sigma\) grows.

The phase is the EXACT \(\varphi(u)=2Kd\cdot Y_j(v)\). On the chosen
endpoint chart,

\[
 |\varphi'(u)|\ge c_0K/\sigma,\qquad
 |\varphi''(u)|\le C_0K/\sigma^2.                       \tag{45}
\]

Indeed \(\partial_v(d\cdot Y_j)=-\rho_{K,j}\cos v\) on each
illuminated endpoint chart, and \(\cos v\) has a fixed positive lower
bound. Finite geometric derivatives give the second inequality.
The amplitude vanishes at \(u=0\), due to \(\sin^2v\), and at its
other endpoint, due to the cutoff. One integration by parts using
\(1/(i\varphi')\), followed by (44)--(45), proves

\[
 \left|\int A(u)e^{i\varphi(u)}du\right|
  \le C_\kappa(\sigma/K+1/K)\le C_\kappa\sigma/K.
                                                               \tag{46}
\]

On the middle illuminated portion, (18) gives directly an absolute
bound \(C\mathsf E_{j,f}e^{-a_\kappa v_0\sigma}\). Dividing by
\(\mathsf E_{j,f}d_\sigma\) costs at most \(\sigma^4\). Therefore
there exists a nonincreasing function tending to zero,

\[
 \omega_\kappa(S)=C_\kappa\sup_{y\ge S}
                           y^4e^{-a_\kappa v_0y},
\]

such that, for \(\sigma\ge S\ge1\),

\[
 \sum_j|\mathcal C_j|/\mathcal R
       \le C_\kappa\sigma/K+\omega_\kappa(S).          \tag{47}
\]

This treatment allows the original phase to have a stationary point in
the middle. It does not make an oscillatory assertion about the full
shadow current, whose \(\chi\) was controlled absolutely in (41).

It remains to move the scalar GO integrals from actual to reference
geometry. The normal, \(C\), and angular interval are unchanged in
the laboratory coordinates. Uniform \(O(E_K)\) differences of positions
and radii give, by the mean-value formula for the exponential,

\[
 |J_j^{\rm act}-J_j|
 \le C(1+\sigma)E_Ke^{C\sigma E_K}
       \int_I e^{2\sigma a\cdot X_j}|a\cdot n|C^2d\theta.
                                                               \tag{48}
\]

The reference version of (19) has zero longitudinal endpoint error.
Its absolute integral in (48) is at most
\(C_\kappa e^{2r_j|z|}(q\sigma^{-3}+\sigma^{-4})\), by integrating
\(e^{-a_\kappa\sigma v}(q+v)v^2\). Consequently

\[
 \sum_j|J_j^{\rm act}-J_j|/\mathcal R
       \le C_\kappa(1+\sigma)E_Ke^{C\sigma E_K}.        \tag{49}
\]

No approximation to \(e^{iKd\cdot Y_j}\) is involved in (48)--(49).
In particular \(KE_K=O(\log K)\) has never been treated as small.

Write \(\mathcal E=\mathcal E_{\rm ill}+\mathcal E_{\rm sh}\).
By (28), (41), and the signed definitions (3),

\[
\begin{split}
 |\operatorname{tr}D_K-4(J_+^{\rm act}-J_-^{\rm act})|
       &\le\mathcal E,\\
 |\chi(D_K)-(\mathcal C_+-\mathcal C_-)|&\le\mathcal E.
\end{split}                                                     \tag{50}
\]

The operator norm of a real symmetric matrix is at most half the sum
of the absolute trace and the modulus of \(\chi\). Combining
(33), (41), (47), (49), and (50) proves the required NEW full-matrix
relative estimate:

\[
 \boxed{\quad
 \frac{\|D_K(\sigma,a)-2\Delta J(\sigma,a)I_2\|}
      {\mathcal R(\sigma,a)}
  \le C_\kappa b(\sigma/N)+\omega_\kappa(S)+r_\kappa(K),
 \quad S\le\sigma\le T_0N,\quad c\ge\kappa,\quad |z|\ge1.
 \quad}                                                        \tag{51}
\]

Here \(S\ge4\). There is a single preliminary threshold \(K_0\),
independent of \(S\), for which (51) holds for every selected
\(K\ge K_0\) and every indicated \(\sigma,a\). All geometric
perturbation bounds used above were taken uniformly over
\(\sigma\le T_0N\), and the truncation and cutoff thresholds depend
only on the already fixed choices. The function \(r_\kappa(K)\to0\)
can be chosen to be a fixed constant times

\[
 \frac{T_0N}{K}+\left(\frac{T_0N}{K}\right)^2+K^{-2}
       +(1+T_0N)E_Ke^{CT_0NE_K}.                       \tag{52}
\]

All constants in (51)--(52) were fixed by the geometry, \(\kappa\),
and the preliminary \(T_0,D,M\). They do not depend on the eventual
\(t_*\), on \(S\), or on \(\sigma,a,K\). In fact the estimates before
(51) also make sense for bounded \(z\); the new assertion is restricted
as shown so that (12) is used directly in its paid range.

Since \(b(t)\to0\) as \(t\downarrow0\), (51) is an absorbable
small-\(t\) error. It is not claimed to be \(o_K(1)\) at a fixed
positive \(t\). This distinction preserves the actual Fock correction
at the upper endpoint \(\sigma=t_*N\).

## 8. Transverse directions: a fixed illuminated real-phase Gram

We now make the earlier choice of \(\kappa\) precise without reference
to the forward constants. Put
\(g_0=\min(\epsilon/8,\rho_*/8)>0\).
Choose \(0<\kappa<1/8\) so small that

\[
\begin{split}
 (1+\epsilon)\sqrt{1-4\kappa^2}-1-(16/3)\delta&\ge4g_0,\\
 \rho_*-\rho^*(1-\sqrt{1-4\kappa^2})&\ge4g_0.
\end{split}                                                     \tag{53}
\]

Such a positive choice exists: at \(\kappa=0\) the first left-hand
side is at least \(\epsilon(1-1/7500)>\epsilon/2\), and the
second is \(\rho_*\), whereas \(4g_0\le\epsilon/2,\rho_*/2\).
Fix it once, and use this value in §§3--7.

Suppose \(|c|=|a\cdot d|\le2\kappa\). Then
\(q=|a\cdot e|\ge\sqrt{1-4\kappa^2}>0\). Choose
\(\nu_f\) by \(\nu_fs=q\) and let
\(b_f=a\cdot Y_+(\theta_{\nu_f})\). From (6),

\[
 b_f\ge(1+\epsilon)q-CE_K,\qquad
 h_{K,-}(a)\le1+(16/3)\delta+CE_K.                     \tag{54}
\]

For the entire negative outer wall, (14) yields height at most
\(h_{K,+}(a)-\rho_*\), while (14) applied at
\(\theta_{\nu_f}\) gives
\(h_{K,+}(a)-b_f\le\rho^*(1-q)\). By (53)--(54), at one
uniform threshold,

\[
 h_{K,-}(a)\le b_f-g_0,\qquad
 \sup_{a\cdot n\le0}a\cdot Y_+\le b_f-g_0,
 \qquad b_f\ge3/4.                                    \tag{55}
\]

These are inequalities for whole walls, not selected pieces.

Choose a fixed \(v_b>0\) so small that \(3v_b/2<1/4\) and

\[
 \rho^*\{2\kappa(3v_b/2)+(3v_b/2)^2/2\}\le g_0/4.
                                                               \tag{56}
\]

Choose a nonzero fixed smooth \(0\le\zeta_b\le1\), supported in
\((v_b/2,3v_b/2)\). On the favorable illuminated chart
\(\theta=\theta_{\nu_f}-\nu_fv\), its support has

\[
 d\cdot n=-\sin v\le-\mu_b<0,\quad
 a\cdot n=q\cos v-c\sin v\ge1/2,
 \quad a\cdot Y_+\ge b_f-g_0/4.                       \tag{57}
\]

Here \(\mu_b=\sin(v_b/2)\). The normal bound follows from
\(q\ge\sqrt{1-4\kappa^2}\), \(|c|\le2\kappa<1/4\), and
\(v<1/4\). For the height bound, direct differentiation gives

\[
 a\cdot[Y_+(v)-Y_+(0)]
       =-\int_0^v\rho_{K,+}(u)(c\cos u+q\sin u)du
       \ge-\rho^*(2\kappa v+v^2/2),
\]

so (56) applies even when \(c\) is negative.

Define the ACTUAL unweighted matrix

\[
 B_{K,\nu_f}=\int\zeta_b(v)W_+(v)W_+(v)^Tds_Y.
\]

By (11), with its original phase, its trace is

\[
 \operatorname{tr}B_{K,\nu_f}
   =4\int\zeta_b(v)\sin^2v\,\rho_{K,+}(v)dv+O(K^{-1})
   \ge T_b-O(K^{-1}),
\quad
 T_b=4\rho_*\sin^2(v_b/2)\int\zeta_b(v)dv>0.          \tag{58}
\]

The leading \(\chi\) is the same integral with a minus sign and
the factor \(e^{2iKd\cdot Y_+(v)}\). Its amplitude and first
derivative have fixed bounds. The exact phase derivative has magnitude
\(2K\rho_{K,+}\cos v\ge K\rho_*\), and its second derivative is
\(O(K)\). Integration by parts, with the compact cutoff, bounds
this leading \(\chi\) by \(C/K\). The actual GO error in (11)
also contributes \(O(K^{-1})\) to both encodings. After one threshold,

\[
 B_{K,\nu_f}\succeq b_T I_2,\qquad b_T=T_b/4>0.        \tag{59}
\]

There are only two cutoffs, for the two endpoint choices; their uniform
constants contain no dependence on \(\sigma\), \(a\), or a real phase
vector. In particular this Gram has constant size, not \(N^{-3}\).

Use (57), (59) for the positive outer contribution. Drop other positive
outer terms and favorable inner negative terms. Bound the ENTIRE inner
wall and the ENTIRE negative outer wall by (11) and (55). This gives

\[
 D_K(\sigma,a)\succeq e^{2\sigma(b_f-g_0/4)}
       [b_T/2-2M_0e^{-3\sigma g_0/2}]I_2,
       \qquad |c|\le2\kappa.                          \tag{60}
\]

All signs have now been accounted for. Since \(b_f-g_0/4>0\), choose
a fixed \(S_T\ge1\) so that the bracket is at least \(b_T/4\) for
\(\sigma\ge S_T\). Then, at the same uniform geometric/source
threshold,

\[
 D_K(\sigma,a)\succeq (b_T/4)\sigma^{-4}I_2,
             \quad \sigma\ge S_T,\quad |c|\le2\kappa. \tag{61}
\]

Only \(\sigma\ge1\) and the fact that the exponential in (60) is
at least one were used in the last weakening. No inequality comparing
a fixed exponential in \(\sigma\) with a shrinking \(N^{-3}\) was used.

## 9. Backward directions, including the stationary case a=-d

Suppose \(c\le-\kappa\). Fix

\[
 r_b=\min(g/4,\rho_*/16,\rho_*\kappa^2/128,1/8)>0.
                                                               \tag{62}
\]

Let \(n(\theta_a)=a\). Choose a fixed
\(0<v_B\le\min(\kappa/4,1/4,\sqrt{r_b/\rho^*})\), and a
nonzero smooth \(0\le\zeta_B\le1\) supported in \((-v_B,v_B)\).
Use the translated normal-angle cutoff
\(\zeta_a(\theta)=\zeta_B(\theta-\theta_a)\) in its local chart.
On its support, (14) and the choice of \(v_B\) give

\[
 a\cdot Y_+\ge h_{K,+}(a)-r_b,\quad a\cdot n\ge1/2,
 \quad d\cdot n\le-\kappa/2.                          \tag{63}
\]

For the last inequality use
\(|n-a|\le|\theta-\theta_a|\le v_B\le\kappa/4\).
The cutoff length has a fixed positive lower bound in arclength.
Consequently the actual GO formula (11) gives, for
\(B_a=\int\zeta_a W_+W_+^Tds_Y\),

\[
 \operatorname{tr}B_a\ge T_B-O_\kappa(K^{-1}),\qquad
 T_B=\kappa^2\rho_*\int\zeta_B(v)dv>0.                \tag{64}
\]

The leading complex square is

\[
 \int A_a(\ell)e^{2iKf_a(\ell)}d\ell,\qquad
 A_a=-4\zeta_a(d\cdot n)^2,\quad f_a=d\cdot Y_+,
\]

where \(\ell\) is rescaled arclength along the cap. Its amplitude
has uniformly bounded supremum and first-derivative \(L^1\) norm.
The exact phase satisfies

\[
 f_a''=-\rho_{K,+}^{-1}d\cdot n
                  \ge\kappa/(2\rho^*)>0.              \tag{65}
\]

This follows from \(Y_\ell=T\) and \(T_\ell=-n/\rho\).
It expressly permits \(f_a'=0\), including at \(a=-d\).

For completeness, put \(h_K=K^{-1/2}\). Since \(f_a'\) is strictly
increasing, the subset \(|f_a'|\le h_K\) has length at most
\(2h_K/ (\kappa/(2\rho^*))\); its integral is \(O(K^{-1/2})\).
On the at most two complementary intervals, integrate by parts with
\(1/(2iK f_a')\). The boundary and amplitude-derivative terms are
\(O((Kh_K)^{-1})\). The remaining term has the same bound because
monotonicity gives
\(\int f_a''/|f_a'|^2d\ell\le2/h_K\) on those intervals.
Thus the leading \(\chi\) is \(O(K^{-1/2})\), uniformly in \(a\).
The error from the actual current in (11) is \(O(K^{-1})\).
Equations (5), (64) now yield, at one uniform threshold,

\[
 B_a\succeq b_BI_2,\qquad b_B=T_B/4>0.                 \tag{66}
\]

The whole inner wall lies below \(h_{K,+}(a)-g\) by (13), and the
whole negative outer wall lies below \(h_{K,+}(a)-\rho_*\) by (14).
By (62) both heights are at most \(h_{K,+}(a)-4r_b\). Using (11),
(63), and (66) gives the complete signed bound

\[
 D_K(\sigma,a)\succeq e^{2\sigma(h_{K,+}(a)-r_b)}
             [b_B/2-2M_0e^{-6\sigma r_b}]I_2,
                 \qquad c\le-\kappa.                 \tag{67}
\]

Since \(h_{K,+}(a)\ge3/4\) and \(r_b\le1/8\), the exponential
is at least one. Choose a fixed \(S_B\ge1\) so that the bracket is
at least \(b_B/4\) for \(\sigma\ge S_B\). Then

\[
 D_K(\sigma,a)\succeq(b_B/4)\sigma^{-4}I_2,
              \quad \sigma\ge S_B,\quad c\le-\kappa.  \tag{68}
\]

The matrix Gram was established before extracting the least weight on
the cap. No cap or threshold was chosen separately for a real phase.

## 11. Constant order, finite overlaps, and proof of (69)

First fix the physical objects and the entire 459d sequence. Then fix
the uniform geometric bounds, \(g,g_0,\kappa\), and all cutoffs in
§§7--9. In particular (53) is imposed before the forward constants
are evaluated. Equations (22), (27) determine the positive fixed
model margin \(m_\kappa\).

Use the actual-source constants in §2. Fix \(\eta=1/2\) and the
preliminary \(T_0\) in §6, then \(D\), then \(M\). All constants
\(C_\kappa,\omega_\kappa,r_\kappa\) in (51) are now fixed.
Use (12) with \(Z=2\), keeping its fixed constants.

Let \(t_c(r_+)=\lambda r_+^{-2/3}>0\), with \(\lambda\) from §2.
Choose one fixed

\[
 0<t_*\le\min(T_0,t_{\rm bd},t_c(r_+)/2)
 \quad\text{such that}\quad C_\kappa b(t_*)\le m_\kappa/8.
                                                               \tag{70}
\]

This is possible because \(b(t)\to0\). It controls all smaller
positive \(t\), since
\(b'(t)=t^2[3\log(2+1/t)-1/(2t+1)+4t]>0\).
Next choose a fixed

\[
 S_*\ge\max(4,S_{\rm bd},S_T,S_B),\qquad
                    \omega_\kappa(S_*)\le m_\kappa/8. \tag{71}
\]

Finally choose \(K_*\) larger than the finitely many geometry, source,
cutoff and Gram thresholds already used, larger than \(K_{\rm bd}\),
and so large that for every selected \(K\ge K_*\),

\[
 r_\kappa(K)\le m_\kappa/8,\qquad t_*N\ge2S_* .        \tag{72}
\]

The assertions on all such \(K\), rather than a subsequence, follow
from the uniform estimates and the limits explicitly displayed in
(16), (35), (38), (46), (49), and (52).

For \(c\ge\kappa\) and \(|z|\ge1\), (27), (51), and (70)--(72)
give

\[
 D_K\succeq(m_\kappa-3m_\kappa/8)\mathcal R I_2
          \succeq(m_\kappa/2)\sigma^{-4}I_2.           \tag{73}
\]

For \(c\ge\kappa\), \(|z|\le2\), unit length implies
\(a=\sqrt{1-z^2/\sigma^2}d+(z/\sigma)e\); hence (12) applies.
Its overlap with (73) is the fixed interval \(1\le|z|\le2\).
The transverse and backward estimates (61) and (68) cover respectively
\(|c|\le2\kappa\) and \(c\le-\kappa\). These sectors have the
fixed overlaps \(\kappa\le c\le2\kappa\) and
\(-2\kappa\le c\le-\kappa\), and together cover all of \(S^1\).
Set

\[
 c_* =\min(m_\kappa/2,c_{\rm bd},b_T/4,b_B/4)>0.        \tag{74}
\]

Equations (12), (61), (68), and (73) prove (69) as the complete
independently adopted argument. All four estimates are matrix inequalities with uniform
constants, so the conclusion includes phase and direction sequences
depending arbitrarily on \(K\).

The requested finite overlaps with the existing weight ranges are also
fixed before the final threshold. Apply **fact_id e0460bad3d8c889a (C)**
once at the single finite upper weight \(2S_*\). Its positivity
overlaps (69) on \([S_*,2S_*]\). Apply **fact_id 842659e279146cc0** once
to the fixed compact interval \([t_*/2,t_*]\subset(0,t_c(r_+))\).
Its all-angle positivity overlaps (69) on
\([t_*N/2,t_*N]\), which lies above \(S_*\) by (72).
Increase \(K_*\) to the maximum of these TWO additional thresholds
and the earlier finite maximum. This changes none of the previously
fixed constants or roots. It uses neither a varying compact interval
nor an exchange of \(\forall S\,\exists K_S\) with a uniform quantifier.

## 12. Dependency, completeness, and evidence audit

The direct input graph for (69) is:

- **459d8bd60c5aab79:** once-chosen balanced physical sequence, finite jets,
  laboratory normals, and exact glancing positions.
- **e0460bad3d8c889a:** the exact complete signed-model tensor identity (7)
  and its fixed small-\(\delta\) margin. Its compact conclusion is used
  once more only for the explicit finite overlap.
- **0cd40f0fda527b7d:** (12) at the single fixed choice \(Z=2\), plus
  the accepted current estimates (8)--(9) in its proof §§4--5.
- **4a6b18fc73ef4082:** the same actual high-order source normalization,
  fixed-order remainder and low-order GO bound, at their precise §2 scope.
- **16c7be934476f547 (A):** full actual shadow upper norm at the ONE fixed
  value \(\eta=1/2\), including both paths.
- **51d952a7eaff5c6e (2), proof §1:** complete unweighted current norm and
  fixed illuminated GO formula with the original physical phase.
- **842659e279146cc0:** used only at the already fixed compact interval
  \([t_*/2,t_*]\) for the final overlap, never with constants sent to zero.

The following are NEW internal parts of this candidate, rather than
preexisting accepted conclusions: the weighted comparison (22)--(27);
the entire-illumination and entire-shadow estimates (33), (41);
the growing-angle original-phase and root transfer (47)--(51);
the fixed transverse illuminated Gram and complete signed comparison
(55)--(61); and the final finite uniform assembly. The backward argument
is written in full at its new \(\sigma\)-uniform scope, including its
stationary phase, rather than inferred from a fixed-positive-\(t\) result.

The helper note `literature/notes/low_airy_all_angle_feasibility.md` was
read in full and used as advice for the decomposition. Its proposed
(G), (R), and fixed-cap mechanisms have all been proved internally above;
the note is not a mathematical predecessor. The endpoint upper/inverse
fact 209e370a8eed8fc1 is not needed. No new literature result, numerical
calculation, source lower bound, or general varying-shape theorem is used.

Every error estimate used a positive measure before restoring the signed
matrix. Both encodings in (50) are controlled. The original physical
phases occur explicitly in (36), (42), (58), and §9, and have never been
replaced by reference phases. The source truncation has fixed order,
chosen after its fixed logarithmic width; its squared remainder and
cross terms are separately paid in (38)--(40). Entire negative outer and
inner-wall costs are paid in (60) and (67), not discarded as small pieces.

The two previously invalid extrapolations are avoided for stated reasons.
The illuminated \(D\log K/N\) cutoff would omit most mass when
\(\sigma\) is fixed; (29) integrates the whole illuminated arc at scale
\(1/\sigma\). A shrinking \(N^{-3}\) transverse Gram would not beat
a fixed-\(\sigma\) negative term; (59) instead has a fixed positive
eigenvalue. Neither repair changes the physical sequence.

This is one bounded auxiliary pressure result. Even if accepted later,
it would not prove the original arbitrary smooth connected-obstacle
single-plane-wave uniqueness theorem. It asserts no equality of complete
far fields, no all-weight conclusion for a single actual member, and no
critical or supercritical continuation. Those scopes remain separate.

**Current evidence status:** all accepted inputs above are native facts;
the complete new theorem remains an UNVERIFIED proof attempt after this
independent whole-manuscript adoption. No verifier turn was used or requested
in this assignment. A later native gate requires a separate assignment from
main and must retain this one whole theorem. The present bounded task ends
after the complete proof, independent audit, shared finding and report.
The original general uniqueness target remains unproved.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json.
codex
I’ll use the required proof-verification skills to check the argument in order, compare its cited inputs with the fact graph, and write the verdict to the specified JSON file.
exec
/bin/bash -lc "pwd; rg --files -g 'AGENTS.md' -g 'SKILL.md' .agents /home/ddd/src/Pharos/agents/skills/verify /home/ddd/src/Pharos/runtime/projects/sff2d-connected 2>/dev/null" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/history-preservation-20261021/archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat ../fact_graph/facts/459d8bd60c5aab79.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 459d8bd60c5aab79
problem_id: sff2d-connected
author: max3
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
---

## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)

### B. The exact external current input and its scope

Only two fixed planar bodies are used. For a fixed smooth strictly
convex body B with everywhere positive curvature, let (q_B(κ,α,x))
be the actual outgoing Dirichlet total-field normal derivative for
the coefficient-one plane wave (e^{i\kappa\alpha\cdot x}), and put

    V_B(κ,α,x)=κ^(-1) exp(-iκα·x) q_B(κ,α,x).

The source result used is Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1 (2.12), in its incidence-direction-explicit form; the
published source is *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*,
Numer. Math. 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
Theorem 2.1 and Corollary 2.1. Its global planar extension and illuminated
normalization are read in Domínguez--Graham--Smyshlyaev, *A hybrid
numerical-asymptotic boundary integral method for high-frequency acoustic
scattering*, Numer. Math. 106 (2007), 471--510, DOI
10.1007/s00211-007-0071-4, Theorem 5.1, Corollary 5.3, and the full proof
on pp.493--498, in particular (5.13)--(5.15).

The complete portion used, in the preceding normalization, is the following
conservative form of the planar expansion. For nonnegative integers P,Q,m,
and κ>=1,

    V_B = Σ_(p=0)^P Σ_(q=0)^Q
        κ^(-1/3-2p/3-q) b_pq(α,x) Ψ^(p)(κ^(1/3)Z(α,x))
        + R_PQ,
    |∂_s^m R_PQ| <= C_PQm (1+κ)^[-μ_PQ+m/3],
    μ_PQ=min{2(P+1)/3,Q+1}.                              (11)

Here s is arclength on the fixed B. Constants are uniform in α and x;
the coefficients are smooth on this compact parameter set. This is the
normalized remainder in DGS07 Corollary 5.3 (5.7)--(5.8). ER06 Theorem
2.1 retains α explicitly in b_pq, Z and the current remainder, with
constants independent of α. Its stronger printed remainder is not needed
here. ER09 Theorem 2.1, Corollary 2.1 and Remark 2.1 give a published
symbol formulation consistent with the weaker bound (11).

The planar global extension in DGS07 is a matching construction, not
an extra shape theorem. On the illuminated overlap it imposes (5.15),
beginning with d_0=a_0 b_00 Z and d_0=2iα·ν, and then uses smooth
cutoffs. On a fixed body the overlaps can be chosen in normal angle
relative to α. They stay a fixed distance from glancing, so Z stays
bounded away from zero there; compactness of α in S^1 bounds the
smooth coefficients and the divisions in that matching construction.
In deep shadow any smooth continuation of the coefficients is allowed,
since the exact current and the Airy terms have arbitrary algebraic
decay on compact shadow subsets. These are the incidence-uniform
fixed-body estimates stated by ER06, read with the published planar
extension and the positive-curvature assumption of ER09.

The function Z has simple
zeros at the two glancing points, is positive on α·ν<0 and negative
on α·ν>0. The entire function Ψ has a differentiable asymptotic
expansion (a_0 z+a_1z^{-2}+a_2z^{-5}+\cdots) at positive infinity,
with (a_0\ne0), and decays faster than any power with its derivatives
at negative infinity. The exact leading illuminated coefficient is
2iα·ν. Thus (a_0b_{00}Z=2i\alpha\cdot\nu) on the illuminated
side. On fixed compact illuminated subsets the expansion is a classical
inverse-κ expansion with all fixed arclength derivatives, starting with
2iα·ν. On fixed compact shadow subsets it is smaller than every
power of κ, again with all fixed arclength derivatives.

The preprint discusses a simple integral equation away from its interior
resonances. That is not a physical hypothesis here: ER09 pp.277--278
defines the actual exterior field and provides the combined-field
equation (2.6); the asymptotic source comes from the exterior Dirichlet
construction. The outward normal, incident coefficient and dimension
therefore agree with those in the statement for every positive κ.

No assertion of uniformity over changing shapes is imported. Rotations
and scales are reduced exactly to α and κ on B_+ or B_-.
No exponentially relative shadow remainder, source-distance limit or
shape derivative of a remainder is used.

### C. Integrated force error is smaller than the uniform current error

Let (V_0=2i\min(\alpha\cdot\nu,0)), and let (r(x)) be arclength
distance to the nearer glancing point on the fixed body. The simple
zeros of Z and its smooth dependence on α imply, in fixed glancing
charts, (|Z|\asymp r) uniformly in α. Off these charts both distances
are bounded below. The positive-end expansion of Ψ and its negative
decay give, for real z,

    |Ψ(z)-a_0 max(z,0)| <= C(1+|z|)^(-2).

Take P=1,Q=0 in the already normalized formula (11). It reads

    V_B=κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
         +κ^(-1)b_10 Ψ'(κ^(1/3)Z)+R_10,
    |∂_s^m R_10|<=C_m κ^(-1+m/3).

The p=1 term is O(κ^(-1)) because Ψ' is bounded on the real axis;
the retained remainder is also O(κ^(-1)). No O(κ^(-4/3)) remainder
is needed. Subtracting the leading illuminated term a_0b_00 Z and
using the displayed bound on Ψ gives

    |V_B-V_0| <= C[κ^(-1)
          + κ^(-1/3)(1+κ^(1/3)r)^(-2)].                 (12)

This also follows from DGS07 by retaining its p=1 term; it does not
mistake that paper's coarser P=Q=0 remainder for an O(κ^(-1)) bound.

On either side of glancing (|V_0|\le Cr). With (R=V_B-V_0),

    ||V_B|^2-|V_0|^2| <= 2|V_0||R|+|R|^2.

The κ^(-1) contribution integrates to O(κ^(-1)). The only logarithmic
term is bounded by a constant times

    κ^(-1/3) ∫_0^c r(1+κ^(1/3)r)^(-2) dr
      =κ^(-1) ∫_0^(cκ^(1/3)) u(1+u)^(-2) du
      <= C log(2+κ)/κ.

The square term integrates to O(κ^(-1)), since

    κ^(-2/3) ∫_0^c(1+κ^(1/3)r)^(-4)dr <= Cκ^(-1).

It follows that

    ∫_(∂B) ||V_B|^2-4 min(α·ν,0)^2| ds
       <= C log(2+κ)/κ.                                (13)

In particular multiplication by either bounded component of ν preserves
this error. These are trace-pressure errors; they contain no discarded
real-phase oscillatory term, because tr(QQ^T)=|q|^2 exactly.

### D. Complex backscatter, including its phase and remainder

The same expansion gives

    ||V_B||_∞+||∂_s V_B||_∞ <= C,
    ||∂_s^2 V_B||_∞ <= Cκ^(1/3).                      (14)

For example twice differentiating κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
gives terms bounded by C, C, and Cκ^(1/3), using
|Ψ(z)|<=C(1+|z|), |Ψ'(z)|<=C and |Ψ''(z)|<=C.
The p=1 term and R_10 have smaller second-derivative bounds. The
zero and first derivatives are bounded by C. Smooth bounded changes
between arclength and normal angle preserve these estimates.

Let F_B(v;α,κ) denote the far field at observation direction v for the
actual total field on B at frequency κ and incident direction α.
The outgoing kernel is Φ_κ(y,x)=(i/4)H_0^(1)(κ|y-x|).
Its large-|y| expansion is

    Φ_κ(rv,x)=c_κ r^(-1/2) exp(iκr) exp(-iκv·x)+O(r^(-3/2)).

Green's formula for the exterior total field, with zero boundary trace
and the material-to-fluid normal, gives the scattered field
minus the single-layer potential of q_B. Thus the exact
two-dimensional far-field representation, in the convention
(F=\lim_{r\to\infty}\sqrt r e^{-i\kappa r}s(r\theta)), is

    F_B(-α;α,κ)
      =-c_κ κ ∫_(∂B) exp(2iκα·x)V_B ds,
    c_κ=exp(iπ/4)/sqrt(8πκ).                       (15)

There are precisely two stationary points of α·x on a positive-curvature
convex wall. Choose smooth cutoffs about the front and back with fixed
normal-angle widths, uniformly in α. The back is in fixed deep shadow,
so its integral is O(κ^(-N)) for arbitrary N. At the front (x_f),
the phase has second arclength derivative 1/ρ_f>0, and the illuminated
expansion gives

    ∫_front exp(2iκα·x)V_B ds
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.
Its second u derivative is O(K^(1/3)). The other factors have uniformly
bounded C^1 norms for (0\le t_0\le T, |a|=1). One integration by
parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
Thus γ_(j,±)=m_(j,±)/2 is the limit in (8).

The entire Ψ is not identically zero because its positive-end leading
coefficient a_0 is nonzero. Since b and z are nonzero, A_(j,±) cannot
vanish on an interval. A nonnegative smooth nonzero χ is positive on
some interval, so the integral (24) is strictly positive. The exponential
weight is uniformly bounded above and below on the fixed support for
the compact (t_0,a) parameter set. It follows that m has a positive
minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
the uniform smallest-eigenvalue lower bound in (8), completing the proof.

## intuition
The fourth control is the common physical size, so one joint Brouwer map can match the full complex backscatter and both real force components without translating either wall. The integrated Airy error is O(log K/K); the resulting rotations and scale preserve glancing locations strongly enough that the actual complex currents remain stable and their rapidly oscillating local real-phase Gram becomes scalar.

exec
/bin/bash -lc 'cat ../fact_graph/facts/e0460bad3d8c889a.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: e0460bad3d8c889a
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0535d8ff0f63926f]
glossary_introduces: {}
external_refs: []
---

## statement
Fix k>0 and a unit vector d in R^2, and let e be its counterclockwise
quarter-turn. Set epsilon=1/1000. For real theta write

    C=cos(theta), Y=sin(theta),
    n(theta)=-C d+Y e, t(theta)=Y d+C e,
    h(theta)=1+(89/24)C^4-(81/40)C^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},
    I=[-pi/2,pi/2].

Here a prime denotes theta differentiation. Fix
0<delta<min(1/192,3epsilon/32), and let B_j be the bounded interiors of
these support curves. Choose once any sequence provided by
fact_id 459d8bd60c5aab79, at these fixed k,d,epsilon,delta. In its notation,
K=K_m>0 for integers m>=m_0, L=K/k, E_K=log(2+K)/K, and
C_*>0,m_0 are fixed constants. The root sequence satisfies
|K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)),
so K_m tends to infinity. The actual obstacles are

    A_+=Ls_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K| <= C_* E_K.

The rotation R_omega is counterclockwise. The selected sequence, including
all its roots and its value of delta, is fixed before every S below.
It has strict nesting and exact zero-weight matrix balance by that fact.

Let U_j=exp(ik d.x)+s_j be the independently solved sound-soft total
field in the complete exterior G_j=R^2\closure(A_j), satisfying
(Delta+k^2)U_j=0 there, with zero trace on the whole boundary and
s_j satisfying the outgoing two-dimensional Sommerfeld condition. The normal nu_j points from the obstacle
into its exterior. Define

    q_j=partial_(nu_j) U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
                   exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    D_K(sigma,a)=Pi_+(sigma,a)-Pi_-(sigma,a),
    J_j(sigma,a)=integral_I
                   exp(2sigma a.X_j)(a.n) C^2 rho_j dtheta,
    DeltaJ=J_+-J_-.

Here a is a unit vector, sigma,tau>=0, ds is positive arclength,
and matrix inequalities are inequalities of real quadratic forms.
The real identity matrix is I_2; ||.|| denotes its operator norm.
Define the continuous scalar function

    M_delta(sigma,a)=2 DeltaJ(sigma,a)/sigma, sigma>0,
    M_delta(0,a)=2 partial_sigma DeltaJ(0,a).

The following conclusions form one compact-weight diagnosis of this
fixed parameterized family.

1. For every finite S>0,

    sup_(0<=sigma<=S, |a|=1)
       ||D_K(sigma,a)/sigma-M_delta(sigma,a)I_2|| -> 0.       (A)

   At sigma=0 the quotient D_K(sigma,a)/sigma means
   partial_sigma D_K(0,a), its continuous extension. In particular,
   there exist c_S>0 and a threshold such that every sufficiently large
   selected K satisfies
   P_+(sigma/L,a)-P_-(sigma/L,a)>=c_S k^2 L sigma I_2
   simultaneously for 0<sigma<=S and every unit a, if and only if

    min_([0,S] x S^1) M_delta > 0.                          (B)

2. If the already fixed delta satisfies

    0<delta<=epsilon/40000,

   then (B) holds for every finite S. One may take

    c_S=(21 pi epsilon/25600) exp(-4S)                       (C)

   in the actual estimate

    P_+(sigma/L,a)-P_-(sigma/L,a)
          >=c_S k^2 L sigma I_2,
    0<sigma<=S, |a|=1,

   for all sufficiently large selected K. The choice of delta and of
   the sequence does not depend on S. The bound on delta is sufficient;
   it is not claimed to be sharp.

3. At the allowed fixed value delta=9/100000, put

    sigma_0=sqrt(226), a_0=(15d-e)/sqrt(226).

   The complete signed model satisfies the strict enclosure

    -574/10^9 < sigma_0 DeltaJ(sigma_0,a_0) < -572/10^9.      (D)

   Consequently, for every already chosen 459d sequence at this delta,
   and all sufficiently large selected K,

    P_+(sigma_0/L,a_0)-P_-(sigma_0/L,a_0)
               <=-(1/20000000) k^2 L I_2.                  (E)

   Thus the requested compact-weight assertion fails for S=16 for
   this allowed member of the same family, despite all four exact real
   zero-weight rows. This refutes an assertion covering every delta
   permitted by 459d; it does not refute the small-delta conclusion 2.

No sign classification is asserted for all the delta values between the
explicit sufficient range in 2 and the witness in 3. No assertion about
a single actual member at all positive weights, or the original
single-plane-wave uniqueness problem, follows from this result.

## proof
The direct predecessors are fact_id 459d8bd60c5aab79 and fact_id
0535d8ff0f63926f, including the fixed-body source estimates established
inside their accepted proofs. Fact_id 459d8bd60c5aab79 supplies the exact
sequence, its zero rows, its similarity bounds, and the uniform
demodulated-current estimates in its Sections B--C. Section 4 of
fact_id 0535d8ff0f63926f establishes compact-weight C1 transfer for fixed
reference bodies and compact similarities; its S-dependent choice of
bodies is not imported. The complete transfer is supplied again below
for the present fixed sequence. All new model, tensor and certificate
calculations are internal to this proof; no unverified finding is used
as a predecessor and no new external result is imported.

### 1. The complete actual current gives uniform C1 convergence

In laboratory normal angle put

    Y_(K,+)(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_(K,-)(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)=s_K rho_+(theta+phi_K),
    rho_(K,-)=rho_-(theta+psi_K).

Then Y_(K,j)'=rho_(K,j)t and the physical normal at LY_(K,j) is n.
The finite-jet convergence in native 459d gives Y_(K,j)->X_j and
rho_(K,j)->rho_j, uniformly with every fixed number of derivatives.

Define the actual demodulated envelope by

    q_j(LY_(K,j)(theta))/k
       =exp(iK d.Y_(K,j)(theta)) V_(K,j)(theta).             (1)

This is an identity in the original coefficient-one physical phase;
neither field is independently rephased. The fixed-body result in the
accepted proof of native 459d, Sections B--C, and exact similarity
covariance give

    V_(K,j)=V_0+O(K^(-1/3)),
    V_0(theta)=2i min(d.n(theta),0)=-2i C 1_I(theta),
    ||V_(K,j)||_infinity <=C,                               (2)

uniformly on the complete boundary for both bodies. On the fixed
reference bodies the relevant frequencies are K and s_K K and the
incident directions are the corresponding inverse rotations of d;
these lie in the compact parameter sets of the native estimates.
Thus (2) does not assume arbitrary shape-uniform high-frequency theory.
In particular it retains both glancing regions and the entire shadow.

For a real symmetric matrix B put

    chi(B)=B_11-B_22+2i B_12.

For Q(w)=(Re w,Im w)^T one has
tr(Q(w)Q(w)^T)=|w|^2 and chi(Q(w)Q(w)^T)=w^2. Therefore the exact trace
and anisotropy of Pi_j are

    tr Pi_j = integral exp(2sigma a.Y_(K,j))(a.n)
                         |V_(K,j)|^2 rho_(K,j) dtheta,
    chi(Pi_j) = integral exp(2sigma a.Y_(K,j))(a.n)
         exp(2iK d.Y_(K,j)) V_(K,j)^2 rho_(K,j) dtheta.     (3)

Both integrals are over the complete normal-angle circle. A sigma
derivative multiplies each integrand by 2a.Y_(K,j). On [0,S] x S^1
this factor, all weights, and their first theta derivatives are
uniformly bounded. Equation (2) gives O_S(K^(-1/3)) errors, also after
one sigma derivative, when |V_(K,j)|^2 is replaced by 4C^2 1_I and
V_(K,j)^2 by -4C^2 1_I. The estimate is absolute over the complete
wall and uses the signed a.n without changing its sign or removing it.

The resulting trace is 4J_(K,j), where J_(K,j) uses Y_(K,j),rho_(K,j)
instead of X_j,rho_j. It tends to 4J_j in C1 with respect to sigma,
uniformly in a, by the stated geometric convergence.

The remaining anisotropy is an oscillatory integral over I. Its phase
is 2K d.Y_(K,j), whose theta derivative is

    2K rho_(K,j) sin(theta).

The radii have fixed positive lower bounds. Remove a smooth interval
of width O(eta) around theta=0. The removed integral is O_S(eta),
including one sigma derivative. On its complement the phase derivative
has magnitude at least c_eta K. Integration by parts bounds the
remaining integral by C_(eta,S)/K. The amplitude and its first theta
derivative are uniformly bounded for fixed eta; the factor C^2 makes
the endpoint terms at +/-pi/2 vanish. Thus first K->infinity and then
eta->0 give uniform convergence to zero. The same proof applies to
the sigma derivative because its additional factor has bounded first
theta derivative. There is no shadow stationary-point term: the
replacement error on the shadow was already included in (2)--(3),
and the replaced leading amplitude is zero there.

The trace and chi determine a real symmetric matrix through

    B=(1/2) [[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]].

We have proved, uniformly on [0,S] x S^1,

    Pi_j ->2J_j I_2,
    partial_sigma Pi_j ->2 partial_sigma J_j I_2.          (4)

This proves actual two-phase control, not merely trace convergence.

For completeness the model zero row vanishes exactly. Differentiation
of the supports gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta).

The integrals of C^3,C^5,C^7,C^9 over I are respectively
4/3,16/15,32/35,256/315. They give integral_I C^3 f_h=0;
integral_I Y C^2 f_h=0 by parity. The longitudinal integral for f_p
vanishes by parity; its transverse integral is

    5(8/15)-28(16/105)-63(-8/315)=0.

Consequently DeltaJ(0,a)=0 for every a. The actual identity
D_K(0,a)=0 is the exact four-row balance in native 459d. Subtract
these two zero rows and use the fundamental theorem of calculus:

    D_K(sigma,a)/sigma - M_delta(sigma,a) I_2
      = integral_0^1 [partial_sigma D_K(u sigma,a)
                  -2 partial_sigma DeltaJ(u sigma,a)I_2] du.   (5)

The uniform convergence of the derivatives in (4) proves (A), including
sigma=0. If the minimum in (B) is positive, use half of it for c_S
once the error in (A) is smaller than that half. Conversely, a fixed
positive c_S in the actual inequalities passes to the limit in (A),
and continuity at zero gives M_delta>=c_S on the compact set. This
proves (B). A pointwise o(1) estimate at positive sigma alone would
not prove (5).

### 2. A fixed sufficiently small delta pays all compact intervals

The following calculation is internal to this proof. For a smooth support
deformation v with integral_I C^2 n(v+v'')dtheta=0, define

    f_v=v+v'',
    A_v(theta)=integral_(-pi/2)^theta C(u)^2 n(u) f_v(u) du,
    V_v=v n+v' t,
    T_v=C^2 sym(n V_v^T)-sym(A_v t^T),
    sym(B)=(B+B^T)/2.

The zero force variation means A_v vanishes at both endpoints. In the
moving orthonormal basis (n,t) the entries are

    (T_v)_nn=C^2 v,
    (T_v)_nt=(C^2 v'-A_v.n)/2,
    (T_v)_tt=-A_v.t.                                      (6)

For h the explicit primitives, with x,y denoting d,e components, are

    (A_h)_x=Y C^4(1-C^2)(63C^2+2)/8,
    (A_h)_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Differentiating using C'=-Y,Y'=C gives A_h'=C^2 n f_h, and the
endpoint values are zero. Substitution into (6) gives

    (T_h)_nn=C^2 h,
    (T_h)_nt=Y C^3(189C^4-341C^2+20)/120,
    (T_h)_tt=C^4(10+183C^2-135C^4)/120.                    (7)

Let D=diag(C,C^2) in this basis for theta in the interior of I.
The normalized matrix B_h=D^(-1)T_hD^(-1) extends continuously to
both endpoints. Its determinant is Q(C^2)/14400, where

    Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5
        =sum_(j=0)^5 binomial(5,j)b_j u^j(1-u)^(5-j),
    (b_0,...,b_5)=(800,8000,2769/10,108051/10,94632/5,18676).

The last equality is a polynomial identity obtained by expanding the
six displayed terms. All its coefficients in the Bernstein basis are
positive and that basis sums to one. Thus det B_h>=2769/144000.
Its first diagonal entry h is at least one, so B_h is positive definite.
Its trace is at most

    (1+89/24)+(10+183)/120=379/60<7.

For its two positive eigenvalues, the smaller is the determinant divided
by the larger; the larger is at most the trace. Consequently

    B_h >=(1/400)I_2.                                    (8)

For p, use p=(32/15)Y C^3(27C^2-20) and u=C^2. Exact primitives are

    (A_p)_x=-(32/5)C^5(8-40u+35u^2),
    (A_p)_y=-32Y^3 C^4(7u-2).

They vanish at both endpoints and differentiate to C^2 n f_p.
Define B_p=D^(-1)T_pD^(-1) on the interior of I, continuously extended
to the endpoints. Equation (6) gives its complete matrix:

    (B_p)_nn=p,
    (B_p)_nt=(32/15)C(21u^2-37u+15),
    (B_p)_tt=(32/5)Y C(5u-2).                             (9)

Here |p|<=16/3. The quadratic 21u^2-37u+15 has minimum -109/84
at u=37/42 and maximum 15 on [0,1], so its absolute value is at
most 15. Also |YC|<=1/2 and |5u-2|<=3. Thus the absolute row sums
of B_p are bounded by 16/3+32 and 48/5+32, both smaller than 42.
Symmetry implies ||B_p||<=42.

For v=epsilon h-delta p, linearity of (6), (8), and (9) shows that
when delta<=epsilon/40000,

    D^(-1)T_vD^(-1)
       >=(epsilon/400-42delta)I_2
       >=(epsilon/800)I_2.                               (10)

Interpolate supports by H_r=H_-+r v, 0<=r<=1, and set
X_r=H_r n+H_r't, rho_r=H_r+H_r''. The crude bounds
|f_h|<=931/4 and |f_p|<=96 give rho_r>=3/4. The bounds
|h|<5, |h'|<27, |p|<6, |p'|<22, together with the allowed
epsilon,delta, give |X_r|<2. These inequalities hold by convex
combination for the whole interpolation.

Define J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.
Differentiate J_r with respect to r. The derivative of its radius
contribution is (a.n)C^2 f_v=a.A_v'. Integrating that contribution
by parts has zero endpoint terms, and X_r'=rho_r t. The complete
identity is

    DeltaJ(sigma,a)/sigma
       =2 integral_0^1 integral_I
          exp(2sigma a.X_r)rho_r a^T T_v a dtheta dr.       (11)

It extends to sigma=0 through its right side. No positive or negative
signed-pressure term has been dropped. Direct expansion and parity give

    integral_I [C^2(a.n)^2+C^4(a.t)^2] dtheta
       =(7pi/16)|a|^2.                                   (12)

Indeed the d coefficient is 2 integral C^4-integral C^6,
the e coefficient is integral C^2-integral C^4+integral C^6,
and the cross term is odd. The three even integrals are
pi/2,3pi/8,5pi/16. Using (10)--(12), rho_r>=3/4 and
exp(2sigma a.X_r)>=exp(-4S), gives

    DeltaJ(sigma,a)/sigma
       >=(21pi epsilon/25600) exp(-4S),
       0<=sigma<=S, |a|=1.                               (13)

Apply (A) with an error smaller than half of the lower bound on
M_delta=2DeltaJ/sigma. The resulting actual inequality has exactly
the c_S in (C). This proves conclusion 2 on the same selected sequence.

### 3. A negative complete signed model inside the stated delta range

Now fix delta=9/100000. This is strictly between zero and
3epsilon/32=3/32000 and is smaller than 1/192. We do not move it
as S or K changes. Put b=15d-e=sigma_0 a_0. Then

    sigma_0 DeltaJ(sigma_0,a_0)
       =integral_I (b.n)C^2
          [exp(2b.X_+)rho_+-exp(2b.X_-)rho_-] dtheta.      (14)

This is the full signed integral, including both illumination endpoints.
The factor b.n=-15C-Y changes sign on the illuminated arc. Keeping
that change of sign is essential to the witness.

The following is an exact rational-arithmetic enclosure of (14) with
an analytic error bound, rather than numerical sampling. It is stated
in enough detail to check the finite calculation without a scattering
solver, a numerical derivative, or a quadrature library.

Use z=tan(theta/2), so -1<=z<=1 and

    C(z)=(1-z^2)/(1+z^2), Y(z)=2z/(1+z^2),
    dtheta=2 dz/(1+z^2).

Use the following rational polynomials, with u=C^2:

    h=1+(89/24)u^2-(81/40)u^3,
    h'=-Y[(89/6)C^3-(243/20)C^5],
    p=(32/15)YC^3(27u-20),
    p'=(32/15)u(162u^2-215u+60),
    f_h=1+(89/2)u-(931/8)u^2+(567/8)u^3,
    f_p=-32YC(8-56u+63u^2).

Set H_+=1+h/1000, H_-=1+9p/100000 and use the corresponding
H_j', rho_+=1+f_h/1000, rho_-=1+9f_p/100000. In d,e coordinates set

    x_j=-H_j C+H_j'Y, y_j=H_jY+H_j'C,
    calQ_j(z)=2(15x_j-y_j),
    calA_j(z)=(-15C-Y) C^2 rho_j 2/(1+z^2),
    calF_j(z)=calA_j(z) exp(calQ_j(z)).                    (15)

These are auxiliary scalar functions for the integral certificate;
calQ_j is an exponent, not a physical boundary current.
Then (14)=integral_(-1)^1(calF_+-calF_-) dz.

#### Analytic truncation bound

For every real m in [-1,1], consider |z-m|<=1/32. Writing w=z-m,

    |1+z^2| >=(1+m^2)(1-1/32-1/1024)
               =(991/1024)(1+m^2).

The derivatives with respect to z are dC/dz=-4z/(1+z^2)^2 and
dY/dz=2(1-z^2)/(1+z^2)^2; their absolute values are below 5 on the disk.
Consequently |C|,|Y|<=37/32<6/5 there. Substitution into the
six polynomials in (15) gives

    |h|<15, |h'|<68, |p|<261, |p'|<2168,
    |f_h|<519, |f_p|<10105.                              (16)

These bounds use the triangle inequality term by term; for example
|p'| is at most
(32/15)(36/25)[162(36/25)^2+215(36/25)+60]<2168.

At real m, -30C(m)-2Y(m)<=2. Its real part on the disk is at most
2+(30+2)5/32=7. The outer support correction changes this exponent
by less than (192/5)(15+68)/1000<4. The inner correction changes
it by less than (192/5)(9/100000)(261+2168)<9. Thus

    Re calQ_j(z)<16.

Both radii in (15) have modulus less than 2 by (16), and

    |calA_j| <=(96/5)(36/25)2(2048/991)<128.

It follows from exp(1)<3 that each calF_j is analytic on this disk and

    |calF_j|<128*3^16<2^34.                               (17)

Divide [-1,1] into 256 equal cells. Their midpoints are
m_l=(2l+1-256)/256, 0<=l<256, and their half-width is h_0=1/256.
Let T_(j,l) be the Taylor polynomial of calF_j at m_l of degree 24.
By Cauchy's coefficient estimate, (17), and h_0/(1/32)=1/8,

    |calF_j(z)-T_(j,l)(z)|
       <=2^34 (1/8)^25/(1-1/8)

on that real cell. Integrating over all cells and both signs gives

    | integral_(-1)^1(calF_+-calF_-)
        -sum_l integral_cell(T_(+,l)-T_(-,l)) |
       <=(32/7)2^(-41)<2^(-38)<1/10^11.                  (18)

#### A written endpoint-residual certificate for the evaluated integral

The evaluated integral is now certified by finite polynomial identities
and rational inequalities written below and in Appendix B. The old
program's returned endpoint integers are not premises of this argument.

Continue to use the functions calA_j,calQ_j in (15), and put D(z)=1+z^2.
In this subsection and Appendix B, primes on functions of z mean z
differentiation; h' and p' in (15) keep their theta-derivative meanings.
Here D is a scalar polynomial, distinct from the earlier normalization
matrix. Appendix B lists integer polynomials qpoly_j and apoly_j, with

    calQ_j=qpoly_j/(beta_j D^7),
    calA_j=apoly_j/(alpha_j D^10),
    (beta_+,alpha_+)=(2000,1000),
    (beta_-,alpha_-)=(15625,3125).

Multiplying (15) by these denominators gives the four listed polynomials;
they have degrees 14 and 18. They preserve the full signed amplitude.

Define T_0(z)=1,T_1(z)=z and
T_(n+1)(z)=2zT_n(z)-T_(n-1)(z). Thus T_n(cos t)=cos(nt), and
|T_n(z)|<=1 on [-1,1]. Let r_(j,n), 0<=n<=160, be exactly the integers
in the first table of Appendix B, and define the rational polynomials

    R_j(z)=10^(-30) sum_(n=0)^160 r_(j,n)T_n(z).

No approximate-solution or fitted-value assertion is needed: these
displayed coefficients define R_j exactly. Put

    S_j=apoly_j/alpha_j-D^10 R_j'
          -D^2(D qpoly_j'-14z qpoly_j)R_j/beta_j.

The second coefficient table in Appendix B gives the complete identity

    S_j=Lambda_j^(-1) sum_(n=0)^179 s_(j,n)T_n,           (21)
    Lambda_+=65536000000000000000000000000000000000,
    Lambda_-=1638400000000000000000000000000000000000.

Here is an explicit coefficient rule for checking all of (21), without
running a program or recovering any hidden fitted coefficient. If
P=sum p_n T_n, define [P]_n=p_n, with coefficients outside the degree
range equal to zero. Use the exact identities

    z^m=2^(-m) sum_(l=0)^m binomial(m,l)T_(|m-2l|),
    T_r T_s=(T_(r+s)+T_(|r-s|))/2,
    [T_m']_t =
       2m, if 1<=t<m and m-t is odd;
       m,  if t=0 and m is odd;
       0,  otherwise.

The first identity follows by expanding
((exp(it)+exp(-it))/2)^m and setting z=cos t; both sides are
polynomials and therefore agree identically. The second follows by
multiplying cos(rt)cos(st), and differentiating the defining recurrence
gives the third. For finite coefficient arrays define

    H(n;r,s)=(1_(n=r+s)+1_(n=|r-s|))/2.

Let d_r=[D^10]_r, let u_(j,n)=[apoly_j/alpha_j]_n, and let
v_(j,r)=[D^2(D qpoly_j'-14z qpoly_j)/beta_j]_r.
Their exact coefficients are obtained from the four short monomial
arrays using the first identity and D^h=sum_l binomial(h,l)z^(2l).
Every entry in the residual table is the following explicit rational
linear combination of the first table:

    s_(j,n)=Lambda_j { u_(j,n)
       -10^(-30) sum_(m=0)^160 r_(j,m) [
          sum_(r=0)^20 sum_(t=0)^159
                 d_r [T_m']_t H(n;r,t)
          +sum_(r=0)^18 v_(j,r)H(n;r,m) ] }.             (21a)

The degrees show that there are no omitted coefficients. In particular,
the highest two coefficient checks simplify to
s_(+,179)=-20000 r_(+,160)=-4642280000 and
s_(-,179)=-500000 r_(-,160)=-241539500000, and

    s_(+,178)=-125(159 r_(+,159)+8r_(+,160))=4640719250,
    s_(-,178)=-3125(159 r_(-,159)+8r_(-,160))=1022989671875.

The remaining coefficients, and intermediate sixteen-index sums, are
all written in Appendix B. Their absolute sums are exactly

    sum |s_(+,n)|=1669990688927148600 < Lambda_+/10^18,
    sum |s_(-,n)|=269511602892387701884 < Lambda_-/10^18.

Since D>=1 on the integration interval, identity (21) proves

    |calA_j-R_j'-calQ_j'R_j|<10^(-18), -1<=z<=1.       (22)

There is no numerical rounding error in (21)--(22): every coefficient
is a specified integer divided by a specified positive integer.

On the real interval, |h|<5,|h'|<27,|p|<6,|p'|<22. The base exponent
-30C-2Y is <=2. Its outer support correction is bounded in modulus by
32(5+27)/1000=128/125, and its inner correction by
32(9/100000)(6+22)<1. Consequently calQ_j<4 for both signs and
exp(calQ_j)<81, using exp(1)<3.

The exact derivative (R_j exp(calQ_j))' is
(R_j'+calQ_j'R_j)exp(calQ_j). Integrate (22) over [-1,1], and
subtract the two bodies. With

    mathcalI=integral_(-1)^1 (calF_+-calF_-)dz,
    E=[R_+exp(calQ_+)-R_-exp(calQ_-)]_(z=-1)^(z=1),

one obtains

    |mathcalI-E|<324/10^18<1/10^15.                    (22a)

The endpoint numerators of R_j are given with intermediate sums in
Appendix B. Substitution at z=+/-1 in the four short polynomials gives
calQ_+(1)=-1001/500, calQ_+(-1)=1001/500,
calQ_-(1)=-2 and calQ_-(-1)=2.

For clarity, the transcendental constants in E are also bounded by a
written rational certificate. For x in {1001/500,2}, Appendix B lists
all 21 integers f_(x,n), 0<=n<=20, satisfying

    f_(x,n)<=10^16 x^n/n!<f_(x,n)+1.

Each row is an integer inequality after multiplication by n!500^n
or n!, respectively. The positive exponential tail is less than
10^(-13): for x<=201/100 the ratios after degree 20 are <1/10, so
the tail is at most (10/9)(201/100)^21/21!. The elementary bound
(1+1/200)^21<=1/(1-21/200)=200/179 and 2^21=2097152
give (201/100)^21<3000000; also
21!=51090942171709440000>5*10^19. These inequalities give the asserted
tail bound. Adding the 21 floor errors contributes less than 21/10^16.

The listed sums and integer comparisons consequently prove

    74038489990/10^10 < exp(1001/500) < 74038489991/10^10,
    73890560989/10^10 < exp(2) < 73890560990/10^10.

The final four positive endpoint integers and the displayed exact
rational bounds E_lo,E_hi in Appendix B then prove

    -57300605/10^14 < E < -57300595/10^14.              (23)

Both positive margins in these two rational comparisons are explicitly
given as fractions with positive numerator and denominator. Combining
(22a) with (23) gives the stronger direct integral enclosure

    -5730061/10^13 < mathcalI < -5730059/10^13.          (24)

This proves (D) directly, independently of any execution of the old
Taylor-sum algorithm.

It also proves the precise short Taylor-sum enclosure (20) retained
below. To see this, retain the sharper constant 128*3^16 in (17)
rather than enlarging it to 2^34. The same Cauchy-tail calculation
for both functions over the whole interval gives

    |mathcalI - Taylor_sum|
       <= 3^16/(7*2^63) < 7/10^13.                     (18a)

The last strict inequality is the integer comparison
430467210000000000000 < 451945229805884014592.
By (24) and (18a), the Taylor sum is between
-5730068/10^13 and -5730052/10^13, a strict subinterval of
[-573007/10^12,-573005/10^12]. Thus (20) now follows from a complete
written polynomial identity and rational inequality certificate.

#### The finite Taylor calculation

The entire integer procedure is reproduced in the appendix. The
following recurrences specify its mathematical content.

At a midpoint m use the local variable s=z-m. For the coefficients
v_n of (1+(m+s)^2)^(-1), set

    v_0=1/(1+m^2),
    v_n=-(2m v_(n-1)+v_(n-2))/(1+m^2), n>=1,
    v_(-1)=0.

Then C=2v-1, Y=2(m+s)v. Polynomial convolution gives the coefficients
A_n and q_n of calA_j and calQ_j in (15) through degree 24. For the
coefficients e_n of exp(calQ_j(m+s)-q_0), use

    e_0=1,
    e_n=(1/n)sum_(r=1)^n r q_r e_(n-r), 1<=n<=24.

Put g_n=sum_(r=0)^n A_r e_(n-r). The integral of the Taylor polynomial
is exactly

    exp(q_0) sum_(0<=n<=24, n even)
                    2g_n/[(n+1)256^(n+1)].               (19)

Every arithmetic operation in the appendix rounds outwards to the
dyadic grid with denominator 2^256. Integer addition, subtraction,
multiplication and division specify these intervals exactly. To enclose
exp(q_0), compute the degree-32 Taylor polynomial at q_0/128 and
add the interval [-2^(-150),2^(-150)], then square seven times.
At the real midpoint the base exponent has absolute value at most 32,
and (16) bounds either support correction by less than 9. Thus
|q_0|<41<64. The code also checks that its enclosing interval lies
inside (-64,64). For |x|<=1/2 the exponential Taylor
remainder is at most 2(1/2)^33/33!<2^(-150), since 33!>2^122.
Thus the exponential enclosure and every subsequent interval operation
are rigorous. Positivity of all denominators used is explicit in the
recurrences. The program includes no floating-point arithmetic.

The original execution record reported the following endpoints over
2^256 for its outward-rounded total interval. They are retained as
provenance data and are not assumptions in the proof; the independent
written argument (21)--(24) and (18a) already proves (20):

    lower = -66349562655016870159960659572863081332231284136172755280932823897101325,
    upper = -66349562655016870159960659572863081332213695407632539520557432057933790.

The independently established short enclosure is

    -573007/10^12 <= sum_l integral_cell(T_(+,l)-T_(-,l))
                              <= -573005/10^12.           (20)

The displayed recurrences and original code specify a reproducible
alternative calculation, while (21)--(24) and (18a) are the written
certificate for the short enclosure. No conclusion depends on accepting
the program's final assertions or its reported terminal integers.
Combining (18) and (20) also yields (D).

### 4. Actual-source consequence and precise scope

At this fixed sigma_0,a_0, equation (4) yields

    D_K(sigma_0,a_0) -> 2 DeltaJ(sigma_0,a_0) I_2.

Since sqrt(226)<16, (D) gives

    2 DeltaJ(sigma_0,a_0)<-2(572/10^9)/16<-1/20000000.

The inequality is strict, so operator-norm convergence gives (E) for
all sufficiently large selected K. This includes both real phases:
the entire anisotropy tends to zero, and the limiting scalar is
strictly negative. The rotations, scales, zero rows, complete actual
currents, and root sequence are exactly those of native 459d. In
particular no altered physical phase, artificial density, omitted
shadow term, or root selection depending on S is involved.

For S=16, sigma_0 lies in (0,S); the negative definite matrix (E)
precludes the requested positive lower bound. This is an obstruction
to the assertion under its full allowed delta range, not a failure of
the C1 transfer. For the sufficiently small fixed delta range of
conclusion 2, the same transfer proves the desired lower bound.

The original inverse-scattering uniqueness problem, comparison over all
weights, and comparisons outside compact sigma intervals remain
unresolved by this theorem. The intermediate delta range is also not
classified here. Both the sufficient positive range and the negative
witness concern delta fixed before the sequence and before every S.

## Appendix: complete exact-arithmetic procedure for (20)

The complete exact-arithmetic procedure follows. Its original execution
was through pharos compute in the default tier; this adoption does not
repeat that computation. The proof of its analytic tail is (16)--(18);
that tail is not a numerical estimate. The final integer comparisons
in the code are the checks reported in (20).

```python
"""Exact dyadic Taylor certificate for one signed model integral.

All arithmetic is integer arithmetic with outward rounding.  No floating
point values, quadrature nodes, numerical derivatives, or external packages
are used.  The analytic Taylor-tail bound is proved in the accompanying text.
"""
from dataclasses import dataclass

BITS = 256
UNIT = 1 << BITS
DEG = 24
CELLS = 256

def ceildiv(a,b):
    return -((-a)//b)

@dataclass(frozen=True)
class IV:
    lo: int
    hi: int

    @staticmethod
    def q(p,q=1):
        assert q > 0
        return IV((p*UNIT)//q,ceildiv(p*UNIT,q))

    def __add__(self,other):
        return IV(self.lo+other.lo,self.hi+other.hi)

    def __neg__(self):
        return IV(-self.hi,-self.lo)

    def __sub__(self,other):
        return self+(-other)

    def __mul__(self,other):
        p=(self.lo*other.lo,self.lo*other.hi,
           self.hi*other.lo,self.hi*other.hi)
        return IV(min(p)//UNIT,ceildiv(max(p),UNIT))

    def __truediv__(self,other):
        assert other.lo>0
        p=((self.lo,other.lo),(self.lo,other.hi),
           (self.hi,other.lo),(self.hi,other.hi))
        return IV(min(a*UNIT//b for a,b in p),
                  max(ceildiv(a*UNIT,b) for a,b in p))

ZERO=IV.q(0)
ONE=IV.q(1)
def const(q):
    return [q]+[ZERO]*DEG

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def neg(a):
    return [-x for x in a]

def sub(a,b):
    return add(a,neg(b))

def scale(a,p,q=1):
    c=IV.q(p,q)
    return [c*x for x in a]

def mul(a,b):
    return [sum((a[j]*b[n-j] for j in range(n+1)),ZERO)
            for n in range(DEG+1)]

def exp_scalar(x):
    # |x| < 64; hence |x/128| < 1/2.
    assert x.lo > -64*UNIT and x.hi < 64*UNIT
    z=x/IV.q(128)
    term=ONE
    total=ONE
    for j in range(1,33):
        term=term*z/IV.q(j)
        total=total+term
    err=1 << (BITS-150)
    total=IV(total.lo-err,total.hi+err)
    assert total.lo>0
    for _ in range(7):
        total=total*total
    return total

def exp_jet(q):
    out=[ONE]
    for n in range(1,DEG+1):
        v=sum((IV.q(j)*q[j]*out[n-j] for j in range(1,n+1)),ZERO)
        out.append(v/IV.q(n))
    return out

def local_jets(m):
    d0=ONE+m*m
    d1=IV.q(2)*m
    inv=[ONE/d0]
    for n in range(1,DEG+1):
        t=d1*inv[n-1]
        if n>=2:
            t=t+inv[n-2]
        inv.append((-t)/d0)
    c=sub(scale(inv,2),const(ONE))
    z=const(m)
    z[1]=ONE
    y=scale(mul(z,inv),2)
    u=mul(c,c); u2=mul(u,u); u3=mul(u2,u)
    c3=mul(c,u); c5=mul(c,u2)
    h=add(const(ONE),sub(scale(u2,89,24),scale(u3,81,40)))
    hp=neg(mul(y,sub(scale(c3,89,6),scale(c5,243,20))))
    p=scale(mul(mul(y,c3),sub(scale(u,27),const(IV.q(20)))),32,15)
    pp=scale(mul(u,add(sub(scale(u2,162),scale(u,215)),const(IV.q(60)))),32,15)
    fh=add(add(const(ONE),scale(u,89,2)),sub(scale(u3,567,8),scale(u2,931,8)))
    fp=scale(mul(mul(y,c),add(sub(const(IV.q(8)),scale(u,56)),scale(u2,63))),-32)
    return inv,c,y,u,h,hp,p,pp,fh,fp

def local_integral(jets,outer):
    inv,c,y,u,h,hp,p,pp,fh,fp=jets
    if outer:
        H=add(const(ONE),scale(h,1,1000))
        Hp=scale(hp,1,1000)
        rho=add(const(ONE),scale(fh,1,1000))
    else:
        H=add(const(ONE),scale(p,9,100000))
        Hp=scale(pp,9,100000)
        rho=add(const(ONE),scale(fp,9,100000))
    x=add(neg(mul(H,c)),mul(Hp,y))
    yy=add(mul(H,y),mul(Hp,c))
    q=scale(sub(scale(x,15),yy),2)
    amp=mul(mul(sub(scale(c,-15),y),u),mul(rho,scale(inv,2)))
    fj=mul(amp,exp_jet(q))
    integ=ZERO
    for n in range(0,DEG+1,2):
        integ=integ+fj[n]*IV.q(2,(n+1)*CELLS**(n+1))
    return exp_scalar(q[0])*integ

total=ZERO
for j in range(CELLS):
    midpoint=IV.q(2*j+1-CELLS,CELLS)
    jets=local_jets(midpoint)
    total=total+local_integral(jets,True)-local_integral(jets,False)

# A short rational enclosure of the polynomial integrals, prior to the
# analytic tail. The printed assertions are part of the written certificate.
lower=IV.q(-573007,10**12)
upper=IV.q(-573005,10**12)
assert total.lo >= lower.hi
assert total.hi <= upper.lo
print('EXACT_INTEGER_CERTIFICATE_PASS')
print('Taylor_polynomial_sum in [-573007/10^12, -573005/10^12]')
print('sum_lower_numerator=',total.lo)
print('sum_upper_numerator=',total.hi)
print('common_denominator=2^256')
print('analytic_total_tail < 2^-38 < 1/10^11')
print('complete_signed_integral in (-574/10^9, -572/10^9)')
```


## Appendix B: complete rational endpoint-residual certificate

### Exact polynomial data for the endpoint-residual certificate

All coefficient arrays below are in increasing degree; all integers are exact.
RUNIT=10^30. The polynomials qpoly_j and apoly_j are in monomials z^n.
calQ_j=qpoly_j/(beta_j (1+z^2)^7), calA_j=apoly_j/(alpha_j (1+z^2)^10).
(beta_+,alpha_+)=(2000,1000); (beta_-,alpha_-)=(15625,3125).

qpoly_+ = [-60161, -8000, -301127, -47740, -549231, -121424, -269385, -158184, 269385, -121424, 549231, -47740, 301127, -8000, 60161]

apoly_+ = [-30000, -4000, -87075, -15610, -43275, -21380, 413505, 33754, -144615, 14472, 144615, 33754, -413505, -21380, 43275, -15610, 87075, -4000, 30000]

qpoly_- = [-468792, -62500, -2341344, -429000, -4234032, -548700, -2309640, -1919600, 2309640, -548700, 4234032, -429000, 2341344, -62500, 468792]

apoly_- = [-93750, -4400, -280170, -201200, -19080, 764320, 839496, -1976080, 381852, 2834720, -381852, -1976080, -839496, 764320, 19080, -201200, 280170, -4400, 93750]

The exact polynomial is R_j=RUNIT^(-1) sum_(n=0)^160 r_(j,n) T_n(z).

| n | r_(+,n) | r_(-,n) |
|---:|---:|---:|
| 0 | -67113836302026509208760395843 | -66883769288100269434026352091 |
| 1 | -139942407307756618349704204313 | -139930180734795951418798733471 |
| 2 | 117746614813646651818024776737 | 117300301507803801082989317946 |
| 3 | 353825687291932604664459554756 | 353742172907698453110505751773 |
| 4 | -80903056937446188106615454947 | -80502346146432158230748322393 |
| 5 | -439678087632032715331870574809 | -439478663764161372227110707051 |
| 6 | 41935707966184055586517602985 | 41569746387628037138083893355 |
| 7 | 432693482352852890222119088259 | 432415141003252741731390720657 |
| 8 | -8676933580742120063959393867 | -8289692715129507266093317506 |
| 9 | -384835666502363356989628197262 | -384544912938792198310118296582 |
| 10 | -16574085723055085592071763104 | -17000446368357596449837590628 |
| 11 | 323854624845426909525323908914 | 323589347196732695623407527560 |
| 12 | 33138725277255534812086978399 | 33550145561579707799790249802 |
| 13 | -261389723893828578835490481427 | -261157968646830599846367779937 |
| 14 | -41661014240437816113422109207 | -41975357709906780066498836868 |
| 15 | 203240420217487323620876188871 | 203041561458206128646377397272 |
| 16 | 43665864497153114448948592610 | 43822231250314449177473993412 |
| 17 | -152545099193951770320114565353 | -152381793935618876220429826742 |
| 18 | -41066940650075894410322671587 | -41044853215922065204302180736 |
| 19 | 110681907391650461340245933697 | 110560183940319448840653702513 |
| 20 | 35745929876184122906584010546 | 35561644150924952426354525884 |
| 21 | -77732486293264512609812957174 | -77657458307326969206746109945 |
| 22 | -29273132732926311215088696330 | -28966695652075148615836347758 |
| 23 | 52906685391937793429216267291 | 52879048741114835709380073068 |
| 24 | 22781192856858080854028003619 | 22402359897490624458744076774 |
| 25 | -34939651159382112567685353838 | -34954608931705281180967988686 |
| 26 | -16962621443956831531996553608 | -16559391942489137865414813413 |
| 27 | 22414332768917337925042065140 | 22462647499221062872513328244 |
| 28 | 12144016666059297919234426033 | 11755229804990690713360799310 |
| 29 | -13983290092786207122353428218 | -14053460496282567590375268960 |
| 30 | -8391424693682364389624890254 | -8043480120841845214050064375 |
| 31 | 8492214330497567112176308820 | 8572774774815279853325803224 |
| 32 | 5613597257433156196674965095 | 5320495949254773332434153698 |
| 33 | -5025556861122017804740660400 | -5106826512439431766125526400 |
| 34 | -3644888507280008799782521902 | -3410386780908184106658184923 |
| 35 | 2900628671478223723515483872 | 2975638959983149863654225227 |
| 36 | 2302019521563794666890298481 | 2122696813894848848924054694 |
| 37 | -1634197900149715149535325290 | -1698847807905766150664432040 |
| 38 | -1416900231608991165822676536 | -1285216858276559215187410299 |
| 39 | 899384741769649655394604336 | 952052154677206801357127862 |
| 40 | 851344984209182448259827387 | 758140357603123076063058881 |
| 41 | -483836709405434150494155556 | -524718873861333919724494484 |
| 42 | -500108613824178122210958531 | -436331526579372853262514429 |
| 43 | 254568200796488354302571195 | 284979773184783614103847182 |
| 44 | 287615016305052346985232016 | 245317235252666854818334717 |
| 45 | -131053969485175140016777620 | -152828302779203109692649362 |
| 46 | -162141068817586691182267197 | -134891816022062867722535537 |
| 47 | 66033697285028913117552630 | 81090870248085131241386490 |
| 48 | 89704023490160284048965822 | 72618549349013942965168101 |
| 49 | -32569161166659376894569990 | -42653641424261835123552472 |
| 50 | -48756733283570098949641402 | -38311767258159683474937548 |
| 51 | 15723107679521126722305264 | 22280003252324015960231567 |
| 52 | 26061244655723246387872039 | 19825218043776353973914423 |
| 53 | -7426923785340447681087368 | -11574126666983203360211267 |
| 54 | -13711940888921399809057786 | -10070277910049202048275694 |
| 55 | 3430115283228913904340497 | 5986291315947561188236891 |
| 56 | 7107638769951609017029337 | 5024488849371863291011887 |
| 57 | -1547063987852619651286213 | -3084806102681662876669176 |
| 58 | -3632704807934728451450678 | -2463783293960739555974613 |
| 59 | 680076462616830157988852 | 1584230307713486236796065 |
| 60 | 1832090969545825066660417 | 1187784427470899734307253 |
| 61 | -290479198853798696170202 | -810737312271443136549242 |
| 62 | -912408944991979570797072 | -563085543657935322784394 |
| 63 | 119959327607351105927486 | 413262782976218223550907 |
| 64 | 449005696565633877890439 | 262468519426769283569001 |
| 65 | -47505930595116052108107 | -209687354022436220994917 |
| 66 | -218479209491098596484108 | -120243619348601052782915 |
| 67 | 17778755520994683855657 | 105822741263564226605643 |
| 68 | 105177606464943638541006 | 54093369239251346725944 |
| 69 | -6106206883316646656301 | -53075205216387245743041 |
| 70 | -50122644704257147950385 | -23859357261086757047177 |
| 71 | 1790671236066823441097 | 26434405911670118384240 |
| 72 | 23657524014050147905561 | 10292842766830956870133 |
| 73 | -337784621884881202476 | -13064906383131853960432 |
| 74 | -11064748190169973567109 | -4325925354846928494123 |
| 75 | -70601593094043242632 | 6403842922425450294601 |
| 76 | 5130373833514884449964 | 1760215150941976003404 |
| 77 | 135105436516125695234 | -3111424690434545690581 |
| 78 | -2359265123986887482380 | -686132625853645685046 |
| 79 | -107718478514480687128 | 1497937453966794731910 |
| 80 | 1076458390662398228868 | 251299561249342563127 |
| 81 | 69342844603110680862 | -714353682140645088858 |
| 82 | -487496209758736938621 | -82993238019164998072 |
| 83 | -40303643638106832330 | 337377590073693961486 |
| 84 | 219203984578636230033 | 22021974379499941746 |
| 85 | 22026496217354202425 | -157767928045514814913 |
| 86 | -97896749336094933086 | -2288467935635696213 |
| 87 | -11541534529296175800 | 73037165723389833992 |
| 88 | 43437075931711110662 | -2680842821242258503 |
| 89 | 5861959909902606402 | -33466512925368831670 |
| 90 | -19153421655413623861 | 2977685844435681628 |
| 91 | -2905558265842830412 | 15174724834177334312 |
| 92 | 8395342775177383594 | -2169637229439996291 |
| 93 | 1411858652130413705 | -6806892749886913818 |
| 94 | -3658828138601899013 | 1357764132240608006 |
| 95 | -674706900538774058 | 3019440766619353108 |
| 96 | 1585825428021628438 | -783067808856886271 |
| 97 | 317850115309770954 | -1323815390880531841 |
| 98 | -683707583708922462 | 428507441014606514 |
| 99 | -147873514928742105 | 573254411045195473 |
| 100 | 293273642544302638 | -225817540444016033 |
| 101 | 68034344484544897 | -244949908075143053 |
| 102 | -125182556491665801 | 115594600893189600 |
| 103 | -30990181265346469 | 103148857972518322 |
| 104 | 53181217045819584 | -57790425198196771 |
| 105 | 13988706216110341 | -42732123358421436 |
| 106 | -22489888724483739 | 28319845993266796 |
| 107 | -6262111658278328 | 17373944006548930 |
| 108 | 9468857097645759 | -13637838556046139 |
| 109 | 2781854699576071 | -6908694419634934 |
| 110 | -3969645583779347 | 6465683745622728 |
| 111 | -1227038975184017 | 2673092970574230 |
| 112 | 1657329497588114 | -3021904793497908 |
| 113 | 537650431435911 | -998246176924501 |
| 114 | -689167177678364 | 1393718517112991 |
| 115 | -234121078510678 | 354875879389647 |
| 116 | 285464035602226 | -634763670705146 |
| 117 | 101353670147828 | -116959555610766 |
| 118 | -117798256360344 | 285636555146735 |
| 119 | -43635357441380 | 33595940412222 |
| 120 | 48432154338152 | -127035128373204 |
| 121 | 18688063393235 | -6779096494364 |
| 122 | -19841771452029 | 55848989378569 |
| 123 | -7963988495656 | -541189029843 |
| 124 | 8100665643126 | -24271351546437 |
| 125 | 3377850892276 | 1763583842965 |
| 126 | -3296053295997 | 10425494783027 |
| 127 | -1426222883762 | -1424928479797 |
| 128 | 1336714171159 | -4424717616627 |
| 129 | 599593249405 | 898060797633 |
| 130 | -540367572988 | 1854540050924 |
| 131 | -251030511857 | -506193849715 |
| 132 | 217761029055 | -767040732637 |
| 133 | 104681046422 | 267231570845 |
| 134 | -87486940050 | 312727086480 |
| 135 | -43485658138 | -134974584969 |
| 136 | 35043616326 | -125494809936 |
| 137 | 17997722556 | 65980203829 |
| 138 | -13996073893 | 49463425326 |
| 139 | -7422132342 | -31431702580 |
| 140 | 5573948523 | -19091091668 |
| 141 | 3050041470 | 14655981648 |
| 142 | -2213635749 | 7183356514 |
| 143 | -1248914481 | -6707707886 |
| 144 | 876724612 | -2616760448 |
| 145 | 509443178 | 3018235699 |
| 146 | -346309248 | 912272426 |
| 147 | -206845403 | -1335762456 |
| 148 | 136441648 | -297943812 |
| 149 | 83417264 | 580587228 |
| 150 | -53625271 | 87007537 |
| 151 | -33231093 | -246530526 |
| 152 | 21029274 | -19782218 |
| 153 | 12891732 | 100790206 |
| 154 | -8228334 | 1098790 |
| 155 | -4681804 | -38110819 |
| 156 | 3191535 | 2446886 |
| 157 | 1408879 | 11786631 |
| 158 | -1112794 | -1751013 |
| 159 | -245174 | -2083153 |
| 160 | 232114 | 483079 |

The exact residual numerator is
S_j=calA_j*(1+z^2)^10-(1+z^2)^10 R_j'-
    (1+z^2)^2[ (1+z^2)qpoly_j'-14z qpoly_j ]R_j/beta_j.
It has S_j=Lambda_j^(-1) sum_(n=0)^179 s_(j,n) T_n(z), where
Lambda_+=65536000000000000000000000000000000000 and Lambda_-=1638400000000000000000000000000000000000.

| n | s_(+,n) | s_(-,n) |
|---:|---:|---:|
| 0 | 4435866723967570 | 990363448648077386 |
| 1 | -19443371612852 | -699710432200720 |
| 2 | -8742121855973376 | -1977922508281668477 |
| 3 | -19345887264856 | -705080880833600 |
| 4 | 8871601364040071 | 1980726435233915519 |
| 5 | -19280055064848 | -710110581863800 |
| 6 | -8742113112616650 | -1977922072525966464 |
| 7 | -19200609218368 | -710815312141076 |
| 8 | 8871818387937783 | 1980728842228652717 |
| 9 | -18989277213088 | -707796058809232 |
| 10 | -8741802234736299 | -1977916889373095641 |
| 11 | -18760967318914 | -703779168100374 |
| 12 | 8872234248120245 | 1980738071172747760 |
| 13 | -18716143137580 | -699921855304230 |
| 14 | -8741192653478235 | -1977904327161350942 |
| 15 | -18846601346766 | -695861712864976 |
| 16 | 8873084940107878 | 1980748771461630965 |
| 17 | -19022675351526 | -692620869761960 |
| 18 | -8740105319156207 | -1977902311208733871 |
| 19 | -19181062647552 | -691390192359554 |
| 20 | 8874261478817853 | 1980740945963357569 |
| 21 | -19339192443662 | -692045040188514 |
| 22 | -8739175608776212 | -1977912149209890854 |
| 23 | -19420619499662 | -692984855931882 |
| 24 | 8874584036410285 | 1980738208859562984 |
| 25 | -19160387942476 | -692738616508186 |
| 26 | -8739610379802235 | -1977906110208226380 |
| 27 | -18428285498024 | -691972766236608 |
| 28 | 8873527252906761 | 1980753061814268127 |
| 29 | -17453134431808 | -695558679334520 |
| 30 | -8740855895293660 | -1977878126950925871 |
| 31 | -16701296387216 | -709498461634942 |
| 32 | 8872745501305980 | 1980794138687266729 |
| 33 | -16626005601088 | -732779521209582 |
| 34 | -8740822653702645 | -1977834239572371254 |
| 35 | -17316727598988 | -756870365309820 |
| 36 | 8873158618185984 | 1980828228083852957 |
| 37 | -18428837013822 | -772482808713108 |
| 38 | -8740954323509380 | -1977814318665301019 |
| 39 | -19564554582668 | -775998774890856 |
| 40 | 8871997246801653 | 1980838273300867880 |
| 41 | -20624839094378 | -771926734466368 |
| 42 | -8742591614474655 | -1977810742748992794 |
| 43 | -21764452858676 | -769350161102742 |
| 44 | 8870894167993039 | 1980836512804391826 |
| 45 | -22969673174168 | -774882686420526 |
| 46 | -8742857524131451 | -1977811473605315057 |
| 47 | -23909832254056 | -789559447867190 |
| 48 | 8870903649740842 | 1980843817912538804 |
| 49 | -24314166478402 | -812408840479058 |
| 50 | -8742980926002903 | -1977799470691509691 |
| 51 | -24436074745176 | -841653529459228 |
| 52 | 8870857927010760 | 1980845773561702570 |
| 53 | -24870688927920 | -873726873340828 |
| 54 | -8742792460845087 | -1977822501400225465 |
| 55 | -25938408666380 | -900779415675492 |
| 56 | 8871178246882497 | 1980799080136186394 |
| 57 | -27467075446734 | -915213220021376 |
| 58 | -8742265675292544 | -1977875594384644432 |
| 59 | -29026828784524 | -918030891484842 |
| 60 | 8871723902269309 | 1980753016274197588 |
| 61 | -30094526862066 | -915537531182890 |
| 62 | -8742666749845477 | -1977910111793498058 |
| 63 | -30343782405396 | -911540723849526 |
| 64 | 8869442814629834 | 1980737145578523274 |
| 65 | -29992614505868 | -901375222404886 |
| 66 | -8746676564745547 | -1977899768153345363 |
| 67 | -29494026069846 | -880085979658990 |
| 68 | 8864964976546942 | 1980770834213412866 |
| 69 | -28907631653388 | -856143343066734 |
| 70 | -8750163027829641 | -1977858602155431572 |
| 71 | -28102951709860 | -844571682245212 |
| 72 | 8863025861655159 | 1980801060086643792 |
| 73 | -27108309307948 | -851274566199104 |
| 74 | -8751136676408333 | -1977844791895608076 |
| 75 | -26188314326808 | -868329474096834 |
| 76 | 8862359580859120 | 1980809321008376432 |
| 77 | -25728403492414 | -883411860655050 |
| 78 | -8751167119744698 | -1977827081503915080 |
| 79 | -25660011404582 | -883461957431706 |
| 80 | 8863630632770770 | 1980836935746930943 |
| 81 | -25315813441336 | -862026214267702 |
| 82 | -8749033042079921 | -1977809771195433555 |
| 83 | -24337210174724 | -825359374799148 |
| 84 | 8865225499749027 | 1980821721156423156 |
| 85 | -23118238699760 | -780644555940084 |
| 86 | -8748946337513449 | -1977854852491604850 |
| 87 | -22209622103848 | -732592382049360 |
| 88 | 8863641254702629 | 1980772129630586919 |
| 89 | -21828127174206 | -687302731696984 |
| 90 | -8752476997024290 | -1977888626201190284 |
| 91 | -21836888313998 | -644361642758162 |
| 92 | 8857792867853085 | 1980760984115468336 |
| 93 | -22243524934532 | -599281519206546 |
| 94 | -8760192052437139 | -1977878583651152131 |
| 95 | -23049252841622 | -556403915780306 |
| 96 | 8849244673940247 | 1980779889028954779 |
| 97 | -23925440955146 | -531601828538278 |
| 98 | -8768723633895887 | -1977871252349565067 |
| 99 | -24535690000894 | -542781076093442 |
| 100 | 8841584437470944 | 1980757550072130277 |
| 101 | -24983891792216 | -590878602372314 |
| 102 | -8774266052375996 | -1977929830492194616 |
| 103 | -25409683964872 | -653086176999106 |
| 104 | 8839293302107330 | 1980667898312365940 |
| 105 | -25388828778790 | -692250900142234 |
| 106 | -8773270516228994 | -1978042906228443262 |
| 107 | -24425345223216 | -683020834195300 |
| 108 | 8842127369326630 | 1980541589370477815 |
| 109 | -22881691180166 | -635927446860260 |
| 110 | -8770588226034924 | -1978164617977392191 |
| 111 | -21555407767608 | -581041815880334 |
| 112 | 8843790093709468 | 1980437890127264830 |
| 113 | -20745555666778 | -527148302272054 |
| 114 | -8768968324635954 | -1978250338176645503 |
| 115 | -20410567296286 | -456169972127356 |
| 116 | 8846623206244329 | 1980361407000281197 |
| 117 | -20569043581488 | -365335271267116 |
| 118 | -8765399227627917 | -1978334413447505168 |
| 119 | -20946837082128 | -284723210887956 |
| 120 | 8849390036211067 | 1980247888610385766 |
| 121 | -20837131843000 | -249269467679992 |
| 122 | -8764018875359839 | -1978492768371241716 |
| 123 | -19667208076100 | -264259639530052 |
| 124 | 8849574821125946 | 1980050628837302557 |
| 125 | -17709861961594 | -300320889877516 |
| 126 | -8765455457570666 | -1978696408977218046 |
| 127 | -16019542702928 | -329455653668994 |
| 128 | 8845709517284719 | 1979892949053762241 |
| 129 | -15467068832834 | -354194065856670 |
| 130 | -8771641160194750 | -1978755489046617495 |
| 131 | -15708700058668 | -388558560157586 |
| 132 | 8838598372713987 | 1979944287916981175 |
| 133 | -15719804523386 | -436035684430386 |
| 134 | -8777976491426345 | -1978635125543990213 |
| 135 | -14832236796590 | -488816608050450 |
| 136 | 8833634972897414 | 1980088876287694672 |
| 137 | -12735595029634 | -536515075552942 |
| 138 | -8782183597290151 | -1978483568528797616 |
| 139 | -9967151925144 | -571582554933310 |
| 140 | 8830221497417792 | 1980217086186599604 |
| 141 | -7705522562518 | -597362692831854 |
| 142 | -8783650460003378 | -1978445251854269081 |
| 143 | -6244666797034 | -612660956637144 |
| 144 | 8830525711333761 | 1980065750158483712 |
| 145 | 1151166628512 | -277416354184288 |
| 146 | -8790051465583322 | -1980182761585177881 |
| 147 | 103331735848442 | 5356797952041096 |
| 148 | 8723242712059116 | 1957014201068357732 |
| 149 | 1052271451040328 | 59582718079935968 |
| 150 | -9789276027033469 | -2193828508773954858 |
| 151 | 6818547846828202 | 400610816599431948 |
| 152 | 2629619196708860 | 649006092103307097 |
| 153 | 29405132320714586 | 1804640717615525296 |
| 154 | -33757827846073140 | -7354733113156342586 |
| 155 | 81645486484142964 | 5259971487995402084 |
| 156 | -53006803957552067 | -11344219666634415225 |
| 157 | 130419520427272408 | 8815807876304533340 |
| 158 | -85869101472811581 | -18678211739027821589 |
| 159 | 76442295916100124 | 5575014137773991916 |
| 160 | 4405879413008236 | 989729894926584481 |
| 161 | -76446560732439542 | -5575239598240023196 |
| 162 | 77068029172426620 | 16699046762194331981 |
| 163 | -130423823466401404 | -8816075339290575430 |
| 164 | 61822151371522260 | 13323761763600414079 |
| 165 | -81649631358730426 | -5260326376529667350 |
| 166 | 24963043417477512 | 5375696408908804556 |
| 167 | -29408988426226960 | -1805112996513960898 |
| 168 | 6193266987148819 | 1330689651802332271 |
| 169 | -6822586164145790 | -401199027742139674 |
| 170 | 1001980667219930 | 214973770397465502 |
| 171 | -1057072564324476 | -60249619211589626 |
| 172 | 106111540179411 | 22886760609207347 |
| 173 | -108885078366090 | -6045335479564106 |
| 174 | 7105934050715 | 1547136847500155 |
| 175 | -7172134386260 | -387042183602490 |
| 176 | 274830092335 | 59852998744160 |
| 177 | -274883064500 | -14543973407530 |
| 178 | 4640719250 | 1022989671875 |
| 179 | -4642280000 | -241539500000 |

The following intermediate sums group sixteen successive indices, with the last group shortened.

| indices | sum abs(s_+) | sum abs(s_-) |
|---|---:|---:|
| 0--15 | 66171333493047501 | 14849855670627592914 |
| 16--31 | 70603911565473017 | 15840138495158552787 |
| 32--47 | 70617226572282631 | 15840711777968339708 |
| 48--63 | 70671861090206017 | 15841738257179996242 |
| 64--79 | 70680118884889988 | 15841517258681014971 |
| 80--95 | 70644877361814336 | 15840311576525288466 |
| 96--111 | 70652204191043860 | 15839666122512605215 |
| 112--127 | 70610125790695488 | 15837648425955155819 |
| 128--143 | 70561996815754344 | 15838448360617162439 |
| 144--159 | 537284185737730882 | 68058523801182906616 |
| 160--175 | 501492288428054451 | 59882967484477763142 |
| 176--179 | 558996156085 | 75661501323565 |

sum abs(s_+)=1669990688927148600 < Lambda_+/10^18.
sum abs(s_-)=269511602892387701884 < Lambda_-/10^18.

| indices | sum r_+ | sum (-1)^n r_+ | sum r_- | sum (-1)^n r_- |
|---|---:|---:|---:|---:|
| 0--15 | 65660450645096981657885524142 | -109876208098339935394285041836 | 65445077710395131882944921838 | -109907915252224662735626838604 |
| 16--31 | -66062502480768228231523508606 | 103348271231994657395047950664 | -65645622543070547046316298186 | 103499710887855586798976276382 |
| 32--47 | 176508229147469281355191980 | 6484568486813372478268605646 | -9636364673276466441558723 | 6369283113111742605259472327 |
| 48--63 | 35810840574230736707029003 | 79571579345694778772132351 | 19387602816568636674262688 | 75106650511042362450596142 |
| 64--79 | 266521623390281472398332 | 335369043346978414207644 | 40719949232641902786644 | 318279874754168455531798 |
| 80--95 | 782507301107788849370 | 696071869010362267782 | -296261294863499320933 | 671310894063571011789 |
| 96--111 | 1322701644082996414 | 890097296318093726 | -1423381852147353885 | 420529769330434733 |
| 112--127 | 1543146462922658 | 795299725847110 | -2796060930595810 | -1328629844806936 |
| 128--143 | 1373163385418 | 528893699348 | -2545809622819 | -3679051040429 |
| 144--159 | 990269001 | 265953843 | 155500958 | -4022324662 |
| 160--160 | 232114 | 232114 | 483079 | 483079 |

R_+(1)=-189465460494609001614710174/10^30; R_+(-1)=36539265819898371783948392/10^30.
R_-(1)=-190753172270365673466795149/10^30; R_-(-1)=36504350858554719498795619/10^30.

### Rational exponential and endpoint arithmetic

In the next table f_(x,n)=floor(10^16 x^n/n!) for x=1001/500 or x=2.
Each row means f_(x,n) <= 10^16 x^n/n! < f_(x,n)+1, except that
equality on the left is permitted. These are integer cross-multiplication inequalities.

| n | f_(1001/500,n) | f_(2,n) |
|---:|---:|---:|
| 0 | 10000000000000000 | 10000000000000000 |
| 1 | 20020000000000000 | 20000000000000000 |
| 2 | 20040020000000000 | 20000000000000000 |
| 3 | 13373373346666666 | 13333333333333333 |
| 4 | 6693373360006666 | 6666666666666666 |
| 5 | 2680026693346669 | 2666666666666666 |
| 6 | 894235573346672 | 888888888888888 |
| 7 | 255751373977148 | 253968253968253 |
| 8 | 64001781337781 | 63492063492063 |
| 9 | 14236840693137 | 14109347442680 |
| 10 | 2850215506766 | 2821869488536 |
| 11 | 518739222231 | 513067179733 |
| 12 | 86542993575 | 85511196622 |
| 13 | 13327621010 | 13155568711 |
| 14 | 1905849804 | 1879366958 |
| 15 | 254367420 | 250582261 |
| 16 | 31827723 | 31322782 |
| 17 | 3748182 | 3685033 |
| 18 | 416881 | 409448 |
| 19 | 43926 | 43099 |
| 20 | 4397 | 4309 |

For x=1001/500: sum f=74038489990976654, and
74038489990*10^6 <= 74038489990976654 < 74038489990977675 < 74038489991*10^6.
Hence 74038489990/10^10 < exp(x) < 74038489991/10^10.

For x=2: sum f=73890560989306041, and
73890560989*10^6 <= 73890560989306041 < 73890560989307062 < 73890560990*10^6.
Hence 73890560989/10^10 < exp(x) < 73890560990/10^10.

Write c_+=189465460494609001614710174, b_+=36539265819898371783948392, c_-=190753172270365673466795149, b_-=36504350858554719498795619.
Set E_2002=exp(1001/500), E_2=exp(2). Their lower and upper bounds are
E_(2002,lo), E_(2002,hi), E_(2,lo), E_(2,hi), respectively, as just displayed.
The endpoint difference E is (-c_+/E_2002-b_+E_2002+c_-/E_2+b_-E_2)/10^30.
The rational lower and upper bounds are
E_lo=(-c_+/E_(2002,lo)-b_+E_(2002,hi)+c_-/E_(2,hi)+b_-E_(2,lo))/10^30 = -313477007658321915052267158102195654684197156112904181/547074556021359949010000000000000000000000000000000000000000,
E_hi=(-c_+/E_(2002,hi)-b_+E_(2002,lo)+c_-/E_(2,lo)+b_-E_(2,hi))/10^30 = -3134770032820610535480846307908658825153778478721950373/5470745560213451561099000000000000000000000000000000000000000.
Their exact positive margins are
E_lo+57300605/10^14 = 22742981264958154352397804345315802843887095819/547074556021359949010000000000000000000000000000000000000000,
-57300595/10^14-E_hi = 275882219520934330768858658825153778478721950373/5470745560213451561099000000000000000000000000000000000000000.

## intuition
For the same once-selected exact balanced sequence, uniform C1 transfer pays the quotient at zero. A tensor normalized to its endpoint orders gives a fixed small-delta margin before S is chosen; the wider geometric delta interval admits an exact signed negative witness. Both conclusions retain the complete actual original-plane current.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc "rg -n '"'^#|''^##|''^###|Do not cite|禁止引用'"' ../fact_graph/facts/459d8bd60c5aab79.md ../fact_graph/facts/e0460bad3d8c889a.md ../fact_graph/facts/0cd40f0fda527b7d.md ../fact_graph/facts/4a6b18fc73ef4082.md ../fact_graph/facts/16c7be934476f547.md ../fact_graph/facts/51d952a7eaff5c6e.md ../fact_graph/facts/842659e279146cc0.md ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md:1:# CURRENT — 2026-10-21 已授权的2维连续攻坚
../expert_guidance/GUIDANCE.md:7:## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）
../expert_guidance/GUIDANCE.md:16:## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）
../expert_guidance/GUIDANCE.md:26:## 当前入口与连续性
../expert_guidance/GUIDANCE.md:32:## 历史使用与适用范围
../expert_guidance/GUIDANCE.md:39:## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）
../expert_guidance/GUIDANCE.md:47:## Papers the expert named
../expert_guidance/GUIDANCE.md:51:## Do not cite / superseded
../expert_guidance/GUIDANCE.md:58:### 文献版本审计补记（main检索记录，非新增用户原话）
../fact_graph/facts/51d952a7eaff5c6e.md:10:## statement
../fact_graph/facts/51d952a7eaff5c6e.md:83:## proof
../fact_graph/facts/51d952a7eaff5c6e.md:84:### 1. Exact scope of the external input
../fact_graph/facts/51d952a7eaff5c6e.md:226:### 2. Polynomial physical bounds and a global lower bound for every phase
../fact_graph/facts/51d952a7eaff5c6e.md:297:### 3. A fixed analytic strip for the normalized actual source
../fact_graph/facts/51d952a7eaff5c6e.md:345:### 4. Quantitative propagation from the complete wall to any fixed arc
../fact_graph/facts/51d952a7eaff5c6e.md:418:### 5. Exact transformations and uniformity over calC
../fact_graph/facts/51d952a7eaff5c6e.md:444:### 6. Complete comparison estimate in the physical variables
../fact_graph/facts/51d952a7eaff5c6e.md:496:## intuition
../fact_graph/facts/842659e279146cc0.md:10:## statement
../fact_graph/facts/842659e279146cc0.md:11:## 1. Statement, physical normalization, and quantifiers
../fact_graph/facts/842659e279146cc0.md:98:## proof
../fact_graph/facts/842659e279146cc0.md:99:## 2. Accepted inputs and their exact scopes
../fact_graph/facts/842659e279146cc0.md:235:## 3. Fixed geometry and angular sectors
../fact_graph/facts/842659e279146cc0.md:287:## 4. Complete shadow defect and choice of logarithmic cutoff
../fact_graph/facts/842659e279146cc0.md:326:## 5. Illuminated tails in the same normalization
../fact_graph/facts/842659e279146cc0.md:362:## 6. Uniform complete two-tangency expansion
../fact_graph/facts/842659e279146cc0.md:538:## 7. Forward comparison: complete inner matrix and both endpoints
../fact_graph/facts/842659e279146cc0.md:616:## 8. Transverse directions: full height gaps before the local Gram
../fact_graph/facts/842659e279146cc0.md:673:## 9. Backward directions, including a=-d
../fact_graph/facts/842659e279146cc0.md:772:## 10. One uniform threshold and conclusion
../fact_graph/facts/842659e279146cc0.md:806:## 11. Dependency and evidence boundary
../fact_graph/facts/842659e279146cc0.md:862:## intuition
../fact_graph/facts/4a6b18fc73ef4082.md:10:## statement
../fact_graph/facts/4a6b18fc73ef4082.md:213:## proof
../fact_graph/facts/4a6b18fc73ef4082.md:214:## 2. Actual source input and identification of its Airy coefficient
../fact_graph/facts/4a6b18fc73ef4082.md:223:### 2.1. Exact published source input and its normalization
../fact_graph/facts/4a6b18fc73ef4082.md:282:### 2.2. The next illuminated coefficient from the ACTUAL planar equation
../fact_graph/facts/4a6b18fc73ef4082.md:386:### 2.3. Exact Airy saddle constants and matching of the curvature scale
../fact_graph/facts/4a6b18fc73ef4082.md:462:### 2.4. Fixed logarithmic strips and the global algebraic bound
../fact_graph/facts/4a6b18fc73ef4082.md:508:## 3. Both glancing points, trace, and the original complex square
../fact_graph/facts/4a6b18fc73ef4082.md:558:## 4. Complete tails and the precise conditional transfer
../fact_graph/facts/4a6b18fc73ef4082.md:635:## 5. A complete actual-current barrier at the first pole
../fact_graph/facts/4a6b18fc73ef4082.md:705:## 6. Fourier norm and the Airy covariance identity
../fact_graph/facts/4a6b18fc73ef4082.md:778:## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof
../fact_graph/facts/4a6b18fc73ef4082.md:847:## 8. The exact first formal action threshold of these reference bodies
../fact_graph/facts/4a6b18fc73ef4082.md:923:## 9. Source scope and the sharp-action conditional consumer
../fact_graph/facts/4a6b18fc73ef4082.md:965:## intuition
../fact_graph/facts/16c7be934476f547.md:10:## statement
../fact_graph/facts/16c7be934476f547.md:108:## proof
../fact_graph/facts/16c7be934476f547.md:109:## 1. Exact conjugated collar operator
../fact_graph/facts/16c7be934476f547.md:178:### 1.1 Coarse derivative control, with no sharp assumption
../fact_graph/facts/16c7be934476f547.md:226:### 1.2 Refine the real tests using (9)
../fact_graph/facts/16c7be934476f547.md:283:### 1.3 The sharp gap and its parameter order
../fact_graph/facts/16c7be934476f547.md:390:## 2. Smooth the minimum of both actions without losing its slope
../fact_graph/facts/16c7be934476f547.md:426:## 3. Attach the complete actual outgoing field
../fact_graph/facts/16c7be934476f547.md:535:## 4. Apply the newly accepted exact W12 consumer
../fact_graph/facts/16c7be934476f547.md:620:## 5. Audit of scope and the two possible shortcuts
../fact_graph/facts/16c7be934476f547.md:662:## intuition
../fact_graph/facts/0cd40f0fda527b7d.md:10:## statement
../fact_graph/facts/0cd40f0fda527b7d.md:104:## proof
../fact_graph/facts/0cd40f0fda527b7d.md:105:## 1. Exact normal-coordinate energy estimate in two dimensions
../fact_graph/facts/0cd40f0fda527b7d.md:207:## 2. An exponential tangential weight with a uniform inverse
../fact_graph/facts/0cd40f0fda527b7d.md:245:## 3. Place the ACTUAL unit-plane solution on this cylinder
../fact_graph/facts/0cd40f0fda527b7d.md:429:## 4. Actual Airy input, with its precise use
../fact_graph/facts/0cd40f0fda527b7d.md:524:## 5. Quantitative logarithmic matching in the full-current norm
../fact_graph/facts/0cd40f0fda527b7d.md:619:## 6. Illuminated pressure error, with both encodings retained
../fact_graph/facts/0cd40f0fda527b7d.md:672:## 7. Complete signed geometric margin and the remaining chi
../fact_graph/facts/0cd40f0fda527b7d.md:758:## 8. Fixed positive t interval, quantitative overlap, and scope
../fact_graph/facts/0cd40f0fda527b7d.md:802:## intuition
../fact_graph/facts/e0460bad3d8c889a.md:10:## statement
../fact_graph/facts/e0460bad3d8c889a.md:120:## proof
../fact_graph/facts/e0460bad3d8c889a.md:133:### 1. The complete actual current gives uniform C1 convergence
../fact_graph/facts/e0460bad3d8c889a.md:251:### 2. A fixed sufficiently small delta pays all compact intervals
../fact_graph/facts/e0460bad3d8c889a.md:365:### 3. A negative complete signed model inside the stated delta range
../fact_graph/facts/e0460bad3d8c889a.md:410:#### Analytic truncation bound
../fact_graph/facts/e0460bad3d8c889a.md:458:#### A written endpoint-residual certificate for the evaluated integral
../fact_graph/facts/e0460bad3d8c889a.md:622:#### The finite Taylor calculation
../fact_graph/facts/e0460bad3d8c889a.md:680:### 4. Actual-source consequence and precise scope
../fact_graph/facts/e0460bad3d8c889a.md:710:## Appendix: complete exact-arithmetic procedure for (20)
../fact_graph/facts/e0460bad3d8c889a.md:860:# A short rational enclosure of the polynomial integrals, prior to the
../fact_graph/facts/e0460bad3d8c889a.md:861:# analytic tail. The printed assertions are part of the written certificate.
../fact_graph/facts/e0460bad3d8c889a.md:876:## Appendix B: complete rational endpoint-residual certificate
../fact_graph/facts/e0460bad3d8c889a.md:878:### Exact polynomial data for the endpoint-residual certificate
../fact_graph/facts/e0460bad3d8c889a.md:1285:### Rational exponential and endpoint arithmetic
../fact_graph/facts/e0460bad3d8c889a.md:1334:## intuition
../fact_graph/facts/459d8bd60c5aab79.md:10:## statement
../fact_graph/facts/459d8bd60c5aab79.md:151:## proof
../fact_graph/facts/459d8bd60c5aab79.md:152:### A. Exact geometry and the nondegenerate limiting map
../fact_graph/facts/459d8bd60c5aab79.md:213:### B. The exact external current input and its scope
../fact_graph/facts/459d8bd60c5aab79.md:289:### C. Integrated force error is smaller than the uniform current error
../fact_graph/facts/459d8bd60c5aab79.md:341:### D. Complex backscatter, including its phase and remainder
../fact_graph/facts/459d8bd60c5aab79.md:403:### E. All four actual residuals are solved in one map, with a rate
../fact_graph/facts/459d8bd60c5aab79.md:520:### F. The glancing positions, jets and actual complex current
../fact_graph/facts/459d8bd60c5aab79.md:577:### G. Both real phases on the glancing scale
../fact_graph/facts/459d8bd60c5aab79.md:635:## intuition

exec
/bin/bash -lc "sed -n '1,212p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 459d8bd60c5aab79
problem_id: sff2d-connected
author: max3
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
---

## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)


exec
/bin/bash -lc "sed -n '1,119p' ../fact_graph/facts/e0460bad3d8c889a.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: e0460bad3d8c889a
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0535d8ff0f63926f]
glossary_introduces: {}
external_refs: []
---

## statement
Fix k>0 and a unit vector d in R^2, and let e be its counterclockwise
quarter-turn. Set epsilon=1/1000. For real theta write

    C=cos(theta), Y=sin(theta),
    n(theta)=-C d+Y e, t(theta)=Y d+C e,
    h(theta)=1+(89/24)C^4-(81/40)C^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},
    I=[-pi/2,pi/2].

Here a prime denotes theta differentiation. Fix
0<delta<min(1/192,3epsilon/32), and let B_j be the bounded interiors of
these support curves. Choose once any sequence provided by
fact_id 459d8bd60c5aab79, at these fixed k,d,epsilon,delta. In its notation,
K=K_m>0 for integers m>=m_0, L=K/k, E_K=log(2+K)/K, and
C_*>0,m_0 are fixed constants. The root sequence satisfies
|K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)),
so K_m tends to infinity. The actual obstacles are

    A_+=Ls_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K| <= C_* E_K.

The rotation R_omega is counterclockwise. The selected sequence, including
all its roots and its value of delta, is fixed before every S below.
It has strict nesting and exact zero-weight matrix balance by that fact.

Let U_j=exp(ik d.x)+s_j be the independently solved sound-soft total
field in the complete exterior G_j=R^2\closure(A_j), satisfying
(Delta+k^2)U_j=0 there, with zero trace on the whole boundary and
s_j satisfying the outgoing two-dimensional Sommerfeld condition. The normal nu_j points from the obstacle
into its exterior. Define

    q_j=partial_(nu_j) U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
                   exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    D_K(sigma,a)=Pi_+(sigma,a)-Pi_-(sigma,a),
    J_j(sigma,a)=integral_I
                   exp(2sigma a.X_j)(a.n) C^2 rho_j dtheta,
    DeltaJ=J_+-J_-.

Here a is a unit vector, sigma,tau>=0, ds is positive arclength,
and matrix inequalities are inequalities of real quadratic forms.
The real identity matrix is I_2; ||.|| denotes its operator norm.
Define the continuous scalar function

    M_delta(sigma,a)=2 DeltaJ(sigma,a)/sigma, sigma>0,
    M_delta(0,a)=2 partial_sigma DeltaJ(0,a).

The following conclusions form one compact-weight diagnosis of this
fixed parameterized family.

1. For every finite S>0,

    sup_(0<=sigma<=S, |a|=1)
       ||D_K(sigma,a)/sigma-M_delta(sigma,a)I_2|| -> 0.       (A)

   At sigma=0 the quotient D_K(sigma,a)/sigma means
   partial_sigma D_K(0,a), its continuous extension. In particular,
   there exist c_S>0 and a threshold such that every sufficiently large
   selected K satisfies
   P_+(sigma/L,a)-P_-(sigma/L,a)>=c_S k^2 L sigma I_2
   simultaneously for 0<sigma<=S and every unit a, if and only if

    min_([0,S] x S^1) M_delta > 0.                          (B)

2. If the already fixed delta satisfies

    0<delta<=epsilon/40000,

   then (B) holds for every finite S. One may take

    c_S=(21 pi epsilon/25600) exp(-4S)                       (C)

   in the actual estimate

    P_+(sigma/L,a)-P_-(sigma/L,a)
          >=c_S k^2 L sigma I_2,
    0<sigma<=S, |a|=1,

   for all sufficiently large selected K. The choice of delta and of
   the sequence does not depend on S. The bound on delta is sufficient;
   it is not claimed to be sharp.

3. At the allowed fixed value delta=9/100000, put

    sigma_0=sqrt(226), a_0=(15d-e)/sqrt(226).

   The complete signed model satisfies the strict enclosure

    -574/10^9 < sigma_0 DeltaJ(sigma_0,a_0) < -572/10^9.      (D)

   Consequently, for every already chosen 459d sequence at this delta,
   and all sufficiently large selected K,

    P_+(sigma_0/L,a_0)-P_-(sigma_0/L,a_0)
               <=-(1/20000000) k^2 L I_2.                  (E)

   Thus the requested compact-weight assertion fails for S=16 for
   this allowed member of the same family, despite all four exact real
   zero-weight rows. This refutes an assertion covering every delta
   permitted by 459d; it does not refute the small-delta conclusion 2.

No sign classification is asserted for all the delta values between the
explicit sufficient range in 2 and the witness in 3. No assertion about
a single actual member at all positive weights, or the original
single-plane-wave uniqueness problem, follows from this result.


exec
/bin/bash -lc "sed -n '251,364p' ../fact_graph/facts/e0460bad3d8c889a.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
### 2. A fixed sufficiently small delta pays all compact intervals

The following calculation is internal to this proof. For a smooth support
deformation v with integral_I C^2 n(v+v'')dtheta=0, define

    f_v=v+v'',
    A_v(theta)=integral_(-pi/2)^theta C(u)^2 n(u) f_v(u) du,
    V_v=v n+v' t,
    T_v=C^2 sym(n V_v^T)-sym(A_v t^T),
    sym(B)=(B+B^T)/2.

The zero force variation means A_v vanishes at both endpoints. In the
moving orthonormal basis (n,t) the entries are

    (T_v)_nn=C^2 v,
    (T_v)_nt=(C^2 v'-A_v.n)/2,
    (T_v)_tt=-A_v.t.                                      (6)

For h the explicit primitives, with x,y denoting d,e components, are

    (A_h)_x=Y C^4(1-C^2)(63C^2+2)/8,
    (A_h)_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Differentiating using C'=-Y,Y'=C gives A_h'=C^2 n f_h, and the
endpoint values are zero. Substitution into (6) gives

    (T_h)_nn=C^2 h,
    (T_h)_nt=Y C^3(189C^4-341C^2+20)/120,
    (T_h)_tt=C^4(10+183C^2-135C^4)/120.                    (7)

Let D=diag(C,C^2) in this basis for theta in the interior of I.
The normalized matrix B_h=D^(-1)T_hD^(-1) extends continuously to
both endpoints. Its determinant is Q(C^2)/14400, where

    Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5
        =sum_(j=0)^5 binomial(5,j)b_j u^j(1-u)^(5-j),
    (b_0,...,b_5)=(800,8000,2769/10,108051/10,94632/5,18676).

The last equality is a polynomial identity obtained by expanding the
six displayed terms. All its coefficients in the Bernstein basis are
positive and that basis sums to one. Thus det B_h>=2769/144000.
Its first diagonal entry h is at least one, so B_h is positive definite.
Its trace is at most

    (1+89/24)+(10+183)/120=379/60<7.

For its two positive eigenvalues, the smaller is the determinant divided
by the larger; the larger is at most the trace. Consequently

    B_h >=(1/400)I_2.                                    (8)

For p, use p=(32/15)Y C^3(27C^2-20) and u=C^2. Exact primitives are

    (A_p)_x=-(32/5)C^5(8-40u+35u^2),
    (A_p)_y=-32Y^3 C^4(7u-2).

They vanish at both endpoints and differentiate to C^2 n f_p.
Define B_p=D^(-1)T_pD^(-1) on the interior of I, continuously extended
to the endpoints. Equation (6) gives its complete matrix:

    (B_p)_nn=p,
    (B_p)_nt=(32/15)C(21u^2-37u+15),
    (B_p)_tt=(32/5)Y C(5u-2).                             (9)

Here |p|<=16/3. The quadratic 21u^2-37u+15 has minimum -109/84
at u=37/42 and maximum 15 on [0,1], so its absolute value is at
most 15. Also |YC|<=1/2 and |5u-2|<=3. Thus the absolute row sums
of B_p are bounded by 16/3+32 and 48/5+32, both smaller than 42.
Symmetry implies ||B_p||<=42.

For v=epsilon h-delta p, linearity of (6), (8), and (9) shows that
when delta<=epsilon/40000,

    D^(-1)T_vD^(-1)
       >=(epsilon/400-42delta)I_2
       >=(epsilon/800)I_2.                               (10)

Interpolate supports by H_r=H_-+r v, 0<=r<=1, and set
X_r=H_r n+H_r't, rho_r=H_r+H_r''. The crude bounds
|f_h|<=931/4 and |f_p|<=96 give rho_r>=3/4. The bounds
|h|<5, |h'|<27, |p|<6, |p'|<22, together with the allowed
epsilon,delta, give |X_r|<2. These inequalities hold by convex
combination for the whole interpolation.

Define J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.
Differentiate J_r with respect to r. The derivative of its radius
contribution is (a.n)C^2 f_v=a.A_v'. Integrating that contribution
by parts has zero endpoint terms, and X_r'=rho_r t. The complete
identity is

    DeltaJ(sigma,a)/sigma
       =2 integral_0^1 integral_I
          exp(2sigma a.X_r)rho_r a^T T_v a dtheta dr.       (11)

It extends to sigma=0 through its right side. No positive or negative
signed-pressure term has been dropped. Direct expansion and parity give

    integral_I [C^2(a.n)^2+C^4(a.t)^2] dtheta
       =(7pi/16)|a|^2.                                   (12)

Indeed the d coefficient is 2 integral C^4-integral C^6,
the e coefficient is integral C^2-integral C^4+integral C^6,
and the cross term is odd. The three even integrals are
pi/2,3pi/8,5pi/16. Using (10)--(12), rho_r>=3/4 and
exp(2sigma a.X_r)>=exp(-4S), gives

    DeltaJ(sigma,a)/sigma
       >=(21pi epsilon/25600) exp(-4S),
       0<=sigma<=S, |a|=1.                               (13)

Apply (A) with an error smaller than half of the lower bound on
M_delta=2DeltaJ/sigma. The resulting actual inequality has exactly
the c_S in (C). This proves conclusion 2 on the same selected sequence.


exec
/bin/bash -lc "sed -n '520,577p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

codex
The balanced-sequence geometry and signed tensor identity match the uses in the proof. I’m now checking the current estimates, especially whether their remainder bounds cover the full illuminated and shadow arcs uniformly in the claimed weight range.
exec
/bin/bash -lc "sed -n '1,104p' ../fact_graph/facts/0cd40f0fda527b7d.md
sed -n '429,523p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0cd40f0fda527b7d
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual unit-plane normal-current source convention, fixed-body Airy expansion with incidence explicitly parameterized, smooth coefficients and simple glancing zeros, and direction-uniform fixed finite-order remainder. The adopted proof weakens its normalized exponent to the published rate. No arbitrary shape-family theorem is used.", "grounding": "Native search_arxiv_theorems returned unrelated statements. Exact institutional preprint pp.3-5 read; no arXiv identifier fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); source representation (2.6)-(2.9)", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Published positive-curvature and actual-current definitions, finite algebraic Airy remainder with normalized exponent -1-min(2P/3,Q), and its planar global extension. Displays suppress incidence; direction-explicit provenance is ER06. No interior nonresonance condition is imposed on the physical problem.", "grounding": "Published primary pp.277-282 read. Publisher version metadata checked. Same source lineage as ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; physical setup (2.5)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Normalized actual Dirichlet current, fixed physical tangency charts, Fock-function derivative asymptotics including exponential negative-side decay, and low-order global algebraic remainder/leading GO coefficient matching. The actual shadow exponential theorem 6.5 and Remark6.6 are not used. No normalized remote-source theorem or lower bound is imported.", "grounding": "Exact published §2 and §5 through the full Corollary5.3 proof read. Native theorem query did not locate the exact older source; primary publisher version checked.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1, Remark 5.2, Corollary 5.3 and its proof, (5.3)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: Definitions, Power Series, and Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Outgoing H_0^(1) large-complex-argument asymptotics in the first quadrant with differentiated expansions, and the local analytic-plus-logarithmic kernel decomposition from the convergent J_0 and Y_0 series.", "grounding": "Exact NIST primary formula pages read. This is a special-function reference rather than an arXiv theorem.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17.11", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof
## 4. Actual Airy input, with its precise use

The high-frequency input is used with the following exact source
conventions and scopes. ER06 is Fatih Ecevit--Fernando Reitich,
Analysis of Multiple Scattering Iterations for High-frequency Scattering
Problems I: The Two-dimensional Case, MPI-MiS Preprint137/2006,
Theorem2.1, (2.12)-(2.13). It explicitly keeps incidence alpha.
ER09 is the published article with the same authors/title, Numerische
Mathematik114 (2009),271-354, DOI10.1007/s00211-009-0249-z,
Theorem2.1, Corollary2.1 and Remark2.1. Its displayed theorem suppresses
alpha, and its printed remainder exponent differs from the preprint.
We keep that distinction. Both concern the actual total-field normal
current on a fixed positive-curvature convex obstacle, not an
arbitrarily chosen density. ER09(2.5) defines that current with the
material-to-fluid normal and (2.6) explains how to avoid any reliance
on invertibility of the uncombined boundary integral equation at
interior resonances. Only fixed-body incidence and frequency vary here.

In the normalization

    q_B(K,alpha,x)=K exp(iK alpha.x)V_B(K,alpha,x),

their expansion near both tangencies has the form

    V_B=sum_(p=0)^P sum_(q=0)^Q
          K^(-1/3-2p/3-q)b_pq(alpha,x)Psi^(p)(N Z(alpha,x))
          +R_PQ.                                       (22)

For every prescribed M>0, finite P,Q can be chosen with
|R_PQ|<=C_M K^(-M), uniformly on fixed tangency charts and the fixed
incidence set. The coefficients and Z are smooth there, Z has simple
zeros, and Z is positive in illumination and negative in shadow.
The global absolute envelope needed below follows from the global
extension of this expansion. The source is the actual total-field
normal derivative for the unit plane wave, not a freely chosen density.
More explicitly, ER06 gives the normalized exponent
-1-min(2P/3,Q+1/3)+|a|/3 for partial_x^a R_PQ.
ER09 Theorem2.1 gives the weaker normalized exponent
-1-min(2P/3,Q)+|a|/3 (and the additional -2n/3 for n frequency
derivatives). Use this weaker exponent here. For any prescribed M,
choose fixed P,Q with 1+min(2P/3,Q)>=M. The direction parameter and
constants are supplied by ER06's explicit parameterized formulation;
we only weaken its error to the published rate. No estimate of the
growth of constants in P,Q is used. Only a=0 is needed for the
logarithmic matching. Smooth incidence-dependent coefficients, simple
zeros and the stated direction-uniform remainder yield uniform
constants on the compact incidence set.

The accompanying Fock function bounds used here are stated and explained
in Victor Dominguez--Ivan G. Graham--Valery P. Smyshlyaev,
A hybrid numerical-asymptotic boundary integral method for high-frequency
acoustic scattering, Numerische Mathematik106 (2007),471-510,
DOI10.1007/s00211-007-0071-4 (DGS07), Section5, Theorem5.1,
Remark 5.2, Corollary 5.3 and its proof, especially (5.3)-(5.15):

    Psi(u)=a_0 u+O(u^(-2)) as u->+infinity, a_0 nonzero,
    Psi^(p)(u)=O_p((1+|u|)^(2p)exp(-b|u|)) as u->-infinity,
    a_0 b_00 Z=2i alpha.nu on illumination.             (23)

Here b>0 can be chosen independent of any FIXED finite list of p,
by decreasing the first-root exponent in DGS (5.5). Formula (5.5)
retains the highly oscillatory cubic phase; only its modulus is used
on shadow in this proof. Its sign convention has alpha_1 equal to
exp(-2pi i/3) times the rightmost negative Ai zero, giving positive
Im alpha_1 and therefore decay for negative u.

For the low-order estimate, DGS07 Corollary5.3 and its proof give
the global normalized remainder exponent
-min{2(P+1)/3,Q+1}, with a further +n/3 for n boundary derivatives.
Choose P=1,Q=0: the remainder is O(K^(-1)).
The p=1 term is K^(-1)b_10 Psi', also O(K^(-1)).
On illumination, the p=0 term differs from a_0 b_00 Z by
O(N^(-1)(1+N ell_g)^(-2)); this follows from the positive-side
expansion in (23), smoothness on a bounded argument interval, and
the simple zeros of Z. The identity a_0 b_00 Z=2i alpha.nu is
DGS07(5.15)'s leading coefficient identity, obtained by matching its
illuminated expansion (5.13). Consequently, with
V_0=2i min(alpha.nu,0),

    |V_B-V_0|<=C[K^(-1)
           +N^(-1)(1+N ell_g)^(-2)],                    (24)

where ell_g is distance to the nearer tangency on either side.
We use (24) in illumination, not as a weighted shadow estimate.

The exact transformation under similarities is

    q_(LsRB)(LsRx)/k
       =exp(i sK (R^(-1)d).x)V_B(sK,R^(-1)d,x).          (25)

Thus only frequency and incidence on the same two reference bodies
vary. The asymptotic constants required in (22)-(24) have precisely
the explicit incidence scope in ER; no variable-shape asymptotic
theorem or DGS Remark 6.6 interpretation is used.


exec
/bin/bash -lc "sed -n '524,568p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## 5. Quantitative logarithmic matching in the full-current norm

Apply (S) directly to the rescaled actual bodies
Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
Y_+(theta)=s_KR_(phi_K)X_+(theta+phi_K), at frequency K and incidence d.
Write w_j(theta)=q_(A_j)(LY_j(theta))/k. Define ell on each shadow
as its arclength distance to the nearer tangency. In what follows it
is this RESCALED arclength, not physical arclength.

For a suitable lambda>0, uniformly on the fixed shadow tangency
charts, (22)-(23) imply that any one sufficiently high finite
truncation A_(K,M) in (22) satisfies

    |A_(K,M)(x)|<=C_M N^(-1)exp(-lambda N ell(x)),
    |V_K(x)-A_(K,M)(x)|<=C_M K^(-M).                    (26)

The harmless finite polynomial powers in (23) have been absorbed by
decreasing lambda. The finite list of coefficients is bounded. We
choose lambda once from the simple zeros of Z and the positive Fock
decay rate, then use finite truncations; no uniformity in truncation
order is asserted.

Fix

    0<T<=min(1,gamma/4,lambda/4).

Choose fixed D>0 and M>0 so that

    2(gamma-T)D>=8, M>TD+3, and set ell_0=D log K/N.     (27)

For large K this lies inside the fixed tangency charts. On shadow
define the explicitly truncated current

    w_app=exp(iK d.Y) A_(K,M) for ell<=ell_0,
    w_app=0 for ell>ell_0.                              (28)

No PDE boundary condition is asserted for this approximation; its
purpose is a weighted current comparison. The current w itself
remains the complete actual current everywhere.

The geometry supplied by fact_id 459d8bd60c5aab79 gives
max_glancing |d.Y|=O(E_K^2). On shadow, |d.Y-d.Y_glancing|<=ell
along the nearer path. For sigma<=TN and a=a_(sigma,z), |z|<=Z,
the transverse part of sigma a.Y is bounded by C_Z, the difference
between the d coefficient and one contributes at most C_Z/sigma,

exec
/bin/bash -lc "sed -n '1,212p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 4a6b18fc73ef4082
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0cd40f0fda527b7d]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.", "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.", "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.", "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004", "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF9", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros", "year": 2026, "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.", "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.", "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC", "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)", "url": "https://dlmf.nist.gov/9.7", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"]}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument", "year": 2026, "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.", "grounding": "Exact current NIST primary derivative and asymptotic formulas read.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC", "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.6", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
quarter-turn. For real theta define the reference support functions and curves

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

Let B_j be the bounded open interiors of X_j, with j=+ denoting the outer
reference body and j=- the inner one. A prime denotes theta differentiation.
Choose once any exact balanced sequence from fact_id459d8bd60c5aab79.
For every sufficiently large integer m it consists of K=K_m,
L=K/k, N=K^(1/3), E=log(2+K)/K, and real s_K>0,phi_K,psi_K, with

    A_+=Ls_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_*E,
    |K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)).

Here R_omega is counterclockwise spatial rotation, and C_* is a fixed
constant. The sequence is fixed before all weights, cones, compact intervals
and truncations below. It has closure(A_-) contained in A_+ and the exact
identities P_+(0,a)=P_-(0,a) for every unit a, with P defined below.
In laboratory normal angle write

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_j'=rho_(K,j) T, r_+=1+epsilon, r_-=1.

Let U_j=exp(ik d.x)+s_j solve (Delta+k^2)U_j=0 in the complete exterior
of A_j, with zero trace on the complete boundary and s_j satisfying
the outgoing two-dimensional Sommerfeld condition. These are the independently
solved fields for the same coefficient-one plane wave. Let nu_j point from
A_j into its exterior, so nu_j(LY_j(theta))=n(theta).
Put q_j=partial_(nu_j)U_j, w_j(theta)=q_j(LY_j(theta))/k, and let
Q(q)=(Re q,Im q)^T. The full signed matrix is

    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L), tau,sigma>=0, |a|=1.

No incident phases are changed. For fixed finite Z>=0 and t>0, |z|<=Z, set

    sigma=tN,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

The expression is used only for K large enough that tN>|z|.

Let Ai be the standard Airy function, normalized by
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity,
and satisfying Ai''(z)=z Ai(z). Put A(zeta)=Ai(exp(2pi i/3)zeta), and
let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    alpha_1=a_1 exp(i pi/3), beta=Im alpha_1=sqrt(3)a_1/2,
    a_0=4pi exp(-i pi/3),
    Psi(u)=exp(-iu^3/3) integral_c exp(-i zeta u)/A(zeta) dzeta,
    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
    J(p)=integral_R exp(-2pu) f(u) du, 0<p<beta,
    b_r=(r/2)^(1/3), p_r(t)=t r/b_r=2^(1/3)t r^(2/3), r>0,
    t_c(r)=beta b_r/r=beta/(2^(1/3)r^(2/3)).

For the contour c choose any fixed theta_c in (0,pi/6), travel from infinity
to zero on arg(zeta)=pi-theta_c, then from zero to infinity on the positive
real ray. The integral converges absolutely and has the outgoing Fourier
distribution as its real-line boundary value. This is the DGS07(5.3) contour.
The following real scalar retains BOTH glancing points and their signs:

    H_r(t,z)=(4/b_r) cosh(2rz) J'(p_r(t))
                   +(8z/t) sinh(2rz) J(p_r(t)).                 (1)

It is defined for 0<t<t_c(r). It is not an unsigned Gram.

All matrix inequalities below are inequalities of real quadratic forms and
I_2 is the real two by two identity. The following conclusions hold.

**A. Exact complete-source limit and its tightness interface.** Let I=[t_0,T] with
0<t_0<T<t_c(r_+). Define ell_j to be rescaled boundary arclength distance
to illumination {d.n<=0}, zero there and the shorter of the two shadow
distances to tangency on {d.n>0}. The following tightness condition is sufficient:

    lim_(R->infinity) limsup_(K->infinity) sup_(t in I, |z|<=Z)
       N^4 integral_(shadow, ell_j>R/N)
         exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y =0.    (T)

Here ds_Y=rho_(K,j)dtheta is rescaled arclength, and the condition is
required for both j. Under (T), uniformly on I x [-Z,Z],

    N^4 Pi_j(tN,a_(tN,z)) -> H_(r_j)(t,z) I_2,
    N^4 tr Pi_j -> 2H_(r_j), N^4 chi(Pi_j) ->0,                (2)
    chi(B)=B_11-B_22+2iB_12.

Conversely, uniform convergence of the complete traces to 2H_(r_j)
implies (T). Thus (T) is an exact missing source interface, not merely a
convenient sufficient assumption. The equivalence uses the actual algebraic
current expansion on the illuminated part and compact glancing charts.

An explicit sufficient replacement for (T) is the following hypothesis,
with constants gamma>0, 0<C<infinity and a finite real mu independent of K:

    integral_(boundary Y_j) exp(2gamma N ell_j)|w_j|^2 ds_Y
           <=C K^mu, j=+,-.                                  (W_gamma)

Under (W_gamma), (2) holds on every compact I contained in
(0,min(gamma,t_c(r_+))). Fact_id0cd40f0fda527b7d supplies (W_gamma),
with mu=7/3 and some gamma>0, for both actual rescaled bodies in this same
sequence: take the finite reference list B_+,B_- and the compact scale range
[1/2,2]. Consequently (2) holds unconditionally on each such compact I.
The conditional equivalence with (T) remains valid on every larger compact
interval below t_c(r_+). Both paths and their interference belong to the
complete current in these assertions.

**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
every finite Z and the same459d sequence,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(t_c(r_j)N,a_(t_c(r_j)N,z))]
                    >=c_Z (log K)^2                          (3)

for all sufficiently large K, with c_Z>0. For each fixed t>t_c(r_j)
and each fixed A_*>0, for sufficiently large K,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(tN,a_(tN,z))]>=K^(A_*).    (4)

The threshold depends on A_*,t,Z. These are lower bounds for the complete
actual matrices, after bounding their entire negative signed portions.
They follow from actual logarithmic glancing strips, not a fixed-margin
creeping approximation. Consequently (2) cannot have a finite limit at or
above t_c(r_j). Also (W_gamma) is impossible with gamma>t_c(r_j), for
any fixed polynomial exponent mu. This gives a necessary ceiling on any
future improved actual-current estimate of that form.

**C. Exact scalar identities and rigorous sign scope.** For 0<p<beta,

    J(p)=(1/(8pi)) integral_R |A(x+ip)|^(-2) dx,              (5)
    J''(p)>0, (log J)''(p)>=2p.                              (6)

Writing w=rz, differentiation of (1) gives

    partial_r H_r(t,z)=4 cosh(2w)/(3r b_r p) times C(p,w),
    C(p,w)=2p^2 J''(p)+(10w tanh(2w)-1)pJ'(p)+12w^2 J(p),   (7)

where p=p_r(t). The all-r, all-z radius-monotonicity question is exactly
C(p,w)>0. It is NOT concluded here from J>0 or J''>0.

More precisely, put q(p)=pJ'(p)/J(p). For every real w, C(p,w)>0 if
-12<=q(p)<=0, or q(p)>=1/2, or if q(p)>=0 and p>32^(-1/3).
No assertion that these conditions cover every p in (0,beta) is made.

For every finite Z>=0 there are t_s(Z)>0 and c_s(Z)>0, independent of
epsilon when 1<=r<=2, such that

    partial_r[t^4 H_r(t,z)]>=c_s(Z),
    0<t<=t_s(Z), |z|<=Z, 1<=r<=2.                            (8)

In particular H_(1+epsilon)-H_1>=c_s(Z)epsilon t^(-4) there.
This follows by differentiating the exact profile and is separate from
an absolute two-body GO error bound. Quantitatively,

    t^4 H_r(t,z)=2F_r(z)+O_Z(t^3 log(2+1/t)),
    partial_r[t^4 H_r(t,z)]=2partial_r F_r(z)
                                   +O_Z(t^3 log(2+1/t)),       (9)
    F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3).

The estimates are uniform on 1<=r<=2. Near t_c(r_+) from below the
canonical difference H_(r_+)-H_1 is also uniformly positive for bounded z,
and tends to +infinity. This is a statement about the canonical profile;
it transfers to actual matrices only on intervals where (T) is established.

Neither positivity throughout 0<t<t_c(r_+), nor (T) throughout that
interval, is established. An earlier nonlocal shadow-action onset is not
excluded. The original fixed-plane-wave uniqueness problem remains open.

**D. Formal curvature action and a conditional consumer.** Put
lambda=beta/2^(1/3), R=1+epsilon. On either oriented shadow path of either
reference body, parametrize the normal angle from its starting tangency
toward the other tangency by v in [0,pi]. Let rho(v) be its curvature radius,
and define X_d(v)=integral_0^v rho(u)cos(u)du and
S(v)=integral_0^v rho(u)^(1/3)du. Then

    inf {lambda S(v)/X_d(v): both bodies, both paths,
                                 0<v<pi, X_d(v)>0}=t_c(R).

The infimum is approached at an outer tangency. For every fixed positive v
with X_d(v)>0, lambda S(v)>t_c(R)X_d(v). For the actual rescaled radii,
the corresponding ratio uses X_d(v)=d.[Y(v)-Y(0)] and its infimum is
t_c(R)+O(E), with no sequence reselection.

For each actual body and each shadow point let Gamma_(K,j) be lambda times
the smaller of the two integrals integral rho_(K,j)^(-2/3)ds_Y along the
shadow paths from the two actual tangencies to that point. Put Gamma_(K,j)=0
on illumination. Suppose, additionally, that for every fixed eta in (0,1)
there are C_eta and finite mu_eta, independent of K, such that

    integral exp(2(1-eta)N Gamma_(K,j)) |w_j|^2 ds_Y
                                      <=C_eta K^(mu_eta), j=+,-.   (W_action)

Then (T), and hence (2), hold on every compact I contained in (0,t_c(R)).
This paragraph is conditional on (W_action). The preceding action geometry
is not an asymptotic or an upper estimate for the actual currents, and
(W_action) is not asserted as an unconditional conclusion.


exec
/bin/bash -lc "sed -n '223,281p' ../fact_graph/facts/4a6b18fc73ef4082.md
sed -n '462,507p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
### 2.1. Exact published source input and its normalization

For a fixed smooth strictly convex planar body with positive curvature,
let u=exp(iK alpha.x)+s be its actual outgoing Dirichlet total field,
q=partial_nu u with the material-to-exterior normal, and
V=K^(-1)exp(-iK alpha.x)q. The exterior field exists for every K>0.
The source input, in this normalization, has the following content.

On fixed physical neighborhoods of the two tangencies,

    V=sum_(l,m) K^(-1/3-2l/3-m) b_lm(alpha,x)
                         Psi^(l)(N Zeta(alpha,x))+R, N=K^(1/3),
    |partial_s^a R|<=C_(M,a) K^(-M+a/3).                    (10)

For every prescribed M and finitely many a, a sufficiently long FINITE
sum has this bound. The coefficients and real Zeta are smooth in position
and incidence; Zeta is positive in illumination, negative in shadow, and
has simple zeros at tangency. There is a global extension with these
fixed-order bounds. On a compact illuminated subset the actual V has a
classical inverse-K expansion sum K^(-m)d_m with all fixed derivatives,
beginning with d_0=2i alpha.nu. On a compact shadow subset V and all its
fixed derivatives are O(K^(-M)) for every prescribed M. All constants
needed here are uniform over incidence on the two fixed reference bodies.
Similarities are reduced exactly to incidence and frequency on those
bodies; no general moving-shape theorem is used.

Sources, with definitions checked in their own conventions:

- Ecevit--Reitich, MPI-MiS137/2006 (ER06), Theorem2.1(2.12)-(2.13),
  with its incidence-explicit coefficients and actual-current definition
  (2.6)-(2.9). Its printed normalized remainder exponent is
  -1-min(2P/3,Q+1/3)+a/3.
- Their published article, Numer.Math.114(2009),271--354,
  DOI10.1007/s00211-009-0249-z (ER09), Theorem2.1, Corollary2.1,
  Remark2.1, pp277--282. Its actual-current setup(2.5) uses the same
  normal and unit-plane source. The normalized printed remainder exponent
  is -1-min(2P/3,Q)+a/3. We may use this weaker rate, since arbitrarily
  high fixed order is enough. The combined-field discussion(2.6) prevents
  any interior-resonance restriction on the physical current.
- Dominguez--Graham--Smyshlyaev, Numer.Math.106(2007),471--510,
  DOI10.1007/s00211-007-0071-4 (DGS07), Theorem5.1, Remark5.2,
  Corollary5.3, and the complete matching proof through(5.15), pp493--498.
  This is explicitly the planar actual normal current, with the factor K
  removed in(5.1). It specifies exactly the contour and Psi in the
  statement. Corollary5.3 gives the alternative normalized exponent
  -min(2(P+1)/3,Q+1)+a/3. None of these exponents is conflated.

DGS(5.4)-(5.5) gives differentiable asymptotic expansions

    Psi(y)=a_0 y+a_F y^(-2)+O(y^(-5)), y->+infinity,
    Psi(y)=c_0 exp(-iy^3/3-i alpha_1 y)
                       (1+O(exp(eta y))), y->-infinity,       (11)

where a_F denotes the second illuminated expansion coefficient (not the
Airy zero modulus a_1), eta>0 and c_0 is nonzero, with each fixed derivative interpreted
termwise. The second formula concerns Psi, not an actual-current error.
The coefficient and coordinate of the actual leading term are identified
next. A frozen parabolic model alone would not make that identification.

### 2.4. Fixed logarithmic strips and the global algebraic bound

On each actual wall459d gives radius and all needed source-parameter jet
changes O(E), with frequency and incidence obtained by exact similarity
on the fixed reference bodies. For |u|<=DlogK, D fixed,

    N Zeta(u/N)=-b_r u+O(E|u|+u^2/N),
    b_00(u/N)=-2i/(a_0 b_r)+O(E+|u|/N).

For u>=u_0 large the first-pole term(11) is nonzero and has modulus
comparable to exp(-beta b_r u). Its logarithmic derivative and every
fixed higher derivative divided by itself grow at most polynomially
in u. Hence changes of the argument give relative errors
O((E+N^(-1))(logK)^C), and each retained (l,m)!=(0,0) term has an
extra K^(-2l/3-m) times a fixed polynomial in logK. For the additive
remainder in(10), choose M>1/3+beta b_r D+1, enlarging it for the
finitely many other fixed losses if necessary. Then N R divided by
the first-pole size is o(1), uniformly on [u_0,DlogK]. All choices
are made before K grows; the physical sequence never changes.

Consequently the actual envelope relative to the full canonical A_r
is 1+o(1) on that strip, with the same bound for the squared modulus
and complex square. Replacing A_r by the first pole introduces the
additional O(exp(-eta b_r u_0)) error. This is uniformly small for
large fixed u_0, but is not falsely declared o_K(1). On compact u
sets convergence is additive, so no division by a possibly zero current
is made. These conclusions follow from the complete-current expansion;
a second propagation path is included in its actual remainder.

We also need a low-order global consequence of the same input, already
derived in the proof of fact_id459d8bd60c5aab79. For clarity its derivation
is repeated as an internal estimate. Retain l=0,1 and m=0 in DGS's
normalized global expansion. The l=1 term and remainder are O(K^(-1)).
The differentiated illuminated/shadow asymptotics give
|Psi(y)-a_0 max(y,0)|<=C(1+|y|)^(-2). Since Zeta has simple glancing
zeros and a_0 b_00 Zeta=2i alpha.nu on illumination, this proves

    |V-V_GO|<=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],
    V_GO=2i min(alpha.nu,0), |V|<=C,                       (16)

where ell_g is arclength distance to the nearer tangency on either side.
The constants are uniform for the similarities and incidences at issue.
This algebraic estimate does not supply an exponentially weighted
full-shadow estimate. The latter is supplied, at a possibly small rate,
by the separate accepted predecessor0cd40f0fda527b7d.


exec
/bin/bash -lc "sed -n '1,145p' ../fact_graph/facts/51d952a7eaff5c6e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 51d952a7eaff5c6e
problem_id: sff2d-connected
author: max3
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Theorem 2.1, (2.12)-(2.13), with incident direction alpha explicit: smooth joint coefficients on S^1 times the complete fixed wall and the uniform remainder. The P=Q=0 case yields the global O(K) current bound and the uniform illuminated expansion after identifying its leading coefficient in DGS07/ER09. The exact preprint was read together with the published revision. Matlas search did not return this non-arXiv result; source and bibliographic record were checked directly.", "paper_id": "MPI-MiS preprint 137/2006", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Theorem 2.1, Corollary 2.1 and Theorem 3.3 (3.43) with m=0: the actual normal-current expansion and illuminated leading coefficient 2i alpha dot nu after division by K. Read definitions (2.5)-(2.7), the physical-source and integral-equation scope at pp.277-282, and the m=0 statement. No multiple-reflection estimate or nonresonance assumption is used. Direction uniformity is retained in the explicit ER06 formulation."}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5, Theorem 5.4 n=0 and (5.13)-(5.15) with proof: uniform boundedness of the normalized actual source and its leading illuminated coefficient. The complete global extension and source normalization were read. No relative creeping-wave estimate is imported."}, {"key": "LZ20-local", "authors": ["Fanghua Lin", "Jiuyi Zhu"], "title": "Upper bounds of nodal sets for eigenfunctions of eigenvalue problems", "arxiv": "2005.04079v3", "year": 2020, "cited_for": "Proof of Proposition 1, local parameter-free analytic boundary extension step (2.3)-(2.7), especially (2.6), pp.5-6, and Remark 1 p.7 including Laplace Dirichlet problems. Only the local analytic regularity estimate is used. The proof gives the explicit cylindrical Fermi-coordinate three-dimensional second-order operator, its analytic coefficient bounds, uniform ellipticity, Dirichlet complementing condition, and artificial-boundary separation. The global eigenfunction theorem is not applied to an exterior solution. Matlas exact-statement search returned Proposition 1; primary arXiv page confirmed v3 is latest."}, {"key": "TZ07-scope-only", "authors": ["John A. Toth", "Steve Zelditch"], "title": "Counting Nodal Lines Which Touch the Boundary of an Analytic Domain", "arxiv": "0710.0101v4", "year": 2007, "cited_for": "Scope comparison only, not a mathematical premise: Section 6 Lemma 14 and Section 7 concern complexified Cauchy data of bounded-domain eigenfunctions. Their Volterra proof and boundary normalizations were read; no eigenfunction bound is imported into exterior scattering. The primary arXiv page confirmed v4 is latest."}]
---

## statement
Let m>=1 be an integer, and let B_1,...,B_m be a finite collection of
nonempty bounded strictly convex open subsets of R^2 whose complete
boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and 0<=Z<infinity. Let calC be the collection of all bodies

    B=s R B_j+z,
    1<=j<=m, s_0<=s<=s_1, R in SO(2), |z|<=Z.

For B in calC, K>0, and alpha in S^1, let u_(B,K,alpha) be the actual total
sound-soft field for the coefficient-one incident wave exp(iK alpha.x):
it solves (Delta+K^2)u=0 in R^2\closure(B), has zero trace on the entire
boundary, and u-exp(iK alpha.x) satisfies the outgoing Sommerfeld condition.
Let nu_B be the material-to-fluid normal and put

    w_(B,K,alpha)=K^(-1) partial_nu_B u_(B,K,alpha),
    W_(B,K,alpha)=(Re w_(B,K,alpha), Im w_(B,K,alpha))^T,
    h_B(a)=max_(x in closure(B)) a.x,
    Gamma_B(a,r)={x in boundary(B): h_B(a)-a.x<=r}.

All matrix inequalities below are inequalities of real symmetric quadratic
forms. The identity matrix of order two is I_2.

For every fixed r>0 there are constants c,C,M,K_0>0, depending only on the
finite reference list, s_0,s_1,Z and r, such that, for every B in calC,
K>=K_0 and alpha,a in S^1,

    integral_Gamma_B(a,r) W_(B,K,alpha) W_(B,K,alpha)^T ds
        >= c exp(-C K) I_2,                                      (1)
    integral_boundary(B) |w_(B,K,alpha)|^2 ds <= M.                 (2)

Moreover, fix a separation delta>0. For each reference boundary let
kappa_j(x)>0 denote its curvature, and define

    rho_* = s_0 min_(1<=j<=m) min_(x in boundary(B_j)) 1/kappa_j(x),
    r_delta=min(delta/4,rho_*/16).

Use the constants c,C,M,K_0 from (1)--(2) with r=r_delta, and set

    K_1=max(K_0,1),
    A=[C+1+max(0,log(8M/c))]/(6r_delta).

These constants depend only on the reference list, s_0,s_1,Z and delta.
Fix any original k>0 and d in S^1, any L>0 with kL>=K_1, and any
B_-,B_+ in calC satisfying

    h_(B_+)(a)-h_(B_-)(a)>=delta for every a in S^1.               (3)

Set D_L=L B_- and Omega_L=L B_+. For j in {D_L,Omega_L}, let
U_j(x)=exp(ik d.x)+s_j(x) be its independently solved total field:
(Delta+k^2)U_j=0 in R^2\closure(j), U_j=0 on boundary(j), and s_j
satisfies the outgoing two-dimensional Sommerfeld condition. Let nu_j
point from j into its exterior, and define

    q_j=partial_nu_j U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_boundary(j)
                    exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds.

Then

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L
           exp(2L tau(h_(B_+)(a)-r_delta)-CkL) I_2>0
       for every tau>=A k and every a in S^1.                    (4)

In (4), >0 means positive definite, simultaneously for every nonzero real
phase vector. The constants are independent of k,L, of the chosen members
of calC, of d, and of tau in this entire tail. No zero-weight equality is
assumed. No equality of full far fields is asserted. The additional
analyticity and convexity here restrict this auxiliary result only; they
are not added to the project's original target.

## proof
### 1. Exact scope of the external input

We use the following two local/physical estimates, with their meanings
expanded here. Neither is a theorem about an arbitrary assigned density.

**Physical convex-current estimate.** On one fixed C-infinity strictly
convex planar body B with positive curvature, write its actual normal
derivative as

    partial_nu u_(B,K,alpha)(x)
      =K exp(iK alpha.x) V_B(K,alpha,x).

For K sufficiently large, uniformly in alpha and x,

    |V_B(K,alpha,x)|<=C_B.                                      (5)

For every eta>0, on alpha.nu_B(x)<=-eta one has

    V_B(K,alpha,x)=2i alpha.nu_B(x)+O_eta(K^(-1)),                 (6)

uniformly in alpha and x. The normal is outward from the obstacle. V is
the demodulated total-field normal derivative, not an arbitrary potential
density. Here and below an illuminated margin eta can be restricted to
0<eta<1; larger margins either reduce to this case or give an empty set.

Sources: Ecevit--Reitich, *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*, MPI-MiS
preprint 137/2006, Theorem 2.1 and (2.12), with incidence alpha explicit;
published Numer. Math. 114 (2009), 271--354, DOI
10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1, and Theorem 3.3
(3.43). Dominguez--Graham--Smyshlyaev, *A hybrid numerical-asymptotic
boundary integral method for high-frequency acoustic scattering*, Numer.
Math. 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Section 5:
Theorem 5.4 with n=0 gives (5); (5.13)--(5.15), with their proof, identify
the leading illuminated coefficient in (6). All these source sections have
been read. In DGS07 (1.1) and (5.1), their v is partial_nu of the TOTAL
field and their V is exactly the V defined here. In ER09 (2.5)--(2.7),
their eta is the same normal derivative and eta^slow=K V. Thus (3.43)
is precisely an O(K^(-1)) remainder after our normalization. The
nonuniqueness at interior resonances of ER09's integral equation (2.4)
does not change the actual exterior current. ER09 pp.277--278 gives the
combined-field equation (2.6) and states that the expansions do not depend
on invertibility of (2.4). No nonresonance hypothesis is imported.

The incident-direction uniformity is contained in the parameter-explicit
ER06 Theorem 2.1 (2.12). In its notation the coefficient functions
b_(p,q)(alpha,x) and Z(alpha,x) are smooth, Z is positive on the
illuminated side and has a simple zero at each tangency, and its remainder
bounds have constants independent of alpha. In particular the P=Q=0
case is

    K V=K^(2/3)b_(0,0)(alpha,x) Psi(K^(1/3)Z(alpha,x))+R_(0,0),
    |R_(0,0)|<=C_B.

On the real line Psi(t)=O(1+|t|); this follows from its positive-side
expansion and its negative-side decay in ER06 (2.13), with boundedness on
a compact t-interval. Compactness of S^1 times boundary(B) then gives (5).
On {alpha.nu<=-eta}, the continuous positive function Z has a positive
minimum. There Psi(t)=a_0 t+O(t^(-2)), so the preceding formula gives
V=a_0 b_(0,0)Z+O_eta(K^(-1)) uniformly in alpha. The illuminated
coefficient identification in DGS07 (5.13)--(5.15), or equivalently
ER09 (3.43), is a_0 b_(0,0)Z=2i alpha.nu. This proves the stated uniform

exec
/bin/bash -lc "sed -n '1,108p' ../fact_graph/facts/16c7be934476f547.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 16c7be934476f547
problem_id: sff2d-connected
author: max2
predecessors: [0cd40f0fda527b7d, 51d952a7eaff5c6e, 459d8bd60c5aab79, 4a6b18fc73ef4082]
glossary_introduces: {}
external_refs: [{"key": "DLMF-Airy", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy and Related Functions", "year": 2026, "cited_for": "Airy differential equation Ai''(x)=x Ai(x), negative real zeros with a largest one, and the positive real-axis asymptotic. The full imported statements and the ground-state factorization proof of the Dirichlet inequality are given in proof section 1.3. No nonselfadjoint spectral theorem is used.", "grounding": "Direct primary-source check by max on 2026-10-21 UTC: DLMF 9.2(i), equation 9.2.1 and standard Ai solution; 9.9(i), ordered negative real Ai zeros; 9.7(i)-(ii), zeta=(2/3)z^(3/2), u_0=1 and equation 9.7.5 on the positive real axis. The internal ground-state factorization proves the needed finite-interval Dirichlet inequality. DLMF is a standard online reference, not an arXiv paper; no arXiv id is invented. The cited year is the access year. Independently rechecked by max2 on 2026-10-21 UTC (2026-10-22 Asia/Shanghai): complete primary sections for the Airy equation and real zero ordering, and 9.7.1, u_0=1, 9.7.5 with its sector. The standard DLMF a_1 is negative; the theorem uses its positive modulus. No new arXiv search is needed for this non-arXiv standard reference, and the assigned broad source search was not repeated.", "paper_id": "DLMF Chapter 9", "theorem_id": "9.2.1; 9.9(i); 9.7.1; 9.7.5", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.9", "https://dlmf.nist.gov/9.7"]}]
---

## statement
Let J be a positive integer, and let B_1,...,B_J be bounded strictly convex
open subsets of the plane with complete real-analytic embedded Jordan
boundaries and everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and Z_0>=0. Let C be the family

    B=s R B_j+v,  1<=j<=J,  s_0<=s<=s_1,
    R in SO(2),  |v|<=Z_0.

For B in C, K>0 and alpha in S^1, let U be the actual sound-soft total
field for the coefficient-one incident wave exp(iK alpha.x): it solves
(Delta+K^2)U=0 on the complete exterior, has zero trace on the complete
boundary, and U-exp(iK alpha.x) satisfies the outgoing two-dimensional
Sommerfeld condition. Let nu be the material-to-exterior normal,
kappa>0 the boundary curvature, ds positive arclength, and
w=K^(-1)partial_nu U. Put N=K^(1/3).

Let Ai be the standard real Airy function, characterized by Ai''(x)=x Ai(x)
and Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    beta=(sqrt(3)/2)a_1,   lambda=beta/2^(1/3).

The illuminated arc is I={alpha.nu<=0}. At a shadow point x, let
S_1(x),S_2(x) be the integrals of kappa^(2/3)ds along the two shadow
paths from the two tangencies to x. Define

    Gamma(x)=lambda min(S_1(x),S_2(x)) on shadow,
    Gamma(x)=0 on I.

Then, for every fixed eta in (0,1), there are C_eta,K_eta>0,
depending only on eta and the fixed family, such that

    integral_(boundary B) exp(2(1-eta)N Gamma)|w|^2 ds
                       <=C_eta K^(7/3), K>=K_eta,             (A)

uniformly in B and alpha. Thus the requested polynomial exponent can
be chosen to be 7/3 for every eta.

Here is the precise actual-source consumer. Fix k>0, d in S^1, and
let e be its counterclockwise quarter-turn. Define

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

A prime in these formulas denotes theta differentiation. Let B_j be
the bounded interiors of these support curves and put r_+=1+epsilon,
r_-=1. Let R_omega denote counterclockwise rotation by omega. Choose
once any sequence supplied by fact_id 459d8bd60c5aab79, indexed by all
sufficiently large integers m. Write its parameters as K=K_m,
L=K/k, E_K=log(2+K)/K, s_K,phi_K,psi_K, and set

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    A_+=L s_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-.

Thus the complete physical walls are L Y_j(S^1). There is a fixed
constant C_*>0 with |s_K-1|+|phi_K|+|psi_K|<=C_*E_K, and the sequence
has strict nesting and all the exact balance identities of 459d.
Define rho_(K,j)>0 by Y_j'=rho_(K,j)T. Let nu_j be the
material-to-exterior normal, so nu_j(LY_j(theta))=n(theta).
Let U_j be the independently solved sound-soft total field on the
complete exterior of A_j for the same unit plane exp(ikd.x), with
zero boundary trace and outgoing scattered part, and put

    w_j(theta)=partial_(nu_j)U_j(LY_j(theta))/k,
    ds_Y=rho_(K,j)(theta)dtheta,
    ell_j=intrinsic arclength distance on Y_j to {d.n<=0}.

The shadow in the next integral is {theta:d.n(theta)>0}.
For every compact interval I_0=[t_0,T_0] with
0<t_0<T_0<lambda r_+^(-2/3), and every finite Z>=0, put

    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

For all sufficiently large K this is defined for t in I_0, |z|<=Z.
The complete actual currents satisfy, for each j,

    lim_(R->infinity) limsup_(m->infinity)
       sup_(t in I_0, |z|<=Z)
       N^4 integral_(shadow,ell_j>R/N)
          exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y
       =0.                                                   (B)

The sequence is fixed before eta, I_0, Z, R or logarithmic cutoffs
are chosen. Both propagation paths and all actual incident/scattered
phases are retained. Conclusion (B) is precisely the full actual-shadow
tightness condition (T) in fact_id 4a6b18fc73ef4082. Its accepted
part A consequently applies with its exact canonical normalization.
No scalar sign throughout the subcritical interval, shadow lower
bound, cap eigenvalue estimate, supercritical comparison, pressure comparison
for all directions, or original uniqueness theorem is asserted here.

## proof

exec
/bin/bash -lc "sed -n '418,443p' ../fact_graph/facts/51d952a7eaff5c6e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
### 5. Exact transformations and uniformity over calC

If B=s R B_j+z, put alpha'=R^(-1)alpha and K'=Ks. Direct substitution
in the outgoing boundary problem gives

    u_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) u_(B_j,K',alpha')(y),
    w_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) w_(B_j,K',alpha')(y).                    (19)

The material-to-fluid normal transforms by R and arclength by s.
Multiplication by exp(iK alpha.z) is an orthogonal rotation of the
two real phase coordinates, preserving all eigenvalue bounds. A cap of
depth r on B corresponds to a cap of depth r/s on B_j, which contains
one of depth r/s_1. Also K'=Ks is between s_0K and s_1K. Applying the
fixed-body result with depth r/s_1 and using finiteness of the list
proves (1)--(2) uniformly throughout calC. More explicitly, if its
constants for B_j are c_j,C_j,M_j,K_(0,j), take

    c=s_0 min_j c_j,  C=s_1 max_j C_j,
    M=s_1 max_j M_j,  K_0=max(1,(max_j K_(0,j))/s_0).

No arbitrary variation of analytic
norms or unproved uniformity over an infinite-dimensional shape class is
being used.


exec
/bin/bash -lc "sed -n '1,98p' ../fact_graph/facts/842659e279146cc0.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 842659e279146cc0
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 4a6b18fc73ef4082, afc7bf50e4a69c17, 16c7be934476f547, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: []
---

## statement
## 1. Statement, physical normalization, and quantifiers

Fix k>0 and d in the unit circle of the plane, and let e be the
counterclockwise quarter-turn of d. Fix epsilon=1/1000 and
0<delta<=epsilon/40000. Define, for real theta,

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

A prime denotes theta differentiation. Let B_j be the bounded interiors
of these analytic strictly convex support curves. Choose ONCE any entire
balanced sequence furnished by fact_id 459d8bd60c5aab79 for these data.
For every sufficiently large integer m this gives K=K_m>0, L=K/k,
E=log(2+K)/K, real s_K>0, phi_K, psi_K, with one fixed C_*>0 such that

    |K_m-pi m/(161epsilon/60)|
        <=C_* log(2+pi m/(161epsilon/60)),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E.

For counterclockwise spatial rotation R_omega put

    A_+=L s_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)(theta)=s_K rho_+(theta+phi_K),
    rho_(K,-)(theta)=rho_-(theta+psi_K).

Thus the physical wall is L Y_j, Y_j'=rho_(K,j)T, the positive rescaled
arclength is ds_Y=rho_(K,j)dtheta, and closure(A_-) is contained in A_+.
This whole selection precedes every interval, angular cutoff, source
expansion order, tolerance and threshold used below.

For j=+,- let U_j be the independently solved total sound-soft field for
the SAME original coefficient-one plane exp(ikd.x):

    (Delta+k^2)U_j=0 in R^2\closure(A_j),
    U_j=0 on the complete boundary,
    U_j-exp(ikd.x) is outgoing in the two-dimensional Sommerfeld sense.

Let nu_j point from material into fluid; nu_j(LY_j(theta))=n(theta).
For a complex number v set Q(v)=(Re v,Im v)^T, and define

    q_j=partial_(nu_j)U_j,
    P_j(tau,a)=integral_(boundary A_j)
        exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
        tau>=0, a in S^1.

Here ds is exact positive physical arclength. The selected sequence has
P_+(0,a)=P_-(0,a) for every a, but equality of complete far fields is
neither an assumption nor a conclusion.

Let Ai be the standard Airy function, solving Ai''(x)=x Ai(x), with
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity.
Let a_1>0 be its smallest positive zero modulus, Ai(-a_1)=0, and put

    beta=sqrt(3)a_1/2, lambda=beta/2^(1/3),
    r_+=1+epsilon, r_-=1,
    b_r=(r/2)^(1/3), t_c(r)=lambda r^(-2/3).

The candidate conclusion is: for EVERY fixed compact interval
I=[t_0,T] with 0<t_0<=T<t_c(r_+), there are c_I,K_I>0 such that for
every selected K_m>=K_I, every t in I, and EVERY a in S^1,

    P_+(t K^(1/3)/L,a)-P_-(t K^(1/3)/L,a)
        >=c_I k^2 L K^(-4/3) I_2.                         (1)

I_2 is the real two by two identity, and inequalities are inequalities
of real quadratic forms. Constants may depend on the fixed geometry,
sequence bound C_*, k, and I, but not on m,t,a. A singleton I may be
enlarged to a compact interval with distinct endpoints inside the same
open subcritical interval; hence the proof may assume t_0<T.

For the proof write N=K^(1/3),

    w_j(theta)=q_j(LY_j(theta))/k,
    W_j=Q(w_j), V_j(theta)=exp(-iK d.Y_j(theta))w_j(theta),
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L)
       =integral exp(2sigma a.Y_j)(a.n)W_jW_j^T ds_Y,
    DeltaPi=Pi_+-Pi_-.

The demodulated V_j is an algebraic representation of the original
current. It does not change either physical incident phase.

## proof

codex
The cited facts support the current bounds with the required normalization and uniformity. So far, the forward argument accounts for both tangencies and both signed contributions. I’m checking the remaining matrix errors and the coverage of transverse and backward directions.
codex
The transverse and backward cap arguments provide uniform bounds for both real phases, including the stationary case \(a=-d\). The angular sectors cover all directions. I’m finishing the checks on constant order, fixed overlaps, and the prohibition rules before writing the verdict.
exec
/bin/bash -lc 'ls -ld /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
drwxr-xr-x 2 ddd ddd 4096 Oct 22 03:54 /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1

codex
The final constants are uniform over every selected \(K\), and both overlap citations apply on fixed intervals. I found no errors, gaps, or prohibition violations. I’m writing the verification JSON now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4e3b61c26646ce2a2a5566a50abb74d53c4bdf8
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4e3b61c26646ce2a2a5566a50abb74d53c4bdf8
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4e3b61c26646ce2a2a5566a50abb74d53c4bdf8
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a4e3b61c26646ce2a2a5566a50abb74d53c4bdf8
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T195417Z_9e56cf0cfbc1/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
96,229
{
  "verification_report": {
    "summary": "Verified the self-contained statement and the full proof in textual order. The cited native facts 459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, and 842659e279146cc0 match the geometry, normalization, hypotheses, and uniformity required at their respective uses. The source estimates extracted from predecessor proofs are explicitly present there; no conditional tightness assertion is improperly assumed. Sections 3–4 establish the global height bounds and the weighted positive signed-model margin. Sections 5–6 bound the complete illuminated and shadow contributions, including the squared remainder and its cross terms, with a decay rate fixed before the truncation order. Section 7 retains the original optical phases, controls both trace and complex-square encodings, and transports only the scalar geometric model; its relative error is uniformly absorbable for sufficiently small fixed sigma/K^(1/3). Sections 8–9 establish uniformly positive real-phase Gram matrices on fixed illuminated caps and pay the entire adverse signed contributions. The backward argument explicitly covers the stationary case a=-d. Section 11 selects constants in a valid order, covers every direction through the stated overlaps, and obtains one threshold for all sufficiently large members of the originally selected sequence. Both additional overlap citations are applied only on fixed intervals. Exact zero-weight balance is consistent with the construction and compact overlap; its absence from the new positive-weight estimates creates no gap. No prohibited source appeals, unsupported residual assumptions, undefined hypotheses, or new external-paper citations occur. The matrix conclusion (69), including directions and phase vectors depending on K, follows.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
