# Working original-problem blueprint: post-comparison research

Terminal verdict: **CHECKPOINT**.

This file records complete scoped arguments and the unresolved original target. It is not a completed proof of alternative A or B, and has not passed a native verifier. The normalized scoped packets are separately available for an independent review. No previous pending verification is used as a premise.

# A disjoint sound-soft ball cannot preserve the physical far field

Terminal verdict: **CHECKPOINT**.

This is a complete author-side derivation of a scoped diagnostic, with an explicit countertest to its proposed general-shape extension. It does not settle either alternative of the original inverse obstacle problem. No novelty is claimed. No native verifier, independent final audit, Lean build, or axiom audit was run for this helper.

`RH_MODE=RETHLAS_ONLY`. Role: bounded author research helper, not verifier. Requested model/effort: `gpt-6-astra/ultra`; effective backend: `UNVERIFIED`. Allowed history: the root task packet, `data/relay001/continuation_011_postcomparison.md`, and selective relevant files in its new reference directory. All previous continuation bytes are frozen. Native memory: `relay001/continuation_011_postcomparison/satellite`.

The first open arrow for the broader added-component question is:

> A full physical plane-plus-outgoing field vanishing on an arbitrary smooth added component, possibly at a multiple Dirichlet eigenvalue, implies a contradiction.

The ball calculation below proves this arrow only for balls. The original problem also permits pairs that are not related by adding a disjoint component.

## Definitions and source/dependency boundary

Fix the original real number $k>0$ and $d\in S^2$, and retain exactly $p_d(x)=e^{ikd\cdot x}$, with coefficient one. For any admissible original obstacle $D$, write $G_D=\mathbb R^3\setminus\overline D$ and $U_D=p_d+u_D^s$. Thus $G_D$ is connected, $U_D$ solves Helmholtz there and has zero trace on the whole of $\partial D$, and $u_D^s$ is outgoing. Neither $D$ nor $\partial D$ is assumed connected.

An added ball means the open ball $B_r(c)$, with **its whole closed ball** $\overline{B_r(c)}\subset G_D$. The new obstacle is $D^+=D\cup B_r(c)$. Compact containment supplies positive separation from $\overline D$. A sphere enclosing part of $D$, or a ball touching $\partial D$, is outside this lemma.

The only special-function facts used are the following complete formulas for nonnegative integers $\ell$. Here $j_\ell,y_\ell$ are the ordinary spherical Bessel functions of the first and second kinds, not the modified spherical functions, and $h_\ell^{(1)}=j_\ell+iy_\ell$.

\[
z^2 f''+2zf'+(z^2-\ell(\ell+1))f=0,
\tag{D1}
\]
\[
j_\ell(z)=z^\ell\sum_{q=0}^{\infty}
\frac{(-z^2/2)^q}{q!(2\ell+2q+1)!!},\qquad
y_\ell(z)\sim-(2\ell-1)!!z^{-\ell-1}\quad(z\to0),
\tag{D2}
\]
\[
j_\ell(z)=\frac{\sin(z-\ell\pi/2)}z+O(z^{-2}),\qquad
h_\ell^{(1)}(z)=(-i)^{\ell+1}\frac{e^{iz}}z+O(z^{-2})
\quad(z\to+\infty).
\tag{D3}
\]

Source: `paper_id=NIST DLMF, Chapter 10`; `theorem_id=10.47.1, 10.52.1–4, 10.53.1`; `arXiv id=not applicable`. Primary pages read: [differential equation and definitions](https://dlmf.nist.gov/10.47), [power series](https://dlmf.nist.gov/10.53), and [limiting forms](https://dlmf.nist.gov/10.52). The degree is fixed in (D3); finiteness of the degree set is established before this asymptotic is applied to a sum. Equation (D2) can also be obtained directly by substitution in (D1), and (D3) from $j_0(z)=\sin z/z$, $j_1(z)=\sin z/z^2-\cos z/z$, and the three-term recurrence. Thus no large-order asymptotic, common-zero theorem, or numerical root computation is needed.

We use the usual orthonormal spherical harmonics $Y_{\ell m}$, $-\ell\le m\le\ell$, with $\Delta_{S^2}Y_{\ell m}=-\ell(\ell+1)Y_{\ell m}$. Their complete orthogonal decomposition on $L^2(S^2)$ is standard: restrictions of polynomials are dense, and homogeneous polynomials decompose into solid harmonic polynomials times powers of $|x|^2$. Definitions and orthogonality were checked against [NIST DLMF §14.30](https://dlmf.nist.gov/14.30), `paper_id=NIST DLMF, Chapter 14`, `theorem_id=14.30.1, 14.30.8`, `arXiv id=not applicable`.

Two standard PDE facts are used in precisely the following forms.

* A classical solution of $(\Delta+k^2)v=0$ on a connected open subset of $\mathbb R^3$, zero on a nonempty open subset, is zero everywhere. One elementary reduction is to the harmonic function $e^{kt}v(x)$ in four variables; harmonic functions are real analytic by the local Poisson formula, and a real-analytic function zero on an open set vanishes on its connected domain.
* A radiating Helmholtz solution outside a ball has the uniform three-dimensional expansion $v(R\theta)=e^{ikR}v^\infty(\theta)/R+O(R^{-2})$. If $v^\infty=0$, then $v=0$ outside that ball. The expansion follows from the outgoing Green representation on a containing sphere and the expansion of $e^{ik|x-y|}/(4\pi|x-y|)$ for bounded $y$. For uniqueness, project onto each $Y_{\ell m}$: its radial coefficient solves (D1), and the radiation condition eliminates the incoming $h_\ell^{(2)}$ solution. A zero far field makes that coefficient $O(R^{-2})$, whereas a nonzero multiple of $h_\ell^{(1)}(kR)$ has a nonzero $R^{-1}$ leading coefficient by (D3). Every coefficient is therefore zero, and completeness gives $v=0$. Unique continuation then extends equality over any connected domain on which the difference is defined.

These facts and the outgoing asymptotic proof were also checked in the supplied extracted source `data/relay001/continuation_011_postcomparison.refs/physical_sources/hybrid_method.txt`: Pedro Serranho, *A Hybrid Method for Inverse Obstacle Scattering Problems* (2007), Theorem 2.4 and its proof, Lemma 2.7, Corollary 2.8, and the analyticity discussion following Theorem 2.3. This source's Rellich statement refers to another proof; the harmonic-coefficient argument above supplies the required special case here. `paper_id=Serranho 2007 dissertation`; `arXiv id=not applicable`; [primary repository identifier](https://d-nb.info/988952734/34). No uninspected paper theorem is a dependency.

Native theorem search was called for the spherical obstruction and the arbitrary-domain spectral diagnostic. It returned no direct spherical theorem. The nearest result was arXiv:1209.0982, Proposition 4.8, a Rellich statement; it was not adopted as an imported paper result. The other returned statements concerned different equations, dimensions, boundary conditions, or far-field operators and were not applied. Missing retrieval is not evidence of novelty or falsity.

Selective comparison exposure: the short retained time-reversal and finite-real-multipole statements, the new boundary/source reduction, and the source sections just identified were read. The retained finite-outgoing-multipole exclusion is not a carrying premise of this proof: the finite field here is an **entire regular** spherical sum obtained from an interior zero sphere. This packet is an elementary scoped diagnostic, not a claim of an unrecorded new restriction.

# Lemma 1: a free ball does not disconnect the exterior

## Statement

Let $G\subset\mathbb R^3$ be connected and open, and let $\overline{B_r(c)}\subset G$, $r>0$. Then $G\setminus\overline{B_r(c)}$ is connected and open.

## Proof

Choose $\eta>0$ with $\overline{B_{r+\eta}(c)}\subset G$, and put $s=r+\eta/2$. Every point of $G\setminus\overline{B_r(c)}$ with distance from $c$ less than $s$ can be joined radially to $\partial B_s(c)$ without entering $\overline{B_r(c)}$. Thus it suffices to join two points of $G$ at distance at least $s$ from $c$.

Open connected subsets of Euclidean space are path connected. Choose a path in $G$ between these two points. If it enters $B_s(c)$, replace the part between its first and last contacts with $\partial B_s(c)$ by a path on the sphere $\partial B_s(c)$. This sphere is path connected and contained in $G\setminus\overline{B_r(c)}$. The portions before and after those contacts already avoid $B_s(c)$. The modified path avoids the closed ball of radius $r$. This proves path connectedness. Openness is immediate.

In particular, $D^+=D\cup B_r(c)$ is admissible: it is bounded and open, its separated boundary pieces remain $C^\infty$, and its exterior is connected. This argument uses no connectedness of $D$.

# Lemma 2: only finitely many spherical degrees can resonate at a fixed radius

## Statement

For any $k,r>0$, the set

\[
\mathcal L(k,r)=\{\ell\in\mathbb N_0:j_\ell(kr)=0\}
\]

is finite. Each of its elements satisfies $\ell(\ell+1)<k^2r^2$.

## Proof

Fix $\ell\in\mathcal L(k,r)$, and set $f(s)=j_\ell(ks)$. Equation (D1) reads

\[
(s^2 f')'+\big(k^2s^2-\ell(\ell+1)\big)f=0.
\]

Multiply by $\overline f$ and integrate over $0<s<r$. The endpoint term at $r$ vanishes because $f(r)=0$. At zero it vanishes because (D2) gives $f(s)=O(s^\ell)$, with $f'(s)=O(s^{\ell-1})$ for $\ell\ge1$, and $f'(s)=O(s)$ for $\ell=0$. Hence

\[
k^2\int_0^r s^2|f|^2\,ds
=\int_0^r s^2|f'|^2\,ds
+\ell(\ell+1)\int_0^r|f|^2\,ds.
\tag{2.1}
\]

The function $f$ is nonzero by its leading power in (D2), and the derivative integral is strictly positive: if it were zero, $f$ would be constant and its zero value at $r$ would make it identically zero. Bounding $s^2\le r^2$ in the left side of (2.1) and dividing by $\int_0^r|f|^2>0$ yields $\ell(\ell+1)<k^2r^2$. There are only finitely many nonnegative integers satisfying that inequality.

This allows all resonant radii and any degeneracy among degrees. It does not assume the eigenvalue is simple or that different Bessel functions have no common zeros.

# Lemma 3: a regular zero sphere forces an entire decaying continuation

## Statement

Let $k,r>0$, $c\in\mathbb R^3$, and let $V$ solve $(\Delta+k^2)V=0$ on an open neighborhood of $\overline{B_r(c)}$. If $V=0$ on $\partial B_r(c)$, then on $B_r(c)$, $V$ agrees with a finite sum

\[
E(x)=\sum_{\ell\in\mathcal L(k,r)}\sum_{m=-\ell}^{\ell}
a_{\ell m}j_\ell(k|x-c|)
Y_{\ell m}\!\left(\frac{x-c}{|x-c|}\right).
\tag{3.1}
\]

Each summand has a removable expression at $x=c$, and the extended $E$ is a Helmholtz solution on all of $\mathbb R^3$, with $E(x)=O(|x|^{-1})$ uniformly as $|x|\to\infty$. If $V$ is also a Helmholtz solution on a connected open set $G$ containing the ball, then $V=E$ throughout $G$.

## Proof

For $0<s\le r$, define

\[
v_{\ell m}(s)=\int_{S^2}V(c+s\theta)\overline{Y_{\ell m}(\theta)}\,dS_\theta.
\]

The spherical-coordinate formula for $\Delta$, followed by integration by parts on $S^2$, gives

\[
s^2v_{\ell m}''+2sv_{\ell m}'
+\big(k^2s^2-\ell(\ell+1)\big)v_{\ell m}=0.
\]

Smoothness at the center makes this coefficient bounded as $s\to0$. The singular $y_\ell(ks)$ solution is therefore absent, so

\[
v_{\ell m}(s)=a_{\ell m}j_\ell(ks).
\]

The zero sphere gives $a_{\ell m}j_\ell(kr)=0$. Thus every coefficient outside the finite degree set $\mathcal L(k,r)$ vanishes identically. Completeness of the harmonics gives (3.1) on each sphere $0<s<r$, first in $L^2(S^2)$ and then pointwise because both sides are continuous. Continuity also gives equality at the center.

To see that (3.1) is entire, let $H_{\ell m}(y)=|y|^\ell Y_{\ell m}(y/|y|)$, the solid harmonic polynomial. Formula (D2) rewrites each summand as

\[
k^\ell H_{\ell m}(y)
\sum_{q=0}^{\infty}
\frac{(-k^2|y|^2/2)^q}{q!(2\ell+2q+1)!!},\qquad y=x-c.
\tag{3.2}
\]

This is a globally convergent power series in polynomials, regular at $y=0$. It solves Helmholtz away from the center by separation and at the center by smooth continuation. Formula (D3), boundedness of every fixed spherical harmonic, and the finiteness already proved give $E(x)=O(|x-c|^{-1})=O(|x|^{-1})$. Finally, $V-E$ is a Helmholtz solution on the connected set $G$ and zero on the nonempty open ball, so unique continuation gives $V=E$ on $G$.

No assumption about $V(c)$ has occurred. In particular, nodal centers do not invalidate the lemma.

# Diagnostic: the precise general-shape failure

## An explicit countertest to the finite-mode step

The statement obtained by replacing the ball in Lemma 3 with an arbitrary bounded smooth domain is false, even for a real-analytic domain diffeomorphic to a ball and an entire Helmholtz solution.

Fix the same $k>0$, put $r_0=\pi/k$, and for small nonzero real $\varepsilon$ define

\[
v_\varepsilon(x)=j_0(k|x|)+\varepsilon\cos(kx_3).
\tag{4.1}
\]

Both terms are entire solutions of Helmholtz in $\mathbb R^3$. At $\varepsilon=0$, $v_0=0$ on $r=r_0$ and

\[
\left.\partial_rj_0(kr)\right|_{r=r_0}=-k/\pi\ne0.
\]

Choose a sufficiently small fixed annulus about $r_0$ on which this radial derivative remains strictly negative and the values at its inner and outer radii have opposite signs. Since $\cos(k r\theta_3)$ and its radial derivative are uniformly bounded in $\theta\in S^2$, these properties persist for sufficiently small $|\varepsilon|>0$. For every $\theta$, there is a unique zero $r=\rho_\varepsilon(\theta)$ in the annulus. The real-analytic implicit-function theorem and uniqueness give a global real-analytic radial graph $\rho_\varepsilon:S^2\to(0,\infty)$.

Let $K_\varepsilon=\{r\theta:0\le r<\rho_\varepsilon(\theta)\}$. This is a bounded connected smooth domain with connected exterior; its boundary is a real-analytic embedded sphere, and $v_\varepsilon=0$ on all of it. The solution is nonzero, for example $v_\varepsilon(0)=1+\varepsilon\ne0$. Consequently its restriction is an interior Dirichlet eigenfunction with eigenvalue $k^2$.

Nevertheless, along $x=t e_1$,

\[
v_\varepsilon(te_1)=j_0(k|t|)+\varepsilon\longrightarrow\varepsilon\ne0.
\]

It is not $O(|x|^{-1})$, and hence cannot be any finite regular spherical-wave sum. Nor can its interior restriction have a different entire decaying continuation: unique continuation in all of $\mathbb R^3$ would make that continuation equal to (4.1).

This example satisfies regularity, Helmholtz, exact full zero boundary trace, a bounded smooth connected domain bounded by a nodal surface, and even entire continuation. It **does not** satisfy the original coefficient-one incident plane plus outgoing condition. Indeed it is real and has two opposite plane-wave components in its cosine term. Taking additionally $|\varepsilon|<1/2$, we have $|v_\varepsilon(x)|\le|\varepsilon|+O(|x|^{-1})$; for every coefficient-one plane wave $p$, the difference satisfies $|v_\varepsilon-p|\ge1-|\varepsilon|-O(|x|^{-1})$. It cannot be outgoing. It is an auxiliary countertest to the proposed inference, not a physical equal-data pair.

The first false line of that general-shape proof would be: “the Dirichlet eigenspace at $k^2$ is finite-dimensional, therefore this eigenfunction has finite spherical-harmonic support or an entire decaying continuation.” Finite-dimensionality counts independent eigenfunctions; it does not bound the angular degrees of one eigenfunction. For the ball, the decisive extra structure was the common radius and the diagonal conditions $a_{\ell m}j_\ell(kr)=0$. That structure is lost for a general boundary.

## What still follows for a physical arbitrary component

Suppose $K$ is a bounded connected smooth domain with $\overline K\subset G_D$, and suppose $U_D=0$ on $\partial K$. The restriction $U_D|_K\in H_0^1(K)$ is nonzero, since zero on $K$ would imply zero on all of connected $G_D$, contradicting the incident wave at infinity. Thus $k^2$ is a Dirichlet eigenvalue of $K$.

Moreover, $\Re U_D|_K$ and $\Im U_D|_K$ are linearly independent over $\mathbb R$. Otherwise some real $a,b$, not both zero, would make $a\Re U_D+b\Im U_D=0$ on $K$, and hence on connected $G_D$ by unique continuation. Along $x=td$ for all large $t$, the outgoing decay would imply

\[
a\cos(kt)+b\sin(kt)=O(t^{-1}).
\]

A nonzero sinusoid cannot tend to zero: choose a sequence tending to infinity at one of its maxima. This is a contradiction. Hence the real eigenspace has dimension at least two. Nonresonance and simple eigenvalues are excluded, but a multiple eigenvalue does not yield a contradiction from this reasoning.

This real/conjugate-field independence is a classical spectral diagnostic, already present in the supplied Serranho Theorem 2.18 proof (attributed there to Gintides). It is proved directly above and is not claimed as new. Neither eigenvalue nonresonance nor simplicity belongs to the original problem.

## Reproducibility and limitations

The derivation requires no floating-point computation or executable numerical certificate. It can be reproduced by checking the radial ODE projection, the boundary terms in (2.1), the finite sum (3.2), the free-collar path replacement, and the outgoing harmonic-coefficient uniqueness argument. The general-shape countertest is an exact implicit-function construction, with all required signs controlled uniformly on one fixed annulus; no numerical level-set plot is evidence for it.

Intermediate conclusions, the proof steps, the failed extension, the countertest, search/source exposure, and branch decisions are persisted through native MCP memory in the declared namespace. Only this helper output and its own new memory/log records were written. No old result, pending verification, Git branch, canonical state, other workspace, Device B, or Goal status was modified. There are no formalization claims. Root must decide whether to submit this scoped complete packet to a separate real verifier; this helper did not duplicate M63, M64, or M65.

# Theorem: every disjoint added ball changes the full complex physical far field

## Statement

Fix the original real $k>0$ and $d\in S^2$, and the coefficient-one incident field $p_d(x)=e^{ikd\cdot x}$. Let $D\subset\mathbb R^3$ be any bounded open obstacle with $C^\infty$ boundary and connected exterior $G_D=\mathbb R^3\setminus\overline D$; neither $D$ nor its boundary need be connected. Let $r>0$ and $c\in\mathbb R^3$ satisfy $\overline{B_r(c)}\subset G_D$. Then $D^+=D\cup B_r(c)$ is admissible and its full complex physical far-field function differs from that of $D$:

\[
U_{D^+}^{\infty}(\,\cdot\,;d,k)
\ne U_D^{\infty}(\,\cdot\,;d,k).
\]

This holds at every radius, including all ball Dirichlet resonances, and whether or not $U_D(c)=0$. More basically, $U_D$ cannot vanish on the whole sphere $\partial B_r(c)$.

## Proof

Admissibility and connectedness of $G_{D^+}=G_D\setminus\overline{B_r(c)}$ follow from Lemma 1.

Suppose first that $U_D=0$ on $\partial B_r(c)$. The total field is a regular Helmholtz solution on a neighborhood of the whole closed ball, because that ball is contained in the open exterior. Lemmas 2 and 3 give an entire finite regular spherical-wave sum $E$ agreeing with $U_D$ throughout connected $G_D$, with $E(x)=O(|x|^{-1})$. But the outgoing scattered field satisfies $u_D^s(x)=O(|x|^{-1})$, while $|p_d(x)|=1$. Thus throughout the far exterior,

\[
1=|p_d(x)|=|E(x)-u_D^s(x)|\le |E(x)|+|u_D^s(x)|=O(|x|^{-1}),
\]

which is impossible. This proves the zero-sphere exclusion without any nonnodal-center or nonresonance assumption.

Now suppose the two full complex far fields are equal. The difference $u_{D^+}^s-u_D^s$ is outgoing, solves Helmholtz on $G_{D^+}$, and has zero far field. The outgoing uniqueness argument gives equality outside a containing ball; unique continuation and the connectedness proved in Lemma 1 give $U_{D^+}=U_D$ on all of $G_{D^+}$. Taking the continuous exterior trace on the added sphere yields $U_D=U_{D^+}=0$ there. This contradicts the zero-sphere exclusion just established. Therefore the far fields cannot be identical.

---

# General physical backgrounds: transverse current, shrinking-ball backflow, and exact data change

RH_MODE=RETHLAS_ONLY. Required model/effort: gpt-6-astra / ultra; effective backend UNVERIFIED. This is a post-comparison author candidate, not a blind experiment, native-verifier output, or final nonauthor certification.

The original k>0, d in S^2 and coefficient-one incident p_d(x)=exp(ikx·d) are fixed throughout. No pending verification, including M63, M64 or M65, is a premise. The earlier two-ball calculation motivates the present construction; the estimates needed here are reproduced, and the general-background Green function is constructed below.

## Scope and notation

D is a nonempty bounded open set with C-infinity one-sided boundary Gamma and connected exterior G=R^3\closure(D). Neither D nor Gamma is required to be connected. Let U=p_d+u^s be its physical sound-soft field and J=Im(conj(U)grad U). For any unit omega write P_omega=I-omega tensor omega.

Use the common calculational normalization
u^s(r theta)=e^(ikr)f_D(theta)/r+O(r^-2).
Any other fixed common nonzero far-field prefactor changes both sides of our data comparisons by that prefactor. It changes neither equality nor convergence. Define
Phi_k(x,y)=e^(ik|x-y|)/(4pi|x-y|).

The proposed result is a universal obstruction to stability of pointwise forward-current coercivity under the specifically stated addition of a tiny disjoint component. It does not establish a topology-preserving C-infinity deformation result, nor a uniform bound over different obstacles or centers.

## Standard dependencies with exact scope

We use the following classical local and scattering facts.

- An outgoing Helmholtz solution outside a ball has a smooth far-field expansion with spatial first derivatives O(1/r), and radial differentiated remainder O(r^-2). A zero far field implies zero solution outside that ball (Rellich).
- Helmholtz solutions are real analytic inside their domains and satisfy unique continuation on a connected open domain.
- Smooth homogeneous Dirichlet data on a smooth boundary give a solution smooth up to that original boundary locally. This says nothing about continuation through the obstacle.
- For a smooth compact surface Gamma with normal nu pointing from D into its exterior, the single and double potentials S_k,D_k have traces
  gamma^+ S_k phi=gamma^- S_k phi=S_k phi,
  gamma^± D_k phi=(±I/2+K_k)phi;
  the double-layer normal derivative has no jump, and
  partial_nu^± S_k phi=(∓I/2+K'_k)phi.
  On a C-infinity Gamma, the boundary operators S_k,K_k map H^s to H^(s+1) for each nonnegative integer s, and are compact on C(Gamma). Potentials and their kernels are smooth away from Gamma.
- Green's identity applies to the smooth interior/exterior pieces; in particular div Im(conj(V)grad V)=0 for a Helmholtz solution.

A public source checked for the layer statements and direct construction is Pedro Serranho, *A Hybrid Method for Inverse Obstacle Scattering Problems*, Göttingen dissertation (2007), paper_id=Serranho-2007-dissertation, theorem_id=Theorems 2.9--2.13 and Remark 2.14, arXiv id=not identified, https://d-nb.info/988952734/34. The definitions and relevant proofs on printed pp.16 and 21--25 were downloaded, extracted and read. The source introduces a connected boundary. We use its local jump/mapping statements componentwise and prove the needed general-boundary solvability below. Off-diagonal kernels between distinct compact components are smooth. Thus connected boundary and interior nonresonance are not silently added.

# Lemma 1. Every exterior open set contains transverse physical current

## statement

For every nonempty D as above,
{ x in G : P_d J(x) != 0 }
is an open dense subset of G.

## proof

The components of U, their derivatives, and therefore J are real analytic in G. If P_d J vanished on a nonempty open set, analyticity and connectedness would make it vanish throughout G. Then J=q d for a real analytic scalar q, and div J=0 gives d·grad q=0.

Choose R with closure(D) contained in B_R. If x·d>R, the entire forward ray x+td, t>=0, lies in G. The physical asymptotics give
U=p_d+O(|x|^-1), grad U=ikd p_d+O(|x|^-1),
hence J=kd+O(|x|^-1). Constancy of q on the forward ray implies q(x)=k. Thus J=kd on an exterior half-space. Analyticity then gives J=kd everywhere in G.

But D is nonempty and bounded, so it has a boundary point. Smoothness up to Gamma and U|Gamma=0 imply J tends to zero there, contradicting J=kd with k>0. Hence the transverse zero set has no interior. Its complement is open by continuity and dense by the preceding contradiction.

Nonemptiness is necessary: D empty gives U=p_d and J=kd.

# Lemma 2. General-background outgoing Green function, with controlled regular part

## statement

For every y in G there is an outgoing Dirichlet Green function
G_D(x,y)=Phi_k(x,y)+H_D(x,y),
zero on Gamma, with H_D smooth in x throughout G. If a closed ball N lies in G, H_D is jointly C-infinity on N×N. Its far field G_D^infinity(theta,y) is jointly smooth on S^2×N and is not the zero function of theta for any y in N.

No interior spectral exclusion and no connectivity of D or Gamma is required.

## proof

Fix a real coupling parameter eta>0 and let
B=I/2+K_k-i eta S_k
on C(Gamma). The standard compact mapping statements make B Fredholm of index zero. We give the injectivity argument because it removes the otherwise dangerous interior-resonance hypothesis.

If B phi=0, first bootstrap the homogeneous density: phi belongs to C(Gamma), hence L^2(Gamma), and phi=-2(K_k-i eta S_k)phi successively belongs to every H^s(Gamma) by the smoothing mapping properties, hence is C-infinity. The outgoing combined potential v=(D_k-i eta S_k)phi is therefore smooth up to each side of Gamma and has zero exterior Dirichlet trace. Green's imaginary flux identity, outgoing asymptotics and Rellich make v zero outside a ball, and unique continuation on connected G makes it zero throughout G. The jump relations give
v^-=-phi, partial_nu v^-=-i eta phi.
Sum Green's first identity over the components of D:
i eta integral_Gamma |phi|^2
= integral_D (|grad v^-|^2-k^2|v^-|^2).
The right side is real, so phi=0. Compactness of Gamma as a smooth manifold ensures finitely many components: a finite cover by connected coordinate neighborhoods meets every component. The argument is valid componentwise without assuming any one component.

Thus B is invertible, with a bounded inverse on C(Gamma). For smooth boundary data its solution density is smooth, again by the smoothing identity. Define
phi_y=B^(-1)[-Phi_k(.,y)|Gamma],
H_D(x,y)=(D_k-i eta S_k)phi_y(x).
These formulas solve the boundary condition exactly and make H_D outgoing and homogeneous in x on G.

Choose a slightly larger closed exterior neighborhood N' containing N, still separated from Gamma. The map y↦-Phi_k(.,y)|Gamma is C-infinity from N' to C(Gamma), with bounded derivatives of each fixed order. Applying the fixed bounded inverse shows the same for y↦phi_y. The observation kernels for the combined potential and all their x derivatives are uniformly smooth on N'×Gamma. Differentiating under the integral therefore proves joint smoothness of H_D on N×N, with finite bounds for every prescribed finite derivative order.

The far field is given directly by the combined-potential kernel:
H_D^infinity(theta,y)
=(1/(4pi)) integral_Gamma [-ik theta·nu(z)-i eta]e^(-ik theta·z)phi_y(z)dS_z.
Adding e^(-ik theta·y)/(4pi) gives G_D^infinity. The same derivative bounds prove the stated joint smoothness.

If G_D^infinity(.,y)=0, Rellich makes G_D(.,y) zero outside a ball. The domain G\{y} is connected: any polygonal path in connected open G can be detoured around a sufficiently small ball about y contained in G. Unique continuation gives zero throughout G\{y}. This contradicts
G_D(x,y)=1/(4pi|x-y|)+O(1)
near y, since H_D is smooth there. Therefore its far field is nonzero.

# Lemma 3. Exact unit-sphere operators for a small ball

## statement

For small real t define the outgoing unit-sphere potential
mathcal S_t mu(y)=integral_(S^2) e^(it|y-omega|)mu(omega)/(4pi|y-omega|)dS_omega,
|y|>1,
and let S_t be its boundary trace. Let M mu=(1/(4pi))integral mu be the constant average. For any fixed nonnegative integer s,
S_t=S_0+itM+O_(H^s→H^(s+1))(t^2).
On every degree-l spherical harmonic Y,
S_0Y=Y/(2l+1),
mathcal S_0Y(r omega)=r^(-l-1)Y(omega)/(2l+1).
Thus S_0:H^s→H^(s+1) is an isomorphism.

## proof

For r>1 the generating expansion of the Newton kernel and the spherical-harmonic addition formula give the displayed multipliers. Their decay 1/(2l+1), with the spectral Sobolev norms on S^2, proves the isomorphism.

For q=|omega-eta|, Taylor's formula gives
e^(itq)/(4pi q)=1/(4pi q)+it/(4pi)+t^2 q F(tq),
where F is entire with bounded derivatives on the fixed compact interval under consideration. The remainder and its first weak tangential derivative are bounded by Ct^2: |grad_omega q|<=1 almost everywhere. Integration on the compact sphere bounds the remainder from L^2 to H^1.

Its kernel is zonal and so commutes with every rotation. Differentiating along rotation vector fields and commuting these derivatives onto the input upgrades the bound to H^s→H^(s+1). Products of rotation fields give equivalent integer Sobolev norms. Density extends the calculation from smooth functions. No truncated Helmholtz solution or unproved large-order asymptotic is used.

# Lemma 4. Exact small-ball solution and scaled current transfer

## statement

Fix x0 in G, a closed neighborhood N of x0 contained in G, and put
U0=U(x0), g=grad U(x0), J0=Im(conj(U0)g),
beta=ik+4pi H_D(x0,x0).

For sufficiently small epsilon>0, D_epsilon=D union B_epsilon(x0) is admissible and its exact physical total field has, on every fixed compact K contained in {y:|y|>1},
U_epsilon(x0+epsilon y)
=U0 A(y)+epsilon[(g·y)C(y)-beta U0 A(y)]
+O_(C^1(K))(epsilon^2),
where A(y)=1-|y|^-1 and C(y)=1-|y|^-3.

For y=r omega, this implies
J_(U_epsilon)(x0+epsilon r omega)
=T(r)P_omega J0+N(r)(J0·omega)omega+O(epsilon),
where
T(r)=(r-1)^2(r^2+r+1)/r^4,
N(r)=(r-1)^3(r+1)/r^4.
The error is uniform on each such fixed compact K. All constants are allowed to depend on D,k,x0,N,K.

## proof

A closed ball sufficiently small about x0 lies strictly inside G. Removing it leaves G connected: take paths in G and, whenever they enter the ball, replace that part by a path on a slightly larger concentric sphere still contained in G. Such a sphere is connected in three dimensions. The new obstacle is bounded, open and smooth, with separated boundary components.

Seek the exact field in the form
U_epsilon(x)=U(x)-epsilon integral_(S^2)
G_D(x,x0+epsilon eta)mu_epsilon(eta)dS_eta.
It already has zero trace on the original Gamma, solves Helmholtz outside both obstacles, and differs from p_d by an outgoing field. On the new sphere its exact zero-trace equation is
T_epsilon mu_epsilon=f_epsilon,
T_epsilon=S_(k epsilon)+epsilon R_epsilon,
R_epsilon mu(omega)=integral_(S^2)
H_D(x0+epsilon omega,x0+epsilon eta)mu(eta)dS_eta,
f_epsilon(omega)=U(x0+epsilon omega).

For a fixed integer s>=6, Lemmas 2--3 and Taylor expansion give
T_epsilon=S_0+epsilon beta M+O_(H^s→H^(s+1))(epsilon^2),
f_epsilon=U0+epsilon g·omega+O_(H^(s+1))(epsilon^2).
Indeed the smooth regular-part kernel contributes
4pi epsilon H_D(x0,x0)M
at first order; the next term is O(epsilon^2) in every fixed finite kernel derivative norm. A norm-convergent Neumann series for
I+S_0^(-1)(T_epsilon-S_0)
therefore gives an exact inverse for all sufficiently small epsilon, and
mu_epsilon=U0+epsilon(3g·omega-beta U0)
+O_(H^s)(epsilon^2).
This uses S_0(1)=1 and S_0(g·omega)=(g·omega)/3. Substitution and the uniformly bounded inverse justify the remainder. The representation with this exact density is the unique physical solution by exterior Dirichlet uniqueness. The density expansion is used only to estimate that exact solution.

For x=x0+epsilon y with y in K, the free part of the layer is mathcal S_(k epsilon)mu_epsilon(y). On K, all free kernels and their first y derivatives are uniformly smooth. Lemma 3 gives its zero-frequency constant and linear terms:
U0/r+epsilon(g·y)/r^3-epsilon beta U0/r+ik epsilon U0
+O_(C^1(K))(epsilon^2).
The regular Green part contributes
4pi epsilon H_D(x0,x0)U0+O_(C^1(K))(epsilon^2).
Subtracting both from U(x0+epsilon y)=U0+epsilon g·y+O_(C^1(K))(epsilon^2) proves the displayed scaled field expansion.

The physical gradient is epsilon^-1 grad_y. On multiplying the field and conjugate gradient expansions, the leading epsilon^-1 term is real and contributes no current. The terms containing beta combine as -(beta+conj(beta))|U0|^2 A grad A, also real. The remaining current is
A grad_y[(J0·y)C]-(J0·y)C grad_y A+O(epsilon).
The differentiated O(epsilon^2) field remainder becomes O(epsilon) in this current, including its product with the leading scaled gradient.

Since
grad A=y/r^3, grad C=3y/r^5,
the tangential eigenvalue of this real linear map on J0 is
AC=T(r).
Its radial eigenvalue is
AC-r^2(r^-3-3r^-5+2r^-6)=N(r).
This yields the stated formula. In particular N(r)/T(r)=(r^2-1)/(r^2+r+1) tends to zero as r decreases to 1. No boundary Taylor expansion with epsilon-dependent curvature is required.

# Lemma 5. Exact leading far-field change

## statement

For the fixed x0 of Lemma 4 and every nonnegative integer m,
f_(D_epsilon)-f_D
=-4pi epsilon U0 G_D^infinity(.,x0)+O_(C^m(S^2))(epsilon^2).
If J0 has a nonzero transverse component, there are c,C>0 such that
c epsilon <= ||f_(D_epsilon)-f_D||_(L^2(S^2)) <= C epsilon
for all sufficiently small epsilon.

## proof

Take the far field of the exact representation in Lemma 4:
f_(D_epsilon)(theta)-f_D(theta)
=-epsilon integral_(S^2)
G_D^infinity(theta,x0+epsilon eta)mu_epsilon(eta)dS_eta.
Lemma 2 gives uniform C^m angular bounds and smooth source dependence. Taylor expansion and mu_epsilon=U0+O_(H^s)(epsilon) give the first formula, with sphere area 4pi.

Nonzero transverse J0 implies U0!=0. Lemma 2 says the smooth function G_D^infinity(.,x0) is nonzero. The leading coefficient therefore has strictly positive L^2 norm. The triangle and reverse-triangle inequalities give the asserted two-sided estimate after reducing epsilon. In particular the construction never has exactly equal original far fields.

## Countertests, comparison and first remaining original-problem implication

The root-supplied statements establish that the earlier time-reversal closure and finite-source exclusions are covered by retained N2/N3/M1/M31. They are not new results in this packet, and their complete proofs are not used here. General physical backflow already existed in a retained construction; the theorem below concerns every nonempty physical background and arbitrarily small additions, with controlled exact data change.

The nonempty hypothesis in Lemma 1 cannot be dropped: the empty obstacle has J=kd. The outgoing physical hypothesis cannot be replaced by an arbitrary local Helmholtz field: a real standing field has zero current. Neither example satisfies the corrected antecedent.

A transverse point x0 is fixed before the small-radius constants are chosen. No uniform estimate as x0 approaches Gamma is claimed. The final approximation result below uses a diagonal choice of epsilon after each center, explicitly accommodating deterioration of those constants. The negative-current bound is independent of epsilon for a fixed center, but may tend to zero along the sequence of centers.

These results do not provide an original equal-data pair. The separate helper packet tests a closer possibility and excludes exact invisibility of adding any disjoint ball, including resonant radii and nodal centers. Its attempted extension to arbitrary added smooth components fails at a specific implication, countertested there by an entire eigenfunction with a nonspherical analytic zero boundary and nondecaying behavior.

The one first open implication of the selected original-pair subroute is:

For an admissible D and a nonempty bounded smooth E with closure(E) contained in G_D and D union E admissible, does U_D|boundary(E)=0 lead to a contradiction?

This is exactly the issue of invisibility of adding an arbitrary disjoint component: if the zero trace held, the same original U_D would be the unique physical total field for D union E and their far fields would coincide; conversely equal fields outside the union and continuation give that trace. The disjoint-component problem is only a subcase of the original alternatives. No reduction of all unequal obstacle pairs to this case is claimed.

# Theorem. Universal shrinking-ball backflow with small, strictly unequal physical data

## statement

Fix the original k>0 and d in S^2, with coefficient-one incident p_d. Let D be any nonempty original admissible obstacle.

1. Every nonempty open subset O of G_D contains a point x0 with nonzero transverse physical current.
2. Such an x0 can be chosen with a closed neighborhood inside O. There exist r*>1, omega* in S^2, c*>0 and epsilon*>0 such that for every 0<epsilon<epsilon*, the obstacle D_epsilon=D union B_epsilon(x0) is admissible and
   J_(U_epsilon)(x0+epsilon r*omega*)·d <= -c*.
   The strict inequality persists on a nonempty exterior open set. Simultaneously, for every fixed m,
   f_(D_epsilon)-f_D=-4pi epsilon U_D(x0)G_D^infinity(.,x0)+O_(C^m)(epsilon^2),
   and the far-field difference is nonzero.
3. There exists a sequence D_n, each obtained by adding one disjoint ball to D, such that closure(D_n) tends to closure(D) in Hausdorff distance and f_(D_n) tends to f_D in C^m(S^2) for every fixed m. Every D_n has physical backward longitudinal current on an exterior open set and f_(D_n)!=f_D.

The constants in item 2 are local to the fixed background and center. The theorem asserts no globally uniform constants and no convergence in a boundary topology that fixes the number of components. It establishes neither original A nor B.

## proof

Item 1 is Lemma 1. Since the transverse-current set is open, choose x0 inside O and a sufficiently small closed neighborhood contained in O.

Write J0=J_U(x0), L=J0·d, J_T=P_d J0, b=|J_T|>0 and e_T=J_T/b. Choose
t=min{1/2, b/[2(|L|+b)]}>0,
omega*=(d+t e_T)/sqrt(1+t^2).
Then
d·P_(omega*)J0=(t^2 L-tb)/(1+t^2)<0.
Let m0 be its negative.

The current limit in Lemma 4 at r omega* has longitudinal component
-T(r)m0+N(r)(J0·omega*)(d·omega*).
Since N(r)/T(r) tends to zero as r decreases to 1, choose and fix r*>1 such that the absolute value of the second term is at most T(r*)m0/2. This gives a fixed strictly negative limiting value at r*omega*. Fix a compact exterior scaled neighborhood K of that point. Lemma 4's O(epsilon) current remainder is uniformly smaller than T(r*)m0/4 for all sufficiently small epsilon. Thus the bound holds with c*=T(r*)m0/4. Reduce epsilon* further to keep the ball and the chosen evaluation neighborhood inside the fixed exterior neighborhood, disjoint from D. Lemma 4 proves all geometric admissibility and physical boundary conditions. Continuity of the exact current gives the stated open set. Lemma 5 proves the exact far-field statement and its nonvanishing, completing item 2.

For item 3 fix any boundary point b0 of D. For each n choose a transverse-current point x_n in G_D∩B_(1/n)(b0), possible by Lemma 1 and the local exterior side. Apply item 2 at this fixed x_n. Only afterwards choose a radius epsilon_n small enough that its backflow conclusion holds and
epsilon_n < min{dist(x_n,closure(D))/4, 1/n},
||f_(D union B_epsilon_n(x_n))-f_D||_(C^n(S^2))<1/n.
The estimate in Lemma 5 guarantees the latter choice for each fixed n; no uniformity in x_n is required. Choose standard increasing derivative norms, so control of C^n controls each fixed lower-order norm. The far-field difference remains nonzero after making the radius smaller.

Since D is a subset of D_n, and every satellite point is within |x_n-b0|+epsilon_n<2/n of closure(D), the Hausdorff distance is at most 2/n. The diagonal far-field inequalities give convergence in every C^m. Every D_n retains the exact original p_d and outgoingness because the added layer is outgoing and its boundary equation is solved exactly. Each has a smooth separated extra component and connected exterior. The proof is complete.

## Reproduction and verification status

All estimates above are analytic operator estimates for exact solutions. There is no finite-mode matching, floating certificate, or formalization claim. Reproduce the argument by checking the summed interior Green identity in Lemma 2, the rotation-commuted kernel remainder in Lemma 3, the exact boundary equation and scaled physical-gradient factor in Lemma 4, and the nonzero Green far field in Lemma 5.

No native verifier was invoked by this continuation; the current input reserves root-owned fresh submissions and prohibits duplicating the three running ones. This complete normalized candidate may be reviewed independently by that stage. Its original-goal coverage is explicitly scoped.

---

# Final target: the original fixed-incidence inverse obstacle problem

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

Unresolved. The complete results above prove neither alternative A nor alternative B. The small-ball construction has strictly unequal data; arbitrarily close data is insufficient. The all-radius ball exclusion does not settle arbitrary added components or general pairs.

The single first open implication in the selected original-pair subroute is: for an admissible D and a nonempty bounded smooth E with closure(E) contained in G_D and D union E admissible, does U_D=0 on the full boundary of E imply a contradiction?

If this zero trace holds, restricting the same original coefficient-one plane-plus-outgoing field gives the physical solution of D union E and hence an exact pair under alternative B. Conversely equality of the full complex far fields for this pair gives equality in the connected exterior of the union by Rellich and unique continuation and therefore the zero trace. The ball proof settles this implication only when E is a ball. The explicit analytic nodal-domain countertest invalidates the attempted finite-angular-support extension to general E; its field is auxiliary and does not settle the physical implication. No reduction of arbitrary original obstacle pairs to this disjoint-addition subcase has been proved.

