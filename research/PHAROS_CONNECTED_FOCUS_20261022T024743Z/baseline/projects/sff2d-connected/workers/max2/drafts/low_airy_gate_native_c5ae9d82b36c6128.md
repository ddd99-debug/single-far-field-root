---
fact_id: c5ae9d82b36c6128
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, 842659e279146cc0]
glossary_introduces: {}
external_refs: []
---

## statement
## 10. Main candidate theorem, with full quantifiers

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

## proof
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

## intuition
The complete positive deformation tensor yields an endpoint-weighted signed model margin. Full illumination and the entire shadow give a uniform small-t relative trace/complex-square error; the original physical phases are retained. Fixed illuminated transverse and backward matrix Grams pay the whole adverse walls, and finitely chosen constants combine all directions and weights on the same once-selected balanced sequence.
