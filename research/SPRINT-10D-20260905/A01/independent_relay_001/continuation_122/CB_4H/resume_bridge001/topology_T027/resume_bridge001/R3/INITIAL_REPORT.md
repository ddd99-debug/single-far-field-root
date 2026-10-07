# C122-BRIDGE-01 — R3 independent initial report

Role: new nonauthor reviewer R3. Requested model gpt-6-astra, requested reasoning effort max, requested fork_context=false; final backend **UNKNOWN**. No descendants. This report was completed without reading current peer reports, the forbidden interruption review, or the lead's new mathematical conclusions. Historical labels are exposure, never proof premises.

**Terminal verdict: CHECKPOINT.** The independent review is complete. T1, T2 and T3 are each supported as stated by the reconstructed argument below. **First unsupported implication within T1–T3: NONE identified.** This is a scoped independent mathematical audit, not a verifier-service result, a Lean result, root adjudication, or completion of CB/SC.

## 1. Exact object and separate dispositions

The reviewed object is results/c018_topology/T027/frozen_user_stop001/, including complete STATEMENT, PROOF, GEOMETRY, DEPENDENCIES, FORWARD_SETUP, C033_COMPLETE, PRIOR_SCOPE, FROZEN_BINDING and SOURCE_BINDING. Old files were not changed. Actual SHA256 bindings:

| File | Actual SHA256 |
|---|---|
| STATEMENT.md | e4ef8c628356a9ce8e7711662a8bd7d1ca69d993d4b33f3eedc1ba418f127d22 |
| PROOF.md | 9fd9dac2e39df629847215c4a97f72d17bba169cecd9e8e8f4e52ce6afa5953a |
| GEOMETRY.md | a851a8db3cfa2a3ff5a72ed111bd20e15796d60dcf032cb8ac80fce7b6461193 |
| C033_COMPLETE.md | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c |
| DEPENDENCIES.md | d11e8a18cc15a9f01d13592e63af42b7648ff27ad2493a7fbe9999d3feed2b05 |
| FORWARD_SETUP.md | 91b6d54182589dc6349fce5ee65f4f60f766aa97b14541f6625eb3201446e874 |
| PRIOR_SCOPE.md | d2c574ac04675b34b6f4cffc542672d57758b5049d616481e2f4bdb8775b42a7 |
| FROZEN_BINDING.json | 2f1523003227e70205bfe44033d374fbd126d588681a14e5fb502b1a2feaa614 |
| SOURCE_BINDING.json | d052b6d10d6d01ee12692161bfb872e1c9769285d93209b1e2d7be971eef8739 |

The four expected hashes match. Byte agreement is not proof. Other actual hashes and semantic ranges are recorded separately in READ_SCOPE.json and READ_EVENTS.jsonl.

Common physical hypotheses: fixed \(k>0,d\in S^2\), coefficient-one \(p(x)=e^{ikd\cdot x}\), bounded open one-sided smooth materials, connected own exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\), and actual fields \(U_j=p+s_j\) solving Helmholtz on their WHOLE \(G_j\), with zero trace on EVERY own wall. Only \(s_j\) is outgoing. Full complex far fields have normalization \(s_j=e^{ikr}f_j/r+O(r^{-2})\). Material and entire boundary connectivity are additional CB requirements; simple connectedness is additional for SC, not silently imposed on T1.

| Claim | Additional exact hypotheses | Independent disposition |
|---|---|---|
| T1 | \(T=x_0+\ell O(Z/|Z|^2)\), \(Z=(ab\cos\phi,ab\sin\phi,(a^2-b^2)/2)\), \(\ell>0\), orthogonal \(O\), \(0<\delta<1\), an open angular interval \(J\) of length less than \(2\pi\). The entire product \((1-\delta,1)^2\times J\) maps into the ACTUAL unbounded common exterior \(E\); its \(a=1\) and \(b=1\) half-faces are the correctly labeled genuine own walls; the edge lies on both smooth walls with their actual own-side jets. | Full chain reconstructed. \(f_1\ne f_2\), equivalently nonzero complete enclosing-sphere trace difference. No full circle, symmetry, angular endpoint, or uniform bound added. |
| T2 | Exactly GEOMETRY's finite cap/cutoff definitions, \(\epsilon=1/20,c=21/20\), every admitted cutoff and every \(L\in[5\pi,15\pi]\); \(x=(L/k)O_dy\), \(O_de_3=d\), \(\Sigma=\partial B_{30\pi/k}\). | Material/boundary/exterior connectivity, ball-like topology, distinctness, hidden fluid, actual exposure, and original-plane inequality all follow. |
| T3 | Fix one such \(L\); \(J_0\Subset J_1\), \(J_1\) of length less than \(2\pi\); sufficiently small \(0<\delta_\mu<w/2\); separate global orientation-preserving smooth diffeomorphisms fixing the exact open set \(A\) pointwise and fixing a neighborhood of and everything outside \(\Sigma\). Recompute both fields with the same \(p\). | Legal topology and distinctness persist; the specified arc and common access remain for the NEW materials, so T1 applies. No smallness of the diffeomorphisms is needed. |

## 2. Complete reconstruction of the carrying C033 finite-order lemma

The statement needed is qualitative: a real nonzero Helmholtz solution on a connected open set on one side of a smooth graph, smooth up to and zero on the graph, has a nonzero finite derivative at every graph point. There is no uniform order. The following reconstructs the supplied argument; it is not a replacement proof or repair proposal.

### Regularity and harmonic-lift dimension

The actual exterior energy solutions have local \(H^1\) control in bounded own-wall collars. Flattening the smooth Dirichlet wall, applying tangential difference quotients, solving for the second normal derivative and iterating gives smooth true-side jets. A smooth extension through a smaller chart may represent these jets, but is not declared to solve a PDE in material.

For a three-dimensional Helmholtz solution set \(v(x,t)=e^{kt}u(x)\). Then \(\Delta_{x,t}v=0\) in **four dimensions**. After placing the physical normal coordinate last, its three tangential coordinates are \((x_1,x_2,t)\); the graph is independent of \(t\), so its Hessian has the same bound. Interior analyticity and connectedness give nonvanishing on every interior open set. Infinite full vanishing of \(u\) would imply that of \(v\). Thus the harmonic proof below is applied with \(n=4\).

### Fixed-center identities and the outward normal

Write the true side near zero as \(\Omega=\{x_n>f(x')\}\), with \(f(0)=0,Df(0)=0,\|D^2f\|\le M\). Its outward normal is
\[
\nu=(Df,-1)/\sqrt{1+|Df|^2}.
\]
For a fixed interior center \(y\), put \(X=x-y,w=s^2-|X|^2,z=X\cdot\nabla v,q=|\nabla v|^2\), and integrate over \(\Omega\cap B_s(y)\):
\[
H=\int v^2w,\qquad I=\int qw^2,\qquad J=\int z^2w.
\]
\(H>0\). The graph zero trace and the sphere weights remove the corresponding integration-by-parts terms. In detail,
\[
0=\int\operatorname{div}(v\nabla v\,w^2)=I-4\int vzw,
\quad I=4\int vzw.
\]
The divergence of \(Xv^2w\), using \(|X|^2=s^2-w\), yields
\[
2s^2\int v^2=(n+2)H+I/2,\qquad sH'=(n+2)H+I/2. \tag{C1}
\]
For \(\mathcal R=qX-2z\nabla v\), direct differentiation gives \(\operatorname{div}\mathcal R=(n-2)q\). On the graph all tangential derivatives vanish, so \(\nabla v=(\partial_\nu v)\nu\) and \(\mathcal R\cdot\nu=-(X\cdot\nu)q\). With
\[
B=\int_{\partial\Omega\cap B_s(y)}(X\cdot\nu)qw^2,
\]
the weighted divergence identity is
\[
(n-2)I=-B+4s^2\int qw-4I-8J.
\]
Since \(sI'=4s^2\int qw\), this becomes
\[
sI'=(n+2)I+8J+B. \tag{C2}
\]
The **plus** sign on \(B\) is correct. The sphere flux vanishes. One can initially use transverse radii; absolute continuity gives the integrated identities across the other radii. All balls lie within the chart, so no artificial boundary term has been suppressed.

For \(N=I/H\), (C1)–(C2) give
\[
N'=\frac{B}{sH}+\frac{8J}{sH}-\frac{N^2}{2s}.
\]
Cauchy–Schwarz gives \(I^2\le16HJ\), hence \(B\ge0\) implies \(N'\ge0\). Also \(d\log H/d\log s=n+2+N/2\). Thus \(\log H\) is convex in \(\log s\), and for \(s_1<s_2<s_3\) in the signed range,
\[
\log\frac{H(s_2)}{H(s_1)}
\le\frac{\log(s_2/s_1)}{\log(s_3/s_2)}
\log\frac{H(s_3)}{H(s_2)}. \tag{C3}
\]

### Signed ranges, changing centers and logarithmic iteration

Fix \(A>M+1\). At each small scale \(r\), set \(a=Ar^2,y=ae_n\). For graph points \(|x|\le r\),
\[
(x-y)\cdot\nu=
\frac{x'\cdot Df(x')-f(x')+a}{\sqrt{1+|Df|^2}}\ge0.
\]
Indeed
\[
x'\cdot Df(x')-f(x')=\int_0^1t\,x'^TD^2f(tx')x'\,dt,
\]
whose absolute value is at most \(M|x'|^2/2\). Every point of \(B_{r-a}(y)\) belongs to \(B_r(0)\). Therefore the entire interval \(0<s\le r-a\) is an admissible **fixed-center** interval. The proof never differentiates a frequency while its center moves.

Let \(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|x|^2)\). For centers separated by distance \(a\), the pointwise inequality
\[
(s^2-|x-y|^2)_+\le((s+a)^2-|x|^2)_+
\]
follows, where the left side is positive, from \(|x|^2-|x-y|^2\le2as+a^2\). The reverse-center inequality holds too. Taking
\[
s_1=r/4-a,\quad s_2=r/2+a,\quad s_3=r-a
\]
gives positive ordered radii for small \(Ar<1/4\), with \(s_3\) still in the signed range, and
\[
H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
These directions, inserted into (C3), give
\[
\log\frac{G(r/2)}{G(r/4)}
\le L(Ar)\log\frac{G(r)}{G(r/2)},\quad
L(e)=\frac{\log((1/2+e)/(1/4-e))}{\log((1-e)/(1/2+e))}. \tag{C4}
\]
\(L\) is smooth near zero, \(L(0)=1\), and \(L(e)\le1+Ce\) on a fixed small nonnegative interval. Let \(r_j=2^{-j}r_0\) and \(F_j=\log(G(r_j)/G(r_{j+1}))\ge0\). Equation (C4) says
\[
F_{j+1}\le(1+CAr_j)F_j.
\]
Since \(\sum_jr_j=2r_0\),
\[
F_j\le F_0e^{2CAr_0}=:C_*,\qquad
G(r_j)\ge G(r_0)e^{-jC_*}.
\]
Monotonicity interpolates \(G(r)\ge cr^\beta\) for a finite \(\beta>0\). Infinite-order vanishing, with the smooth own-side extension, instead gives \(|v(x)|\le C_N|x|^N\) for every \(N\), hence \(G(r)\le C'_Nr^{2N+n+2}\). Choosing \(N\) large contradicts the fixed power lower bound. This proves the harmonic result, then the Helmholtz result by the four-dimensional lift.

No sign, center-range, weight-comparison, iteration or regularity gap was found in this supplied proof. Its truth is supported by this reconstruction rather than recognition of a familiar theorem type.

## 3. Physical equality, Kelvin transform and full three-dimensional gauge

Under the contrary assumption \(f_1=f_2\), the full outgoing spherical expansion of \(s_1-s_2\) outside a containing sphere has coefficients \(a_{lm}\). Its far-field coefficients are \((-i)^{l+1}a_{lm}/k\); completeness gives zero in every mode. Analytic continuation gives \(U_1=U_2\) throughout connected \(E\), and nowhere else is equality inferred.

\(\Re U_1\) is nonzero on every own-fluid open set. Otherwise continuation through connected \(G_1\) would make it zero everywhere, contrary to
\[
\Re U_1((2\pi N/k)d)=1+O(1/N)
\]
for large \(N\). The obstacle is bounded, so this sequence lies in its true exterior. No freely chosen field or changed incidence is used.

Normalize \(x=x_0+\ell OX\), \(u(X)=U_1(x)=U_2(x)\) on the actual product, and \(\kappa=k\ell\). The exact incident expression is \(e^{ikd\cdot x_0}e^{i\kappa(O^Td)\cdot X}\). For \(R=|Z|\), \(X=Z/R^2\), \(v=R^{-1}u(Z/R^2)\), the inversion Jacobian is \(R^{-2}(I-2ee^T)\), \(e=Z/R\). Its product with its transpose is \(R^{-4}I\); \(\Delta(Z_i/R^2)=-2Z_i/R^4\), and \(\Delta R^{-1}=0\). The first-derivative chain-rule term cancels the product-gradient term, giving
\[
\Delta_Zv=R^{-5}(\Delta_Xu)(Z/R^2),\qquad
(\Delta_Z+\kappa^2R^{-4})v=0.
\]
The parabolic coordinate derivatives are orthogonal with squared lengths \(a^2+b^2,a^2+b^2,a^2b^2\). Thus the density is \((a^2+b^2)ab\), \(R=(a^2+b^2)/2\), and
\[
\Delta_Zv=\frac{v_{aa}+a^{-1}v_a+v_{bb}+b^{-1}v_b}{a^2+b^2}
+\frac{v_{\phi\phi}}{a^2b^2}.
\]
Putting \(v=(ab)^{-1/2}W\) cancels BOTH first normal derivatives and adds the positive gauge potential. The exact equation is
\[
W_{aa}+W_{bb}+(a^{-2}+b^{-2})W_{\phi\phi}
+\left[\frac{a^{-2}+b^{-2}}4+\frac{16\kappa^2}{(a^2+b^2)^3}\right]W=0. \tag{P1}
\]
No \(\phi\)-derivative was removed. The map and gauge are nonsingular near \(a=b=1\).

A smooth extension of \(U_1\) represents its own-wall jets. Equality in the actual quadrant and \(U_2\)'s zero trace provide the second zero face by true-side limits. No extension is a PDE field in either solid. The transformations are smooth invertible coordinate changes and positive gauges, so finite nonzero full order of \(\Re U_1\), supplied by Section 2, is equivalent to finite nonzero full order of \(w=\Re W\).

## 4. The compatibility calculation for every possible leading degree

Put \(x=1-a,y=1-b\), and let \(P_j(\phi,x,y)\) be the finite homogeneous transverse Taylor coefficient functions. Each vanishes on both coordinate axes. The complete degree-zero, one and two transverse coefficient operators of (P1) are
\[
\begin{aligned}
T_0&=2\partial_\phi^2+1/2+2K,\\
T_1&=(x+y)(2\partial_\phi^2+1/2+6K),\\
T_2&=(x^2+y^2)(3\partial_\phi^2+3/4+9K)+24Kxy,\qquad K=\kappa^2>0.
\end{aligned}
\]
For example, \(a^2+b^2=2[1-(x+y)+(x^2+y^2)/2]\), so
\[
16K/(a^2+b^2)^3
=2K+6K(x+y)+9K(x^2+y^2)+24Kxy+O_3.
\]
The mixed term is essential.

If any coefficient function is nonzero, choose a smaller interval and the least such transverse degree \(n\). All lower coefficient functions and their \(\phi\)-derivatives vanish identically. The lowest equation is \(\Delta_\perp P_n=0\). The polar harmonic classification and two axis values give
\[
P_n=A(\phi)H_n,\quad H_n=r^n\sin(n\theta),\quad n\ge2\text{ even},
\]
with \(A\) smooth and not identically zero. This does not assume constant pointwise order.

The next coefficient has odd degree, zero forcing and zero axes, so \(P_{n+1}=0\). As \(\Delta_\perp(r^2H_n)=4(n+1)H_n\), the FULL following term is
\[
P_{n+2}=-\frac{T_0A}{4(n+1)}r^2H_n+B(\phi)H_{n+2}.
\]
This retains \(A''\), the free \(B\), and their later derivatives. The equation \(\Delta_\perp P_{n+3}=-T_1P_n\) generally has nonzero forcing. Nevertheless the next compatibility is
\[
\Delta_\perp P_{n+4}
=-T_0P_{n+2}-T_1P_{n+1}-T_2P_n
=-T_0P_{n+2}-T_2P_n. \tag{P2}
\]
There is no \(P_{n+3}\) term because (P1) has no first normal derivatives. Odd coefficients have not all been declared zero.

Write \(P_{n+4}=r^{n+4}f(\theta)\) at fixed \(\phi\). Both axis values give \(f(0)=f(\pi/2)=0\). Projection against \(\sin((n+4)\theta)\) and two integrations by parts make the left side of (P2) zero. Every \(T_0P_{n+2}\) contribution has normal sine frequency \(n\) or \(n+2\), even when its coefficient involves fourth \(\phi\)-derivatives. The \((x^2+y^2)\) part of \(T_2P_n\) has frequency \(n\). Their projections vanish, leaving
\[
0=-24KA(\phi)I_n,\quad
I_n=\int_0^{\pi/2}\sin((n+4)\theta)\cos\theta\sin\theta\sin(n\theta)\,d\theta.
\]
Product-to-sum gives
\[
I_n=\frac14\left\{\int_0^{\pi/2}\sin(2\theta)\cos(4\theta)\,d\theta
-\int_0^{\pi/2}\sin(2\theta)\cos((2n+4)\theta)\,d\theta\right\}.
\]
For every even \(n\), these two integrals are respectively
\[
\tfrac12(1/3-1)=-1/3,\qquad
\tfrac12(1/(n+3)-1/(n+1))=-1/((n+1)(n+3)).
\]
Thus
\[
I_n=-\frac{n(n+4)}{12(n+1)(n+3)}\ne0
\]
for every even \(n\ge2\). This is an all-degree proof, not finite samples. Since \(K>0\), \(A\) is identically zero, a contradiction. All transverse coefficient functions must therefore vanish, and so do all their tangential derivatives. This contradicts the finite nonzero full jet in Section 3 and proves T1.

No integration in \(\phi\), periodicity, angular endpoint condition, finite angular support, uniform vanishing order, or convergent Taylor series was assumed. Complete trace equivalence follows because \(U_1-U_2=s_1-s_2\) is outgoing: zero trace on an enclosing sphere gives the zero exterior solution, while equal far fields give the zero exterior solution and hence trace.

## 5. Entire finite cap geometry and original-plane accounting for T2

The supplied \(\eta(s)\), zero for \(s\le1\) and \(\int_1^s(s-v)e^{-1/(v-1)}dv\) above 1, is smooth, flat at 1, convex, nondecreasing and unbounded. Hence
\[
V=\{(q,t):t^2+\eta(|q|^2)<1\}
\]
is bounded convex. Its level gradient cannot vanish: if \(t=0\), \(\eta=1\) implies \(|q|>1,\eta'>0\). Its radial boundary derivative is \(2t^2+2|q|^2\eta'>0\). Every ray from zero meets the boundary once transversely, giving a smooth spherical boundary parametrization and ball-like interior/closure.

Define \(K_+\) as the image of \(V\) under the stereographic/radial map \((q,t)\mapsto(1+\epsilon t)\omega(q)\), \(\omega(q)=(2q_1,2q_2,1-|q|^2)/(1+|q|^2)\). This is a coordinate diffeomorphism near the compact closure: radius stays positive, and bounded \(q\) avoids the missing south pole. It produces the whole smooth boundary of \(K_+\), including its joining rim. Reflection \(y_3\mapsto-y_3\) gives \(K_-\). These are finite three-dimensional materials, not zero-thickness walls.

For each cap, its own entire exterior is connected. In each direction in its base, the closed material occupies a single radial interval in \([1-\epsilon,1+\epsilon]\). Fluid above it moves outward; fluid below it moves inward. An absent angular direction joins the free inner and outer spheres. Directions without an interval have free radial access. Fluid points cannot be endpoints of those closed intervals. The same path argument covers directions where the interval collapses at the rim.

The cutoff hypotheses are real smooth \(0\le\lambda\le1\), \(\lambda=1\) on \([1/2,3/2]\), and \(\lambda=0\) for \(r\le1/4\) or \(r\ge2\), with \(L_\lambda=\sup|\lambda'|\). Set \(w=\min(1/1000,1/[100(1+L_\lambda)])\). Choose any even smooth \(0\le\chi\le1\), equal to 1 on \(|\mu|\le w/2\) and to 0 on \(|\mu|\ge w\), where \(\mu=\omega_3\). Then
\[
\Phi_\pm(r\omega)=[r\pm c\mu\chi(\mu)\lambda(r)]\omega
\]
has radial derivative at least \(1-cwL_\lambda>1-c/100>0\). It is identity near zero and outside \(B_2\); every ray maps increasingly onto itself. Its radial/angular Jacobian determinant is positive. Large but finite derivatives of the arbitrary smooth angular cutoff do not change this radial monotonicity argument. Thus \(\Phi_\pm\) are global smooth diffeomorphisms. Set \(D_\pm^{\rm dim}=\Phi_\pm(K_\pm)\) and \(D_\pm(L)=(L/k)O_dD_\pm^{\rm dim}\). Each image material remains ball-like, simply connected, one-sided smooth, with connected entire boundary and connected own exterior.

All initial cap radii lie where \(\lambda=1\). For \(0<\mu<w/2\), write \(s=c\mu\) and retain
\[
F(\mu)=1-\sqrt{1-\eta((1+\mu)/(1-\mu))}>0.
\]
It is smooth and flat at zero. It is defined throughout the required collar: \(\eta(z)\le(z-1)^2/2\), and for \(0\le\mu\le1/1000\) the resulting bound is \(2/998001<1\). The actual four wall radii are
\[
\begin{array}{ll}
D_+:&r_{\rm out}=c+s,\quad r_{\rm in}=1-\epsilon+s,\\
D_-:&r_{\rm out}=c-\epsilon F(\mu)-s,\quad
r_{\rm in}=1-\epsilon+\epsilon F(\mu)-s.
\end{array}
\]
Reflection supplies the negative-\(\mu\) formulas. Thus the outer exposed positive face is the genuine \(D_+\) face \(r=c(1+\mu)\), and the negative face is the genuine \(D_-\) face \(r=c(1-\mu)\). The buried opposing correction was not discarded. At the equator the material-outward normals are \((e_\rho-e_3)/\sqrt2\) and \((e_\rho+e_3)/\sqrt2\). Each own wall is smooth through the crossing.

Every point with \(|\mu|<w/2,r>c(1+|\mu|)\) has a free outward radial path to infinity. For \(X=y/c,\ell=cL/k\), the exact prescribed chart satisfies
\[
|X|=2/(a^2+b^2),\qquad \mu=(a^2-b^2)/(a^2+b^2).
\]
The face \(a=1,b<1\) gives \(|X|=1+\mu\); \(b=1,a<1\) gives \(|X|=1-\mu\). Both \(a,b<1\) give \(|X|>1+|\mu|\). A small enough product is therefore in the actual UNBOUNDED common exterior with the correct face labels.

For actual distinctness witnesses, take \(\mu=w/4>0,r=c\): it is in \(D_+\) but outside \(D_-\), because \(c\mu<2\epsilon\) and \(F(\mu)>0\). Reflection gives the reverse witness.

The hidden common fluid is genuine. Both materials avoid \(r<9/10\), since
\[
1-\epsilon-cw\ge18979/20000>9/10.
\]
Their union contains the entire sphere \(r=1\) in its interior: use \(D_+\) for \(\mu\ge0\), \(D_-\) for \(\mu\le0\), and \(cw\le21/20000<\epsilon\). Any path from the central ball to infinity crosses that sphere, so the central common-fluid component is bounded. The actual separate forward problems still retain their whole exteriors and all walls; their fields are not identified in this hidden component.

Finally \(x=(L/k)O_dy\) gives exactly \(p(x)=e^{iLy_3}\) for the original physical \(k,d,p\). The local transformed parameter is \(\kappa=cL>0\); no frequency is tuned to manufacture a root. Every dimensionless material radius is at most \(c+cw\le21021/20000<11/10\). Hence for every \(L\le15\pi\), the physical radius is less than \(33\pi/(2k)<30\pi/k\). The same sphere encloses all admitted shapes. T1 applies for every admitted \(L\) and cutoff, proving T2.

## 6. Actual finite diffeomorphisms in T3

Each global diffeomorphism carries the whole material, its boundary and its own exterior homeomorphically to the new ones. Smoothness, one-sidedness, ball-like topology and all required connectivity are preserved. Identity near and outside \(\Sigma\), together with injectivity, prevents material initially inside it from being imported into its fixed exterior.

The protected open set is
\[
A=\{x=(L/k)O_d(r\omega):
\phi(\omega)\in J_1,\ |\omega_3|<\delta_\mu,\ r>c-\delta_\mu\}.
\]
A bijection fixing \(A\) pointwise cannot map any point outside \(A\) into \(A\): each point there already has its own unique preimage. Consequently \(D'_j\cap A=D_j\cap A\), including unchanged local wall sides. Shrink the working chart inside \(J_0\Subset J_1\) and \(|\mu|<\delta_\mu\). Its half-faces and ALL radial paths to infinity remain in \(A\), hence in the new unbounded common exterior. Distinct tangent normals in the unchanged open region certify distinctness; alternatively use the same witness with arbitrarily small positive \(\mu<\delta_\mu\).

The fields are then recomputed on their whole new exteriors for the same original \(p\), and T1 applies. No old field, normal datum, spectral projection or inverse was transported. No smallness is needed. T3 does not claim preservation of every hidden-cell topology or a quantitative lower bound.

## 7. Fixed-geometry forward dependency and other C033 content

FORWARD_SETUP and the fully read C096 P1–P4 module give the fixed-geometry functional setting. The complete sphere multiplier is \(kh_l^{(1)\prime}(kR)/h_l^{(1)}(kR)\); the real Bessel Wronskian rules out a positive-real denominator zero. Its difference from the decaying Laplace multiplier \(-(l+1)/R\) is compact \(H^{1/2}\to H^{-1/2}\). The fixed-domain form is a compact perturbation of a coercive shifted form, by trace/lift, compact embedding and the Fredholm alternative. In the homogeneous kernel the imaginary Green identity gives \(k\|f\|^2=0\) in the current normalization. All-mode Rellich and connected continuation give zero kernel, hence existence/uniqueness for the prescribed boundary data.

The actual total-field boundary condition is
\[
(\partial_r-\Lambda_{\rm out})U=(\partial_r-\Lambda_{\rm out})p.
\]
Only the scatter is outgoing. C096's old far-field convention accounts for its \(1/(16\pi^2)\); that constant is not copied into the current convention. No hidden eigenmode is removed and no geometry-uniform inverse is used. The external relation citation in C096 P2 is not an imported black box here; the nested/shared-wall theorem and GL86 route are not carrying dependencies.

C033_COMPLETE was read in FULL, including its no-secondary-sheet, parallel-contact, shared-component propagation and rational-angle arguments. Those global conclusions are not carrying premises for T1. The carrying use is the finite-order proof and the smooth own-wall, Rellich and interior continuation facts reconstructed above. Its historical wrapper does not enlarge the current dependency boundary.

## 8. Complete relevant C074/C075 method comparison

C074 req1's complete contact-method module, proof lines 1–107, already selects the least nonidentically-zero transverse degree via C033 and performs the later angular projection. C074 req2's complete general transport module, lines 1–95, retains the full metric and cubic wall data and derives
\[
\tau A'+\tfrac12\tau'A=(n+1)(a_3-b_3)A.
\]
Division by \(\tau\) occurs only in its nowhere-zero-twist period step.

For the present circle \(R_c=cL/k\), \(t=e_\phi\), \(n_1=(e_\rho-e_z)/\sqrt2\), \(n_2=(e_\rho+e_z)/\sqrt2\), direct differentiation gives \(\tau=0\) and both curvature components \(-1/(\sqrt2R_c)\). In the true normal coordinates put \(h=(X+Y)/\sqrt2,z=(Y-X)/\sqrt2\). The first-wall equation is
\[
(R_c+h)^2+z^2-R_c\sqrt{(R_c+h)^2+z^2}-R_cz=0.
\]
Its terms through degree three are
\[
\sqrt2R_cX+\tfrac34(X^2+Y^2)+\tfrac12XY+
\frac{(X+Y)(Y-X)^2}{4\sqrt2R_c}.
\]
Substitution yields \(a_2=-3/(4\sqrt2R_c)\), \(a_3=1/(16R_c^2)\); reflection gives \(b_2=a_2,b_3=a_3\). The buried corrections are flat. The old undivided first relation is therefore \(0=0\), and its period theorem cannot be applied by division by zero.

C075 req1's complete relevant modules, lines 1–254, already give the all-rational-angle recurrence, polynomial inversion, free amplitude at every resonance, all intervening tangential derivatives, and the distinction between a formal compatible jet and an actual field. Its flat-twist necessary condition is inconclusive here because both \(\tau\) and \(a_3-b_3\) vanish. Its explicit circular two-phase exclusion and hostile test have angles \(\pi/3\) or \(2\pi/3\) and different lower wall jets.

C075 req2's complete new modules, lines 1–110, with the complete carried recurrence just read, already give the dependent source equation at every orthogonal resonance, including on an open segment. Flat twist lies outside its finite-order-zero matching classification, but not outside the general undivided recurrence. Its ninth-wall example has straight contact, \(\tau=s\), and cubic defect \(1/6\), not the present invariants. The current \(n+4\) projection is a specific evaluation of that old framework in coordinates exposing a mass-dependent obstruction. It is not a new general recurrence method or the invention of open-segment reasoning.

C076/C077 complete statements were read to check applicability: their compared collars impose different angles/lower jets and additional exact rotational or finite-character hypotheses. A circular contact alone does not supply those hypotheses. Their full proof files were not semantically audited here; headings were navigation only. No correctness or complete-method novelty claim about those proofs is made.

| Question | R3 finding |
|---|---|
| Correctness | The exact T1–T3 argument is independently supported as supplied. No carrying repair needed. |
| Targeted novelty | General method ancestry is old in the actually read C074/C075 modules. This is an evaluated later compatibility and its specified cap/protected-arc application. Whether this exact application occurs elsewhere is UNKNOWN; no forced firstness verdict. |
| State gain | A new independent reconstruction of the frozen scoped result. No new original-plane matched state, controlled near-root, continuation interval or response estimate. |
| CB/SC terminal scope | Exclusion of the specified exposed-arc class, finite SC/CB caps and protected-arc deformations. Full CB and SC remain unresolved. |

## 9. Gaps, wording and exposure

No mathematical gap or false carrying line was identified in T1–T3. There is no AUTHOR_REPAIR_PROPOSAL in this report: the integrations, coordinate calculations and elementary inequality details reconstruct the supplied proof. The explicit bound ensuring \(F\) is defined merely spells out the finite cutoff inequalities; it adds no hypothesis and replaces no carrying argument.

Noncarrying wording/scope limits: C033's wrapper describes its earlier global assertions, whereas this object uses its local lemma; finite order is qualitative; buried faces retain flat corrections; the open arc is not an arbitrary curve or isolated point; finite arc-preserving diffeomorphisms do not imply a uniform far-field gap. The frozen statement already respects these limits.

**EXPOSURE:** The complete current authorization/task/BOUNDARY and the frozen author's object were read. Author/provenance/status labels in the bindings and historical texts were visible, never used as premises. No C122_INTERRUPTION_REVIEW_AND_BRIDGE_SCOPE, current peer report/verdict, other new role directory, new lead mathematical conclusion, or external “no error found” opinion was read before this report's freeze. No external search was run. Model/effort are requested values only; backend was not tested or inferred.

## 10. READ_SCOPE, reproducibility and actual request status

FULL semantic reads: USER_AUTHORIZATION 1–13, C122_BRIDGE_RESUME_AND_REVIEW_TASK 1–200, BOUNDARY 1–34; frozen STATEMENT 1–52, PROOF 1–92, GEOMETRY 1–86, DEPENDENCIES 1–24, FORWARD_SETUP 1–20, C033_COMPLETE 1–150, PRIOR_SCOPE 1–32, FROZEN_BINDING 1–120, SOURCE_BINDING 1–174; the six C074/C075/C076/C077 statements at their full recorded lengths.

PARTIAL as whole files, but COMPLETE selected semantic modules: C074_req1_proof 1–107; C074_req2_proof 1–95; C075_req1_proof 1–254; C075_req2_proof 1–110; C096_forward_source 204–277. Other headings from rg were navigation, not semantic proof reading. C076/C077 proof files received heading-only navigation. One overlarge navigation display was truncated. A later combined display affected part of C075's beginning, which was explicitly reread at lines 7–26. No full reading is inferred from inclusion, hashing or enumeration.

READ_SCOPE.json consolidates these ranges and actual digests; READ_EVENTS.jsonl preserves read events and labels backfilled records of the first actual displayed chunks. Reproduce the mathematical review by following Sections 2–8 against these exact ranges. exact_checks.ps1 performs only fixed exact symbolic coefficient/denominator-clearing checks and rational geometry inequalities. EXACT_CHECKS_ACTUAL_OUTPUT.txt is its actual successful output. The script does not sample vanishing orders, solve scattering or replace the all-even-n argument.

One initial Python read-helper invocation returned exit code 1 with empty output; no Python result is claimed. The subsequent PowerShell reader and exact-check script succeeded. An initial report apply_patch request was rejected for malformed patch text before file creation; this report is the subsequent successful write, not a silent modification of frozen input.

There were no asynchronous mathematical requests or owned workers. Pending tools/requests: **NONE observed for R3** on completion. Legacy/global queues remain **UNKNOWN_UNTOUCHED**, not asserted empty. No Goal/Git/GitHub, config, account, service, database, install, model-test, memory/search/fresh retry, verifier-service or Lean action was taken. The lead closes this reviewer only after completed status and owns any root adjudication.

The single first open arrow for the original target, outside this scoped result, is: **after genuinely escaping the specified exposed-arc hypothesis, establish a complete original-plane matching construction or a carrying rigidity mechanism for the remaining CB class.** This report supplies neither and leaves full CB/SC unresolved.
