# ROUND025 — Canonical Cross Residue, Herglotz Feature, and the N2 Rank Gate

## 0. Executive verdict

`TASK = ROUND025_CANONICAL_CROSS_RESIDUE_HERGLOTZ_N2_RANK_GATE`

`STATUS = N2_FEATURE_RANK_TWO_OPEN_AT_EXACT_MATRIX_IDENTITY`

The terminal alternative is **not** resolved: this round proves neither one-plane-wave uniqueness nor a coefficient-one physical counterexample. The unique project-level unproved arrow remains ROUND013 equation `(18.2-UNDECIDED)`. No Pair request is made and `pair_required=false`.

What is proved is the following complete checkpoint.

1. For every shell Dirichlet eigenfield,
   \[
   A_-q_-=A_+q_+,
   \qquad
   4\pi\iint_{\Gamma_-\times\Gamma_+}
   j_0(k|x-y|)q_-(x)\overline{q_+(y)}\,dS_xdS_y
   =\|A_+q_+\|_2^2.
   \]
   For an exact coefficient-one collision this common feature is
   \(-4\pi A\), and its squared norm is strictly positive.
2. Without an additional cross-boundary correspondence, every universal local finite-jet cross pairing natural under independent reparametrizations is zero. The displayed \(j_0\)-pairing is canonical precisely because it is nonlocal on the product boundary.
3. The shell DtN map has a positive \((z-k^2)^{-1}\) residue of rank \(\dim E_k(\Omega)\). Its cross blocks are nonzero finite-rank smoothing operators, so they provide no paired high-frequency principal-symbol obstruction.
4. The feature kernel is exactly the set of shell eigenfields extending to Dirichlet eigenfunctions of \(D_+\). In N2 the feature rank is therefore exactly one or two.
5. The frozen collision compiler satisfies \(JT=-4\pi F|_K\), with columns \(A\) and \(CA\). Rank one is an exact real nodal-extension/non-scattering mechanism and remains physically open. Rank two is also compatible with all presently available exact identities.
6. In rank two the remaining saturation test is
   \[
   \left|(F_+^2)(-d,d)\right|
   =\frac{4\pi}{k}\operatorname{Im}A(d,d).
   \tag{0.1}
   \]
   Equality is **equivalent to rank collapse**; it is not a new theorem, an easier route, or a replacement for `(18.2-UNDECIDED)`.

```mermaid
flowchart TD
    H["Canonical feature identity"] --> K["Feature-kernel theorem"]
    D["DtN residue: rank 2, smoothing"] --> K
    K --> R1["rank 1: real nodal extension; open"]
    K --> R2["rank 2: Delta_A > 0; open"]
    R1 --> P["ROUND013 (18.2) remains open"]
    R2 --> P
```

---

## 1. Byte ledger, authorized scope, and conventions

### 1.1 Byte ledger

All supplied bytes were rehashed before use.

| Authorized input | SHA-256 |
|---|---|
| ROUND025 prompt | `3ced7efd358dd95b6083f0c51c9c0809a01ad79665e3d6a2b41751238ef68477` |
| `PAIR011_TRUE_PLANE_WAVE_MASTER.md` | `16f2197583cdbfdfe6c08af8e0625893067bdbde4918d625bca76a9713d0afe7` |
| `ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md` | `17b3c1af34c7241fb18dc9499ef45dd3c4eaa2d8e0c23bf548ced991cb9639a8` |
| `ROUND013_PRIOR_ART_MAP.md` | `d518f4ca5bef1be10600774c08734376d5725878711a63ce645642ccb8d6e994` |
| `one-plane-wave-half-wavelength-slab(1).pdf` | `2a6d63da6f328b68227a3507a2f17cfcaaca5ae090ffd98fbfd7e358295bc7e8` |
| `ROUND020_THEORY_MASTER.md` | `3f674a782fed988d07ec92bb53d1b2434ea971879c9e3c7607be783c99173a91` |
| `ROUND020_STATE.json` | `5f101d5bf162a7415aabb92566fa2a99dc7f017e2b139e143fea4e9a159c6e02` |
| `ROUND021_WARD_BORDERED_MASTER.md` | `97577dc6a90d5de92fc0901bf0cdb01e61f47d1d8bdd97c5bf008320522ad613` |
| `ROUND021_STATE.json` | `06117d883c69b9e9969be11a068cef247459cac4cb3b32f33f8f464e457d2bff` |
| `ROUND023_SPHERICAL_SOURCE_CURRENT_GRAMIAN_MASTER.md` | `b9e429a6bdf9b4751dbc6163629e034df3d12f14f88c741171e837b6b62da5ae` |
| `ROUND023_STATE.json` | `c1c9e97457fb93b3ef52d9fa7dcf8771b55b5929721be740748f6d6ae16845bb` |
| `ROUND024_PHYSICAL_PHASE_CROSSING_W3_TRANSFER_MASTER.md` | `826c3853d585af9c5bd19b898fbfab21f589004a07787b4f820c073c9db57769` |
| `ROUND024_STATE.json` | `4ea910dcd1d2c18e626239e776dbd43e4f18d6bc6cd75da050682a1c1cfe5246` |

### 1.1.1 Complete twelve-item frozen ledger

The full inherited state is preserved verbatim in mathematical content:

1. ROUND013 equation (18.2-UNDECIDED) remains the unique project-level arrow.
2. In N2,
   \[
   \dim_{\mathbb C}E_k(\Omega)=2,\qquad
   E_{\mathbb C}=\operatorname{span}_{\mathbb C}\{U,\overline U\},\qquad
   E_{\mathbb R}=\operatorname{span}_{\mathbb R}\{\Re U,\Im U\},
   \]
   both Neumann trace maps are injective, \(Z=\{d\}\), and
   \[
   K=\operatorname{span}_{\mathbb C}\left\{
   \delta_d,\,
   \delta_{-d}-\frac{ik}{2\pi}\overline{A(-\,\cdot,d)}
   \right\}.
   \]
   The second generator is not the pure atom \(\delta_{-d}\).
3. ROUND024 refutes only
   \[
   \texttt{CURRENT\_W3\_OBSTRUCTION}
   \Longrightarrow
   \texttt{NO\_COEFFICIENT\_ONE\_PHYSICAL\_ROOT};
   \]
   it proves no counterexample and does not refute terminal uniqueness.
4. At the concentric calibration,
   \[
   (DI[P_n])_n=\frac{c^2yb_n}{x}P_n\ne0
   \qquad(n\ge1),
   \]
   so the ROUND023 \(P_n\) are not actual collision tangents.
5. SPHERICAL_ALLMODE_PHASE_CROSSING remains proved only in its exact concentric scope.
6. General pointwise phase crossing remains open at the typed cross-boundary locality/full-paired-block arrow.
7. The frozen current-W3 inverse growth is
   \[
   \frac{Ma_M}{b_{M+1}}
   \sim
   \frac{8}{\pi xy^2}M^3
   \left(\frac4{y^2}\right)^M(M!)^2.
   \]
8. Ordinary analytic strip loss, finite Sobolev loss, and finite-order PDO reweighting do not repair that frozen sequence.
9. The nine-part candidate-specific reopen theorem remains only sufficient; no candidate satisfies it, and no candidate search is authorized.
10. The half-wavelength theorem includes equality:
    \[
    \text{equal far fields and }kW_d(D_1\cup D_2)\le\pi
    \Longrightarrow D_1=D_2.
    \]
11. Visible same-tangent ownership seams are excluded only in the exact ROUND010 scope; hidden seams and the strict-nested problem remain open.
12. pair_required=false.

No predecessor claim is enlarged.

### 1.2 Geometry, normals, and traces

Let

\[
\Omega=D_+\setminus\overline{D_-},
\qquad \Gamma_\pm=\partial D_\pm.
\]

Both obstacle normals \(\nu_\pm\) point from the obstacle into its physical exterior. Hence

\[
n_\Omega=-\nu_-\quad\hbox{on }\Gamma_-,
\qquad
n_\Omega=+\nu_+\quad\hbox{on }\Gamma_+.
\tag{1.1}
\]

For a shell eigenfield \(U\), put

\[
q_-=\partial_{\nu_-}U,
\qquad q_+=\partial_{\nu_+}U.
\]

Thus its shell conormal vector is \((-q_-,q_+)\). We use the fundamental solution

\[
\Phi_k^+(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},
\qquad (\Delta_x+k^2)\Phi_k^+(x,y)=-\delta_y.
\tag{1.2}
\]

For the obstacle-normal single layer \(S_\Gamma q=\int_\Gamma\Phi_k^+q\,dS\),

\[
\gamma^{\rm ext}S_\Gamma q=\gamma^{\rm int}S_\Gamma q,
\qquad
\partial_\nu^{\rm ext}S_\Gamma q-
\partial_\nu^{\rm int}S_\Gamma q=-q.
\tag{1.3}
\]

Equivalently, \(\partial_\nu^{\rm int}S q-\partial_\nu^{\rm ext}S q=q\).

### 1.3 Pairings and far-field dictionaries

All Hilbert inner products are linear in the first slot:

\[
\langle f,g\rangle_{\mathbb S^2}
=\int_{\mathbb S^2}f(\theta)\overline{g(\theta)}\,dS_\theta.
\tag{1.4}
\]

The conjugate-linear-first convention conjugates every displayed cross integral but leaves every real norm and rank conclusion unchanged.

Define

\[
(A_\Gamma q)(\theta)
=\int_\Gamma e^{-ik\theta\cdot x}q(x)\,dS_x.
\tag{1.5}
\]

There are two common far-field normalizations:

| Dictionary | Radiating asymptotic | Single-layer far field | Sound-soft total trace relation |
|---|---|---|---|
| FF1, frozen here | \(u^s=e^{ikr}r^{-1}(u^\infty+O(r^{-1}))\) | \((S_\Gamma q)^\infty=(4\pi)^{-1}A_\Gamma q\) | \(A_\Gamma q=-4\pi u^\infty\) |
| FF2 | \(u^s=e^{ikr}(4\pi r)^{-1}(\widetilde u^\infty+O(r^{-1}))\) | \((S_\Gamma q)^{\widetilde\infty}=A_\Gamma q\) | \(A_\Gamma q=-\widetilde u^\infty\) |

Thus \(\widetilde u^\infty=4\pi u^\infty\). In FF1 the scattering operator is

\[
\mathsf S=I+\alpha F,
\qquad \alpha=\frac{ik}{2\pi},
\tag{1.6}
\]

whereas in FF2 it is \(I+ik\widetilde F/(8\pi^2)\). The invariant conclusion below is the same; the frozen compiler constant is

\[
c_F=-4\pi.
\tag{1.7}
\]

### 1.4 Sobolev types

For a smooth shell, eigenfields and their conormals are smooth. The invariant weak types are

\[
E_k(\Omega)\subset H_0^1(\Omega),
\qquad q_\pm\in H^{-1/2}(\Gamma_\pm),
\]

and

\[
A_\pm:H^{-1/2}(\Gamma_\pm)\longrightarrow
C^\infty(\mathbb S^2)
\tag{1.8}
\]

via distributional duality with the smooth plane-wave trace. For disconnected boundaries, the boundary spaces are direct sums and every feature is the sum over components; no componentwise identity is inferred.

---

## 2. H0 — the canonical Herglotz feature identity

### 2.1 First proof: Green's second identity

Let \(U\in E_k(\Omega)\), so \((\Delta+k^2)U=0\) and \(U|_{\partial\Omega}=0\). For \(v_\theta=e^{-ik\theta\cdot x}\), Green's second identity and (1.1) give

\[
\begin{aligned}
0
&=\int_{\partial\Omega}v_\theta\partial_{n_\Omega}U\,dS\\
&=-\int_{\Gamma_-}e^{-ik\theta\cdot x}q_-(x)\,dS_x
  +\int_{\Gamma_+}e^{-ik\theta\cdot x}q_+(x)\,dS_x.
\end{aligned}
\]

Therefore, for every \(\theta\in\mathbb S^2\),

\[
\boxed{A_-q_-=A_+q_+.}
\tag{HG-025}
\]

The same calculation is valid in the \(H^{-1/2},H^{1/2}\) duality.

### 2.2 Independent proof: layer representation

Green representation with (1.2) gives

\[
U=S_{\Gamma_+}q_+-S_{\Gamma_-}q_-
\quad\hbox{in }\Omega,
\tag{2.1}
\]

while the same boundary integral has no source singularity for \(x\notin\overline\Omega\) and equals zero there by Green's formula. In the unbounded exterior its FF1 far field is

\[
\frac1{4\pi}(A_+q_+-A_-q_-),
\]

which vanishes. This independently proves (HG-025), including its sign and normalization.

### 2.3 Exact cross Gram

By (HG-025),

\[
\langle A_-q_-,A_+q_+\rangle
=\|A_+q_+\|_2^2\ge0.
\]

Since

\[
\int_{\mathbb S^2}e^{-ik\theta\cdot(x-y)}\,dS_\theta
=4\pi j_0(k|x-y|),
\qquad j_0(t)=\frac{\sin t}{t},
\]

Fubini for smooth traces, or tensor-product distributional duality in the weak setting, yields

\[
\boxed{
4\pi\int_{\Gamma_-}\int_{\Gamma_+}
j_0(k|x-y|)q_-(x)\overline{q_+(y)}\,dS_xdS_y
=\|A_+q_+\|_2^2.
}
\tag{HG-GRAM-025}
\]

This is a positive semidefinite **nonlocal** identity. It gives neither a pointwise sign nor a pointwise phase correspondence.

### 2.4 Coefficient-one physical normalization and strict positivity

For a sound-soft obstacle, write \(U=p_d+u^s\), \(p_d=e^{ikd\cdot x}\), and \(q=\partial_\nu U\). Exterior Green representation and the zero exterior representation of the entire plane wave give

\[
u^s=-S_\Gamma q.
\tag{2.2}
\]

Thus, in FF1,

\[
A_\Gamma q=-4\pi u^\infty.
\tag{2.3}
\]

For an exact collision with common measured column \(A=u^\infty(\cdot,d)\),

\[
A_-q_-=A_+q_+=-4\pi A,
\tag{2.4}
\]

and hence

\[
\|A_+q_+\|_2^2=16\pi^2\|A\|_2^2.
\tag{2.5}
\]

If \(A=0\), Rellich uniqueness in the connected exterior gives \(u^s=0\). The sound-soft boundary condition would then force the nowhere-zero function \(e^{ikd\cdot x}\) to vanish on a nonempty boundary. This is impossible, so

\[
\boxed{\|A_+q_+\|_2^2=16\pi^2\|A\|_2^2>0.}
\tag{2.6}
\]

The coefficient-one hypothesis is essential. Nonzero conormals alone do not imply positivity; §11.2 gives an exact Herglotz countertest.

`H0_DECISION = GENERAL_HERGLOTZ_CROSS_GRAM_PROVED`.

---

## 3. L0 — naturality and the local cross-boundary no-go

Represent the two boundaries by independent embedded manifolds

\[
e_\pm:M_\pm\hookrightarrow\mathbb R^3,
\qquad e_\pm(M_\pm)=\Gamma_\pm,
\]

with independent reparametrizations \((\phi_-,\phi_+)\in
\operatorname{Diff}(M_-)\times\operatorname{Diff}(M_+)\). A universal local cross density is required to be bilinear or sesquilinear of bidegree \((1,1)\), germ-local, finite-jet, natural under this product action, and defined without a supplied map \(M_-\to M_+\), common base, foliation, or relation.

### 3.1 No-go theorem

Let \(X=M_-\sqcup M_+\). Extend \(q_-\) by zero on \(M_+\), and \(q_+\) by zero on \(M_-\). Any finite-order local bilinear density on one base is a fiber map

\[
b:J^rL_-\times_XJ^sL_+\longrightarrow |\Lambda|^2T^*X.
\]

At \(x\in M_-\), the entire jet of the extended \(q_+\) is zero, so bilinearity gives \(b_x(j^rq_-,0)=0\). At \(x\in M_+\), the other jet is zero. Thus \(b\equiv0\).

Equivalently, a local Schwartz kernel is supported on

\[
\Delta_X=\Delta_{M_-}\sqcup\Delta_{M_+},
\]

which is disjoint from the cross block \(M_-\times M_+\). Peetre–Slovák regular locality reduces the nonlinearly phrased version locally to finite jets, so it offers no escape.

If the output is placed on an auxiliary two-manifold \(B\), reading both jets requires maps

\[
\kappa_-:B\to M_-,
\qquad \kappa_+:B\to M_+.
\]

Those maps are exactly the additional cross-boundary correspondence that the universal construction was forbidden to assume. Even if \(M_-=M_+\), the same-label diagonal is preserved only by the diagonal subgroup \(\phi_-=\phi_+\), not by independent diffeomorphisms.

### 3.2 Why Euclidean embedding does not repair locality

The ambient geometry constructs natural two-point functions such as

\[
|e_-(x)-e_+(y)|,
\quad \nu_-(x)\cdot\nu_+(y),
\quad j_0(k|e_-(x)-e_+(y)|),
\]

but it does not select \(y\) for a given \(x\).

- **Nearest point:** let \(D_+=B_R(0)\) and \(D_-=B_a(ae_1)\) with \(2a<R\). The point \(0\in\Gamma_-\) is distance \(R\) from every point of \(\Gamma_+\), so the nearest set is all of \(\Gamma_+\), even for analytic spheres.
- **Normal exponential:** \(E(y,t)=e(y)+t\nu(y)\) loses local invertibility at \(\det(I-tS_y)=0\). Nonconvex outer boundaries also create tangential hits, multiple hits, and branch switching. Selecting the first hit is global, not finite-jet local.
- **Topology and components:** a solid torus may lie strictly inside a ball, and two small balls may lie inside one large ball. Strict nesting therefore gives neither a boundary diffeomorphism nor a component matching.

The allowed replacement is the product-kernel functional (HG-GRAM-025). It is invariant under independent reparametrizations and nonzero in general, but it is nonlocal because changing data on any remote patch can change the integral.

\[
\boxed{\texttt{UNIVERSAL_LOCAL_CROSS_PAIRING_NOGO_PROVED}.}
\]

The local candidate line refuted by this no-go is:

\[
\boxed{\text{strict nesting plus Euclidean embedding automatically selects a canonical smooth cross-boundary diagonal}.}
\tag{3.1}
\]

---

## 4. D0 — block DtN relation and Laurent residue

Put \(A_D=-\Delta_D\), \(\lambda=k^2\), and

\[
E=\ker(A_D-\lambda),\qquad m=\dim_{\mathbb C}E.
\]

Let

\[
\mathcal H_D=H^{1/2}(\Gamma_-)\oplus H^{1/2}(\Gamma_+),
\qquad
\mathcal H_N=H^{-1/2}(\Gamma_-)\oplus H^{-1/2}(\Gamma_+).
\]

The dual pairing \([f,g]_{\partial\Omega}\) is linear in \(f\). For \(z\notin\sigma_D(\Omega)\), solve

\[
(A_D-z)u_z=0,
\qquad \gamma_Du_z=f,
\]

and define the shell-normal DtN map \(\Lambda^\Omega(z)f=\gamma_N^\Omega u_z\).

### 4.1 Resonant relation and exact Laurent sign

At all \(z\), including eigenvalues, the correct object is the linear relation

\[
\mathscr D^\Omega(z)=
\{(f,g):\exists u,\ (A_D-z)u=0,\ \gamma_Du=f,\ \gamma_N^\Omega u=g\}
\subset\mathcal H_D\times\mathcal H_N.
\tag{4.1}
\]

Take an \(L^2(\Omega)\)-orthonormal basis \(\{\phi_a\}_{a=1}^m\) of \(E\), and set \(t_a=\gamma_N^\Omega\phi_a\). Green's identity gives

\[
(z-\lambda)(u_z,\phi_a)_\Omega=[f,t_a]_{\partial\Omega}.
\tag{4.2}
\]

Therefore

\[
P(z)f=\frac1{z-\lambda}\sum_{a=1}^m
\phi_a[f,t_a]+P_{\rm hol}(z)f,
\]

and

\[
\boxed{
\Lambda^\Omega(z)=\frac{R^\Omega}{z-\lambda}
+\Lambda^\Omega_{\rm hol}(z),
\qquad
R^\Omega f=\sum_{a=1}^m t_a[f,t_a].
}
\tag{4.3}
\]

Thus the literal \((z-\lambda)^{-1}\) residue is positive:

\[
[f,R^\Omega f]=\sum_a|[f,t_a]|^2\ge0.
\tag{4.4}
\]

Here the boundary adjoint is a pivot adjoint, not an untyped Hilbert-space
star. For \(T=\gamma_N^\Omega|_E:E\to\mathcal H_N\), define

\[
T^\sharp:\mathcal H_D\to E,\qquad
T^\sharp f=\sum_a\phi_a[f,t_a],
\qquad
(T^\sharp f,\phi)_E=[f,T\phi]_{\partial\Omega}.
\tag{4.4a}
\]

Then \(R^\Omega=TT^\sharp\). For an individual boundary trace \(q\), the
notation \(q^\sharp\) means the functional \(q^\sharp f=[f,q]\).
An ordinary star below is reserved for an adjoint between stated Hilbert
spaces.

With denominator \((\lambda-z)^{-1}\) the coefficient is \(-R^\Omega\). A Weyl function convention \(M=-\Lambda^\Omega\) consequently has the positive form \(M=A+R^\Omega/(\lambda-z)\); the two functions must not be identified without this sign dictionary.

At resonance,

\[
\boxed{
\begin{aligned}
\operatorname{dom}\mathscr D^\Omega(\lambda)
 &=\{f:[f,t_a]=0\ \forall a\}=\ker R^\Omega,\\
\operatorname{mul}\mathscr D^\Omega(\lambda)
 &=\operatorname{span}\{t_a\}_{a=1}^m,
\end{aligned}}
\tag{4.5}
\]

and

\[
\mathscr D^\Omega(\lambda)=
\{(f,\Lambda^\Omega_{\rm hol}(\lambda)f+t):
f\in\ker R^\Omega,\ t\in\gamma_N^\Omega E\}.
\tag{4.6}
\]

This is a selfadjoint linear relation in the natural boundary pivot; its Cauchy-data graph is Lagrangian for the Green symplectic form.

### 4.2 Every normal dictionary and every block sign

Let

\[
S=\operatorname{diag}(-I,+I),
\qquad
Q\phi=(Q_-\phi,Q_+\phi)
=(\partial_{\nu_-}\phi,\partial_{\nu_+}\phi).
\]

Then \(T^\Omega=SQ\). Define

\[
\mathcal Q=QQ^\sharp=\sum_a q_a\otimes q_a^\sharp,
\qquad q_a=(q_{-,a},q_{+,a}).
\]

The shell residue is

\[
R^\Omega=S\mathcal Q S.
\tag{4.7}
\]

In block order \((-,+)\):

\[
R^\Omega=
\begin{pmatrix}
+\sum q_{-,a}\otimes q_{-,a}^\sharp&-\sum q_{-,a}\otimes q_{+,a}^\sharp\\
-\sum q_{+,a}\otimes q_{-,a}^\sharp&+\sum q_{+,a}\otimes q_{+,a}^\sharp
\end{pmatrix}.
\tag{4.8}
\]

If only the Neumann **output** is converted to obstacle normals, then

\[
\Lambda^\nu=S\Lambda^\Omega,
\qquad R^\nu=SR^\Omega=\mathcal Q S,
\]

so

\[
R^\nu=
\begin{pmatrix}
-\sum q_{-,a}\otimes q_{-,a}^\sharp&+\sum q_{-,a}\otimes q_{+,a}^\sharp\\
-\sum q_{+,a}\otimes q_{-,a}^\sharp&+\sum q_{+,a}\otimes q_{+,a}^\sharp
\end{pmatrix}.
\tag{4.9}
\]

This literal obstacle-output matrix is selfadjoint only for the signed Green pairing \([f,Sq]\). If one also converts the oriented dual input, the conjugated matrix \(S\Lambda^\Omega S\) has residue \(\mathcal Q\), with all four unsigned \(q_\alpha\otimes q_\beta^\sharp\) blocks. These three dictionaries prevent a hidden sign change.

### 4.3 Basis independence, rank, smoothing, and symbol

Writing \(T=\gamma_N^\Omega|_E\), (4.3) is \(R^\Omega=TT^\sharp\), so it is invariant under every unitary basis change. For a nonorthonormal basis one must insert the inverse interior Gram matrix; the bare sum is not invariant.

The full Neumann trace \(T:E\to\mathcal H_N\) is injective by boundary Cauchy uniqueness. Hence

\[
\boxed{\operatorname{rank}R^\Omega=m.}
\tag{4.10}
\]

Every cross block is finite rank. For \(C^\infty\) separated boundaries, every \(q_{\pm,a}\) is smooth, so

\[
R_{-+},R_{+-}\in\Psi^{-\infty},
\qquad
R_{\alpha\beta}:H^s(\Gamma_\beta)\to H^t(\Gamma_\alpha)
\quad\forall s,t.
\tag{4.11}
\]

Indeed the full off-diagonal DtN blocks are smoothing because there is no boundary diagonal between \(\Gamma_-\) and \(\Gamma_+\). Consequently

\[
\boxed{\sigma_{\rm pr}(R_{-+})=\sigma_{\rm pr}(R_{+-})=0.}
\tag{4.12}
\]

This does not make the cross residue zero. In the frozen N2 slice both \(Q_-\) and \(Q_+\) are injective on the two-dimensional \(E\); hence every cross block in (4.8)–(4.9) has rank exactly two.

The diagonal principal symbols are instead

\[
\sigma_1(\Lambda^\Omega)=\operatorname{diag}(|\xi_-|,|\xi_+|),
\qquad
\sigma_1(\Lambda^\nu)=\operatorname{diag}(-|\xi_-|,+|\xi_+|).
\tag{4.13}
\]

The latter sign is merely the inner-wall normal reversal. Without a cross-boundary canonical relation there is no paired covector on which to compare these diagonal symbols. A finite-rank smoothing residue therefore yields no full paired high-frequency principal-symbol obstruction.

### 4.4 Compression to the Herglotz feature

For \(J=A_-Q_-=A_+Q_+\) on \(E\), put

\[
C_{-+}=\sum_aq_{-,a}\otimes q_{+,a}^\sharp.
\]

For \(A_\pm:\mathcal H_{N,\pm}\to L^2(\mathbb S^2)\), define the boundary
pivot adjoint by

\[
[A_\pm^\sharp h,q]_{\Gamma_\pm}
=\langle h,A_\pm q\rangle_{\mathbb S^2},
\qquad
A_\pm^\sharp:L^2(\mathbb S^2)\to\mathcal H_{D,\pm}.
\tag{4.13a}
\]

Then

\[
A_-C_{-+}A_+^\sharp=JJ^*,
\]

and therefore

\[
\boxed{
A_-R^\Omega_{-+}A_+^\sharp=-JJ^*,
\qquad
A_-R^\nu_{-+}A_+^\sharp=+JJ^*.
}
\tag{4.14}
\]

Here \(J^*\) is the ordinary Hilbert adjoint
\(L^2(\mathbb S^2)\to E\). The feature Gram on \(E\) is \(J^*J\).
Although \(R^\Omega\) has rank \(m\), \(J^*J\) has rank
\(\operatorname{rank}J\le m\). This is the exact firewall against identifying
the N2 boundary-residue rank with the N2 feature rank.

`D0_DECISION = BLOCK_DTN_CROSS_RESIDUE_PROVED`.

---

## 5. K0 — exact feature-kernel classification

Let

\[
E=E_k(\Omega),
\qquad J=A_+T_+=A_-T_-.
\]

Under the frozen smooth strict-nested hypotheses, with connected exterior of \(D_+\) and the frozen connected shell in N2,

\[
\boxed{
\ker J=
\left\{\phi\in E:
\begin{array}{l}
\exists\Psi\in H_0^1(D_+),\ (\Delta+k^2)\Psi=0\text{ in }D_+,\\
\Psi|_\Omega=\phi
\end{array}
\right\}.
}
\tag{KERNEL-025}
\]

### 5.1 First proof: outgoing layer, Rellich, jump, and weak gluing

Take \(\phi\in E\), \(q=T_+\phi\), and suppose \(J\phi=A_+q=0\). Let \(w=S^+_{\Gamma_+}q\). Its far field is zero, so Rellich and connectedness of \(\mathbb R^3\setminus\overline{D_+}\) give \(w=0\) outside \(D_+\). Single-layer continuity gives \(w|_{\Gamma_+}=0\), and (1.3) gives

\[
\partial_{\nu_+}^{\rm int}w=q.
\]

Thus \(w\) and \(\phi\) have equal zero Dirichlet data and equal Neumann data on \(\Gamma_+\). Boundary Cauchy uniqueness followed by interior unique continuation yields \(w=\phi\) in the connected shell. Since the source surface is only \(\Gamma_+\), \(w|_{D_+}\in H_0^1(D_+)\) solves Helmholtz across \(\Gamma_-\). Set \(\Psi=w|_{D_+}\).

Conversely, if such \(\Psi\) exists, Green's identity in \(D_+\) against every plane wave gives

\[
\int_{\Gamma_+}e^{-ik\theta\cdot x}\partial_{\nu_+}\Psi\,dS=0.
\]

Since its outer trace is \(T_+\phi\), this is \(J\phi=0\).

### 5.2 Independent proof: Runge/Fredholm annihilator and Cauchy uniqueness

Let \(\mathcal T\) be the set of Dirichlet traces on \(\Gamma_+\) of interior Helmholtz solutions in \(D_+\). Under the connected-exterior hypothesis, Herglotz Runge approximation is dense in the \(H^1(D_+)\)-solution topology, hence after tracing in the \(H^{1/2}(\Gamma_+)\) topology on \(\mathcal T\). The Fredholm alternative at the possibly resonant value \(k^2\) gives

\[
\mathcal T=
\{f:\langle f,\partial_{\nu_+}\psi\rangle=0
\text{ for every }\psi\in E_k(D_+)\}.
\]

Hence \(J\phi=0\) says that \(q=T_+\phi\) lies in the annihilator of \(\mathcal T\), namely the finite-dimensional normal-trace space

\[
q=\partial_{\nu_+}\Psi
\quad\text{for a unique }\Psi\in E_k(D_+).
\]

The uniqueness follows from injectivity of the full Cauchy trace on Dirichlet eigenfunctions. Equal Cauchy data for \(\Psi\) and \(\phi\) on \(\Gamma_+\) then give \(\Psi|_\Omega=\phi\). The reverse implication is again the one-line Green orthogonality. This proof does not invoke the outgoing layer or its jump.

### 5.3 Scope and consequences

- At Lipschitz regularity, conormals and jumps are weak/non-tangential; no pointwise jump should be asserted. The frozen \(C^\infty\) setting is ample.
- Rellich needs the unbounded exterior component. The proof applies on every shell component meeting an outer boundary component; the displayed global theorem uses the frozen connected shell. For a disconnected shell with a component not meeting \(\Gamma_+\), the global equality is not asserted without an additional continuation argument. Multiple boundary components are otherwise handled by direct sums and this component condition.
- The proof never inverts the resonant interior Dirichlet problem. If \(k^2\in\sigma_D(D_+)\), the kernel may be nonzero.
- If \(k^2\notin\sigma_D(D_+)\), then
  \[
  \boxed{J\text{ is injective}.}
  \tag{5.1}
  \]
- For the physical coefficient-one field \(U\), \(JU=-4\pi A\ne0\) by §2.4. Thus, when \(\dim_\mathbb CE=2\),
  \[
  \boxed{\operatorname{rank}J\in\{1,2\}.}
  \tag{5.2}
  \]

`K0_DECISION = N2_FEATURE_KERNEL_CHARACTERIZED`.

---

## 6. C0 — collision-kernel/far-field compiler

In the frozen N2 setting, let

\[
\begin{aligned}
K&=\ker_{\mathcal D'(\mathbb S^2)}(F_+-F_-)
=\operatorname{span}_{\mathbb C}\{g_0,g_1\},\\
g_0&=\delta_d,\\
g_1&=\delta_{-d}-\alpha\,CA,
\qquad \alpha=\frac{ik}{2\pi},\\
(Cf)(\theta)&=\overline{f(-\theta)},
\qquad A=F_+g_0=F_-g_0.
\end{aligned}
\tag{6.1}
\]

Here \(C\) is anti-linear, \(C^2=I\), and the smooth tail \(-\alpha CA\) is mandatory. Let \(T:K\to E\) be the frozen collision-to-shell map, so \(Tg_0=U\), \(Tg_1=\overline U\); in N2 it is an isomorphism.

### 6.1 Exact compiler constant

For every \(g\in K\), the two scattered fields have the same exterior Cauchy data, and the common total field restricted to the shell is \(Tg\). Applying (2.3) on \(\Gamma_+\) gives

\[
\boxed{
JTg=-4\pi F_+g=-4\pi F_-g.
}
\tag{JT-F-025}
\]

Thus \(c_F=-4\pi\) in FF1, and \(c_F=-1\) in FF2.

### 6.2 Independent time-reversal derivation of the second column

The exact lossless time-reversal relation is

\[
\mathsf S C\mathsf S=C,
\qquad \mathsf S=I+\alpha F.
\tag{6.2}
\]

Anti-linearity matters: \(\overline\alpha=-\alpha\). Therefore

\[
C\mathsf Sg_0
=C(g_0+\alpha A)
=\delta_{-d}-\alpha CA
=g_1.
\]

Using (6.2),

\[
\mathsf Sg_1=\mathsf SC\mathsf Sg_0=Cg_0=\delta_{-d}.
\]

Since \(\mathsf Sg_1=g_1+\alpha Fg_1\), it follows, without assumption, that

\[
\boxed{Fg_0=A,\qquad Fg_1=CA.}
\tag{6.3}
\]

Consequently

\[
[F|_K]_{(g_0,g_1)\to(A,CA)}=I_2
\quad\text{when }A,CA\text{ are independent},
\tag{6.4}
\]

and it is the row \([1\ \lambda]\) when \(CA=\lambda A\). Multiplying by \(-4\pi\) gives the corresponding \(JT\) matrices.

The individual scattering map has

\[
[\mathsf S:K\to CK]_{(g_0,g_1)\to(Cg_0,Cg_1)}
=P=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\tag{6.5}
\]

because \(\mathsf Sg_0=Cg_1\) and \(\mathsf Sg_1=Cg_0\). The relative scattering operator \(\mathsf S_+^*\mathsf S_-\) fixes every \(g\in K\), so its restricted matrix is \(I_2\). These are identities on the distributional rigging, not claims that the atoms form an \(L^2\) eigenspace.

---

## 7. R1 — N2 feature rank one

Assume \(\dim_\mathbb CE=2\) and \(\operatorname{rank}J=1\). Put \(B=CA\). Then

\[
B=\lambda A,
\qquad |\lambda|=1,
\qquad \lambda=e^{i\beta},
\tag{7.1}
\]

and conversely (7.1) implies rank one. This is equality in Cauchy–Schwarz together with \(C^2=I\).

The exact kernels are

\[
\ker J=\operatorname{span}_{\mathbb C}\{\overline U-\lambda U\},
\qquad
\ker(F|_K)=\operatorname{span}_{\mathbb C}\{h\},
\quad h=g_1-\lambda g_0.
\tag{7.2}
\]

Since \(J(\overline\phi)=C(J\phi)\), \(\ker J\) is conjugation invariant. Moreover

\[
\phi_R=i e^{-i\beta/2}(\overline U-\lambda U)
\tag{7.3}
\]

is nonzero and real. KERNEL-025 extends \(\phi_R\) to a real \(\Psi\in E_k(D_+)\), and \(\Gamma_-\) lies in its interior nodal set. The normal trace cannot vanish identically on that wall, so the restriction to the inner domain is nontrivial; in the connected smooth setting rank one forces

\[
k^2\in\sigma_D(D_+)\cap\sigma_D(D_-).
\tag{7.4}
\]

On the incidence side,

\[
h=\delta_{-d}-\lambda\delta_d-\alpha\lambda A,
\qquad F_\pm h=0,
\tag{7.5}
\]

and

\[
\mathsf Sh=h,
\qquad Ch=-\overline\lambda h.
\tag{7.6}
\]

Thus \(i e^{-i\beta/2}h\) is \(C\)-real. Rank one is exactly a real common non-scattering **generalized** incidence and exactly an outer Dirichlet eigenfunction with the inner boundary as a nodal wall.

### 7.1 Full physical attack

Every requested invariant was tested, but none excludes this mechanism.

- The Ward/optical theorem gives
  \[
  A(d)-\overline{A(d)}=\alpha\|A\|^2,
  \]
  which is compatible with \(CA=\lambda A\).
- Reciprocity gives the compatible point relations
  \[
  \overline{A(-d,d)}=\lambda A(d,d),
  \qquad
  \overline{A(d,d)}=\lambda A(-d,d).
  \]
- Unitarity permits non-scattering Herglotz channels at interior eigenfrequencies. It does not make \(F\) injective on generalized incidences.
- The incoming/outgoing comparison preserves, rather than deletes, the exact smooth tail \(-\alpha\lambda A\) in (7.5). Hence \(h\) is not a pure second plane wave and does not contradict the frozen atom set \(Z=\{d\}\).
- Real analyticity and nodal geometry permit real entire Helmholtz fields with two nodal walls; the radial double-zero example in §11.2 proves PDE compatibility, though not a coefficient-one counterexample.
- The half-wavelength theorem only says that a distinct exact physical pair must obey
  \[
  kW_d(D_+)>\pi.
  \tag{7.7}
  \]
  It does not prohibit the rank-one nodal extension beyond that range.

Therefore rank one is not excluded and no coefficient-one collision is constructed. The branch-level physical question—whether the self-consistent channel (7.5) can occur in an actual N2 collision—is only a restatement inside ROUND013 `(18.2-UNDECIDED)`, not a new project-level arrow.

`R1_DECISION = PDE_COMPATIBLE_EXACT_COUNTERMECHANISM; PHYSICAL_REALIZATION_OR_EXCLUSION_OPEN`.

---

## 8. R2 — N2 feature rank two

Assume \(A\) and \(B=CA\) are independent. Then

\[
J:E\xrightarrow{\cong}V=\operatorname{span}_{\mathbb C}\{A,B\},
\qquad
J(U)=-4\pi A,
\qquad
J(\overline U)=-4\pi B,
\tag{8.1}
\]

and

\[
J(\overline\phi)=C_VJ(\phi).
\tag{8.2}
\]

In the frame \((A,B)\),

\[
C_V(z_1A+z_2B)=\overline{z_2}A+\overline{z_1}B.
\tag{8.3}
\]

### 8.1 Gram, determinant, trace, and antiunitary invariants

Let

\[
a=\|A\|^2>0,
\qquad c=\langle A,B\rangle=p+iq.
\]

The raw linear-first Gram matrix and its coordinate Hermitian matrix are

\[
G_{\rm raw}=(\langle e_i,e_j\rangle)
=\begin{pmatrix}a&c\\\overline c&a\end{pmatrix},
\qquad
G_{\rm coord}=
\begin{pmatrix}a&\overline c\\c&a\end{pmatrix}.
\tag{8.4}
\]

Both have

\[
\operatorname{tr}G=2a,
\qquad
\det G=\Delta_A=a^2-|c|^2,
\qquad
\sigma(G)=\{a+|c|,a-|c|\}.
\tag{8.5}
\]

Therefore

\[
\boxed{
\Delta_A=0\iff\operatorname{rank}J=1,
\qquad
\Delta_A>0\iff\operatorname{rank}J=2.
}
\tag{8.6}
\]

For real coordinates \((x_1,y_1,x_2,y_2)\) with \(z_j=x_j+iy_j\), the full realification is

\[
G_{\mathbb R}=
\begin{pmatrix}
a&0&p&q\\
0&a&-q&p\\
p&-q&a&0\\
q&p&0&a
\end{pmatrix}.
\tag{8.7}
\]

Its trace is \(4a\), determinant \(\Delta_A^2\), and eigenvalues are \(a\pm|c|\), each twice. The real matrix of \(C_V\) is

\[
C_{\mathbb R}=
\begin{pmatrix}
0&0&1&0\\
0&0&0&-1\\
1&0&0&0\\
0&-1&0&0
\end{pmatrix},
\tag{8.8}
\]

with

\[
C_{\mathbb R}^2=I,
\quad \operatorname{tr}C_{\mathbb R}=0,
\quad \det C_{\mathbb R}=1,
\quad C_{\mathbb R}^TG_{\mathbb R}C_{\mathbb R}=G_{\mathbb R}.
\tag{8.9}
\]

Under \(A\mapsto e^{i\gamma}A\), \(c\mapsto e^{2i\gamma}c\), while \(a,|c|,\Delta_A\) are invariant. The fixed real space

\[
V^{C_V}=\{zA+\overline z\,B:z\in\mathbb C\}
\]

has real dimension two, and \(J:E_{\mathbb R}\to V^{C_V}\) is an isomorphism.

The exact compiler matrix is

\[
[JT]_{(g_0,g_1)\to(A,B)}=-4\pi I_2,
\]

with complex determinant \(16\pi^2\), complex trace \(-8\pi\), real determinant \(256\pi^4\), and real trace \(-16\pi\). For (6.5), \(\det_\mathbb CP=-1\), \(\operatorname{tr}_\mathbb CP=0\); its realification has determinant \(1\) and trace \(0\).

### 8.2 Ward and cokernel matrices

Because \(g_p\in\mathcal D'(\mathbb S^2)\), the next expression is not an
\(L^2\) pairing. For \(h\in C^\infty(\mathbb S^2)\) and
\(g\in\mathcal D'(\mathbb S^2)\), define the linear-first rigged pairing

\[
\langle h,g\rangle_\times
:=\overline{\langle g,\overline h\rangle_{\mathcal D',\mathcal D}}.
\tag{8.9a}
\]

It agrees with the \(L^2\) pairing when \(g\) is smooth and satisfies
\(\langle h,\delta_\omega\rangle_\times=h(\omega)\). Let

\[
f=A(d,d),
\qquad b=A(-d,d),
\qquad H_{pq}=\langle Fg_p,g_q\rangle_\times,
\quad p,q\in\{0,1\}.
\]

Using \(g_1=\delta_{-d}-\alpha B\) and conjugate-linearity in the second slot,

\[
\boxed{
H=
\begin{pmatrix}
f&b+\alpha c\\
\overline b&\overline f+\alpha a
\end{pmatrix}.
}
\tag{8.10}
\]

The smooth far-field kernels extend \(F\) and its Hilbert adjoint from
\(\mathcal D'\) to \(C^\infty\). Thus the \(L^2\) Ward identity extends to
this rigging and gives

\[
H_{pq}-\overline{H_{qp}}
=\alpha\langle Fg_p,Fg_q\rangle_{L^2}.
\tag{8.10a}
\]

Equivalently, unitarity of \(\mathsf S=I+\alpha F\) is exactly

\[
F-F^*=\alpha F^*F.
\]

On \((g_0,g_1)\), this becomes

\[
\boxed{
H-H^*=\alpha
\begin{pmatrix}a&c\\\overline c&a\end{pmatrix}.
}
\tag{8.11}
\]

The diagonal entry gives the optical theorem

\[
f-\overline f=\alpha a,
\qquad
\operatorname{Im}f=\frac{k}{4\pi}a.
\tag{8.12}
\]

The off-diagonal entry reduces to the already displayed \(\alpha c\); it adds no saturation. Also

\[
\operatorname{tr}H=2\operatorname{Re}f+\alpha a,
\]

\[
\det H=|f|^2-|b|^2+
\alpha(af-c\overline b).
\tag{8.13}
\]

The \(L^2\) cokernel is \(V^\perp\). If

\[
r(h)=\binom{\langle h,A\rangle}{\langle h,B\rangle},
\]

then, in rank two,

\[
G_{\rm coord}^{-1}
=\frac1{\Delta_A}
\begin{pmatrix}a&-\overline c\\-c&a\end{pmatrix},
\qquad
P_Vh=(A,B)G_{\rm coord}^{-1}r(h).
\tag{8.14}
\]

This prints the full Ward/cokernel finite-dimensional object without treating \(\delta_{\pm d}\) as \(L^2\) vectors.

### 8.3 Exact reciprocal reduction and physical attack

Reciprocity \(A(\widehat x,\omega)=A(-\omega,-\widehat x)\) gives

\[
\begin{aligned}
c
&=\langle A,CA\rangle
=\int_{\mathbb S^2}A(\theta,d)A(-\theta,d)\,dS_\theta\\
&=\int_{\mathbb S^2}A(\theta,d)A(-d,\theta)\,dS_\theta
=(F^2)(-d,d).
\end{aligned}
\tag{8.15}
\]

Combining (8.12) and (8.15),

\[
\boxed{
\Delta_A=
\left(\frac{4\pi}{k}\operatorname{Im}A(d,d)\right)^2
-\left|(F^2)(-d,d)\right|^2.
}
\tag{8.16}
\]

Thus rank collapse is exactly equality in (0.1), and rank two is strict inequality. No identity using only the forward and backward values \(f,b\) follows from Ward, reciprocity, or time reversal: (8.11) makes the off-diagonal equation a tautology after the smooth tail is retained.

There is also an exact abstract countermodel. On \(\mathbb C^2\), let

\[
C(z_1,z_2)=(\overline z_2,\overline z_1),
\quad g_0=e_1,
\quad \mathsf S=sI,
\quad F=(s-1)\alpha^{-1}I,
\quad s\in\mathbb S^1\setminus\{1\}.
\tag{8.17}
\]

Then \(\mathsf S\) is unitary, \(\mathsf S C\mathsf S=C\), and

\[
A=(s-1)\alpha^{-1}e_1,
\qquad CA=\overline{(s-1)\alpha^{-1}}e_2,
\qquad c=0,
\quad \Delta_A>0.
\]

The reciprocity operator identity also holds. Indeed, with
\(\rho=(s-1)\alpha^{-1}\),

\[
F=\rho I,\qquad F^*=\overline\rho I,\qquad
CF^*C=\rho I=F,
\tag{8.18}
\]

where the last equality uses anti-linearity of \(C\). Moreover
\(g_1=C\mathsf Sg_0=\overline s\,e_2\) and \(Fg_1=CA\).
Thus this model satisfies unitarity, time reversal, reciprocity, and the exact
two-cycle while having \(\Delta_A>0\). It is not an obstacle construction,
but it proves that these abstract scattering axioms cannot exclude rank two.
Independently, if a hypothetical physical N2 collision has
\(k^2\notin\sigma_D(D_+)\), KERNEL-025 forces rank two. Hence rank two is
spectrally compatible and remains open at the exact saturation identity (0.1).

\[
\boxed{\texttt{N2_FEATURE_RANK_TWO_OPEN_AT_EXACT_MATRIX_IDENTITY}.}
\]

The equality is an exact branch-level restatement of rank one, not a new independent project arrow.

---

## 9. What the two rank branches do—and do not—resolve

| Branch | Exact equivalent mechanism | What present identities decide | Physical status |
|---|---|---|---|
| \(\operatorname{rank}J=1\) | \(CA=e^{i\beta}A\); real outer eigenfunction with \(\Gamma_-\) as nodal wall; common generalized non-scattering \(h\) | Compatible with Ward, reciprocity, time reversal, nodal geometry, and width bound | Neither excluded nor realized by a coefficient-one collision |
| \(\operatorname{rank}J=2\) | \(\Delta_A>0\); \(J:E\to\operatorname{span}\{A,CA\}\) isomorphism | Compatible with all abstract scattering identities; forced conditionally if \(k^2\notin\sigma_D(D_+)\) | Neither excluded nor physically constructed |

No generalized Herglotz or finite-plane-wave example below is relabeled as a coefficient-one counterexample. No configuration-independent phase crossing is inferred from the nonlocal Gram, and no finite-rank residue is relabeled as a high-frequency obstruction.

---

## 10. First false line and first unproved arrow

No theorem promoted in §§2–8 has a false load-bearing line. The first refuted candidate upgrade at the rank gate is

\[
\boxed{
\mathsf S C\mathsf S=C\text{ and reciprocity }
\Longrightarrow
|\langle A,CA\rangle|=\|A\|^2.
}
\tag{10.1}
\]

The abstract model (8.17) satisfies the antecedent and has \(\langle A,CA\rangle=0\). Nearby false upgrades are “a nonzero smooth tail forbids generalized non-scattering” and “a real outer eigenextension already contradicts coefficient-one scattering.”

The unique project-level first unproved arrow remains:

\[
\boxed{\text{ROUND013 equation (18.2-UNDECIDED).}}
\tag{10.2}
\]

Within its N2 rank-two branch, (0.1) is the exact matrix restatement of rank collapse. It neither replaces (10.2) nor closes the rank-one branch.

---

## 11. Eight mandatory countertests

### 11.1 Exact concentric all-mode shell

For \(U=f_\ell(r)Y_{\ell m}\) and a sphere of radius \(R\),

\[
A_R(q_RY_{\ell m})
=4\pi R^2(-i)^\ell j_\ell(kR)q_RY_{\ell m}.
\]

The radial Wronskian gives the exact equality of the inner and outer features, including the normal sign. A mode has \(J=0\) exactly when it extends through the outer ball as the relevant regular Dirichlet mode. This verifies HG and KERNEL, but its common radial foliation is symmetry-specific and proves no universal local pairing.

### 11.2 Radial Herglotz double-zero shell

Take

\[
D_-=B_{\pi/k},
\quad D_+=B_{2\pi/k},
\quad U(x)=j_0(k|x|)
=\frac1{4\pi}\int_{\mathbb S^2}e^{ik\omega\cdot x}\,dS_\omega.
\]

Both conormals are nonzero, while both features vanish. This exactly refutes \(q_\pm\ne0\Rightarrow\|J U\|>0\) and realizes the KERNEL extension mechanism. Its incident field is Herglotz, not one coefficient-one plane wave.

### 11.3 Exact rank-two thin-torus nodal model

In cylindrical coordinates, the frozen analytic shell is obtained by revolving

\[
A_\varepsilon
=\left\{a\varepsilon<
\sqrt{(r-R)^2+z^2}<b\varepsilon\right\},
\qquad 0<a<b,\quad b\varepsilon<R.
\]

Its angular sectors have meridian operators

\[
L_\ell=-r^{-1}\partial_r(r\partial_r)-\partial_z^2+\ell^2r^{-2}.
\]

For fixed \(n\ge1\), choose the gap thin enough that

\[
\mu_{0,2}-\mu_{0,1}>
\frac{n^2}{(R-b\varepsilon)^2}.
\]

Min--max, strict monotonicity of the \(\ell^2/r^2\) potential, and the lower
bound on every second radial mode isolate \(\mu_{n,1}\) with total complex
multiplicity exactly two, from \(\ell=\pm n\). Scaling makes it exactly
\(k^2\), and

\[
U_{\rm tor}=F_n(r,z)e^{in\theta}
\]

is the frozen generator. The model has injective boundary traces but no
canonical pointwise cross-boundary phase. KERNEL says its feature rank depends
on outer extendibility; absent such an extension it is rank two. It has no
coefficient-one atomic outgoing lift and is not a collision counterexample.

### 11.4 Several-plane-wave non-scattering

Take

\[
D=(0,\pi)^3,\qquad k=\sqrt3,\qquad
\psi(x)=\sin x_1\sin x_2\sin x_3.
\]

Expanding the three sines shows that \(\psi\) is a sum of eight plane waves
with directions \((\pm1,\pm1,\pm1)/\sqrt3\), and it is a Dirichlet
eigenfunction of the box. It gives a non-scattering sound-soft generalized
incidence. This tests the mechanism but the boundary is nonsmooth and the
incidence is not coefficient one.

### 11.5 Abstract symmetric-unitary one-column model

Model (8.17) has \(\Delta_A>0\) while satisfying unitarity and time reversal. A complementary model supported on a \(C\)-fixed line realizes \(\Delta_A=0\). Thus abstract scattering algebra alone excludes neither branch; neither model is a Euclidean obstacle.

### 11.6 Outer domain off its Dirichlet spectrum

If \(k^2\notin\sigma_D(D_+)\), KERNEL gives \(\ker J=0\), and N2 therefore forces rank two. This conditional theorem is fully compatible with a hypothetical collision and produces no contradiction by itself.

### 11.7 Half-wavelength width theorem, including equality

The frozen theorem states that equal far fields and

\[
kW_d(D_1\cup D_2)\le\pi
\]

imply equality of the obstacles. Hence a distinct strict-nested collision must have \(kW_d(D_+)>\pi\). No equality case is dropped, and the theorem does not settle wider obstacles.

### 11.8 Exact ROUND013 distributional kernel

Every calculation retains

\[
g_1=\delta_{-d}-\frac{ik}{2\pi}\overline{A(-\,\cdot,d)}.
\]

Dropping the smooth term makes the time-reversal calculation false. The atoms are used only in the distributional rigging; all \(L^2\) Gram matrices are formed after applying the smoothing far-field map.

---

## 12. Primary-literature audit

Every source receives its own seven-field record. The prompt calls this a
six-field audit but lists seven labels. Citations control scope only; every
load-bearing sign, constant, kernel, and matrix was derived above.

### 12.1 Meromorphic DtN family

**PRIMARY_SOURCE =** Jussi Behrndt, Fritz Gesztesy, Helge Holden, and Roger
Nichols, “Dirichlet-to-Neumann Maps, Abstract Weyl–Titchmarsh M-Functions,
and a Generalized Index of Unbounded Meromorphic Operator-Valued Functions,”
*J. Differential Equations* 261 (2016), 3551–3587,
[DOI 10.1016/j.jde.2016.05.033](https://doi.org/10.1016/j.jde.2016.05.033).

**EXACT_THEOREM =** Proposition 3.3 gives compact-resolvent Dirichlet
realizations, Lemma 3.5 gives the Poisson/DtN resolvent identities, and
Corollary 3.6 gives finite meromorphy; in the paper's sign convention
\(D'(z)=-P(\overline z)^*P(z)\).

**EXACT_HYPOTHESES =** Hypothesis 3.1: a bounded Lipschitz domain
\(\Omega\subset\mathbb R^n\), \(n\ge2\), and a possibly complex potential
\(q\in L^\infty(\Omega)\), with the paper's Dirichlet realization and
boundary-space implementation.

**ROUND025_USE =** Analytic framework for (4.3); the Green calculation
independently fixes its residue sign and Sobolev pivot.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The paper neither installs the two
obstacle-normal dictionaries nor computes separated cross-boundary blocks.

**NEW_REMAINDER =** The exact \((z-k^2)^{-1}\) sign, four block signs,
rank, smoothing, and feature compression.

### 12.2 DtN relation at an eigenvalue

**PRIMARY_SOURCE =** Jussi Behrndt and A. F. M. ter Elst,
“Dirichlet-to-Neumann Maps on Bounded Lipschitz Domains,”
*J. Differential Equations* 259 (2015), 5903–5926,
[DOI 10.1016/j.jde.2015.07.012](https://doi.org/10.1016/j.jde.2015.07.012).

**EXACT_THEOREM =** Proposition 4.1 identifies the compatible Dirichlet
domain, equation (5.3) identifies the multivalued normal-trace part, and
Theorem 5.9 gives the selfadjoint linear-relation realization at real
spectral parameters.

**EXACT_HYPOTHESES =** A bounded Lipschitz domain in
\(\mathbb R^n\), \(n\ge2\), a real \(V\in L^\infty(\Omega)\), and weak
Dirichlet/Neumann traces in
\(H^{1/2}(\partial\Omega)\times H^{-1/2}(\partial\Omega)\).

**ROUND025_USE =** Type and relation check for (4.1), (4.5), and (4.6).

**DOES_PRIOR_IMPLY_ROUND025 = PARTIAL.**

**FIRST_FAILED_HYPOTHESIS =** It contains no shell/obstacle sign table or
off-diagonal smoothing theorem for two separated walls.

**NEW_REMAINDER =** Explicit pole coefficient and cross-feature
factorization.

### 12.3 Boundary spectral data

**PRIMARY_SOURCE =** Katsiaryna Krupchyk and Lassi Päivärinta,
“A Borg–Levinson Theorem for Higher Order Elliptic Operators,”
*International Mathematics Research Notices* 2012, 1321–1347,
[DOI 10.1093/imrn/rnr062](https://doi.org/10.1093/imrn/rnr062).

**EXACT_THEOREM =** Theorem 2.1 uses the complete Dirichlet eigenvalue
sequence and the boundary normal data of an \(L^2\)-orthonormal eigenbasis
to obtain the stated Borg–Levinson determination; the paper verifies its
operator assumptions for the Laplacian case.

**EXACT_HYPOTHESES =** A bounded \(C^\infty\) domain, an even-order
constant-coefficient real elliptic operator satisfying A1–A2, and a real
\(q\in L^\infty\), with the complete boundary spectral data specified in
the theorem.

**ROUND025_USE =** Confirms that a multiplicity block is represented
canonically by the orthonormal-basis-invariant boundary kernel
\(\sum_a t_a\otimes t_a^\sharp\).

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The inverse spectral theorem fixes neither
the Laurent denominator sign nor a two-wall scattering collision.

**NEW_REMAINDER =** Rank-two cross residue and the distinction between
its rank and \(\operatorname{rank}J\).

### 12.4 Second-order Cauchy data as a Lagrangian plane

**PRIMARY_SOURCE =** Yuri Latushkin and Selim Sukhtaiev,
“The Maslov Index and the Spectra of Second Order Elliptic Operators,”
*Advances in Mathematics* 329 (2018), 422–486,
[DOI 10.1016/j.aim.2018.02.027](https://doi.org/10.1016/j.aim.2018.02.027).

**EXACT_THEOREM =** Theorem 2.8 identifies the relevant selfadjoint
extensions with Lagrangian planes in
\(H^{1/2}\oplus H^{-1/2}\); Theorem 3.2(i) makes the weak-solution Cauchy
trace plane Lagrangian.

**EXACT_HYPOTHESES =** A bounded Lipschitz domain and a formally
selfadjoint second-order elliptic expression, together with Hypothesis 2.6:
equal deficiency indices, density of the trace image, and the stipulated
graph/core density. Remark 2.7 verifies these requirements for the smooth
scalar elliptic and Lipschitz Schrödinger cases used here.

**ROUND025_USE =** Structural check on the Green symplectic form behind
(4.6).

**DOES_PRIOR_IMPLY_ROUND025 = PARTIAL.**

**FIRST_FAILED_HYPOTHESIS =** The paper does not calculate a meromorphic
two-boundary residue.

**NEW_REMAINDER =** Its explicit pole and all normal-dependent signs.

### 12.5 Calderón projection

**PRIMARY_SOURCE =** Bernhelm Booß-Bavnbek, Matthias Lesch, and Chaofeng
Zhu, “The Calderón Projection: New Definition and Applications,”
*Journal of Geometry and Physics* 59 (2009), 784–826,
[DOI 10.1016/j.geomphys.2009.03.012](https://doi.org/10.1016/j.geomphys.2009.03.012).

**EXACT_THEOREM =** The paper constructs an invertible double, Poisson
operators, and the Calderón projection for first-order elliptic operators;
Theorem 6.1 gives a Lagrangian Calderón image in the formally selfadjoint
case under condition (5.9).

**EXACT_HYPOTHESES =** A compact smooth manifold with smooth boundary,
smooth complex vector bundles, and a smooth-coefficient elliptic
first-order operator; the Lagrangian statement additionally uses formal
selfadjointness and the paper's invertible-double/condition-(5.9) scope.

**ROUND025_USE =** Background only for the
Cauchy-data–Calderón–Lagrangian dictionary.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** It is a first-order theory and cannot replace
the second-order \(H^{1/2}\oplus H^{-1/2}\) relation proof.

**NEW_REMAINDER =** The scalar shell's Laurent block computation.

### 12.6 Peetre locality

**PRIMARY_SOURCE =** Jaak Peetre,
“Une caractérisation abstraite des opérateurs différentiels,”
*Mathematica Scandinavica* 7 (1959), 211–218,
[DOI 10.7146/math.scand.a-10574](https://doi.org/10.7146/math.scand.a-10574),
with the correction in volume 8 (1960), 116–120,
[DOI 10.7146/math.scand.a-10598](https://doi.org/10.7146/math.scand.a-10598).

**EXACT_THEOREM =** A real-linear support-nonincreasing map between smooth
sections of finite-rank bundles over one base is locally a differential
operator; its order is uniformly finite on compact subsets, not necessarily
globally on a noncompact base.

**EXACT_HYPOTHESES =** Smooth finite-rank bundles over the same smooth
base, linearity, and the support/sheaf-locality condition.

**ROUND025_USE =** Forces a genuinely local cross kernel to live on a
same-base diagonal before the disjoint-union proof.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The two ROUND025 inputs live on distinct,
independently reparametrized bases.

**NEW_REMAINDER =** The empty cross-diagonal no-go.

### 12.7 Slovák regular-local theorem

**PRIMARY_SOURCE =** Jan Slovák, “Peetre Theorem for Nonlinear Operators,”
*Annals of Global Analysis and Geometry* 6 (1988), 273–283,
[DOI 10.1007/BF00054575](https://doi.org/10.1007/BF00054575).

**EXACT_THEOREM =** A regular local nonlinear operator on the paper's
Whitney-extendible domain depends locally on a finite jet; the order is
local near a chosen section and compact set, not an automatic global
uniform integer.

**EXACT_HYPOTHESES =** A fixed common base, locality, Whitney-extension
conditions on the domain, and regularity under smooth finite-dimensional
parameter families.

**ROUND025_USE =** Closes the attempted “local but infinite-jet” escape
from §3.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The theorem never manufactures a map
\(M_-\to M_+\).

**NEW_REMAINDER =** Finite-jet locality combined with disjoint cross
support.

### 12.8 Nearest-point scope

**PRIMARY_SOURCE =** Herbert Federer, “Curvature Measures,”
*Transactions of the American Mathematical Society* 93 (1959), 418–491,
[DOI 10.1090/S0002-9947-1959-0110078-1](https://doi.org/10.1090/S0002-9947-1959-0110078-1).

**EXACT_THEOREM =** Reach is the radius within which points have a unique
nearest point on the closed set and supports the corresponding projection
and curvature constructions.

**EXACT_HYPOTHESES =** A closed subset of Euclidean space with positive
reach, and query points whose distance from it is strictly smaller than
that reach.

**ROUND025_USE =** Identifies the missing quantitative hypothesis in any
nearest-boundary pairing.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** Strict nesting does not put one wall inside
the other's reach tube.

**NEW_REMAINDER =** The analytic eccentric-sphere multivalued example and
the universal naturality conclusion.

### 12.9 Herglotz approximation

**PRIMARY_SOURCE =** Norbert Weck, “Approximation by Herglotz Wave
Functions,” *Mathematical Methods in the Applied Sciences* 27 (2004),
155–162, [DOI 10.1002/mma.448](https://doi.org/10.1002/mma.448).

**EXACT_THEOREM =** Herglotz wave functions are dense in the reduced-wave
solution space in the \(C^\infty(\Omega)\) topology; the paper then derives
global \(H^m(\Omega)\) and boundary-data approximation results.

**EXACT_HYPOTHESES =** Solutions of the reduced wave equation on the open
set \(\Omega\) for the local \(C^\infty\) result; for the global
Sobolev/boundary result used here, a bounded domain with the needed Sobolev
trace regularity and no complementary Runge obstruction. The frozen smooth
\(D_+\) with connected exterior satisfies this scope.

**ROUND025_USE =** Density input in the second proof of KERNEL-025, with
the topology printed in §5.2.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** Approximation supplies no prescribed shell
normal trace and no two-obstacle collision kernel.

**NEW_REMAINDER =** The Fredholm annihilator and Cauchy match to a shell
eigenfield.

### 12.10 Sound-soft non-scattering superpositions

**PRIMARY_SOURCE =** Emilia Blåsten, Lassi Päivärinta, and John Sylvester,
“Corners Always Scatter,” *Communications in Mathematical Physics* 331
(2014), 725–753,
[DOI 10.1007/s00220-014-2030-0](https://doi.org/10.1007/s00220-014-2030-0).

**EXACT_THEOREM =** The main theorem treats penetrable right-angle corners
whose contrast satisfies the stated nonvanishing/regularity condition. The
introduction also records the exact sound-soft square example
\(4\sin(nx)\sin(my)\), a four-plane-wave Dirichlet eigenfunction with zero
scattering.

**EXACT_HYPOTHESES =** For the countertest used here: a square Dirichlet
obstacle, \(k^2=n^2+m^2\), and a finite non-singleton superposition of the
four corresponding plane waves. This is separate from the penetrable-corner
main theorem.

**ROUND025_USE =** Refutes any claim that unitarity forbids every
finite-atomic non-scattering channel.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The boundary is nonsmooth, the incidence has
several atoms, and there is no strict-nested N2 collision.

**NEW_REMAINDER =** The coefficient-one atom-plus-tail rank gate.

### 12.11 Distributional Fourier extension

**PRIMARY_SOURCE =** J. A. Barceló, M. Folch-Gabayet, T. Luque,
S. Pérez-Esteva, and M. C. Vilela, “The Fourier Extension Operator of
Distributions in Sobolev Spaces of the Sphere and the Helmholtz Equation,”
*Proceedings of the Royal Society of Edinburgh A* 151 (2021), 1768–1789,
[DOI 10.1017/prm.2020.80](https://doi.org/10.1017/prm.2020.80).

**EXACT_THEOREM =** The paper characterizes all entire solutions of the
homogeneous Helmholtz equation arising as Fourier extensions of
\(H^\alpha(\mathbb S^{d-1})\) distributions and then of arbitrary sphere
distributions, using its weighted and square-function criteria.

**EXACT_HYPOTHESES =** Whole space \(\mathbb R^d\), \(d\ge2\), the
homogeneous unit-frequency Helmholtz equation (general \(k>0\) follows by
scaling), \(\alpha\in\mathbb R\), and distributions on
\(\mathbb S^{d-1}\); no obstacle or radiation condition is present.

**ROUND025_USE =** Type legitimacy for the distributional incidences
\(g_0,g_1\).

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The source contains no far-field difference
operator, collision pair, or time-reversal two-cycle.

**NEW_REMAINDER =** The exact map \(T:K\to E\) and its two feature columns.

### 12.12 Rellich uniqueness

**PRIMARY_SOURCE =** Franz Rellich, “Über das asymptotische Verhalten der
Lösungen von \(\Delta u+\lambda u=0\) in unendlichen Gebieten,”
*Jahresbericht der Deutschen Mathematiker-Vereinigung* 53 (1943), 57–65,
[EuDML record](https://eudml.org/doc/146328).

**EXACT_THEOREM =** The exterior uniqueness principle used here says that
a radiating Helmholtz solution with zero far field vanishes in the
unbounded exterior component.

**EXACT_HYPOTHESES =** Positive real frequency, the homogeneous Helmholtz
equation in an exterior region, the outgoing asymptotic/radiation
condition, and the unbounded connected component.

**ROUND025_USE =** Strict coefficient-one positivity and the first
KERNEL proof.

**DOES_PRIOR_IMPLY_ROUND025 = PARTIAL.**

**FIRST_FAILED_HYPOTHESIS =** Rellich alone supplies neither a boundary
feature identity nor an extension across \(\Gamma_+\).

**NEW_REMAINDER =** The exact chains in §§2.4 and 5.1.

### 12.13 Far-field operator adjoints

**PRIMARY_SOURCE =** Andreas Kirsch, “Properties of Far-Field Operators in
Acoustic Scattering,” *Mathematical Methods in the Applied Sciences* 11
(1989), 773–788,
[DOI 10.1002/mma.1670110604](https://doi.org/10.1002/mma.1670110604).

**EXACT_THEOREM =** The paper computes \(L^2\)-adjoints of the far-field
map for the exterior Helmholtz boundary problems it treats and
characterizes the closure of the span generated by plane-wave boundary
traces; in the real nonabsorbing obstacle cases this yields the standard
far-field/scattering-operator structure.

**EXACT_HYPOTHESES =** A bounded obstacle with the boundary regularity
needed for the exterior Dirichlet, Neumann, or impedance boundary problem,
real \(k>0\), Sommerfeld radiation, and ordinary \(L^2\) plane-wave/Herglotz
input and far-field spaces.

**ROUND025_USE =** \(L^2\) adjoint, normality, and scattering-operator
scope check only.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** The frozen generators carry Dirac atoms in
\(\mathcal D'\), and there is no two-obstacle N2 compiler in the paper.

**NEW_REMAINDER =** The rigged Ward matrix and exact second column.

### 12.14 Reciprocity and far-field identities

**PRIMARY_SOURCE =** Rainer Kress and Lassi Päivärinta,
“On the Far Field in Obstacle Scattering,” *SIAM Journal on Applied
Mathematics* 59 (1999), 1413–1426,
[DOI 10.1137/S0036139997332257](https://doi.org/10.1137/S0036139997332257).

**EXACT_THEOREM =** The paper proves far-field identities for
time-harmonic acoustic scattering by sound-soft and sound-hard obstacles,
including the Green identities behind reciprocity, and applies them to
shape differentiability and an inverse method.

**EXACT_HYPOTHESES =** A bounded sufficiently smooth sound-soft or
sound-hard obstacle with connected exterior, real \(k>0\), classical
incident fields and radiating exterior solutions, and the standard
full-aperture far-field normalization.

**ROUND025_USE =** Reciprocity check in (8.15) and the FF1 dictionary;
all \(-4\pi\) and anti-linear constants were rederived.

**DOES_PRIOR_IMPLY_ROUND025 = NO.**

**FIRST_FAILED_HYPOTHESIS =** It has no distributional two-cycle, strict
nested shell, or feature-rank gate.

**NEW_REMAINDER =** \(Fg_1=CA\), \(JT=-4\pi F|_K\), and
\(\langle A,CA\rangle=(F^2)(-d,d)\).
---

## 13. Fifth-agent hostile audit

Exactly five internal agents were used. HFEATURE and RESIDUE froze their first
reports without seeing one another; NATURALITY and N2 did the same. Only after
all four first reports froze was AUDIT started. No sixth agent was created.

### 13.1 Isolated pass A — mathematics, signs, and types

**Initial verdict:** PASS_AFTER_REQUIRED_REPAIRS.  
**Fatal core error:** none.

The auditor independently recomputed HG-025, the \(4\pi j_0\) Gram,
\(-4\pi\) far-field normalization, the positive \((z-k^2)^{-1}\) DtN
residue, every normal block sign, both KERNEL derivations, \(JT\), the
time-reversal second column, both rank compilers, the Ward matrix,
\(4\times4\) realification, and \(c=(F^2)(-d,d)\). All were confirmed.

The required repairs were then incorporated:

1. four malformed TeX tokens were corrected;
2. \(T^\sharp,Q^\sharp,A_\pm^\sharp\) were defined as Sobolev-pivot
   adjoints, leaving \(J^*\) only as a Hilbert adjoint;
3. the rigged pairing (8.9a) and extended Ward identity (8.10a) made every
   distributional matrix entry type-correct;
4. the abstract model now verifies \(F=CF^*C\), so it tests reciprocity as
   well as unitarity and time reversal;
5. the shell-component and Runge topologies were made explicit;
6. the Green representation and finite-plane-wave countertest were fully
   instantiated.

**Post-repair verdict:** PASS_AFTER_REQUIRED_REPAIRS.

### 13.2 Isolated pass B — contract, literature, and scope

This pass restarted from the prompt and did not use pass A.

**Initial verdict:** FAIL_UNTIL_REQUIRED_REPAIRS.  
**Core theorem rejected:** none.

It confirmed exactly two output targets, exactly five agents, no sixth agent,
the required mutual blindness, the exact eight JSON keys, an allowed status,
pair_required=false, no numerical seed search, no Pair request, and no
promotion of generalized incidence to a coefficient-one counterexample.

Its required contract repairs were incorporated:

1. the complete twelve-item frozen ledger is printed in §1.1.1, including
   the exact W3 rate, no-repair classes, and nine-part/no-search restriction;
2. every primary source now has its own seven-field record and concrete
   hypotheses;
3. the local no-go's false candidate was distinguished from the rank-gate
   first refuted upgrade;
4. the exact thin-torus model, spectral separation, and scaling are printed;
5. this section and the anti-early-return ledger now record both audits as
   completed.

**Post-repair verdict:** PASS_AFTER_REQUIRED_REPAIRS.  
**Publish verdict:** PASS_AFTER_REQUIRED_REPAIRS.

---

## 14. Anti-early-return ledger and frozen handoff

| Mandatory item | Location | Result |
|---|---|---|
| HG-025 proof | §§2.1–2.2 | proved twice |
| HG-GRAM-025 | §2.3 | proved with exact \(4\pi\) |
| Physical normalization/positivity | §2.4 | \(-4\pi A\), strictly positive |
| Local naturality decision | §3 | universal no-go proved |
| Full block DtN Laurent residue | §4 | relation, sign, types, all blocks |
| Cross finite rank/smoothing | §4.3 | proved; rank two in N2 |
| KERNEL-025 | §§5.1–5.2 | proved twice |
| JT-F-025 | §6 | proved with \(c_F=-4\pi\) |
| Rank-one compiler/attack | §7 | complete; physical branch open |
| Rank-two compiler/attack | §8 | complete; exact saturation gate |
| Eight countertests | §11 | all passed with scope firewalls |
| Primary-literature audit | §12 | all seven requested topics |
| Two fresh hostile passes | §13 | completed; both pass after incorporated repairs |
| Numerical seed search | entire round | none performed |
| Pair request | entire round | none created |

After incorporating both hostile-audit repair lists, the final checkpoint is

\[
\boxed{\texttt{N2_FEATURE_RANK_TWO_OPEN_AT_EXACT_MATRIX_IDENTITY}.}
\]

`TERMINAL_UNIQUENESS = NOT_PROVED`  
`TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED`  
`PAIR_REQUIRED = false`  
`UNIQUE_PROJECT_ARROW = ROUND013 (18.2-UNDECIDED)`
