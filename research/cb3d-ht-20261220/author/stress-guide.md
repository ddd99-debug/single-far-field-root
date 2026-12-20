# Corner countertests and the accuracy needed to identify an incoming wave

**Status.** Internal reader's checks on guide.md, with an additional author argument in §§4–5 below. This is not a verification receipt. The original question concerns bounded three-dimensional sound-soft obstacles with connected material, full smooth connected boundary and connected own exterior, one fixed unit plane, true outgoing scattering and full complex far fields. No example below is a counterexample to that question.

I found no mathematical counterexample to (41)–(43), or to using their finite-order consequences in the threshold case, with the parameters taken in the stated order. The two most important uniformity requirements are that the grating parameters be fixed **before** passing down the long guide, and that there be a genuine fixed one-sided own-fluid chart near the chosen corner. Section 4 weakens the accuracy required of the geometric approximations. Section 5 shows a limitation of relying solely on local energy and a polynomial outgoing source bound.

## 1. Independent coefficient test of the straight corner

In place of the angular particular-solution recursion, divide the transverse Taylor series by the normalized radial factor of the leading mode,
\[
   B_m(r)=\sum_{j\ge0}\frac{(-\mu r^2/4)^j m!}{j!(m+j)!}.
\]
This is a formal finite calculation. Indeed \((\Delta+\mu)\big(r^n B_n(r)\sin nt\big)=0\), and likewise for the cosine. At every successive degree one may remove its homogeneous harmonic polynomial by these normalized solutions. Thus for a first order \(m\) and through the next four degrees the two trace equations after division by \(r^m B_m\) read
\[
 \sum_{j=0}^4 r^j
  (C_j\cos((m+j)t)+S_j\sin((m+j)t))
  \left(1+\frac{\mu j r^2}{4(m+1)(m+j+1)}\right)=O(r^5).
\]
The ratio is identically one when \(j=0\); for \(j\ge1\) the omitted ratio correction starts at order four. Take \(C_0=0,S_0=1\). At the second endpoint divide the equation by \((-1)^{m/2}\). To reproduce the expansion, rotate the pair \(C_j,S_j\) at side \(h=0,1\) into \(a=C_j\cos(jh\pi/2)+S_j\sin(jh\pi/2)\), \(b'=-C_j\sin(jh\pi/2)+S_j\cos(jh\pi/2)\). With \(n=m+j\) and angular shift \(xr+yr^2+zr^3+wr^4\), the five coefficients before the ratio factor are
\[
 \left(
 a,\ nxb',\
 nyb'-n^2x^2a/2,\
 nzb'-n^2xya-n^3x^3b'/6,\
 nwb'-n^2(xz+y^2/2)a-n^3x^2yb'/2+n^4x^4a/24
 \right).
\]
At each odd shift \(j\) solve for the cosine from side 0 and sine from side 1 with the sign \((-1)^{(j-1)/2}\). At order two the sum of the required endpoint remainders is \(-m(c_0+c_1)\); leave \(S_2\) free after solving for \(C_2\). With the shifts \((b,c,d,e),(B,-c,D,E)\) the order-four difference gives
\[
 m\left[\frac{\mu(2bB+c)}{(m+1)(m+3)}
       +\frac{bB(b^2+B^2)}{3}-2(Bd+Db)+E-e\right].
\]
In particular an arbitrary \(S_2\) cannot repair a failed relation. I also tested this different expansion on 1,000 exact rational substitutions with positive even \(m\), varied signed angular data and arbitrary \(S_2\), as an algebra countertest only. The all-parameter symbolic check in straight-jet.py is a separate route.

For the actual graph, \(W_{XXZ}=-W_{ZZZ}\) at the vertex since \(W_Z=0\). Thus the diagonal cubic is \(-W_{ZZZ}/3\) with zero first vertical derivative there. The fourth-degree coefficient on the same diagonal is \(W_{XXZZ}/6\), as \(W_{XXXX}+2W_{XXZZ}+W_{ZZZZ}=0\) there. For the upper branch, \(Z-Z_*-X=\sqrt2 r\sin(t-\pi/2)\) gives \(B=P/\sqrt8,\ c_1=(-P^2+Q)/4\). The lower branch has \(b=B,\ c_0=-c_1\). Direct differentiation gives
\[
 W_{XXZZ}=Aq^2\delta^2 e^{-\delta Z_*}
                 +4q^2 b_{\rm ev}^2\delta e^{-b_{\rm ev} Z_*},
 \qquad b_{\rm ev}=\sqrt{3+4\delta^2}.
\]
This accounts for the sign and size of \(K\) in (41). At \(\delta=0\) this input degenerates. The use of the square is to bound vanishing orders, not to invert (41) there.

## 2. Testing the lower mass bound (43)

* The limiting square is obtained from \(\sin Z-\cos X\) between the marked end lines. A compact subset exterior to its closure cannot acquire positive cell mass: away from the two horizontal and two vertical endpoints the limiting sign is strict in the fixed bounding rectangle, and the possible limiting endpoint zeros belong to the closed square. Compact interior inclusion follows from strict positivity. Uniform estimates on the turning charts are needed only near the selected left vertex, where the divided analytic equation is nonsingular on the two lines. No uniform estimate on the high curvatures near the other two rounded vertices is used.
* Under zero extension into a common larger box, normalization and the common bound \(\mu\le\alpha^{-2}\) give compactness in \(L^2\). The limiting energy equals the limit of the energies by the interior eigen-equation and the Lipschitz zero-extension characterization on the square. This proves the strong gradient convergence too, including for sequences of complex combinations inside a single eigenspace. Combining eigenfunctions at **different** section eigenvalues and asserting the same frequency control would be unjustified. The longitudinal projection in §3 avoids that issue.
* At the square vertex the coefficients of \(s^{2h+1}t'\) are a Vandermonde system up to nonzero column and row factors. The pairs with different \(j\) have different \(j^2\), since \(l>0\) is fixed by \(j^2+l^2\) and \(j\). The count \(p\le\sqrt{2\mu}\) is sufficient: \(4(2\mu_m)<m^2\) is \(7m^2-32m-24>0\), true from \(m=6\) on. The missing \(m=4\) case would require \(2\mu=14/3\), impossible. A limiting eigenfunction at \(\mu_m\), \(m\ge4\), therefore has order at most \(m-1\), strictly below \(m-1/2\).
* For the quadrant straightening, near the first side the uncut deviation from the identity is \(O(s^2+st')\), its first derivatives \(O(s+t')\). On the support of the angular cutoff, \(r\asymp s\). Derivatives of the cutoff cost \(O(s^{-1})\) and \(O(s^{-2})\), leaving bounded second derivatives in the product. The other sector is disjoint and obeys the same estimates. The map is uniformly \(C^{1,1}\) on the closed small quadrant and has identity derivative at the vertex. Orthogonality of the side derivatives makes each normal-tangential metric entry vanish on that side, precisely the condition needed for its odd coefficient extension to be Lipschitz. The added lift direction is orthogonal and unchanged. Odd reflection of the **solution** is justified weakly by summing signed tests. It does not presume classical traces of second derivatives on the sides.
* The reflected coefficient matrices have a common Lipschitz bound, uniform ellipticity and value identity at the center. The strong \(H^1\) convergence under the changing maps follows by bounded pullback in \(H^1\), smooth approximation of the fixed limit and \(C^1\) convergence of the maps. Thus both \(D_f(r_*)\) and \(H_f(r_*)\) converge at a fixed small radius, the latter by the trace estimate. If a positive-radius height were zero, testing the divergence equation inside that sphere would give zero energy there, whence the original inner eigenfunction would vanish by continuation. In the square limit the lifted harmonic order is the same as the planar order since the additional exponential has nonzero constant term. The order gap permits a fixed radius with \(e^{Cr_*}N(r_*)<T\). For \(r<r_*\), integrating \((\log H)'=(2+2N)/r+O(1)\) **backwards** gives \(H(r)\gtrsim r^{2+2T}\). Integrating in radius and projecting the lifted ball of radius \(c r\) into the planar ball of radius \(r\) gives \(r^{3+2T}\lesssim r\|f\|_{L^2(D_0\cap B_r)}^2\); the extra dimension costs exactly one power for squared mass. This verifies the direction and exponent in (43). All these uniform estimates can be selected by contradiction with \(\delta\downarrow0\), with \(m\) fixed after subselection on the exceptional list.

## 3. Finite derivatives, possible cancellation and threshold

The local lower-wall hypothesis must give a fixed graph neighborhood free of other own wall sheets above the graph on a fixed smaller box. Mere closeness of one selected immersed patch with a second sheet approaching it would not provide the Dirichlet replacement used in the manuscript. The stated fixed own wall chart with fluid above has the required interpretation. To avoid ambiguity this clearance can be stated explicitly.

On that chart use the squared cutoff times the physical field in the zero-trace equation. The local \(H^1\) bound follows from the polynomial local mass without any curvature factor. A vertical graph correction has metric and Jacobian deviations of the required small size in \(L^\infty\), hence gives a small \(H^{-1}\) residual. The fixed half-box can be chosen so that \(\|u\|_2^2\le\tfrac12\|\nabla u\|_2^2\) for its zero-trace space. Thus correcting on this box costs a bounded factor, and local regularity of the corrected field uses just the fixed reference boundary. Comparing the two pullbacks in \(L^2\) is legitimate even if their pointwise paths cross the own wall: the zero extension belongs to \(H^1\), and for maps \(T_0,T_1\) whose deviations have small Lipschitz norm on the local sector one obtains
\[
 \|U\circ T_1-U\circ T_0\|_2
       \le C\|T_1-T_0\|_\infty\|\nabla U\|_{L^2(\text{larger chart})}.
\]
Prove this first by integration along the interpolating segments for smooth \(U\), then use density. Every interpolant is injective and has inverse Jacobian bounded by a common constant because the Lipschitz norm of its deviation is less than \(1/2\). A fixed smaller sector is quasiconvex, giving this Lipschitz bound even when only the \(W^{1,\infty}\) norm is supplied. It would be unsafe to estimate high derivatives by direct repeated composition with either moving map.

At threshold \(\lambda=1\), \(K=y_+\) and \(K'=\mathbf1_{y>0}\), \(K''=\delta_0\) give an \(O((1+L)^2)\) loss at most for the \(H^1\) particular solution with \(L^2+\partial_yL^2\) forcing. Project this block out before applying closed-mode contraction; the next section gap is positive for fixed \(D\). The two endpoint functions \(1,y\) and all distinct nonzero-frequency exponentials have positive definite Gram matrix with a smooth positive subinterval weight. One may isolate the vector in each eigenspace with a fixed dual test, combining every coincident-frequency contribution **before** applying (43). No near-zero uniformity in varying longitudinal frequencies is available. The threshold transverse eigenvalue \(\alpha^{-2}>1\) cannot be the ground value \(\mu_2\); if on the higher exceptional list it uses the stronger bound in (43).

For a target absolute error \(e\) in the fixed-sector \(L^2\) comparison the boundary trace error is \(O(L^C e^{1/2})\), by the multiplicative trace inequality and polynomial \(H^1\) bounds. The PDE error tested in \(H^2_0\) costs \(O(e)\). A normalized order-\(n\) polynomial moment test in an interior planar ball of scale \(t\) has \(H^2\) norm \(O(t^{-n-3})\), and an arc moment test has \(L^2\) norm \(O(t^{-n-1/2})\). The remaining Taylor errors are \(O(L^C t)\) at worst. Taking \(t=e^\theta\), with \(0<\theta<1/(4(n+4))\) and here \(e^\theta\) denoting a power of the small error, gives a positive power of \(e\) times a polynomial in \(L\). Apply this to the PDE through degree \(M+2\) and both traces through degree \(M+4\). The linear map on the jet of degree \(M+4\) is fixed once \(\delta,\beta,\mu\) are fixed. A nonzero first degree \(j<M\) in its kernel necessarily survives the equations through \(j+4\). It must be even and satisfy (42). Hence every order below \(n=M\) off the list, or below \(n=m\) at \(\mu_m\), is bounded by a fixed constant times the jet error, by finite-dimensional linear algebra. This is a distance-to-kernel estimate. It does not require an inverse on the free higher coefficients. The possible poor conditioning as \(\delta\downarrow0\) is why one must hold \(\delta\) fixed during the large-\(L\) argument.

If the resulting small comparison and jet error is \(\varepsilon\), (43) gives
\[
   \|f\|_2\lesssim \varepsilon r^{-(n+1/2)} +L^C r^{1/2}.
\]
Taking \(r=\varepsilon^{1/(2n+2)}\) leaves a positive power of \(\varepsilon\) in both terms. Thus polynomial losses and **fixed positive powers of the input error** suffice at every finite stage. For the pure plane the resulting two phase coefficients use \(i/2\) for the downward sine term, giving \(p_0-ia/2\) and \(-ib_-/2\). The sign of the surviving longitudinal current in (40) is positive. For the two-leg example both straight portions use the same increasing \(y\) coordinate; no tangent orientation of the closed curve is inserted into the gradient of the separating test on the pair of cuts. A single circulating flux would instead give opposite signs on those cuts. The exact unperturbed strip volumes mentioned there become estimates up to the tiny geometric change if the central sections themselves are perturbed.

## 4. Weaker geometric accuracy by continuation in the vertical coordinate

The following is an additional author argument, distinct from checking the submitted proof. Under the other fixed hypotheses of guide.md, replace the \(W^{1,\infty}\) errors of the guide and the local own wall chart by an upper bound \(\kappa_L\) satisfying
\[
   \frac{\log(1/\kappa_L)}{(\log L)^2}\longrightarrow+\infty.                \tag{S1}
\]
Allow zero errors as well. Then (39) and (40) persist. For their leading-order consequences and the exclusion of a separating strip or of the two same-sign legs, it is enough to have \(\kappa_L\le\exp[-A(\log L)^2]\) for a fixed sufficiently large \(A\) depending on the fixed data, polynomial bounds and desired precision. This last fixed-\(A\) claim gives a prescribed finite inverse power of the coefficient error, not every inverse power simultaneously.

Indeed the estimates in §§1–3 and the open/closed decomposition of channel.md, detailed also in stress-channel.md, use only polynomial losses, fixed positive powers of the input error and an intrinsic closed-mode remainder \(O(e^{-cL})\). This replaces every occurrence of an exponentially small error up to the local two-wave approximation by a bound of the form
\[
            C L^{C'}(\kappa_L+e^{-cL})^\theta,\qquad \theta>0.              \tag{S2}
\]
All constants here may depend on fixed \(\delta,\beta,D\). Let
\[
     V=U_A-(a e^{i\beta y}+b_-e^{-i\beta y})W(\alpha x,\alpha z).
\]
The coefficients are polynomially bounded. In the fixed physical ball in the passage the error \(V\) has the form (S2), by composing in \(L^2\) first and then using the homogeneous equation there. The original fixed chain of three-ball estimates only up to a fixed height above the support preserves the form (S2): each step takes a square root times at most a polynomial, and the number of steps is fixed. Hence for fixed \(x=x_0\), and each of two fixed \(y=y_j\) with \(\sin(\beta(y_2-y_1))\ne0\), one has
\[
        \sup_{1\le t\le2}|V(x_0,y_j,H+1+t)|\le \exp(-B_L).
\]
Under (S1), \(B_L/(\log L)^2\to\infty\). For fixed large \(A\) one can take \(B_L\ge c_1 A(\log L)^2\) eventually, with \(c_1>0\) independent of \(A\). The passage and the clear upper half-space provide the fixed chains; the \(y_j\) can be chosen close to zero.

For these \(x_0,y_j\) write \(F(\zeta)=V(x_0,y_j,H+1+\zeta)\). This function is holomorphic on \(\Re\zeta>0\) and
\[
                   |F(\zeta)|\le C L^M e^{|\Im\zeta|}.                    \tag{S3}
\]
For the scattered field use the horizontal Fourier formula of channel.md §2 with the source on \(Y_z\le H\). The part \(|\xi|<1\) has modulus bounded by \(e^{|\Im\zeta|}\) times the kernel weight \(1/(2\sqrt{1-|\xi|^2})\) and the polynomial source variation. The evanescent part is bounded by the integrable weight \(e^{-\sqrt{|\xi|^2-1}}/(2\sqrt{|\xi|^2-1})\) times that variation. These majorants on compact subsets also justify the holomorphic assertion. In \(\Im\zeta\ge0\) the whole outgoing term has polynomial bound without the exponential factor. The explicit grating evanescent terms are bounded there and throughout the half-plane, whereas the two plane terms have at most \(e^{\alpha|\Im\zeta|}\) growth. The horizontal formula here controls actual outgoing data. Merely assuming smoothness of \(V\) on a real horizontal strip would not prove (S3).

For \(T\gg1\) put \(R=KT\), \(K\) a large fixed number, and use the right half-disk \(|\zeta|<R\) cut along the slit \([1,2]\). A barrier is
\[
   b(\zeta)=\int_1^2\log\left|\frac{\zeta+s}{\zeta-s}\right|ds,\qquad
   b_R(\zeta)=b(\zeta)-C_0\,\Re\zeta/R^2 .
\]
It is harmonic off the slit and zero on the imaginary diameter. The slit values are bounded above by a fixed \(C_2\) by integrability of the logarithm. For \(|\zeta|\ge4,\ \Re\zeta>0\), the identity
\[
 \log\left|\frac{\zeta+s}{\zeta-s}\right|
              =\tfrac12\log\!\left(1+\frac{4s\,\Re\zeta}{|\zeta-s|^2}\right)
\]
bounds \(b\) above and below by positive constant multiples of \(\Re\zeta/|\zeta|^2\). Take \(C_0\) sufficiently large that \(b_R\le0\) on the semicircle, then \(K\) sufficiently large that \(b_R(T+iT)\ge c_2/T\). Apply the maximum principle to \(\log|F|+B_L b_R/C_2\) in the slit domain, using (S3) on its outer boundary and the small real values on its slit. All boundary upper limits have the required bounds, including at the slit endpoints. This gives
\[
              \log|F(T+iT)|\le C_3+M\log L+KT-c_3 B_L/T .                 \tag{S4}
\]

For any desired \(N\) choose \(T=C_N\log L\) with \(\alpha C_N>M+N+2\), enlarging \(M\) first for all the polynomial terms. Then (S4) gives \(|F(T+iT)|\le1\) eventually under (S1), or for fixed \(A\) sufficiently large after choosing \(C_N\). At that point the modulus of the downward plane \(e^{-i\alpha z}\) is \(e^{\alpha T}\), while all outgoing and all grating terms other than the downward planes are bounded by \(C L^M\). Divide by the downward plane to find
\[
     \left|(p_0-ia/2)e^{i\beta y_j}-(ib_-/2)e^{-i\beta y_j}\right|
                       \le C L^{-N},\qquad j=1,2 .
\]
The fixed determinant is nonzero. This proves the claimed coefficient estimate. The \(H^1\) norm on the middle strip costs at most an additional factor of order \(\sqrt L\) for the two explicit waves. Averaging their current on fixed compact cuts costs no growing factor, and the other errors retain (S2). This proves the stated versions of (39)–(40).

The same proof also relaxes the approximation in §2 of channel.md for the fixed differential and reflected obstructions. In the first case the Fourier multiplier from the fixed derivatives is polynomial and the evanescent margin is one. In the reflected case evaluate at a bounded horizontal position \(y=y_*+s\) where \(\sin(d_y s)\ne0\); the reflected layer is still supported below \(H\). These fields have a downward component bounded away from zero, so fixed sufficiently large \(A\) already gives a contradiction. The argument does not relax the supporting-plane or clear-passage assumptions.

## 5. Countertest against inference from a small local plane-wave energy alone

Here is a limitation on replacing (S1) by arbitrary algebraic accuracy using only a polynomial bound for a compact outgoing layer and propagation from local measurements. This is explicitly a source construction, **not** a physical obstacle construction.

Fix \(0<\beta<1,\ \alpha=\sqrt{1-\beta^2}\). For large \(L\) there is a smooth compact planar density \(q_L\) on \(z=0\), supported in a disk of radius \(4L\), with
\[
    \|q_L\|_1+\|q_L\|_\infty\le C L^M .
\]
With \(S\) denoting the outgoing three-dimensional unit-frequency layer and fixed \(r>0\) sufficiently small, one has
\[
 \sup_{\substack{|x|\le r,\ |z-1|\le r\\ |y|\le L}}
        |e^{i\beta y-i\alpha z}-S q_L(x,y,z)|
                  \le C\exp[-c(\log L)^2].                                  \tag{S5}
\]
On a slightly smaller cylinder the same holds for every fixed derivative by the homogeneous equation. In particular even the integrated local energy on the long cylinder is smaller than any fixed inverse power. At each \(L\) the layer is genuinely outgoing from a bounded support. The coefficient of the incident plane is still one at infinity. The bound (S5) does not control the quotient in (S1) by an arbitrarily large constant for a fixed source budget.

### 5.1. An evanescent spectrum approximating the downward plane

Write \(w=(z-1)/(z+1)\) and expand
\[
         (1+z)e^{(1-i\alpha)z}=\sum_{j\ge0} c_j w^j,
         \qquad z=(1+w)/(1-w).
\]
Cauchy's inequality at \(|w|=1-(j+1)^{-1/2}\) for large \(j\) gives \(|c_j|\le C e^{C\sqrt j}\). Let
\[
  a_N(t)=e^{-t}\sum_{j=0}^N c_j L_j(2t),\qquad
  L_j(s)=\sum_{l=0}^j {j\choose l}(-s)^l/l!\quad(t\ge0).
\]
By the finite binomial integral,
\[
   \int_0^\infty a_N(t)e^{-(1+t)z}\,dt
                      =\frac{e^{-z}}{1+z}\sum_{j=0}^N c_j w^j .
\]
On the complex disk \(|z-1|\le1/2\), where \(|w|\le1/3\), the error from \(e^{-i\alpha z}\) is \(O(e^{-cN})\). For each fixed nonnegative integer \(p\),
\[
              \int_0^\infty(1+t)^p |a_N(t)|\,dt
                                \le C_p e^{C_p\sqrt N}.                     \tag{S6}
\]
For a direct verification, \(\int_0^\infty e^{-s}L_j(s)L_l(s)\,ds=\delta_{jl}\) follows from Rodrigues' identity \(e^{-s}L_j(s)=(d/ds)^j(e^{-s}s^j)/j!\) by parts. The recurrence \(sL_j=(2j+1)L_j-(j+1)L_{j+1}-jL_{j-1}\) follows from the coefficients, omitting the last term at zero. Applying it \(p+1\) times gives a polynomial bound in \(j\) for the weighted \(L^2\) norm with weight \((1+s)^{2p+2}e^{-s}\). Apply Cauchy–Schwarz with \((1+t)^{-1}\) and sum the coefficients to obtain (S6).

Consider
\[
 U_N(x,y,z)=e^{i\beta y}\int_0^\infty a_N(t)e^{-(1+t)z}
                   \cos(\sqrt{\alpha^2+(1+t)^2}\,x)\,dt,\qquad z>0 .
\]
It is a unit-frequency Helmholtz solution, even in \(x\), and its transverse part satisfies \((\partial_x^2+\partial_z^2+\alpha^2)u=0\). To see the approximation on an open tube, set \(g_N(z)=e^{-i\beta y}U_N(0,y,z)-e^{-i\alpha z}\). At \(x=0\) the \(2j\)-th \(x\)-derivative of the transverse error is \((-1)^j(\partial_z^2+\alpha^2)^j g_N\). For \(|z-1|\le1/8\) Cauchy's estimate bounds its absolute value divided by \((2j)!\) by
\[
                 C e^{-cN}(\alpha^2+16)^j .
\]
The Taylor series represents the transverse error for sufficiently small fixed \(|x|\): the integral is holomorphic in \(x\) for \(|\Im x|<\Re z\) by exponential decay. Thus \(U_N\) differs from the incident plane by \(O(e^{-cN})\) throughout the stated tube for small fixed \(r\), uniformly in \(y\).

### 5.2. Truncation to a compact outgoing source

Set \(X'=(x,y)\), \(R=4L\), and
\[
       \xi_\pm(t)=(\pm\sqrt{\alpha^2+(1+t)^2},\beta).
\]
Then \(|\xi_\pm|^2=1+(1+t)^2\ge2\). Take a smooth cutoff \(\chi\) equal to one on \(|X'|\le1/2\) and supported in \(|X'|\le1\), with \(|\widehat\chi(\eta)|\le C e^{-c\sqrt{|\eta|}}\). For example convolve the indicator of the radius \(3/4\) disk with the normalized bump \(\exp[-1/(1-16|X'|^2)]\) on the radius \(1/4\) disk, extended by zero. Writing \(b=1-16|X'|^2>0\), its complex extension near an interior point on a polydisk of radius \(c_0 b\) has modulus at most \(C e^{-c_1/b}\), by taking \(c_0\) small. Cauchy's estimate then bounds derivatives of order \(j\) by \(C^{j+1}(j!)^2\). Integrating by parts in a largest frequency coordinate with \(j\) a small multiple of \(\sqrt{|\eta|}\) gives the claimed decay.

Define the actual compact density
\[
 q_L(X')=\chi(X'/R)
      \int_0^\infty (1+t)a_N(t)
              \left(e^{i\xi_+(t)\cdot X'}+e^{i\xi_-(t)\cdot X'}\right)\,dt,
       \qquad N=\lfloor(\log L)^2\rfloor.
\]
It is smooth by (S6) and has the asserted polynomial bounds by \(R^2 e^{C\sqrt N}\le C L^M\). The layer also has polynomial local \(L^2\) norm on any polynomial-sized ball, since the integral of \(|X-Y|^{-1}\) over the support disk is \(O(R)\) uniformly in \(X\).

For \(1/2\le z\le3/2\) the outgoing horizontal multiplier is \(m_z(\xi)=i e^{i\omega(\xi)z}/(2\omega(\xi))\), with the square root as in channel.md. In particular
\[
             m_z(\xi_\pm(t))=\frac{e^{-(1+t)z}}{2(1+t)} .
\]
A unit oscillatory sheet at \(\xi\), truncated by \(\chi(X'/R)\), has layer potential
\[
 \frac{e^{i\xi\cdot X'}}{(2\pi)^2}
  \int \widehat\chi(\eta)e^{i\eta\cdot X'/R}
                              m_z(\xi+\eta/R)\,d\eta .
\]
Uniformly for \(|\xi|\ge\sqrt2,\ |X'|\le R/3\), this differs from \(e^{i\xi\cdot X'}m_z(\xi)\) by \(O(e^{-c\sqrt R})\). Here is the error argument. In a fixed complex neighborhood of every such \(\xi\) the multiplier is analytic and uniformly bounded: the square root of \(\xi\cdot\xi-1\) has positive real part bounded below there and the evanescent exponential is decaying. Its Taylor polynomial of order \(n-1\) contributes exactly the constant term after integration over all \(\eta\), since \(\chi\) is identically one near \(X'/R\) and its positive-order derivatives vanish there. For \(|\eta|\le c_0 R\) the Taylor remainder is at most \(C(C_1|\eta|/R)^n\). Integrating costs at most \(C(C_2 n^2/R)^n\), using polar coordinates and the exponential Fourier bound. Choose \(n=\lfloor c_3\sqrt R\rfloor\) with \(c_3\) small. For \(|\eta|>c_0 R\) allocate half the Fourier decay to a factor \(e^{-c_4\sqrt R}\). The remaining half integrates each Taylor term of order \(j<n\) with a bound \(C(C_5 j^2/R)^j\) for \(j\ge1\), and a fixed constant at order zero. Decrease \(c_3\) again to bound the sum. For the actual multiplier on this tail use
\[
          \int |m_z(\xi+\eta/R)|\,d\eta
              = R^2\|m_z\|_1\le C R^2;
\]
the unit circle singularity is integrable and the large-frequency tail decays. This proves the asserted uniform truncation error. Integrate it against \((1+t)a_N(t)\) by (S6). On the tube in (S5) one has \(|X'|\le R/3\) for large \(L\), so the error from \(U_N\) remains \(O(e^{-c'\sqrt L})\), proving (S5).

The example deliberately leaves out the wall-equation requirement. In particular there is no demonstration that \(q_L\) is the true pressure of any legal obstacle, that the total vanishes on any complete wall, or that there is a second wall or a channel eigenfunction. It shows why controlling only a compact outgoing layer, its polynomial variation and a very small local plane energy cannot in general upgrade a fixed power of the accuracy to incoming coefficient identification. A stronger physical argument would need to use additional information such as the complete Dirichlet wall or a constraint on the angular content of its source.

### Reproduction of the auxiliary rational substitutions of §1

This standalone standard-library countertest is finite and does not replace the formal identity. The two printed-value comparisons are implemented as assertions.

```python
from fractions import Fraction as F
from random import Random
rg=Random(889)
for test in range(1000):
 m=F(2*rg.randint(1,100))
 mu,b,B,c,d,D,e,E,cs=[F(rg.randint(-20,20),rg.randint(1,10)) for _ in range(9)]
 C=[F(0)];S=[F(1)]
 for j in range(1,5):
  H=[]
  for side,vs in enumerate(((b,c,d,e),(B,-c,D,E))):
   r=0
   for i in range(j):
    n=m+i
    co=[1,0,-1,0][i*side]
    si=[0,1,0,-1][i*side]
    c0=C[i]*co+S[i]*si
    s0=-C[i]*si+S[i]*co
    x,y,z,w=vs
    a=[c0,n*x*s0,n*y*s0-n**2*x**2*c0/2,n*z*s0-n**2*x*y*c0-n**3*x**3*s0/6,n*w*s0-n**2*(x*z+y**2/2)*c0-n**3*x*x*y*s0/2+n**4*x**4*c0/24]
    r-=a[j-i]
    if j-i>=2:r-=a[j-i-2]*mu*i/(4*(m+1)*(n+1))
   H.append(r)
  C.append(H[0]); S.append((-1)**(j//2)*H[1] if j%2 else cs)
  if j==2: assert H[0]+H[1]==0
  if j==4:
   assert H[0]-H[1]==m*((2*b*B+c)*mu/(m+1)/(m+3)+b*B*(b*b+B*B)/3-2*(B*d+D*b)+E-e)
print('1000 exact rational confirmations of Bessel-divided recurrence')
```

The local run returned `1000 exact rational confirmations of Bessel-divided recurrence`.
