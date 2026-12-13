# The visible wave controls hidden volume, exponential amplification and resonances at a crossing or nested physical wall

## Statement

Consider two distinct bounded three-dimensional smooth sound-soft obstacles in the original CB class. Each material, entire boundary, and own exterior \(G_i\) is connected. Assume equality of their full complex FF4 for one coefficient-one plane \(e^{ikd\cdot x}\) at arbitrary prescribed \(k>0,\ |d|=1\). Let \(E\) be the unbounded common exterior, \(W_i=G_i\setminus\overline E,\ W=W_1\cup W_2\). For each unit real phase take \(u_i=\Re(e^{i\beta}U_i)\) in its own fluid, zero in its solid, \(v=\mathbf1_Eu_E,\ w_i=\mathbf1_{W_i}u_i\), and put
\[
 V(s)=\|v\|_{L^2(B_s(x))},\qquad H(s)=\Big(\sum_i\|w_i\|_{L^2(B_s(x))}^2\Big)^{1/2}.
\]
The geometry and the visible field are common. The two genuine fields in a bounded common-fluid pocket can be different.

There exist absolute \(c,C>0\) with the following properties whenever \(B_r(x)\) meets \(\mathbb R^3\setminus E\). Put \(t=kr,\ \delta=|W\cap B_{8r}(x)|/r^3\).

1. For each phase with \(V(2r)>0\) put \(S_v=1+t+\log(V(8r)/V(2r))\). Then \(\delta>0\). If
\[
 t^2\delta^{2/3}<c,\qquad \delta^{-1/2}\ge C S_v\log(2+S_v),
\]
the actual hidden fields in that same phase satisfy
\[
                H(8r)\ \ge\ V(8r)\exp(c/\sqrt\delta).                 \tag{1}
\]
2. Define \(M(s)^2=\sum_i\|\widetilde U_i\|_{L^2(B_s(x))}^2\) for the complex totals zero extended through their own solids. Whenever \(M(2r)>0\), put \(S=1+t+\log(M(8r)/M(2r))\). Then
\[
  \frac{|W\cap B_{8r}(x)|}{r^3}\ \ge\
    c\min\left\{(1+t)^{-3},[S\log(2+S)]^{-2}\right\}.               \tag{2}
\]
At a smooth visible-wall germ whose smallest finite order among its nontrivial one-sided or full-fluid Taylor expansions is \(a\), the \(\liminf\) of this density is at least \(c/[(1+a)\log(2+a)]^2\).
3. Suppose an arbitrary sequence of such distinct original pairs has \(k_n\) in a compact positive band, \(k_n\to k,\ d_n\to d\), in a fixed bounded housing. In a bounded open \(O\) assume the *complex visible field extended by zero off \(E_n\)* converges in \(L^2_{\rm loc}(O)\) to a free Helmholtz solution \(U_0\). Every real unit phase of \(U_0\) is nontrivial on every component meeting a fixed compact \(K\Subset O\). Suppose \((\mathbb R^3\setminus E_n)\cap K\ne\varnothing\) and \(\Delta_n=|W_n\cap O|\to0\). Then for some \(b>0\)
\[
 \inf_{\beta}\left(\sum_i\|\Re(e^{i\beta}U_{i,n})\|_{L^2(W_{i,n}\cap O)}^2\right)^{1/2}
                          \ge e^{b/\sqrt{\Delta_n}}                 \tag{3}
\]
for all sufficiently large \(n\), with \(\Delta_n>0\). The volume hypothesis concerns only the hidden own fluid. The common material may occupy an arbitrary volume elsewhere. The walls can cross.

If their common enclosing-sphere Cauchy data are uniformly smooth bounded on a material-free enclosing annulus, the **combined multiset** of genuine outgoing resonances of the two actual obstacles contains at least two entries within \(C_0e^{-c_0/\sqrt{\Delta_n}}\) of \(k_n\), counted with analytic multiplicity. Moreover
\[
 \max_i\|\partial_k F_{i,n}(\cdot;d_n,k_n)\|_\infty\ \ge\ c_0 e^{c_0/\sqrt{\Delta_n}}.
                                                                    \tag{4}
\]
At least one body has negative signed wall pressure moment of magnitude at least \(c_0 e^{c_0/\sqrt{\Delta_n}}\) about **every** point of the fixed housing ball, uniformly in the origin. Here \(\partial_k\) holds that body's geometry and incidence fixed. The resonance count can be shared between bodies. In particular two competitors both weakly star-shaped (each about some point in the housing ball) cannot furnish a sequence as in part 3 with bounded common sphere data. In the nested case one bounded-energy outer sequence forces the inner competitor itself to violate that star-shaped condition. These statements use equality only at the actual prescribed measurement of each pair.

## Proof

**The complete physical measure.** Write \(L_t=\Delta+t^2\) after translation and spatial rescaling to \(r=1\). The contact theorem for distinct original pairs says that simultaneous visible contacts, if any, are transverse and form finitely many smooth curves (Pharos e069ec44db95bf21, §§2–8). This is the same precise geometric input as in the independently reviewed visible-flux theorem; its face proof is included below. With \(h=|w_1|+|w_2|\),
\[
                  L_t h\ge |L_t v|,\qquad L_t|v|\ge0.              \tag{5}
\]
The second assertion follows by pasting the nonnegative absolute harmonic lift on \(E\) by zero at its continuous zero boundary. The same pasting gives \(L_t|w_i|\ge0\). Smooth true own-wall traces and Rellich give \(u_i=v+w_i\) throughout. Thus \(|v|,h\) are continuous. In particular \(\delta=0\) implies \(L_t v=0\) and \(w_i=0\) on \(B_8\). A nonzero \(v\) there excludes every open solid by analyticity and hence its wall by closure; any joint-fluid component other than \(E\) belongs to \(W\). This proves the zero-volume case also when only \(M(2)>0\), by selecting one nontrivial quadrature.

**Suppression by a small occupied volume, uniformly in the radius.** For any \(B_q(y)\) with \(tq\le1\), the four-dimensional subharmonic mean applied to \(h(y)e^{t\eta}\) gives
\[
          h(y)\le C q^{-3}\int_{B_q(y)}h .
\]
If \(L_t b\ge0,\ b\ge0\), the same four-dimensional mean at fixed radius \(1/2\) supplies \(\sup_{B_7}b\le Ce^{Ct}\|b\|_{L^2(B_8)}\). Use it for \(h\) and \(|v|\). A second bound is needed at radii larger than \(1/t\). In any ball \(D\subset B_8\), \(P(x)=(t^2/4\pi)\int_D h(y)/|x-y|\,dy\) has \(\Delta P=-t^2h\) there. By subharmonicity of \(h-P\),
\[
 \sup_D h\le\sup_{\partial D} h+C t^2|\{h>0\}\cap D|^{2/3}\sup_D h.
\]
The Newton kernel bound follows by splitting its integral at radius \(|\{h>0\}\cap D|^{1/3}\). Thus \(\sup_Dh\le 2\sup_{\partial D}h\) whenever \(t^2\delta^{2/3}<c\). No wavelength restriction on \(D\) appears.

If \(B_R\subset B_7\), \(0<\ell<R,\ |W\cap B_R|\le b\), choose any \(y\in B_{R-\ell}\). Subdivide \(\ell/3<|z-y|<2\ell/3\) into equal shells of width \(q\) between \(L\sqrt{b/\ell}\) and twice this number. Here \(L\) is a fixed large constant and \(b/\ell^3\) is sufficiently small. There are \(\ell/(3q)\) shells. At most \(b/(\epsilon q^3)\) have occupied volume larger than \(\epsilon q^3\). Choose \(\epsilon\) a sufficiently small absolute constant and then \(L\) large. At least half the shells are good. On the middle sphere of a good shell of midpoint radius \(s\), any ball of radius \(q/3\) centered there stays in that shell. The mean bound, when \(tq\le1\), and the preceding Newton maximum bound on \(B_s(y)\) give
\[
 \sup_{B_{s-q/2}(y)}h\le 2\sup_{\partial B_s(y)}h
               \le C\epsilon\sup_{B_{s+q/2}(y)}h
               \le \tfrac12\sup_{B_{s+q/2}(y)}h .
\]
Across other shells use monotonicity. Altogether
\[
 \sup_{B_{R-\ell}}h\le C\sup_{B_R} h\,\exp[-c\ell^{3/2}/\sqrt b].   \tag{6}
\]
We use this first with \(\ell=1,R=7,b=\delta\), and then with \(\ell=2^{-n-4},b=\delta^{2^n}\). For all these choices the required \(b/\ell^3\) is small when \(A=\delta^{-1/2}\) is larger than an absolute constant. The scale \(tq\le1\) follows from \(t\le c^{1/2}\delta^{-1/3}\): indeed \(t\sqrt{b/\ell}\le C2^{n/2}\delta^{2^{n-1}-1/3}\) at level \(n\), and this tends uniformly to zero as \(\delta\downarrow0\). The zero-volume case on any of these balls has \(h=0\) there.

**Quantitative clearance from the visible field.** Normalize \(V(8)=1\). Write \(m=V(2)>0,\ N=\lceil C_1(1+t+\log(1/m))\rceil\). We prove clearance of \(B_1\) if
\[
      A\ge C_2 N\log(2+N),\qquad H(8)\le e^{c_1 A},               \tag{7}
\]
with \(c_1>0\) sufficiently small, under the Newton hypothesis. Put \(g(y,\eta)=e^{t\eta}v(y)\) and let \(P_s\) be its harmonic extension from \(\partial B_s^4\) to \(B_s^4\). The lift of (5) and the maximum principle for \(e^{t\eta}h\pm(g-P_s)\) give
\[
            \|g-P_s\|_{\infty,B_s^4}\le e^{st}\sup_{B_s} h .        \tag{8}
\]
Normalize the hidden norm only through (7). In (6) one has \(\sup_{B_7}h\le Ce^{Ct+c_1 A}\). Equations (6),(8) on \(B_6\) give initial error \(E_{-1}\le Ce^{Ct-c_2 A}\). The factor \(e^{c_1 A}\) is absorbed into the exponent here and at every later step by taking \(c_1\) small compared to the fixed constants, including the initial level-zero shrink \(2^{-4}\). The visible bound from (5) gives \(\|P_s\|_\infty\le Ce^{Ct}\) for \(s\le6\). At some \(y\in B_2\), \(|P_6(y,0)|\ge cm\) by (7),(8) and \(V(2)=m\). In the horizontal direction \(e\) from 0 to \(y\) the four-ball radius-four harmonic expansion bounds the \(j\)-th Taylor coefficient by \(Ce^{Ct}(j+1)^3 4^{-j}\). This follows from the expansion of \((1-z^2)/(1-2z\cos\theta+z^2)^2\). Its tail at \(|y|\le2\) after \(N\) is \(\le cm/2\) for \(C_1\) large. Consequently for some \(j\le N\)
\[
                  |\partial_e^jP_6(0,0)|/j!\ge e^{-C_3N}.           \tag{9}
\]
If \(y=0\) use order zero.

Set \(R_0=3/2,\ h_n=2^{-n-3},\ s_n=R_n-h_n/2,\ R_{n+1}=R_n-h_n,\ R_\infty=5/4,\ b_n=\delta^{2^n}\). Assuming \(|W\cap B_{R_n}|\le b_n\), which holds initially, (6),(8) give a replacement error on \(B_{s_n}^4\) bounded by
\[
              E_n=Ce^{Ct-c_4\,2^{-3n/2} A^{2^n}} .                \tag{10}
\]
Here and below constants are reduced when necessary uniformly in \(n\). On \(B_{R_{n+1}}^4\) the difference of two consecutive replacements, starting with \(P_6\), has normalized directional derivative of order \(j\le N\) at most \((C2^n)^{N+1}(E_{n-1}+E_n)\) by the same Poisson estimate. Their sum is less than half of (9): for all sufficiently large \(A\), \(2^{-3n/2}A^{2^n}\ge c A4^n\), and the exponent \(Ct+C(n+1)(N+1)\) is dominated by the negative exponential rate in (10). Thus (9) persists with half its value at each stage for \(P_{s_n}\).

**Real-axis propagation of the derivative bound.**

At each such stage there exists \(y_n\) in the horizontal ball of radius \(a_n=h_n/64\) about the origin with
\[
              |P_{s_n}(y_n,0)|\ge e^{-C N(n+1)} .            \tag{11}
\]
Here it matters that \(y_n\) is real. On the horizontal line in (9), write \(F(z)=P_{s_n}(z e_i,0)\) by analytic continuation. The real harmonic expansion from radius one gives \(F\) holomorphic and bounded by \(C e^{Ct}\) on \(|z|\le 1/2\). For a fixed sufficiently large integer \(L=\lceil C_2N\rceil\), let \(T_L\) be its Taylor polynomial of degree \(L\) at zero. For any degree-\(L\) polynomial \(p\) on \([-1,1]\), the magnitude of every coefficient is at most \(4^{L+1}\sup_{[-1,1]}|p|\). Expand \(p(\cos\theta)\) in its finite cosine series; its coefficients are bounded by twice this sup norm, and the sums of absolute monomial coefficients of the Chebyshev polynomials are bounded by \((1+\sqrt2)^\ell\) by their recurrence. From (9) applied to \(T_L(a_n z)\),
\[
    \sup_{[-a_n,a_n]}|T_L|\ \ge\ 4^{-L-1} e^{-CN}a_n^N .
\]
The uniform Taylor tail there is at most \(C e^{Ct}(2a_n)^{L+1}\). It is less than half the displayed lower bound if \(C_2\) is large: \(a_n\le1/512\), \(N\ge C_0t\), and \(8^{L+1}a_n^{L+1-N}\le8^{L+1}(1/512)^{L+1-N}\). This proves (11).

**A one-dimensional sublevel estimate.**

Suppose \(F\) is holomorphic near the closed unit disk, \(\sup |F|\le B,\ |F(0)|\ge b>0\), and set \(\mathcal L=1+\log(B/b)\). For \(0<g<1/16\), if \(\log(B/\epsilon)\ge C\mathcal L/g\), then
\[
 \left|\{s\in[-1+4g,1-4g]:\ |F(s)|\le\epsilon\}\right|
       \le C\exp\!\left[-\frac{c g}{\mathcal L}
                                 \log(B/\epsilon)\right].           \tag{12}
\]
Jensen's formula bounds the number \(q\) of zeros in \(|z|\le1-2g\), counted with multiplicity, by \(\mathcal L/[-\log(1-2g)]\le C\mathcal L/g\). Divide out their unit-disk Blaschke factors. The resulting \(G\) has modulus at most \(B\) on the unit disk, is zero-free in \(|z|<1-2g\), and satisfies \(|G(0)|\ge b\). Harnack's inequality for \(\log(B/|G|)\) on that smaller disk gives \(|G|\ge B e^{-C\mathcal L/g}\) in \(|z|\le1-4g\). Each factor of the Blaschke product has modulus at least \(|z-a_j|/2\) there. Thus \(|F|\le\epsilon\) implies
\[
                  \prod_{j=1}^q |s-a_j|
                     \le 2^q \exp[-\tfrac12\log(B/\epsilon)]
\]
if the threshold constant is chosen large enough. If \(q=0\), the sublevel is empty. The sublevel set \(|p|\le u\) for a monic complex polynomial of degree \(q\ge1\) has real length at most \(C u^{1/q}\). To verify it, select \(q+1\) ordered real sublevel points at separation at least \(\ell/[2(q+1)]\), where \(\ell\) is its positive measure on the indicated interval. Their divided difference is the leading coefficient \(1\), and its modulus is at most \(u[2(q+1)/\ell]^q 2^q/q!\). This proves the bound with an absolute constant. Applying it to the product and using the upper bound on \(q\) proves (12). Jensen's formula with boundary zeros is obtained by a radius limit.


**Closing the iteration.** From the real good point \(y_n\) in (11), in every horizontal direction \(e'\) the function \(z\mapsto P_{s_n}(y_n+ze',0)\) is holomorphic on the disk \(|z|<s_n-a_n,\ a_n=h_n/64\). Its Poisson series has coefficient bound \(C e^{Ct}(j+1)^3(s_n-a_n)^{-j}\), by expanding on contained real four-balls and taking their radius to \(s_n-a_n\). On the disk of radius \(R'=s_n-a_n-h_n/16\) its modulus is \(\le B=C e^{Ct}h_n^{-4}\). In (12) use \(b=e^{-C N(n+1)}\) at the center and \(g_*=h_n/100\) after rescaling this disk to radius 1. Indeed \(R'-(R_{n+1}+a_n)=7h_n/16-2a_n\ge4g_*R'\). Thus \(\mathcal L\le C N(n+1)\). On all of \(B_{R_{n+1}}\setminus E\) the visible field is zero, so \(|P_{s_n}(\cdot,0)|\le E_n\). One has \(\log(B/E_n)\ge c2^{-3n/2}A^{2^n}\), which meets the sublevel threshold at every stage. Integrating (12) along real spatial rays from the good point with bounded polar area weight gives
\[
 |B_{R_{n+1}}\setminus E|\le C\exp[-c\,2^{-5n/2} A^{2^n}/(N(n+1))]
                              \le b_{n+1}.                          \tag{13}
\]
For the last step, \(2^{-5n/2} A^{2^n}/(n+1)\ge c A2^n\) for all \(n\) and \(A\) sufficiently large, while \(\log(1/b_{n+1})=4\cdot2^n\log A\). The function \(A/\log A\) is increasing there and (7) gives \(cA/N\ge4\log A+C\) after increasing \(C_2\). Since \(W\subset\mathbb R^3\setminus E\), (13) closes the induction for this same physical pair. In \(B_{5/4}\) the complement of \(E\) now has zero volume. Any open material, or its smooth one-sided wall by closure, would give positive volume, as would any hidden joint-fluid point. Hence \(B_1\subset E\), a contradiction. This proves (1).

**The true-field ratio.** For (2) normalize \(M(8)=1\) and write \(m=M(2)\). Suppose \(t^2\delta^{2/3}<c\) and \(A\ge C S\log(2+S)\). Among the four real or imaginary components on \(B_2\) at least one has norm \(\ge m/2\). For its phase \(H(8)\le1\). The first application of (6) gives \(\sup_{B_6}h\le Ce^{Ct-cA}\). Thus \(V(2)\ge m/3\) by \(u_i=v+w_i\), and \(m/3\le V(8)\le1\). The visible \(S_v\) is bounded by \(S+C\) and \(H(8)/V(8)\le3/m\). This contradicts (1), for a sufficiently large absolute constant. Failure of the first smallness inequality implies \(\delta\ge c'(1+t)^{-3}\), and failure of the second gives the other term in (2). For the fixed-germ corollary, the leading one-sided Taylor polynomial contributes positive squared mass on the tangent half-ball after rescaling. An own-fluid interior point gives a full ball and a flat quadrature gives higher order than any nonzero leading polynomial. The sum of squared complex norms has no cancellation; \(M(2r)/M(8r)\to4^{-(a+3/2)}\). Let \(r\downarrow0\) in (2).

**Varying pairs and physical consequences.** In part 3 take a radius \(r>0\) uniform on \(K\) with all \(B_{9r}(x)\subset O\) for \(x\in K\). All limiting quadrature norms on \(B_{2r}(x)\) are strictly positive by unique continuation and the component assumption. They depend continuously on \(x\in K\) and on the phase circle, hence have a common positive lower bound. The \(L^2_{\rm loc}\) convergence gives uniform positive lower bounds for \(V_n(2r)\) and uniform upper bounds for \(V_n(8r)\) there. Apply (1) at any \(x_n\in K\setminus E_n\). Since \(\delta_n\le\Delta_n/r^3\), it gives (3) on absorbing the fixed positive prefactor into the exponent. In particular \(\Delta_n\) is eventually positive.

Use the direct sum of the two outgoing pencils in the appendix below on \(Y\oplus Y\), with block \(Q=Q_1\oplus Q_2\). These blocks have norm-compact closure. Take two vectors consisting of the two real parts on their respective bodies and the two imaginary parts, with the traces included. The estimate (3) means every real unit linear combination has norm at least \(e^{b/\sqrt{\Delta_n}}\) in that direct sum. The functions are real, so the same bound holds for unit complex coefficients by separating real and imaginary coefficients. On the enclosing sphere the two quadratures have uniformly bounded boundary loads for both blocks. Two singular values on the associated subspace are therefore at most \(C e^{-b/\sqrt{\Delta_n}}\) after normalization. The full Schur two-root argument below applies verbatim to this direct sum. Outgoing gluing identifies its characteristic values with the multiset sum of the two real obstacles' resonances.

For \(M_i(o)=\int_{\partial A_i}(x-o)\cdot\nu_i|\partial_{\nu_i}U_i|^2\), the two single-body Green identities proved below give \(2k_n^2\int_{B_T\setminus\bar A_i}|U_i|^2+M_i(o)=O(1)\) uniformly for \(o\) in the housing ball. Indeed all sphere Cauchy data through the required orders are uniformly bounded and the coefficients there are bounded uniformly in \(o\). The enclosing sphere can be enlarged to include \(O\) by the free outgoing representation, or choose it to contain all \(W_i\), since the latter are inside a ball enclosing the housing. Formula (3) implies that for each large \(n\) at least one body's volume norm in this identity exceeds \(c e^{b/\sqrt{\Delta_n}}\); choose that body independent of \(o\). Its moment is then \(\le-c_0e^{c_0/\sqrt{\Delta_n}}\) for every \(o\). At \(o=0\), the other identity is \(\mathcal L_{F,d}(\partial_kF+F/k)=-M_i(0)/k\) with \(\mathcal L_{F,d}(H)=H(d)-ik(8\pi^2)^{-1}\int H\bar F\). The common sphere representation bounds \(\|F\|_\infty\), proving (4). A weakly star-shaped smooth material has nonnegative moment about its center directly from its normal. In a nested pair the outer body is the visible body and has no hidden mass; more generally bounded outer energy also forces the diverging norm to belong to the inner body. This completes the proof.

### Appendix. Independent dependencies in their original notation

The following face argument is from the verified visible-flux and capacitary-reconnection theorem. It uses only the original complete-wall contact theorem stated above.

**The local flux.** Every point of \(\partial E\) belongs to at least one true wall. At a point on just one wall, say that of \(A\), the whole point-neighborhood can be taken in \(G_B\). There \(E\) occupies the outer side of \(A\), and \(U_B\) solves Helmholtz across the face, agrees with \(U_A\) on the outer side, and vanishes on the face. The same description holds with the two indices switched. At a transverse simultaneous contact the two true smooth wall graphs form a wedge: suitable smooth defining-function coordinates identify the local common fluid with the intersection of two transverse positive half-spaces. This local sector is connected and meets \(E\), so lies in \(E\). Its edge is a smooth curve. Thus the visible face union is locally Lipschitz, with area-null edges. The fields on the exterior side are smooth to each face and have locally bounded gradients even at an edge, by the true own-wall regularity of either solution. Integration by parts on \(E\) for compact tests, using the zero Dirichlet trace, gives \((\Delta+k^2)v\) as the measure \(-\partial_{\nu_E}u_E\,dS\) on its smooth faces (\(\nu_E\) points out of \(E\)). Equivalently one can remove thin tubes about the finitely many local edge arcs, whose lateral integration errors vanish with the radius. There is no edge mass.

Each \(w_j\) is continuous when zero extended. On \(\partial G_j\) this follows from the own trace. At a point of \(\partial E\) in \(G_j\) the physical field there is continuous and zero by its exterior agreement and the other wall's trace. These two facts cover the relative boundaries of all its nonzero pieces. To prove measure positivity, lift on every local component to the four-dimensional harmonic function \(e^{k\ell}u_j(x)\). Its absolute value is subharmonic; on the boundary of the component cut out by \(G_j\setminus\bar E\) it extends continuously by zero. Pasting by zero there gives a subharmonic function in the whole local space. For example use the subharmonic comparison principle in each ball with the nonnegative harmonic extension of its boundary values; on any intervening component boundary the pasted value is zero. Applying this to all components proves subharmonicity of \(e^{k\ell}|w_j(x)|\). Tensor tests in \(\ell\) then show that \((\Delta+k^2)|w_j|\) is a positive distribution, hence a Radon measure.

On a visible \(A\)-only face the \(B\) field is present on the inner side in \(G_B\setminus\bar E\). The corresponding positive measure has on this face a contribution of at least \(|\partial_{\nu_E}u_E|\,dS\). To see the coefficient, localize where this real derivative is nonzero. The analytic field \(u_B\) has a fixed sign on a small inner half-neighborhood and vanishes on the face. Green's identity for its signed inner restriction extended by zero gives exactly \(|\partial_{\nu_E}u_E|\,dS\) there. Where the derivative vanishes the desired lower bound is zero, including on parts where this quadrature has higher vanishing order. Apply the same argument to the \(B\)-only faces. Since the remaining edge set carries no left-hand mass, and the right-hand measures are nonnegative everywhere, (1) follows on all Borel sets. Testing with a nonnegative smooth cutoff equal to one on \(B_r\), supported in \(B_{2r}\) and with second derivatives \(O(r^{-2})\), gives the example.


The compact-pencil and two-root argument below was verified in the nested case (20261202T101435Z_7869ee4cd68c). Its linear-algebra portion applies on any of the direct sums just used.

**Two poles, without assuming normality of the outgoing resolvent.** On a fixed free enclosing sphere \(\Gamma=\partial H\) let \(T_z\) be its exterior outgoing DtN. Put \(X_C=\{u\in H^1(H):u=0\ {\rm q.e.}\text{ on }\bar C\}\), \(Y=L^2(H)\oplus L^2(\Gamma)\), \(Ju=(u,\gamma u)\). For the uniform coercive form \(a_*(u,h)=\int_H(\nabla u\cdot\nabla\bar h+u\bar h)-\langle T_i\gamma u,\gamma h\rangle\) on \(X_C\), set \(Q_C=J a_*^{-1}J^*\) as an operator on \(Y\). It is self-adjoint and positive, and these operators have compact closure in norm: the images of their unit balls lie in one compact set by uniform coercivity and compactness of both \(H^1(H)\hookrightarrow L^2(H)\) and the trace to \(L^2(\Gamma)\). Approximate that compact set by a common finite-dimensional projection on the left and by self-adjointness on the right. The inhomogeneous truncated equation at \(z\) with boundary forcing \(g\) and no volume forcing reads
\[
  P(Q_C,z)Ju=Q_C(0,g),\qquad
  P(Q,z)=I-Q\,\operatorname{diag}((1+z^2)I,T_z-T_i).
\]
Here \(T_z-T_i\) is holomorphic of bounded order on \(L^2(\Gamma)\) on a connected complex neighborhood linking \(i\) and the compact positive band, avoiding enclosing-sphere DtN poles. This follows directly from the spherical outgoing Hankel multipliers, whose common leading term is \(-(\ell+1)/R_H\) with uniform \(O((1+\ell)^{-1})\) remainder on compact regular frequency sets. Every such pencil is identity at \(i\), hence analytic Fredholm and of finite type at its isolated characteristic values. For actual obstacles the characteristic values near the band are exactly their exterior resonances with analytic multiplicity, by the outgoing gluing at \(\Gamma\). Invertible analytic changes of variables in this truncation preserve multiplicity, equivalently count by the local Schur determinant. A nonzero singular part cannot disappear in the volume resolvent: interior volume test loads pair densely with the adjoint solution space and the exterior spherical continuation is unique. The fixed smooth obstacle has no characteristic point on the positive real axis by outgoing uniqueness or in the upper half of the near-positive neighborhood by self-adjointness.

Take the two real quadratures of \(U_{C_n}\), a complex two-dimensional solution span. On the sphere their full Cauchy data are those of the same quadratures of \(U_{D_n}\), hence their truncated boundary loads \(\partial_\nu u-T_{k_n}\gamma u\) are uniformly bounded on unit coefficient vectors. The real Gram estimate (1) holds also with complex coefficients for these two real functions, by separating real and imaginary parts of the coefficients. Thus \(P(Q_{C_n},k_n)\) has a two-dimensional subspace on which its norm on unit vectors is at most \(C\epsilon_n,\ \epsilon_n=e^{-b/\sqrt{\delta_n}}\).

We provide the uniform two-root step. Near any limit \((Q_*,k_*)\) in the compact norm-closure times the positive band, take a fixed finite-dimensional Schur reduction of the Fredholm pencil with invertible complement; equivalently split kernel and cokernel at the base point and invert the complementary block. The changes of variables and their inverses have locally uniform bounds and are analytic in \(z\). The two-dimensional small-residual subspace projects injectively onto the finite block with inverse bounded there: in the diagonalized pencil its invertible-complement component is \(O(\epsilon_n)\) times the full norm. Consequently the finite square matrix \(S_n(k_n)\) has two singular values at most \(C\epsilon_n\). Its matrix entries and first \(z\)-derivatives remain bounded on a fixed smaller disk. The singular value product for its determinant and the one-column derivative formula (or the cofactor matrix) give
\[
              |\det S_n(k_n)|\le C\epsilon_n^2,\qquad
              |(\det S_n)'(k_n)|\le C\epsilon_n .
\]
An invertible limiting pencil cannot occur along such a sequence. On a fixed disk about a singular base frequency isolating its limiting determinant zero of order \(p_0\), nearby determinants have exactly \(p_0\) roots counted with multiplicity by Rouché. Divide out their monic product. On a smaller disk the remaining unit factor \(g_n\) and its reciprocal and derivative have uniform bounds, by boundary bounds (the roots are in the smaller concentric subdisk), maximum principles and Cauchy. Finite covering of the compact product of all limiting \(Q\) and the frequency band gives a common finite upper bound \(p\ge2\) for all orders used, with uniformly available smaller neighborhoods.

To see why two roots are close, put \(s=\epsilon_n^{1/(2p)}\). If no root is within \(s\) of \(k_n\), the determinant is at least \(c s^{p_0}\), impossible. If just one simple root \(z_1\) is within \(s\), set \(G(z)=g_n(z)\prod_{j>1}(z-z_j)\). At \(k_n\), \(|G|\ge c s^{p_0-1}\) and \(|G'/G|\le C+p/s\). The determinant bound gives \(|k_n-z_1|\le C\epsilon_n^2/s^{p_0-1}=o(s)\). Hence \(|(\det S_n)'(k_n)|=|G||1+(k_n-z_1)G'/G|\ge c s^{p_0-1}/2\), contradicting the derivative bound. This proves the two-pole assertion. The argument uses the analytic determinant derivative in addition to the ordinary one-pole inverse estimate.


The individual-body Green identities, with the same outgoing normalization, are derived as follows.

Green's identity on the exact smooth own fluid inside \(S_T\), with \(U=U_C\), uses \((\Delta+k^2)D_oU=-2k^2 U\). On the inner boundary the outer normal of the integration region is \(-\nu_C\), \(U=0\), and \(D_oU=(x-o)\cdot\nu_C q_C\). Its flux \(\partial_N(D_o U)\bar U-D_o U\partial_N\bar U\) is therefore \(+(x-o)\cdot\nu_C |q_C|^2\). This proves (2), including its sign.

For (1) use centered coordinates \(z=x-o\) and the physical field \(U^o(z)=e^{-ik d\cdot o}U_C(o+z)\), with the original plane of coefficient one and FF4 \(F^o_C\). The exterior Dirichlet field is differentiable in \(k>0\) by the combined-layer formulation and analytic inversion near such a real \(k\). Then \(W=\partial_k U^o-z\cdot\nabla_z U^o/k\) is homogeneous Helmholtz, with the incident terms canceling. It is outgoing with FF4 \(H=\partial_k F^o_C+F^o_C/k\). For instance differentiate the layer representation outside a fixed enclosing sphere and use \(\partial_k \Phi_k(z-y)-(z\cdot\nabla_z/k)\Phi_k(z-y)=\Phi_k(z-y)/k-(y\cdot\nabla_z/k)\Phi_k(z-y)\); derivatives of layer amplitudes are finite on the fixed sphere. Equivalently, differentiate the smooth outgoing asymptotic expansion: the phases cancel under this combined derivative, including the order-one contribution from the next coefficient. On the material \(W=-(z\cdot\nu_C)q^o_C/k\).

Apply the homogeneous second Green identity with \(W,\bar U^o\). The inner flux is \(-M_C(o)/k\). On a surrounding sphere the incident part of the outer flux is \(-H(d)\): for an outgoing field \(W\) cut off to zero near the origin, the Fourier transform at \(kd\) of its compact source \(-(\Delta+k^2)W_{\rm cut}\) is \(H(d)\); integration against the conjugate plane gives the indicated minus sign. The scattered part of the outer flux at infinity is \(2ik(4\pi)^{-2}\int H\overline{F^o_C}\) by the Sommerfeld expansions. The sum is zero and proves (1). No equality between different frequencies was used.

