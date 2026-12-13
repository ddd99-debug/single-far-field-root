# Proposition 460. Arbitrarily small transmitted amplitudes on genuine connected solids at the one prescribed plane

## statement

Fix an original smooth solid \(K\) contained strictly in the terminal half-space \(t<0\), and write \(f=F_K(d;d,k)\) in FF4. For every \(0<\tau<\infty\) there are sequences of original connected bodies as in Proposition 459 with all reference sites copies of \(K\), such that
\[
                   U_n^0\longrightarrow
       \frac{U_K^0}{1-\tau f/(4\pi)}
                       \quad\text{in }H^1_{\rm loc}(\mathbb R^3).    \tag{460.1}
\]
Consequently there are such sequences with unscaled true totals tending to zero in every fixed box, including open fluid boxes downstream. The normalized limits in Proposition 459 remain nonzero. Each finite experiment uses exclusively the prescribed unit plane. No equality of two distinct finite FF4s is asserted.

## proof

First use the full physical solve on the separated union of \(N=\lfloor e^{\tau L}\rfloor\) translates of \(K\) with \(t_i=-(i-1)L,\ x_i=t_i d\), \(kL=(m+1/2)\pi\), \(m\to\infty\). Use the true incident and outgoing maps of Proposition 456. We prove stability for an error equation on the sites, with a different weight from that proposition. Fix a sufficiently large constant \(c>0\) and let
\[
                  \beta=\tfrac12-c/L,\qquad w_i=i^{-\beta}.
\]
Take \(L\) so large that \(1/4<\beta<1/2\). If each local incident equals a regular prescribed error \(R_i\) plus the actual outgoing waves of all other sites, then
\[
 E=\big\|(\|\lambda_i\|_{H^{-1}})_i\big\|_w
            \le C\big\|(\|R_i\|_{H^1(B_b)})_i\big\|_w=:C{\cal R}.  \tag{460.2}
\]
This estimate is for the local pressures in that linear error equation, with the same outgoing maps as before. Existence for the application below follows by subtracting two fields.

Indeed the two directed matrices of Proposition 455, now with \(r_i=i\) and **without** subtracting \(P\), have imaginary quadratic work bounded by \(C(1-2\beta)^{-1}\|g\|_w^2\). For the proof conjugate by \(w\). On comparable indices subtract the unweighted matrices and use the same near-diagonal estimates and the bounded unweighted skew part. For \(j>2i\) the forward matrix is bounded by \(C i^{-\beta}j^{\beta-1}\). The Schur test with \(i^{-1/2}\) costs \(C/(1/2-\beta)\) by summing the powers in the two directions. The reverse matrix at \(i>2j\) has bound \(C/i\) and uniform norm. The conjugated kernel remainder \(O(L^{-2}|i-j|^{-2})\) has norm \(O(L^{-2})\) uniformly since the conjugating ratio is at most \((1+|i-j|)^{1/2}\).

Repeat (456.4)–(456.5) on the error equation with plane coefficients given by the two directed sums alone, and the remainder now bounded by \({\cal R}+CL^{-2}E\). If \(Y^2=\sum w_i^2\|f_i\|_2^2\) for the error waves, the same two-plane injection and optical identity give
\[
 E\le C(Y+{\cal R}+L^{-2}E),\qquad
 Y^2\le C\left(\frac{E^2}{L(1-2\beta)}+E{\cal R}+L^{-2}E^2\right).
\]
The constants here are independent of \(c,L,N\) in the indicated exponent range. Choosing \(c\) large first and absorbing proves (460.2). The full local incident errors are bounded in the same weighted norm by \(C{\cal R}\), using the bound on the two plane coefficients by the far fields and the remainder as in (456.5).

Set \(A=(1-\tau f/(4\pi))^{-1}\), finite since \(\Im f>0\) by the optical identity and nontransparency. Try the local incident \(e^{ikt_i}A p\) and its actual isolated outgoing wave at each site. Let \(R_i\) be the prescribed incoming plane plus the incoming sum of these approximate outgoing waves minus this trial incident. In the forward coefficient the discrepancy is
\[
            1+\frac{Af}{4\pi L}\sum_{j=1}^{N-i}j^{-1}-A .
\]
In the backward coefficient the summands have alternating phases from \(e^{2ikt_j}=(-1)^{j-1}\), so that term is \(O_\tau(L^{-1})\) uniformly. The full kernel errors are \(O_\tau(L^{-2})\) by absolute summability. Thus
\[
 \|R_i\|_{H^1(B_b)}
    \le \frac{C_\tau}{L}\left(1+\log\frac N{N-i+1}\right),\qquad
 {\cal R}=O_\tau(L^{-1/2}).
\]
For the last bound use \(i^{2c/L}\le e^{2c\tau}\), the harmonic sum on the first half of the indices, and \(\sum_{h=1}^N(1+\log(N/h))^2\le C N\) on the second. Subtraction from the exact solution gives precisely the error system just estimated. Since \(w_1=1\), the first true incident converges to \(A p\) in every fixed receiver ball. The bounded single-solid solve then gives (460.1) on fixed boxes for the zero extensions, for the separated union.

For each finite array connect successive copies by smooth thin tubes in a fixed transverse cylinder. For example join the highest axial point of the upstream copy to the lowest of the next by an arc in their free gap with short normal ends. Use a smooth transverse interpolation between their bounded offsets, remaining within the gap, with axial coordinate monotone and transverse slopes bounded independently of \(L\). Use outward rounded attachments confined to arbitrarily small neighborhoods of the arcs and endpoint disks. Joining distinct components along a chain gives one connected smooth embedded two-sided boundary with material locally on just one side. The material is connected and there is no bounded exterior component since the complete boundary is connected. The terminal end stays strictly below \(t=0\).

At each fixed finite array as widths tend to zero, the zero extensions converge strongly in local \(H^1\) to the separated solution. For detail, truncate on a free sphere enclosing this finite array with the outgoing Dirichlet-to-Neumann boundary term. The wall-zero subspaces converge in the following two senses. Weak limits still vanish on the old material, and each fixed test vanishing there can be approximated strongly by tests vanishing also on the added tubes. First approximate by smooth tests avoiding the old solids, then cut off the finitely many smooth arcs at vanishing \(H^1\) cost using logarithmic tubular cutoffs. If the solutions were unbounded in \(H^1\), normalize them and pass to weak limits with strong volume and boundary \(L^2\) convergence. Testing with the approximating tests gives the homogeneous separated problem, with only the zero solution by outgoing uniqueness. The real energy inequality then forces strong convergence to zero, a contradiction. Here the real outgoing spherical boundary form is bounded above by a constant times squared \(L^2\) trace norm, by the negative high-degree logarithmic derivatives of the outgoing spherical Hankel functions. For the bounded solutions the same argument identifies the limit and gives strong convergence by testing the difference from strong approximants of that limit. The truncation sphere can be chosen separately for each finite construction.

Choose the finite widths so the resulting connected solution differs on the radius-\(m\) ball by at most \(1/m\) in \(H^1\), and the slice capacities in (458.1) are at most \(1/m\). This is possible at each fixed stage. No bound uniform in the number of tubes is assumed. This proves (460.1). Finally take a diagonal sequence with \(\tau\to\infty\), \(L\to\infty\), attaining vanishing error on increasing boxes. Since \(f\ne0\), the transmitted factor tends to zero. The large number of sites defeats an absolute lower bound even though all reference shapes stay fixed.

# Proposition 461. A norm on the exterior square of three real solutions in an arbitrary true comparison region

## statement

Let \(W\) be any bounded connected component of \(\{U\ne0\}\) in one original own fluid. Write \(U=u+iv\). Let \(h\) be a real solution at the same \(k\) in \(W\) with a smooth extension of its values to a neighborhood of the closure, with no requirement that the extension solve the equation off \(W\). It may have zeros. Write \(V=\operatorname{span}_{\mathbb R}(u,v,h)\). For \(a,b\in V\) the rule
\[
 {\cal A}(a\wedge b)=\frac1\pi\int_W
                 \frac{|a\nabla b-b\nabla a|^2}{a^2+b^2}\,dx       \tag{461.1}
\]
with zero integrand on joint zeros gives a norm on \(\Lambda^2 V\). In particular the integral is unchanged by **any** determinant-one real replacement of the ordered pair. The two original quadratures have strictly positive area. No condition on the topology or regularity of \(\partial W\) is needed.

If \(a\) vanishes on the whole frontier and \(b\ne0\) as a solution, one has
\[
 {\cal A}(a\wedge b)
    =\frac12\int_{\bar W}|b|\,d\mu_a
    =\int_{W\cap\{b=0,\,\nabla b\ne0\}} |a|\,|\nabla b|\,dS,
 \qquad \mu_a=(\Delta+k^2)|a^0|,                                  \tag{461.2}
\]
where \(a^0\) is the zero extension. The first measure includes all boundary contributions. At a regular one-sided smooth zero face its boundary density is the absolute normal derivative.

## proof

The total and its first derivatives are bounded in the bounded part of the closed own fluid, with smooth one-sided extensions. Each \(a\in V\) vanishing on \(\partial W\) has a Lipschitz zero extension and lies in \(H^1_0(W)\). For instance take first exit along segments to bound the zero extension and truncate its modulus from below for compactly supported approximants. Such \(a\) is a Dirichlet eigenfunction unless zero. The two true quadratures are independent on \(W\), since any real dependence continues to the connected own fluid and is impossible for the plane plus decay. Thus the subspace \(V_0\subset V\) of functions with zero frontier values has codimension at most one.

For \(a\in V_0\) its measure \(\mu_a\) is nonnegative. Test the weak equation for \(a\) with \(\varphi a/\sqrt{a^2+\epsilon^2}\), \(\varphi\) a nonnegative smooth ambient test, and pass to the limit. The differentiated scalar factor gives a nonnegative term on the measure side. Compact support makes the positive measure finite. It is supported in \(\partial W\cup\{a=0\}\), with the stated face density by integration by parts. For any real solution \(b\) put \(\mu_b^{\rm int}=(\Delta+k^2)|b|\) in \(W\). On regular zero patches this is \(2|\nabla b|\,dS\), and there is no additional interior term. For a nontrivial \(b\), the critical zeros are covered by countably many smooth curves and points. Indeed at a zero of order \(m\ge2\) there are two order-\((m-1)\) derivatives with independent gradients, by harmonicity of the initial polynomial, which cannot be a pure power of a real linear form. Use the implicit function theorem on each order stratum. On compact subboxes the positive measure is locally \(H^{-1}\), so it gives no mass to these curves, by the logarithmic \(H^1\) cutoffs of Proposition 253. The identically zero solution has zero measure.

One has
\[
 \int_{\bar W}|b|\,d\mu_a=\int_W |a|\,d\mu_b^{\rm int}
      =\int_W(k^2|a||b|-\nabla|a|\cdot\nabla|b|)\,dx .             \tag{461.3}
\]
For the first pairing approximate an ambient extension of \(|b|\) uniformly and in \(H^1\) near the closure by smooth functions. For the second test first with \((|a|-\epsilon)_+\) inside \(W\), using smooth approximations, then use monotone convergence and \(H^1\) convergence. This also proves finiteness at possibly irregular frontiers.

Define the candidate area for pairs with first entry in \(V_0\) by half of (461.3). This is symmetric when both entries belong to \(V_0\), scales by absolute scalars, and is invariant under \(b\mapsto b+ca\) by the support of \(\mu_a\) and zero frontier values. When both entries are in \(V_0\), symmetry also allows the other shear, proving transformation by the absolute determinant. In a two-plane not contained in \(V_0\), the intersection with \(V_0\) is exactly one line, so choosing the first entry from that line gives a well-defined area on the exterior product by scaling and shear. Set the area at zero to zero. These rules cover all bivectors since \(\dim V\le3\).

For any independent \(a,b\) use the local phase of \(a+ib\) modulo \(\pi\) off joint zeros. At phase \(\theta\), the zero equation is \(b_\theta=-a\sin\theta+b\cos\theta=0\), with complementary coordinate \(a_\theta=a\cos\theta+b\sin\theta\). The coarea formula evaluates the unnormalized integral in (461.1) as
\[
       \int_0^\pi\int_{\{b_\theta=0\}\cap W}
                         |a_\theta|\,|\nabla b_\theta|\,dS\,d\theta .
\]
Use the regular portions, with joint zeros contributing zero. For almost every \(\theta\) choose \(a_\theta+c b_\theta\in V_0\), possible unless \(b_\theta\in V_0\) and the two-plane is not in \(V_0\), an exceptional single angle. Thus the inner integral is exactly the defined area by (461.3), proving (461.1) and (461.2). Vanishing of (461.1) for independent solutions is impossible, since on any ball with \(a\ne0\) it would force \(b/a\) constant, then dependence by continuation.

Finally two nonzero bivectors in dimension at most three admit a common factor \(b\). For fixed \(b\in V_0\) the triangle inequality follows by integration against \(\mu_b\). If \(b\notin V_0\), put both other factors in \(V_0\) by adding multiples of \(b\), and use integration against \(\mu_b^{\rm int}\) instead. This proves the norm property.

This uses the absolute-value exit measure of native record 52-R1 and the phase coarea underlying 56-CP1. The real third solution may change sign or have a nonzero trace. The latter case cannot be reduced to a cyclic phase cover with zero frontier flux for both entries.

# Proposition 462. The positive stress of a real quotient and its complete convex potential

## statement

Use Proposition 461 with \(h\notin\operatorname{span}(u,v)\). On \(W\setminus\{h=0\}\) put \(Y=(u,v)/h\), and on the full value plane set
\[
 G=Y_*\!\left[h^2(\nabla Y_i\cdot\nabla Y_j)_{ij}\,dx\right],
 \quad H(z)={\cal A}((u-z_1h)\wedge(v-z_2 h)),\qquad
 {\cal J}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Then \(G\) is a locally finite positive semidefinite matrix measure and
\[
          D^2 H=2{\cal J}^tG{\cal J},\qquad \operatorname{div}G=0    \tag{462.1}
\]
as distributions, with rowwise divergence. The convex function \(H\) has positive minimum, is globally Lipschitz and grows linearly at infinity. In each real unit direction \(\eta\), let \(a=\eta\cdot(u,v)\) and \(b=({\cal J}\eta)\cdot(u,v)\). One has
\[
 \begin{split}
 H(r\eta)&=\tfrac12\int_{\bar W}|a-rh|\,d\mu_b,\\
 H^\infty(\eta):=\lim_{r\to+\infty}H(r\eta)/r
      &=\int_{\{h=0\}\cap W}|b||\nabla h|\,dS,\\
 D_+H(0;\eta)
      &=\tfrac12\int_{\partial W}|h|\,d\mu_b
          -\tfrac12\int_W h\,\operatorname{sgn}(a)\,d\mu_b .          \tag{462.2}
 \end{split}
\]
Use regular zero surfaces in these integrals. In particular the full width of the subgradient at zero in direction \(\eta\) is \(\int_{\partial W}|h|\,d\mu_b\). The two other sides of the width comparison are resolved separately by
\[
 H^\infty(\eta)-D_+H(0;\eta)
           =\int_{W\cap\{a h>0\}} |h|\,d\mu_b.                       \tag{462.3}
\]

## proof

The bivector defining \(H\) is an affine function of \(z\), with independent constant and two linear coefficients, so all the norm assertions follow from Proposition 461 and finite-dimensional norm equivalence. The first identity of (462.2) uses the fixed factor \(b\). Its interior measure gives no mass to \(a=0\), since \(U\ne0\) in \(W\). Its boundary part sits at \(a=0\). Take limits and one-sided derivatives using finiteness, then use (461.2) on \(b\wedge h\). This proves the remaining identities. The width assertion follows by adding the two opposite directional derivatives.

On bounded \(Y\)-sets, \(h\nabla Y_i=\nabla U_i-Y_i\nabla h\) is bounded, proving local finiteness. Compute in coordinates \(z=t\eta+s{\cal J}\eta\). For fixed \(s\ne0\) write \(b_s=b-sh\). In \((a-th)\wedge b_s\) replace the first factor by \(a-(t/s)b\), which has zero frontier values. At the zeros of \(b_s\) it agrees with \(a-th\). Thus
\[
            H(t\eta+s{\cal J}\eta)=
               \int_{\{b_s=0\}\cap W}|a-th|\,|\nabla b_s|\,dS .
\]
Its distributional second derivative in \(t\) replaces the absolute value by \(2|h|\delta_{a/h}(t)\) where \(h\ne0\), and by zero where \(h=0\). This follows by testing against a compactly supported smooth function of \(t\) and applying Fubini, since the absolute-value integral is locally bounded. Integrate in \(s\), ignoring the single slice \(s=0\) of a locally Lipschitz function when taking derivatives in \(t\). On \(h\ne0\) the condition is \(s=b/h\) and on that surface \(|\nabla b_s|=|h||\nabla(b/h)|\). Coarea in \(s\) now gives for each test \(\psi\)
\[
 \langle\partial_{\eta\eta} H,\psi\rangle
        =2\int_{W\setminus\{h=0\}} h^2|\nabla(b/h)|^2\psi(Y)\,dx .
\]
This proves the matrix identity for all directions. Commutation of distributional derivatives gives the stated divergence.

The signed compact potential of local reference 1966 uses a nonvanishing complex denominator and a current correction. The real denominator here may have an entire nodal surface. In particular its behavior there supplies the recession function and cannot be dropped as a volume-null set. The cofactor formula above was computed directly, without assuming absolute continuity or finite total mass of \(G\).
