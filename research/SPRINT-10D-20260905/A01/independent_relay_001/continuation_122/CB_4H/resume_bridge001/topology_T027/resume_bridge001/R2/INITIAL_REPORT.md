# R2 independent initial report — C122-BRIDGE-01

Review status: **COMPLETE**. The exact frozen T1, T2 and T3 are independently supported in their stated scope. **First unsupported arrow within T1–T3: NONE.** No carrying repair is proposed. This is an independent informal reconstruction, not a verifier-service result, a Lean result, root acceptance, or resolution of the full CB/SC problem.

The reviewed object is `results/c018_topology/T027/frozen_user_stop001/`. All original bytes remain unchanged. Exact hashes and actual semantic read ranges are recorded below and in `READ_SCOPE.json`; the report's own final binding is in `REVIEW_BINDING.json`.

## Role, authority and independence

This is the new nonauthor R2 role, with physical/topological emphasis but a complete reconstruction of T1–T3. The assignment requests `gpt-6-astra`, `reasoning_effort=max`, `fork_context=false`; backend **UNKNOWN**. The exposed leaf tools do not provide a self-model-selection interface. I record the requested pair without claiming a new successful model-setting request or verified backend identity. No descendants or additional model roles were requested.

The first actual clock observation was 2026-10-07 05:24:36 UTC. The entire current authorization, bridge task and BOUNDARY.json were read before the mathematical review. Their bridge instructions supersede the old lead, memory, scheduling and ultra instructions. No Goal, Git/GitHub, configuration, account, service, database, installation or model-test action was taken. No denied memory/search/fresh request was retried.

### EXPOSURE

Before freezing this INITIAL_REPORT, I did **not** read:

- C122_INTERRUPTION_REVIEW_AND_BRIDGE_SCOPE.md;
- current peer reports or verdicts, any other new role directory, or the lead's new mathematical conclusions;
- an external “no error found” opinion.

I did read the specified frozen author object, including its status/provenance labels, its claimed novelty comparison, the task's expected formulas, and the supplied historical statements and selected proof modules listed below. These are disclosed exposure, not correctness premises. In particular, the frozen AUTHOR_RESEARCH / INDEPENDENT_REVIEW_NOT_RUN_USER_STOP labels and historical “new” or “complete” prose do not enter the proof. The included C033 global component/angle conclusions are not used to replace the finite-order proof. No inherited acceptance is used.

## 1. Exact scope and per-claim disposition

The physical data are a single fixed \(k>0\), \(d\in S^2\), and \(p(x)=e^{ikd\cdot x}\), with coefficient one. Each \(D_j\) is bounded open, one-sided \(C^\infty\), and has connected full exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\). Its actual field \(U_j=p+s_j\) solves \((\Delta+k^2)U_j=0\) on all of \(G_j\), has zero trace on **every** material wall, and only \(s_j\) is outgoing. Far fields use \(s_j(r\omega)=e^{ikr}f_j(\omega)/r+O(r^{-2})\). Equality is equality of the whole complex function on \(S^2\).

| Claim | Exact additional hypotheses | Independent disposition | First unsupported arrow |
|---|---|---|---|
| T1 | For some \(x_0\in\mathbb R^3,\ell>0,O\in O(3)\), an open angular interval \(J\) of length \(<2\pi\), and \(0<\delta<1\), the inverse-parabolic chart defined below sends \((1-\delta,1)^2\times J\) into the **unbounded** common fluid component \(E\). Its \(a=1\) and \(b=1\) half-faces are genuine respective own walls, meeting along their own smooth edge, with the stated exterior sides. | Supported: \(f_1\ne f_2\), equivalently the complete \(H^{1/2}\) difference trace on any sphere enclosing both materials is nonzero. | NONE |
| T2 | The precise \(\eta,\lambda,\chi,w,K_\pm,\Phi_\pm\) construction below, \(\epsilon=1/20,c=21/20\), any permitted cutoffs, **every** \(L\in[5\pi,15\pi]\), physical scaling \(x=(L/k)O_dy\), \(O_de_3=d\), and \(\Sigma=\partial B_{30\pi/k}\). | Supported: distinct finite smooth ball-like materials; each whole boundary, material and own exterior connected; legal CB and SC; an actual bounded common-fluid component; unequal original-\(p\) far fields. | NONE |
| T3 | Fix \(L\); a nonempty angular interval \(J_0\Subset J_1\), with \(\lvert J_1\rvert<2\pi\); sufficiently small \(0<\delta_\mu<w/2\); each orientation-preserving global smooth diffeomorphism fixes the stated set \(A\) pointwise and a neighborhood of and the region outside \(\Sigma\). The entire new fields are recomputed for the same \(p\). | Supported for arbitrary finite such diffeomorphisms, without a smallness assumption: legal ball-like distinct materials, preserved exposed arc and actual common access, unequal full far fields. | NONE |

T1 needs neither connected material nor connected whole boundary. T2 and T3 establish these extra CB conditions and simple connectedness themselves. None of the three claims is full CB/SC uniqueness, a same-data pair, a near-root, or a quantitative residual lower bound.

## 2. Full physical chain before local calculation

For a fixed smooth obstacle, truncate its actual fluid at a sphere strictly outside the whole material. The exact outgoing spherical operator is diagonal on **all** \(Y_{\ell m}\):
\[
 \Lambda_{\rm out}Y_{\ell m}
 =k\frac{h_\ell^{(1)\prime}(kR)}{h_\ell^{(1)}(kR)}Y_{\ell m}.
\]
The real \(j_\ell,y_\ell\) Wronskian excludes a common positive-real zero, so the denominator does not vanish. The multipliers are \(-(\ell+1)/R+O((\ell+1)^{-1})\); their difference from the decaying Laplace DtN is compact \(H^{1/2}\to H^{-1/2}\).

On \(H^1\) functions with zero trace on all material walls, the form
\[
 \int_\Omega(\nabla u\cdot\nabla\bar v-k^2u\bar v)
 -\langle\Lambda_{\rm out}u,v\rangle
\]
is Fredholm of index zero: its Laplace version plus a positive \(L^2\) term is coercive, and bounded-domain compact embedding and the DtN difference give compact perturbations. Smooth boundary data have an \(H^1\) lift. In the homogeneous outgoing kernel, the imaginary Green identity gives the nonnegative complete outgoing flux \(k\|f\|_{L^2(S^2)}^2=0\). Spherical completeness, then connected continuation, give zero field. Thus the fixed-domain problem is uniquely solvable. No varying-domain inverse estimate or interior-shell nonresonance is being assumed.

This reconstructs the carrying content of FORWARD_SETUP.md, rather than importing C096's different partial-port geometry. The actual outer condition is
\[
 (\partial_r-\Lambda_{\rm out})U
 =(\partial_r-\Lambda_{\rm out})p.
\]
The total field is not assigned a homogeneous radiation condition. Interior analytic continuation follows, for example, from the harmonic lift \(e^{kt}u(x)\). Local smoothness up to a zero smooth wall follows by flattening, tangential elliptic regularity, solving for the second normal derivative, and iterating. A smooth extension across an own wall represents jets only; it is not a solution in material.

Suppose \(f_1=f_2\). Outside an enclosing sphere, the outgoing difference has the expansion
\[
 s_1-s_2=\sum_{\ell,m} a_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}.
\]
Its far-field coefficient is \((-i)^{\ell+1}a_{\ell m}/k\), so every coefficient vanishes. Continuation gives \(U_1=U_2\) on \(E\), the unbounded connected component of \(G_1\cap G_2\), **and supplies no equality on a different component**.

Also, \(\Re U_1\) cannot vanish on a nonempty own-fluid open set. Such vanishing would continue throughout connected \(G_1\), but along
\[
 x_N=(2\pi N/k)d,\qquad
 \Re U_1(x_N)=1+O(N^{-1}).
\]
The outgoing \(O(r^{-1})\) remainder cannot cancel this original coefficient-one plane. This argument retains the actual \(k,d,p\), including for displaced or rotated local charts.

Finally, zero complete difference trace on an enclosing sphere implies zero outgoing difference outside it by the same uniqueness argument, hence equal far fields. Conversely equal far fields give zero exterior difference and trace. This establishes the trace formulation in T1 without angular truncation.

## 3. Rebuilt C033 finite boundary vanishing order

The carrying assertion is local: a real nonzero Helmholtz solution on a connected smooth one-sided graph neighborhood, smooth to and zero on the graph, has a nonzero finite full jet at every graph point. No uniform order is asserted.

Here is a reconstruction of the signed moving-center proof, including the step that cannot be inherited from a label.

First let \(v\) be harmonic in dimension \(m\), in \(\Omega=\{x_m>f(x')\}\) near zero, zero on the graph, and nonzero on every interior open set. Normalize \(f(0)=Df(0)=0\), with \(\|D^2f\|\le M\). For a fixed center \(y\in\Omega\), let \(X=x-y\), \(w=s^2-|X|^2\), and integrate over \(\Omega\cap B_s(y)\):
\[
 H=\int v^2w,\qquad I=\int|\nabla v|^2w^2,\qquad
 J=\int(X\cdot\nabla v)^2w.
\]
All are finite, and \(H>0\). Zero graph trace and vanishing spherical weights remove the respective boundary terms in the following identities:
\[
 I=4\int v(X\cdot\nabla v)w,\qquad
 sH'=(m+2)H+\tfrac12 I.
\]
The first follows from \(\operatorname{div}(v\nabla v\,w^2)\); the second from \(\operatorname{div}(Xv^2w)\) and \(H'=2s\int v^2\).

For
\[
 F=|\nabla v|^2X-2(X\cdot\nabla v)\nabla v,
 \qquad\operatorname{div}F=(m-2)|\nabla v|^2,
\]
the graph flux is **negative**:
\[
 F\cdot\nu=-(X\cdot\nu)|\nabla v|^2,
\]
because the gradient is normal to the zero graph. Multiplying by \(w^2\), integrating and using
\(I'=4s\int|\nabla v|^2w\), gives
\[
 sI'=(m+2)I+8J+B,\qquad
 B=\int_{\partial\Omega\cap B_s(y)}
       (X\cdot\nu)|\nabla v|^2w^2.
\]
Thus the plus sign of \(B\) is a rearrangement of the actual negative boundary flux, not a discarded boundary term. For regular radii this is direct integration by parts; absolute continuity supplies the integrated identities through exceptional radii.

If \(X\cdot\nu\ge0\), then, for \(N=I/H\),
\[
 N'=\frac{B+8J}{sH}-\frac{N^2}{2s}\ge0,
 \qquad I^2\le16HJ.
\]
Consequently \(\log H(s)\) is convex in \(\log s\), with logarithmic derivative \(m+2+N/2\). For \(s_1<s_2<s_3\),
\[
 \log\frac{H(s_2)}{H(s_1)}
 \le\frac{\log(s_2/s_1)}{\log(s_3/s_2)}
       \log\frac{H(s_3)}{H(s_2)}.                 \tag{F1}
\]

Fix a small scale \(r\), choose \(A>M+1\), \(a=Ar^2\), and \(y=ae_m\). Throughout this application of (F1), **the center is fixed while \(s\) varies**. The outward graph normal gives
\[
 (x-y)\cdot\nu=
 \frac{x'\cdot Df(x')-f(x')+a}{\sqrt{1+|Df(x')|^2}}\ge0
 \quad(|x|\le r),
\]
since
\[
 x'\cdot Df(x')-f(x')
 =\int_0^1 t\,x'{}^TD^2f(tx')x'\,dt
 \ge-\tfrac M2|x'|^2.
\]
All graph points in \(B_{r-a}(y)\) lie in \(B_r(0)\), so the sign holds for every \(s\le r-a\), inside the genuine chart.

Put
\[
 G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|x|^2).
\]
It is positive and nondecreasing. For centers distance \(a\) apart,
\[
 (s^2-|x-y|^2)_+\le((s+a)^2-|x|^2)_+,
\]
because, on the positive left-hand support,
\(|x|^2-|x-y|^2\le2as+a^2\). The reverse-center comparison is the same. With
\[
 s_1=r/4-a,\quad s_2=r/2+a,\quad s_3=r-a
\]
we obtain
\(H(s_1)\le G(r/4)\), \(H(s_2)\ge G(r/2)\), \(H(s_3)\le G(r)\). Inserting the inequalities with these directions into (F1) gives
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\quad
 L(\varepsilon)=
 \frac{\log[(1/2+\varepsilon)/(1/4-\varepsilon)]}
      {\log[(1-\varepsilon)/(1/2+\varepsilon)]}.
\]
For small nonnegative \(\varepsilon\), \(L(0)=1\) and \(L(\varepsilon)\le1+C\varepsilon\). At \(r_j=2^{-j}r_0\), set
\(F_j=\log[G(r_j)/G(r_{j+1})]\ge0\). Then
\[
 F_{j+1}\le(1+CAr_j)F_j,\qquad
 F_j\le F_0e^{2CAr_0}=C_*.
\]
It follows that \(G(r_j)\ge G(r_0)e^{-jC_*}\), and monotonicity interpolates a finite-power lower bound \(G(r)\ge c r^\beta\).

A flat smooth jet at zero would instead give
\(|v(x)|\le C_N|x|^N\) for every \(N\), and hence
\(G(r)\le C'_Nr^{2N+m+2}\). This contradicts that fixed-power lower bound. Smooth extension of the graph-side function justifies the Taylor remainder estimate; no convergent boundary Taylor series is presumed.

For Helmholtz in three dimensions, set \(v(x,t)=e^{kt}u(x)\). It is harmonic in dimension four, with a graph independent of \(t\), zero trace and the same graph Hessian bound. Nonzero connected interior continuation ensures its nontriviality. A flat jet of \(u\) would make the lift flat, contradicting the preceding argument. This proves the required C033 lemma in the scope used here.

The physical \(\Re U_1\) from section 2 therefore has a finite nonzero full jet at each own-wall point. An invertible smooth coordinate change and a nonzero smooth scalar gauge preserve nonflatness. This is the precise finite-order input in the following contradiction.

## 4. Full three-dimensional transformation and every-order compatibility

Set
\[
 Z(a,b,\phi)=(ab\cos\phi,ab\sin\phi,(a^2-b^2)/2),\qquad
 T=x_0+\ell O\,Z/|Z|^2 .
\]
For \(a,b>0\) near one, \(R=|Z|=(a^2+b^2)/2>0\), and the map is a local diffeomorphism. Under the same-data supposition the common field on the genuine quadrant is
\[
 u(X)=U_1(x_0+\ell OX)=U_2(x_0+\ell OX),\qquad
 (\Delta_X+\kappa^2)u=0,\quad\kappa=k\ell.
\]
The incident part in these coordinates is precisely
\(e^{ikd\cdot x_0}e^{i\kappa(O^Td)\cdot X}\). Its source was not retuned.

For the Kelvin field \(v(Z)=R^{-1}u(Z/R^2)\),
\[
 \Delta_Zv=R^{-5}(\Delta_Xu)(Z/R^2),\qquad
 (\Delta_Z+\kappa^2R^{-4})v=0.
\]
Indeed the inversion derivative is \(R^{-2}(I-2ZZ^T/R^2)\);
\(\Delta(Z_i/R^2)=-2Z_i/R^4\); these first-derivative terms cancel the product-gradient terms from \(R^{-1}\), while \(\Delta R^{-1}=0\).

The exact metric and Laplacian are
\[
 ds^2=(a^2+b^2)(da^2+db^2)+a^2b^2\,d\phi^2,
\]
\[
 \Delta_Zv=\frac{v_{aa}+a^{-1}v_a+v_{bb}+b^{-1}v_b}{a^2+b^2}
             +(ab)^{-2}v_{\phi\phi}.
\]
With \(W=\sqrt{ab}\,v\), direct differentiation of \(a^{-1/2}\) and \(b^{-1/2}\) cancels both first transverse derivatives and yields
\[
 W_{aa}+W_{bb}+(a^{-2}+b^{-2})W_{\phi\phi}
 +\left[\frac{a^{-2}+b^{-2}}4+
        \frac{16K}{(a^2+b^2)^3}\right]W=0,\qquad
 K=\kappa^2>0.                                           \tag{P1}
\]
All \(\phi\)-derivatives are retained.

The own-wall extension of \(U_1\) represents a smooth full jet near any smaller edge arc. On the genuine quadrant it is the actual \(U_1\); equality there with \(U_2\) supplies the other zero half-face by limits. Thus \(w=\Re W\) is smooth to the corner, zero on both faces, and satisfies (P1) only where required in true fluid. No PDE extension through a solid is used.

Write \(x=1-a,y=1-b\), and \(P_j(\phi,x,y)\) for its degree-\(j\) homogeneous **transverse finite Taylor coefficient**. The two zero faces imply \(P_j(\phi,x,0)=P_j(\phi,0,y)=0\). The transverse-order-preserving part of (P1) has the first coefficients
\[
 T_0=2\partial_\phi^2+\tfrac12+2K,\quad
 T_1=(x+y)(2\partial_\phi^2+\tfrac12+6K),
\]
\[
 T_2=(x^2+y^2)(3\partial_\phi^2+\tfrac34+9K)+24Kxy.
                                                               \tag{P2}
\]
For completeness,
\[
 a^{-2}+b^{-2}=2+2(x+y)+3(x^2+y^2)+O_3,
\]
\[
 \frac{16K}{(a^2+b^2)^3}
 =2K+6K(x+y)+9K(x^2+y^2)+24Kxy+O_3.
\]
The mixed \(24Kxy\) term is present.

If any coefficient is nonzero, choose a smaller connected interval on which some \(P_j\) is not identically zero, and take the least such degree \(n\). All lower coefficient functions and **all their \(\phi\)-derivatives** vanish identically there. Therefore
\[
 \Delta_\perp P_n=0,\qquad
 P_n=A(\phi)H_n,\quad H_n=r^n\sin(n\theta),\quad n\ge2\text{ even}.
\]
Here \(\theta\) is the transverse polar angle, distinct from \(\phi\). The classification follows from the homogeneous polar harmonic equation and vanishing on both axes. It does not presume constant pointwise vanishing order.

The next degree is an odd homogeneous harmonic polynomial zero on both axes, so \(P_{n+1}=0\). Since
\(\Delta_\perp(r^2H_n)=4(n+1)H_n\),
\[
 P_{n+2}=-\frac{T_0A}{4(n+1)}r^2H_n+B(\phi)H_{n+2}.             \tag{P3}
\]
The full \(A''\) term and unrestricted next harmonic coefficient \(B\) remain. Also
\[
 \Delta_\perp P_{n+3}=-T_1P_n,
\]
which is generally nonzero. Nevertheless, the degree \(n+2\) equation is exactly
\[
 \Delta_\perp P_{n+4}
 =-T_0P_{n+2}-T_1P_{n+1}-T_2P_n
 =-T_0P_{n+2}-T_2P_n.                                      \tag{P4}
\]
There is no \(P_{n+3}\) contribution because (P1) has no first transverse derivatives and its remaining operators do not lower transverse degree. The removed \(T_1\) term multiplies the separately proved zero \(P_{n+1}\).

At fixed \(\phi\), put \(P_{n+4}=r^{n+4}f(\theta)\). Its axis values give \(f(0)=f(\pi/2)=0\). Projection of (P4) against \(\sin((n+4)\theta)\) has zero left side by two integrations by parts:
\[
 \int_0^{\pi/2}\sin((n+4)\theta)[f''+(n+4)^2f]\,d\theta
 =[\sin((n+4)\theta)f'-(n+4)\cos((n+4)\theta)f]_0^{\pi/2}=0.
\]
Terms from \(T_0P_{n+2}\) have only transverse sine frequencies \(n,n+2\), including terms with up to four \(\phi\)-derivatives; they are orthogonal to \(n+4\). The \(x^2+y^2\) part of \(T_2P_n\) has frequency \(n\). The remaining condition is
\[
 0=-24K A(\phi) I_n,\qquad
 I_n=\int_0^{\pi/2}\sin((n+4)\theta)\cos\theta\sin\theta
                         \sin(n\theta)\,d\theta .
\]

For **every even integer \(n\ge2\)**, product-to-sum gives
\[
 I_n=\frac14\left[
  \int_0^{\pi/2}\sin(2\theta)\cos(4\theta)\,d\theta
 -\int_0^{\pi/2}\sin(2\theta)\cos((2n+4)\theta)\,d\theta
 \right].
\]
The first integral is \(-1/3\). The second is
\[
 \frac1{2n+6}-\frac1{2n+2}
 =-\frac1{(n+1)(n+3)},
\]
where the endpoint evaluation uses that \(n\) is even. Hence
\[
 I_n=-\frac{n(n+4)}{12(n+1)(n+3)}\ne0.                       \tag{P5}
\]
No finite list of degrees proves or replaces this identity. Since \(K>0\), (P5) makes \(A\) identically zero, a contradiction.

Thus every transverse coefficient vanishes identically on the arc, and differentiating these zero smooth coefficient functions kills every mixed \(\phi\)-jet as well. The entire full jet is flat. Section 3 gives a nonzero finite full jet of this actual real field at the edge, a contradiction. This proves T1.

There was no \(\phi\)-integration, periodicity, Fourier-support assumption, endpoint condition on \(J\), analytic wall assumption, or assertion that an infinite smooth Taylor series converges.

## 5. Complete finite geometry and all cutoffs — T2

Use dimensionless \(y=r\omega\), \(\mu=\omega_3\), \(\epsilon=1/20\), \(c=21/20\). Define
\[
 \eta(s)=0\ (s\le1),\qquad
 \eta(s)=\int_1^s(s-v)e^{-1/(v-1)}\,dv\ (s>1).
\]
It is smooth and flat at 1, nondecreasing, convex, strictly increasing after 1, and unbounded. For example its second derivative is positive after 1 and bounded below by \(e^{-1}\) for \(s\ge2\), proving eventual quadratic growth.

Let
\[
 \omega(q)=\frac{(2q_1,2q_2,1-|q|^2)}{1+|q|^2},\qquad
 V=\{(q,t):t^2+\eta(|q|^2)<1\},
\]
\[
 K_+=\{(1+\epsilon t)\omega(q):(q,t)\in V\},
 \qquad K_-=\{(y_1,y_2,-y_3):y\in K_+\}.
\]
Choose any smooth \(\lambda\) with \(0\le\lambda\le1\), equal to 1 on \([1/2,3/2]\) and to 0 for \(r\le1/4\) or \(r\ge2\). Set
\[
 L_\lambda=\sup|\lambda'|,\quad
 w=\min\{1/1000,\,[100(1+L_\lambda)]^{-1}\}.
\]
Choose any even smooth \(\chi\), \(0\le\chi\le1\), equal to 1 for \(|\mu|\le w/2\) and 0 for \(|\mu|\ge w\). Define
\[
 \Phi_\pm(r\omega)=
 [r\pm c\mu\chi(\mu)\lambda(r)]\omega,\qquad
 D_\pm^{\rm dim}=\Phi_\pm(K_\pm).
\]

### Smooth material, whole boundary and own exterior

The set \(V\) is bounded and convex: \(t^2\) is convex and \(\eta(|q|^2)\) is a convex nondecreasing composition. On its level boundary,
\[
 \nabla[t^2+\eta(|q|^2)]=(2\eta'(|q|^2)q,2t)\ne0.
\]
If \(t=0\), then \(\eta=1\) forces \(|q|>1\) and \(\eta'>0\). Also
\[
 (q,t)\cdot\nabla[t^2+\eta(|q|^2)]
 =2|q|^2\eta'(|q|^2)+2t^2>0
\]
on that boundary. Every ray from zero therefore meets it once, transversely; the radial boundary parametrization is smooth and is a sphere. This gives a ball-like closure and an open-ball interior, with connected entire boundary and simple connectedness.

The coordinate map \((q,t)\mapsto(1+\epsilon t)\omega(q)\) is a smooth diffeomorphism on a neighborhood of \(\overline V\): radii are positive and bounded finite \(q\) stays away from the missing south pole. Its image has the entire image boundary, including the smooth rim where the two radial faces join. No rim edge, zero-thickness connector or omitted wall occurs.

Along each ray,
\[
 \partial_r[r\pm c\mu\chi(\mu)\lambda(r)]
 \ge1-cwL_\lambda>1-c/100=1979/2000>0.
\]
The maps are identity near zero and for \(r\ge2\), so every ray maps increasingly onto itself. For \(R_\pm(r,\omega)>0\) their Cartesian Jacobian determinant is
\((R_\pm/r)^2\,\partial_rR_\pm>0\); angular derivatives do not alter this triangular determinant. Thus they are orientation-preserving global smooth diffeomorphisms. Arbitrarily large finite derivatives of an allowed \(\chi\) do not invalidate this argument.

For \(K_+\), the closure along a cap direction is one interval
\[
 [1-\epsilon\sqrt{1-\eta(|q|^2)},
   1+\epsilon\sqrt{1-\eta(|q|^2)}]
\]
when \(\eta<1\); at \(\eta=1\) it degenerates to the single rim point \(r=1\). A fluid point lies above or below this closed interval and can move respectively to an outer free sphere or an inner free sphere. Directions in a neighborhood of the missing south pole meet no closure and connect those two spheres. The rim point itself is excluded from the exterior; fluid points on its ray still have the appropriate inward or outward path. These paths show connectedness of the **whole own exterior**. Reflection gives the result for \(K_-\), and ambient diffeomorphisms preserve it for \(D_\pm^{\rm dim}\).

Consequently both finite materials are bounded, one-sided smooth, connected and ball-like, with connected whole boundaries, connected own exteriors and simple connectedness. Compact smooth boundaries have positive individual collars; no uniform collar size over all possible cutoffs is claimed.

### Exact half-faces, including the opposing flat correction

All original cap radii lie in \([1-\epsilon,1+\epsilon]\), where \(\lambda=1\). For \(\mu\ge0\), \(K_+\) has the full radial interval \((1-\epsilon,c)\). For \(\mu>0\) small, write
\[
 F(\mu)=1-\sqrt{1-\eta((1+\mu)/(1-\mu))},\qquad
 s=c\mu\chi(\mu).
\]
The four true radial wall values are
\[
 \begin{array}{c|cc}
 &\text{inner}&\text{outer}\\
 D_+^{\rm dim}&1-\epsilon+s&c+s\\
 D_-^{\rm dim}&1-\epsilon+\epsilon F(\mu)-s&
                    c-\epsilon F(\mu)-s .
 \end{array}                                                \tag{G1}
\]
The function \(F\) is positive for \(\mu>0\) and flat at zero. It must not be replaced by zero.

The size of the collar is justified for **every** permitted cutoff. Since the exponential in the defining integral is at most one,
\[
 \eta(s)\le\tfrac12(s-1)^2\quad(s\ge1).
\]
For \(0\le\mu\le w\le1/1000\), this gives
\[
 \eta((1+\mu)/(1-\mu))
 \le\tfrac12\left(\frac{2\mu}{1-\mu}\right)^2
 \le\frac{2}{998001}<1.
\]
Hence all square roots in this collar are real and smooth. These bounds follow from the specified formula and add no new hypothesis.

For \(0<\mu<w/2\), the farther outer wall is the genuine \(D_+\) face \(r=c(1+\mu)\); for \(-w/2<\mu<0\), by reflection, it is the genuine \(D_-\) face \(r=c(1-\mu)\). At \(\mu=0,r=c\), their own outward normals are proportional to \(e_\rho-e_3\) and \(e_\rho+e_3\). Each own wall is smooth through the edge; the flat opposing correction has all derivatives zero there.

Every point with \(|\mu|<w/2\), \(r>c(1+|\mu|)\) can follow its ray outward to infinity without hitting either material. This is actual membership in the unbounded common fluid, not a topological guess or continuation into hidden fluid.

To match T1, set \(X=y/c\). The chart gives
\[
 |X|=\frac2{a^2+b^2},\qquad
 \mu=\frac{a^2-b^2}{a^2+b^2}.
\]
At \(a=1,b<1\), \(|X|=1+\mu\) with \(\mu>0\); at \(b=1,a<1\), \(|X|=1-\mu\) with \(\mu<0\). If both \(a,b<1\), then
\[
 |X|>1+|\mu|
 \ \Longleftrightarrow\
 2>2\max(a^2,b^2),
\]
which holds. A sufficiently small product lies in \(|\mu|<w/2\); for instance choosing its width below \(w/8\) suffices. Thus the exact smooth own-wall labels and the actual accessible quadrant are both established.

### Distinctness, hidden common fluid and uniform enclosing sphere

At any azimuth, take \(\mu=w/4>0,r=c\). It is inside \(D_+^{\rm dim}\) because \(c\mu<2\epsilon\), and outside \(\overline{D_-^{\rm dim}}\) because the other outer radius in (G1) is strictly below \(c\). Reflection gives the reverse witness. This certifies distinctness without relying only on different formulas.

Every material radius is bounded by
\[
 1-\epsilon-cw\ge18979/20000>9/10,\qquad
 c+cw\le21021/20000<11/10.
\]
Both materials therefore avoid the central ball \(r<9/10\). Their union contains the whole sphere \(r=1\) **in its interior**: for \(\mu\ge0\) use \(D_+\), for \(\mu\le0\) use \(D_-\), and \(c|\mu\chi|\le cw<\epsilon\). A path from the central common fluid to infinity must cross this occupied sphere. Its component is bounded. The two individual exteriors nevertheless remain connected by their respective apertures, as proved above.

No equality between the two actual fields is inferred in that hidden component. Its presence is compatible with, and retained by, the two whole-exterior scattering problems. The proof uses the separate exposed outer arc.

Now fix any orthogonal \(O_d\) with \(O_de_3=d\) and any \(L\in[5\pi,15\pi]\), and set
\[
 D_\pm(L)=(L/k)O_dD_\pm^{\rm dim}.
\]
The same physical incident wave becomes \(e^{iLy_3}\) in \(y\)-coordinates. The local T1 scale is \(\ell=cL/k\), so \(K=(cL)^2>0\) throughout the entire closed interval; no root tuning or exceptional endpoint is needed. The whole pair satisfies
\[
 |x|<(11/10)(15\pi/k)=33\pi/(2k)<30\pi/k.
\]
The fixed sphere \(\Sigma=\partial B_{30\pi/k}\) encloses every member and retains the complete inhomogeneous outgoing condition from section 2. Applying T1 proves T2 for all stated \(L\) and all allowed cutoffs.

## 6. Arbitrary finite protected-arc diffeomorphisms — T3

In the stated physical coordinates the protected set is
\[
 A=\{(L/k)O_d(r\omega):
       \phi(\omega)\in J_1,\ |\omega_3|<\delta_\mu,\
       r>c-\delta_\mu\},
 \qquad 0<\delta_\mu<w/2.
\]
Let \(\Psi_\pm\) satisfy exactly the stated global smooth diffeomorphism and fixing hypotheses, and \(D'_\pm=\Psi_\pm(D_\pm(L))\).

Each ambient homeomorphism takes closure to closure, boundary to boundary and the whole exterior to the whole exterior. Thus ball-like topology, material connectedness, entire-boundary connectedness and exterior connectedness survive. Since \(\Psi_j\) fixes points outside and near \(\Sigma\), injectivity prevents an originally interior material point from mapping to a fixed exterior point. The whole corrected material stays inside \(\Sigma\).

For each \(z\in A\), \(\Psi_j(z)=z\), and injectivity gives \(\Psi_j^{-1}(z)=z\). Consequently
\[
 D'_j\cap A=D_j(L)\cap A.
\]
The corresponding local boundaries, sides and smooth jets agree on the interior of \(A\); a different solid cannot be imported into this region.

Choose a working open interval compactly inside \(J_1\) through a point of \(J_0\), and a sufficiently small \(a,b\) product. One can take its width below \(\delta_\mu/8\); then \(|\mu|<\delta_\mu\), and the product and its half-faces have dimensionless radius at least \(c>c-\delta_\mu\). They lie in \(A\) and are exactly the old inverse-parabolic faces. Every outward ray from the common quadrant stays in \(A\), stays outside both new materials, and reaches infinity. Thus the quadrant is in the **new** unbounded common exterior even when the independent diffeomorphisms change other common-fluid components.

For explicit distinctness within the protected region, take an allowed azimuth, \(\mu=\delta_\mu/2>0,r=c\). Since \(\mu<w/4\), the same strict inequalities in (G1) place it inside \(D_+\) and outside \(\overline{D_-}\). It lies in \(A\), so its membership is unchanged by both maps. Hence \(D'_+\ne D'_-\). This proof does not depend on using the old \(w/4\) witness when that old witness might lie outside a narrower \(A\).

The new fields are solved on their **new whole exteriors**, with every new zero wall and the same original \(p\). Applying T1 to their preserved actual exposed arc gives unequal full far fields. No old field, normal density, spectral projection or hidden-fluid equality was transported across a changed geometry. There is no smallness assumption and no quantitative stability claim. This proves T3.

## 7. Gap classification, novelty and state gain

### Mathematical gap versus wording

No mathematical or scope gap was identified in the exact T1–T3 object. No AUTHOR_REPAIR_PROPOSAL is supplied. The explicit square-root bound, the handling of the cap rim, and the distinctness witness inside an arbitrarily narrowed protected set are direct checks of the frozen definitions and argument, not a replacement theorem or additional hypothesis.

One noncarrying wording detail is that GEOMETRY.md line 36 calls the radial material interval “closed.” The open material has an open interval; its **closure**, which the exterior must avoid, has the closed interval used in the path argument. At the rim it degenerates to a boundary point. Reading that sentence with the exterior's actual closure convention resolves the wording, and the complete path proof above checks that edge case.

There is no justification for extending this verdict to an isolated contact point, arbitrary rational-angle curve, inaccessible hidden arc, arbitrary changed germ, or a deformation that removes every such exposed arc.

### Targeted prior comparison

The normal-jet method is inherited methodology. The comparison below is based on the actual supplied statements and specified proof ranges, not their labels.

On the exposed circle of physical radius \(R_c=cL/k\), with arclength orientation \(t=e_\phi\),
\[
 n_1=(e_\rho-e_z)/\sqrt2,\quad
 n_2=(e_\rho+e_z)/\sqrt2,\quad
 \tau=\langle n_1',n_2\rangle=0,\quad
 \kappa_1=\kappa_2=-1/(\sqrt2R_c).
\]
In the true normal frame, write \(h=(X+Y)/\sqrt2,z=(Y-X)/\sqrt2\). Expanding the first wall equation
\[
 (R_c+h)^2+z^2-R_c\sqrt{(R_c+h)^2+z^2}-R_cz=0
\]
through degree three gives
\[
 \sqrt2R_cX+\tfrac34(X^2+Y^2)+\tfrac12XY
 +\frac{(X+Y)(Y-X)^2}{4\sqrt2R_c}.
\]
Solving \(X=a_2Y^2+a_3Y^3+\cdots\) yields
\[
 a_2=-3/(4\sqrt2R_c),\quad a_3=1/(16R_c^2).
\]
Reflection gives \(b_2=a_2,b_3=a_3\). Thus \(\tau=a_3-b_3=0\).

The C074 req2 nowhere-zero-twist period theorem does not apply; its undivided lower-order equation reduces to \(0=0\). C075's complete every-resonance recursion is already a method that applies, including on open segments. Its explicit first twist-zero tests do not exclude these vanishing first invariants; the req2 finite-order twist-zero matching theorem does not classify identically zero twist. Its ninth-wall example has a different straight, twisting germ. The compared C075 circular exclusion and C076/C077 statements use angles \(\pi/3\) or \(2\pi/3\) and other wall/symmetry/source-access conditions, not the present right angle with nonzero equal quadratic jets. C033's rational-angle condition permits the right angle and does not itself evaluate (P5).

Accordingly, the defensible increment relative to the **explicitly compared tests** is an evaluated inverse-parabolic, mass-dependent later compatibility and its actual finite-material/protected-arc application. The general recurrence, finite boundary order and open-segment coefficient selection are not new methods. I do not establish full-corpus or worldwide firstness, nor claim this calculation cannot be recovered by applying the old general recurrence. Broader novelty remains UNKNOWN.

| Assessment axis | Result |
|---|---|
| Correctness evidence | Complete independent nonauthor informal reconstruction of exact T1–T3; no service or formalization claim. |
| Targeted novelty | Evaluated application relative to the named explicit tests; C074/C075 methods remain ancestors. Broader novelty UNKNOWN. |
| State gain | One completed independent review of an existing frozen candidate. No new original-\(p\) matching state, near-root, protected continuation interval or quantitative correction estimate. |
| CB terminal contribution | Scoped geometric exclusion only; full CB and SC remain unresolved. |

## 8. READ_SCOPE and exact byte bindings

“FULL” means the complete file was actually semantically read in this review. “PARTIAL” means only the listed line range was read; the SHA256 still binds the whole file. Historical SOURCE_BINDING read claims were not adopted. Bounded reads were used. One combined prior-statement tool display was truncated; the affected C075 ranges were explicitly reread, completing those statements.

Paths in the next table are relative to `results/c018_topology/T027/frozen_user_stop001/`.

| File | Actual semantic scope | SHA256 |
|---|---|---|
| STATEMENT.md | FULL, 1–52 | e4ef8c628356a9ce8e7711662a8bd7d1ca69d993d4b33f3eedc1ba418f127d22 |
| PROOF.md | FULL, 1–92 | 9fd9dac2e39df629847215c4a97f72d17bba169cecd9e8e8f4e52ce6afa5953a |
| GEOMETRY.md | FULL, 1–86 | a851a8db3cfa2a3ff5a72ed111bd20e15796d60dcf032cb8ac80fce7b6461193 |
| DEPENDENCIES.md | FULL, 1–24 | d11e8a18cc15a9f01d13592e63af42b7648ff27ad2493a7fbe9999d3feed2b05 |
| FORWARD_SETUP.md | FULL, 1–20 | 91b6d54182589dc6349fce5ee65f4f60f766aa97b14541f6625eb3201446e874 |
| C033_COMPLETE.md | FULL, 1–150; chunks 1–78, 79–150 | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c |
| PRIOR_SCOPE.md | FULL, 1–32 | d2c574ac04675b34b6f4cffc542672d57758b5049d616481e2f4bdb8775b42a7 |
| FROZEN_BINDING.json | FULL, 1–120; metadata, not premise | 2f1523003227e70205bfe44033d374fbd126d588681a14e5fb502b1a2feaa614 |
| SOURCE_BINDING.json | FULL, 1–174; provenance exposure, not inherited reading | d052b6d10d6d01ee12692161bfb872e1c9769285d93209b1e2d7be971eef8739 |
| priors/C096_forward_source.md | PARTIAL, 204–277; carrying fixed-domain/trace scope only | b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319 |
| priors/C074_req1_statement.md | FULL, 1–74; comparison only | 33e6bd3239722c94a3f076440c4e5a9c11548ce1ae7c74fe4da5879488e74500 |
| priors/C074_req2_statement.md | FULL, 1–64; comparison only | 15be9ba134827deec4c3dd17b476b5c387104f9a365e929d290a15796f00a0a5 |
| priors/C075_req1_statement.md | FULL, 1–84; comparison only | 73cf5c4ddeefab4f1b48ccbeed495f39df0890492c3e9b454ac353fc3a36179c |
| priors/C075_req2_statement.md | FULL, 1–54; comparison only | a23d464e745d128a939576f61bbfd7d7acb132ea3880ef1b343a8e3f83eed387 |
| priors/C076_statement.md | FULL, 1–70; comparison only | 57b5b114f0db026f913bb7df09c85548826f983d4634896eb2e17e88eadeb8c9 |
| priors/C077_statement.md | FULL, 1–61; comparison only | aad9beabf27ead4970c09d7a32d59e93a2687cbb972e1538c7831df32de7ac20 |
| priors/C074_req2_proof.md | PARTIAL, 1–95; undivided transport algebra and its scope | 05c0a1a90811b52c642c087e50a613f2613e0a2ceaad9191fc336883dc243bfc |
| priors/C075_req1_proof.md | PARTIAL, 1–208; exact recurrence, flat-order distinction, compared circular test | 5bf593141ae59c1ac4ffdc2093ae9a25c3ce45df0bbd707c8017f987034a464d |
| priors/C075_req2_proof.md | PARTIAL, 1–108; dependent recurrence, finite-order scope, ninth-wall test | 89a14f7ef01234857b9c582758837a0df9e808d564417ab001b4cdee540f7de5 |

Full semantic reading of C033 does not assert independent acceptance of every unused global theorem in that source. The carried finite-order lemma and physical facts were rebuilt above. None of C074–C077's separate physical theorems, F040, or a theorem label is a carrying dependency of T1–T3.

The following complete authorization files were also read; their paths are relative to `data/c018_topology/T027/refs/resume_bridge001/`.

| File | Scope | SHA256 |
|---|---|---|
| USER_AUTHORIZATION.md | FULL, 1–13 | 4324c403bcc9691735d59fff2d1c902a9243f7359b2c0031669d28bccc989ed6 |
| C122_BRIDGE_RESUME_AND_REVIEW_TASK.md | FULL, 1–200 | 9a7fd81d4257b71cb7e85220ca0f7e81bfc789d53906afd488542296209175e4 |
| BOUNDARY.json | FULL, 1–34 | 48868ae4fc57cd1093824c2eb39a8c0e1dc398e307bdb2a9cc59c3bf4091aad2 |

C076_proof.md and C077_proof.md were only measured/hashed, not semantically read or used. C074_req1_proof.md, PACKAGING_STATUS.md and the old CHECKSUMS were merely named by enumeration/manifest exposure, not read as mathematical evidence. No other new role directory was enumerated or read.

## 9. Exact checks, reproducibility and actual request state

The analytic arguments above carry the result. A small exact check verifies the degree-two mass polynomial, gauge coefficient cancellation, the generic polynomial numerator in (P5), denominator-cleared geometry inequalities and the comparison wall coefficients. It does **not** verify scattering, infinitely many sampled degrees, topology, C033, or the complete proof automatically.

The first executable attempt used `exact_checks.py` through the shell. The actual tool returned exit code 1 with no text; the cause is UNKNOWN and that attempt is **not** counted as mathematical evidence. Its source is preserved; the empty tool output and exit code are preserved in TOOL_RECORD.json. The shell attempt did not create its intended output file.

The independent fixed arithmetic was then actually executed as `exact_checks.js` in the existing functions.exec V8 runtime, with BigInt integer coefficients and no external imports. Its real output is `exact_checks_v8_output.txt`, ending ALL_FIXED_EXACT_CHECKS_PASSED. To reproduce, execute that exact source in a JavaScript runtime supplying an `emit(string)` callback; it performs no file/network access. The all-even-\(n\) trigonometric proof is (P5), not a sampling script. Tool records are in `TOOL_RECORD.json`.

For mathematical reproduction: verify the four expected frozen hashes, read the exact core and scoped dependencies, independently derive sections 2–6, and inspect the fixed arithmetic source/output if desired. Hash equality is not proof.

All R2-owned tool calls have returned. There are **no pending R2 requests or descendants**, and no verifier/Lean calls. Other roles and global/legacy queues were not queried and their state is not represented as known. The lead may close this completed reviewer after collecting the report; this reviewer does not close or pause the topology Goal.

## 10. Boundary of this completed review

There is no first unsupported implication inside the reviewed T1–T3 chain. The single first open arrow **outside** this object is:

\[
 \text{this exposed-arc exclusion}
 \ \longrightarrow\
 \text{a carrying resolution for actual original-plane CB pairs
       escaping the exposed-arc hypothesis}.
\]

The independent review is complete; the full CB/SC target remains unresolved. No repair, new matching state, service acceptance, formal proof or canonical promotion is claimed.

Terminal project verdict: **CHECKPOINT**.
