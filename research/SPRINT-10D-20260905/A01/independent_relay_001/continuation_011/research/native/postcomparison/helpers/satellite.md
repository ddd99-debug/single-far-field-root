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

These facts and the outgoing asymptotic proof were also checked in the supplied extracted source `data/relay001/continuation_011_postcomparison.refs/physical_sources/hybrid_method.txt`: Pedro Serranho, *A Hybrid Method for Inverse Obstacle Scattering Problems* (2007), Theorem 2.4 and its proof, Lemma 2.7, Corollary 2.8, and the analyticity discussion following Theorem 2.3. This source's Rellich statement refers to another proof; the harmonic-coefficient argument above supplies the required special case here. `paper_id=Serranho 2007 dissertation`; `arXiv id=not applicable`; [primary repository identifier](https://doi.org/11858/00-1735-0000-0006-B38F-0). No uninspected paper theorem is a dependency.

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
