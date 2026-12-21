# Actual descent with every reentrant jet exact and the leading trace escaping all fixed tests

## RX1. Statement

Use one frozen experiment of RA1–RA2 from [flow-actual-v2.md](flow-actual-v2.md), with the revised low-row proof [flow-integer-v2.md](flow-integer-v2.md). Choose the two simple direction critical points at the reflection axes as in the U2 transfer in FA2. Keep the four-power impedance with a fixed positive coefficient and $H\ge\mathrm{Id}/2$ throughout. The sole physical incident wave is $e^{iz}$ at $k=1$. We use the four losses of AF1 and one more trace from the auxiliary intersection,
$$
 X_1=\Phi,\quad X_2=\Psi,\quad X_3=\|\gamma_\Sigma U_A\|_2^2,\quad
 X_4=\|F_A-F_{MA}\|_2^2,\qquad X_5=\|\gamma_\Sigma Y\|_2^2 .
$$
Here $\Psi=\min_D\|ND-g\|_2^2$ for the real conormal pair of the **complete** doublet and any real two-by-two matrix $D$, with $g$ the true pair on the fixed face. To distinguish the two Robin solves from the real chamber doublet $v_i$ of RA, write $z_i^R$ for the Robin solutions, $f_i=\gamma_\Sigma z_i^R$, and $V_{ij}=\int_\Sigma g_i f_j$.

**Theorem RX.** For any $k_0\ge2$, $0<\epsilon<1/2$ and positive integer $P_0$ there are arbitrarily long finite strings of successive exact halvings of $\Phi$ along true $C^1$ paths of finite legal smooth rooms with the following properties.

* On the entire path, including endpoints, every conclusion on geometry, spectrum and **exact** jet identities of (RA.1) holds. In particular the actual $Y$ for the intersection has exactly the same jets as the actual $Z$ on the common exterior at the whole circular rim, with both phases and all free coefficients. Buried motions only are used, including the spectral retuning. They are flat at the rim. The optional CU selection can be kept.
* In the same graph charts throughout one path, for a time parameter $l$ increasing in the descending direction, one has for $r\le k_0$
$$
           -\frac{d\Phi}{dl}\ \ge\
                    \Phi^{1/2+\epsilon}\|\partial_l I\|_{C^r}.     \tag{RX.1}
$$
In particular (9) of the question holds over the entire finite string with $m_{n,r}=\Phi_{n+1}^{1/2+\epsilon}$ and the total length from any level $\Phi$ to the last bounded by $\Phi^{1/2-\epsilon}/(1/2-\epsilon)$. The lengths can be arbitrarily small compared with the safe radii. These strings start at **shrinking positive levels**, and the member depends on their length.
* More precisely let $\eta\downarrow0$ denote a radial scale used in the construction. With fixed large $B$ and $t$ **decreasing** from $\eta^B$ to $\eta^{11B/10}$, there are $\kappa_j>0$ independent of the member such that
$$
 \begin{split}
 X_j(t)&=(\kappa_j+o(1))t^2\eta^{d_j},&
 \partial_t X_j(t)&=(2\kappa_j+o(1))t\eta^{d_j},\\
 &(d_1,d_2,d_3,d_5)=(3,1,3,3),&&\kappa_3=\kappa_1/4,\\
 0&< \|F_A-F_{MA}\|_{L^2(\mathbb S^2)}
          \le \|F_A-F_{MA}\|_{C^{k_0}(\mathbb S^2)}\,C
                                    \le C' t\,\eta^{P_0}.
 \end{split}                                                        \tag{RX.2}
$$
The far-field upper bound after $t$ differentiation is $C'\eta^{P_0}$. We make no monotonicity assertion for $X_4$. The little-oh estimates are uniform on the path. The Robin traces divided by $\sqrt\Phi$ converge weakly to zero in $L^2(\Sigma)$, uniformly against every fixed finite list of tests. The same holds for the two physical traces in $X_3,X_5$ divided by their respective norms. Moreover
$$
      \Re V=c t^2\eta^2 M_0+o(t^2\eta^2),\qquad
       -\Im V=c' t^2\eta^3 M_0+o(t^2\eta^3),                \tag{RX.3}
$$
with $c,c'>0$ and a fixed positive definite real matrix $M_0$ computed below. In particular $\|V\|/\sqrt\Phi\to0$ despite the full derivative estimate (RX.1).

This is an actual family with finite control of the costs. It gives more information on escape of the observation signal than the absence of positive stationary points. There is no passage here from finite strings to a single starting room supporting infinitely many halvings. We give the proof, including the true elliptic responses which survive the rim and far-field cancellations.

## RX2. A radial velocity invisible to finitely many entire angular rows

Start on the initial rooms of RA2, before any exact reentrant restoration. We keep the small parameter $a$ and mass scale $\delta$ there. Given fixed $m>0$, angular observation order $k_0$, and fixed large $P$, we can choose a nonzero real profile $L\in C_c^\infty(1,2)$ and use
$$
                   h_\eta(r,\sigma)=L(r/\eta),\qquad
                     \eta=a^D,\quad D>2
$$
for sufficiently large fixed $D$. This changes the buried graph $u=B(v,\sigma)$ at $r=-v$, with the actual retuning $\lambda$ of RA4 and the reflected motion. A prime here means the derivative at zero in this retuned direction. The profile can be chosen so that
$$
 \begin{split}
        |\lambda'|&\le C\delta^2\eta^P,\\
    \sum_{\mu\in\mathcal S_m}\|a_\mu'(Y)\|_2&\le C\eta^P,\\
         \|F_A'\|_{C^{k_0}(\mathbb S^2)}&\le C\eta^P .             \tag{RX.4}
 \end{split}
$$
We also require
$$
       \int_1^2 L(x)x^{\pm j\pi/\beta}\,dx=0\quad
       \left(\beta=\pi/2,\pi,3\pi/2,\quad 1\le j\le30\right).     \tag{RX.5}
$$
All these are obtained by imposing **finitely many homogeneous real moments** $\int L(x)x^d(\log x)^i\,dx=0$. Such a nonzero profile exists by finite codimension, for example by taking more disjoint interior bumps than the number of moments.

Here are the details of (RX.4). In the application below any fixed increase of $P$ is allowed before choosing the profile. First work to an arbitrarily high fixed power $K$ in local expansions, keeping factors polynomial in $a^{-1}$. The freedom to take $D$ large comes after all needed orders have been selected.

* For the first line use (RA.8) through power $K$. Include all power-log moments of the two local chamber normal products there. Their coefficients may depend on $a,\sigma$ but the finite list of powers and log degrees depends only on the order. Hence the matrix after division by $\delta^2$ is $O(a^{-d}\eta^K)$ with a polynomial constant by RA4, using a still higher expansion if necessary. This also controls the retuning velocity.
* For the direct second line, use (RH.5) on the initial member with singular tests cut off at radius comparable to $a/32$. For each $\mu\le m$ increase the positive terminal order of their formal sums and regular expansions to exceed $K+2m+20$. The proof of RH3 uses only finitely many further angular derivatives of the test, and RA3–RA4 give polynomial constants. Use the regular expansion of $q$ through the same high weight, keeping every positive frequency of the actual solution. In $q q_{\mu,\psi}$ impose the moments of **all** product terms up to the desired order, with all lower log powers. This handles the scale changes in the logarithms. Negative leading degrees are included. The remaining integral defines a functional bounded by $C a^{-d}\eta^K\|\psi\|_{C^{d_1}}$ on the circle. To obtain the strong bound observe that on $r<\eta/2$ the direct derivative solves the same homogeneous equation with fixed coefficients and sides. Its local energy and every fixed angular derivative there cost at most $C_j a^{-d_j}\eta^{-1}$ by the form variation, (RA.5) and the cutoff angular flow of RA4. The graph direction is radial with first derivative $O(\eta^{-1})$. Thus the unscaled output through $\mu\le m$ costs at most $C_{m,j}a^{-d_{m,j}}\eta^{-m-2}$ through any fixed angular order $j$, by extraction in $r/\eta$ as in RH5. Interpolate the preceding weak bound in $H^{-d_1-1}$ with this estimate in $H^{d_1+1}$. This gives the $L^2$ cost $C a^{-d}\eta^{(K-m-2)/2}$. The remote derivative is covered by (RA.7) and the same homogeneous extraction, with the first line computed to sufficiently high power.
* For the far field use the ordinary smooth-wall outgoing Green identity for the direct shape derivative of $U_A$. The derivative has boundary value $-h_\eta\partial_u U_A$ on this patch, with zero data elsewhere. The far field at $\widehat x$ is given up to an overall sign by integration of this value against the normal derivative of the smooth Dirichlet total with test plane $e^{-i\widehat x\cdot x}$ on the same material. This follows by Green's identity against that total, whose outgoing part has zero sphere pairing with the outgoing derivative. The remaining plane pairing is the far-field representation in the specified normalization. The test is used only for the linear functional, with no change of physical incident field. Sphere derivatives through order $k_0$ correspond to the differentiated tests. Each test has bounded norm (RA.4) by (RA.5) after subtracting a plane cut off to be zero inside a large fixed ball containing the material. The commutator lies on a fixed annulus away from the truncating sphere. The same holds for the true $U_A$ by RA3. The wall of $A$ is smooth through $\Gamma$ with common charts in this region. Its fields have ordinary Taylor estimates of every fixed order on the short collar, with constants polynomial in $a^{-1}$ by smooth local Dirichlet regularity and (RA.4). This uses the actual smooth exterior of $A$, in which the test interface $\Sigma$ is interior except at its edge. Include the ordinary moments of the product with the area factor through order $K$. The direct far-field derivative is $O(a^{-d}\eta^K)$, uniformly in all the indicated test derivatives. The remote part satisfies the same bound by (RA.7) and the sphere representation.

In these checks first take $K$ large with strict exponent slack in the desired powers, then $D$ large enough to absorb the finite polynomial constants. Any finitely many further lower bounds on $D$ in the sequel are compatible. This proves (RX.4). A nonzero profile will nevertheless create an appreciable actual local trace, as shown next.

## RX3. The four local response profiles

On the model infinite sector $0<\phi<\beta$ let $P_{\beta,c}(x,\phi)$ be the harmonic function at radius $x>0$, with values
$$
             F(x)=-xL(x)\quad\text{at }0,\qquad cF(x)
                                         \quad\text{at }\beta,
                         \qquad c=0\ \text{or}\ 1 ,
$$
of finite strip energy and square integrable in the strip variable $y=\log x$ and angle. This problem has a unique solution by subtracting a smooth compactly supported lift in the strip and using side Poincaré, or by Fourier transformation in $y$. Where $x<1$ or $x>2$ it has the corresponding sine expansion, and (RX.5) eliminates its first thirty coefficients at both ends. Indeed integration against $\sin(j\pi\phi/\beta)$ gives a one-dimensional forced equation with forcing proportional to $F(e^y)$ and kernel proportional to $e^{-j\pi|y-y'|/\beta}$. Its two moments are the integrals in (RX.5) up to sign. The remaining modes give bounds $O(x^{20})$ at zero and $O(x^{-20})$ at infinity, also with any fixed number of $x\partial_x,\partial_\phi$ derivatives. This follows directly by summing the geometrically decaying tail outside a larger compact strip and using ordinary boundary regularity on the compact part.

Use angle measured from $I$ into $Q$ in the chart of RP2. The interior ray $\Sigma$ is at $\phi=\pi/2$. Put
$$
 \begin{split}
   N_0(x)&=P_{\pi,1}(x,\pi/2),&
   A_0(x)&=P_{\pi,0}(x,\pi/2)=N_0(x)/2,\\
   Y_0(x)&=P_{3\pi/2,1}(x,\pi/2),&
   Q_0(x)&=x^{-1}\partial_\phi P_{\pi/2,0}(x,\pi/2).
 \end{split}                                                        \tag{RX.6}
$$
The restriction of $P_{\pi,1}$ to the first quadrant has zero Neumann data at the test face. The factor $1/2$ follows by reflection. All four profiles are real, in $L^2(dx)$, and nonzero. With Fourier transform $\widehat f(\xi)=\int e^{-i\xi y}f(y)\,dy$ and input $f(y)=F(e^y)$, the multipliers for $N_0(e^y),Y_0(e^y),e^y Q_0(e^y)$ are respectively
$$
   \frac1{\cosh(\pi\xi/2)},\qquad
   \frac{\cosh(\pi\xi/4)}{\cosh(3\pi\xi/4)},\qquad
                  -\frac{\xi}{\sinh(\pi\xi/2)}
$$
with the continuous values at zero, by solving the strip ordinary differential equation. In particular
$$
    -\int_0^\infty Q_0(x)N_0(x)\,dx
       =\frac1{2\pi}\int_{\mathbb R}
            \frac{\xi\,|\widehat f(\xi)|^2}
                 {\sinh(\pi\xi/2)\cosh(\pi\xi/2)}\,d\xi=:c>0 .   \tag{RX.7}
$$

Write $G=G_*=2a_2^*$, $G_1=\Re G,G_2=\Im G$ for the actual target in RA2, in physical units after the conjugation, which equals one at the rim. These do not depend on the room. The comparison field in $Q$ has leading term $-Guv$ in the complex notation for the two real components. Indeed it has zero wall values, and its conormal agrees in all orders with that of $Z$ on the exposed side by FA2. At $v=-r$ on $I$ the $u$ derivative of this term is $G r$. Define
$$
                M_0=\int_\Gamma (G_i G_j)_{ij}\,d\sigma .
$$
It is positive definite since the real directions are nonconstant and span the plane by the strict margins.

Use $F_\eta^0(r)=F^0(r/\eta)$ for any of the profiles $F^0$ in (RX.6), cut off for $r>a/8$ and unchanged for $r<a/16$, extended by zero off this chart. Here and below the cutoffs have ordinary derivative costs through order $j$ bounded by $C_j a^{-j}$. For any smooth function $G_i$ on the rim,
$$
       \eta^{-1/2}G_i F_\eta^0\rightharpoonup0
             \quad\text{in }L^2(\Sigma),
   \qquad
       \eta^{-1}\!\int_\Sigma G_iG_j F_\eta^0 F_\eta^1
          \longrightarrow (M_0)_{ij}
                           \int_0^\infty F^0(x)F^1(x)\,dx .        \tag{RX.8}
$$
The area density in $(r,\sigma)$ tends uniformly to one there, and the claims follow by scaling and concentration on shrinking sets.

## RX4. From the real variation to the model responses

The derivatives in (RX.4) are still taken at the initial actual finite room. We prove in full $L^2(\Sigma)$
$$
 \begin{split}
        f_i'&=\eta G_i (N_0)_\eta+o(\eta^{3/2}),\\
        \gamma_\Sigma U_A'&=\eta G (A_0)_\eta+o(\eta^{3/2}),\\
        \gamma_\Sigma Y'&=\eta G (Y_0)_\eta+o(\eta^{3/2}),\\
        p_i'&=G_i(Q_0)_\eta+o(\eta^{1/2}),
                       \qquad p_i=\partial_n v_i|_\Sigma .
 \end{split}                                                        \tag{RX.9}
$$
No exterior or chamber field is rescaled by a fitted incident coefficient. We justify the estimates for the genuine currents and loading, with the complete Robin term.

First consider the central variation with all remote parameters held fixed in the first three problems. Its Eulerian derivative solves the homogeneous equation with Dirichlet data minus the velocity times the original directional derivative on $I$, and the reflected data on $MI$ for $Y$. Its remaining data are homogeneous, including the **full** fixed impedance for the Robin problem, and the outgoing condition for the two exteriors. The graph variation is supported away from the corner at this step. This follows by the pulled form identity and subtraction of the displacement dotted with the gradient in the support chart. One can use a taper inside a narrower angular neighborhood of the ray there, touching no other face. The velocity on the graph is $h_\eta$ in the $u$ direction. Thus the Dirichlet value on $I$ in each case is
$$
          \eta G_*^{\,b} F(r/\eta)+O(\eta^2),                    \tag{RX.10}
$$
where $G_*^{\,b}$ denotes the appropriate $G_i$ or $G$. The error holds also after any fixed finite number of $r\partial_r,\partial_\sigma$ derivatives needed for the estimates below. It is supported in $\eta<r<2\eta$. Indeed near that wall patch and at comparable distance from the exposed face, all initial fields in $Q$ differ from the appropriate normalized mode combination by $O(a^\infty)$ in local energy, by RA3. That normalized pair differs likewise from the comparison $w$ of FA2 by (U.7) and cutoff energy. Local smooth-wall estimates for the homogeneous differences there to any fixed order cost at most powers of $\eta^{-1}$, absorbed since $\eta=a^D$ for a fixed $D$. The Taylor expansion of $w$ gives (RX.10). The same calculation on the reflected ray for $Y$ gives equal data in the reflected orientation. Remote terms in these problems cost $O(\eta^P)$ in (RA.4) by (RX.4) and (RA.7).

For the room doublet take the derivative with the exact retuning. One can keep the remote chart pulled back and take just the central Eulerian derivative. The physical equation there again gives (RX.10), with zero data on the exposed face. In the form on zero-boundary tests the only remaining forcing is remote, of energy dual norm at most $C\delta^{-1}|\lambda'|$ by (RA.6). The interior moments are fixed and their supports unchanged. These statements follow by differentiating the homogeneous equation after remote pullback, leaving the central wall in physical coordinates, or by using the supported central subtraction above in the full pulled equation. The remote forcing is small before testing in the bordered Dirichlet inverse. It is not necessary that the separate central boundary data alone be orthogonal to the doublet.

To estimate the responses, first use the function
$$
             \eta\,G_*^{\,b}(\sigma)
                  P_{\beta,c}(r/\eta,\phi)\,\chi_a(r)              \tag{RX.11}
$$
on each indicated sector, with the cutoff of RX3. Use $(\pi,1)$ restricted to the quadrant for the Robin solutions, $(\pi,0)$ for $U_A$, $(3\pi/2,1)$ for $Y$ and $(\pi/2,0)$ for the Dirichlet pair. The error in the Dirichlet data (RX.10) can be lifted in a fixed angular neighborhood of the ray on the annulus using that error times a smooth angular taper. This costs $O(\eta^2)$ in energy and $O(\eta)$ in $H^2$ by scaling. It is zero near the observed face. The same is done on the mirror ray when required.

We give details of the residual estimate. In the flattened transverse Cartesian chart and $\sigma$ the physical energy form has leading coefficient matrix equal to the identity at the edge, with errors $O(r)$ and smooth bounded derivatives. This uses the original cylindrical density $\rho/b$, the arclength coordinate and the higher-order wall terms. In particular no radial weight is removed from the transverse polar integration. By the decay of RX3 and $\eta=a^D$ with $D>2$, (RX.11) has transverse gradient norm $O(\eta)$, weighted transverse gradient norm with factor $r$ of order $O(\eta^2)$, and both volume and longitudinal derivative norms $O(\eta^2)$. These are on the physical tube, or equivalently in the flat measure $r\,dr\,d\phi\,d\sigma$. The cutoff errors in the energy identity are $O(\eta^2)$ or smaller since $r\asymp a$ there and the tail and its scaled derivatives have decay at least $(\eta/a)^{20}$. Integrating the flat transverse part against a zero-Dirichlet test gives zero by harmonicity except for this cutoff error. At the Robin face its flat derivative is zero. Thus the equation errors of (RX.11) and the lift, before the impedance, cost $O(\eta^2)$ on tests of unit (RA.4) norm by the local bound there. For the Dirichlet pair they cost the same on ordinary unit energy tests.

The Robin boundary form applied to (RX.11) has dual norm $o(\eta^{3/2})$. Indeed its trace divided by $\eta^{3/2}$ converges weakly to zero by (RX.8). The impedance acts boundedly on the fixed $L^2$ space. Traces of (RA.4) unit tests are in a **fixed** relatively compact subset of $L^2(\Sigma)$ by tracing their complementary parts on $S$. The weak convergence is uniform on this compact closure. This accounts for the local term and every transposed and finite-rank term, even when their supports are not in the moving collar. Subtract (RX.11) and the lift, and use (RA.5), including the small remote correction. This proves the first three lines of (RX.9).

For the Dirichlet pair the approximation and lift have zero interior moments. The bordered inverse applied to the difference therefore gives global energy error $O(\eta^2)$, including the remote term for $P$ sufficiently large. Its local source in a fixed layer at the observed face has $L^2$ norm $O(\eta)$. In detail the flat transverse Laplacian vanishes on the uncut profile, the weighted second derivatives with one factor of $r$ have norm $O(\eta)$ by scaling, and the first-order terms cost $O(\eta)$ too. The lift has the required $H^2$ bound and the cutoff errors satisfy it by the stated tail decay. The fixed smooth and right-angle local $H^2$ estimate with a layer cutoff as in RA4 now gives $O(\eta)$ error in the conormal. On $\Sigma$ the leading flat derivative of (RX.11) is precisely $G_i(Q_0)_\eta$. Changing to the actual normal costs $O(\eta^{3/2})$ in $L^2$ by the $O(r)$ coefficient error on the face. The pullback is the identity there. This proves the last line of (RX.9).

## RX5. Paying for every reentrant row on the path

We specify the order of choices to verify that correction of even the full reentrant series costs less than the signal in (RX.9). All statements here are uniform on the indicated finite paths.

Choose the low orders of [flow-parameter.md](flow-parameter.md), RZ1–RZ2, and an ordinary order $k$ at least $k_0$ and all the fixed low chart orders for those estimates. Choose the powers $p,\Lambda$ there and a sufficiently large $L_0$ satisfying the requirements of RZ2 and
$$
                       L_0>12(p/2+11+2k).
$$
Then choose the first frequency bound $m>2L_0+50$ large enough for the subsequent increasing budgets in RZ2. Choose $B$ so large that
$$
           B>100(m+L_0+P_0+k+20),\qquad
                         2\epsilon B>k_0+2 .
$$
Use (RX.4) with $P=2B+20$ or larger. In that proof take the coefficient orders before the choice of $D$. Enlarge $D$ a fixed finite amount as needed below. In particular each of the finite initial estimates with polynomial constants $C a^{-d}$ can absorb that factor by $\eta^{-1}$ when needed. None of their exponents $d$ depends on $D$.

Before reentrant restoration take the family at parameter $T\in[0,1]$
$$
             \xi(T)=T\eta^B h_\eta,\qquad t=T\eta^B ,
$$
including exact spectral retuning. This family meets the starting chart requirements of RZ1 since $h_\eta$ costs $C_j\eta^{-j}$ in spatial $C^j$, with no angular growth. The unweighted coefficient mismatch on this first list satisfies
$$
       \sum_{\mu\le m}\|a_\mu-a_\mu^*\|_{C^1_T L^2}
            \le O(a^\infty)+C\eta^{B+P}
                                      +C\eta^{2B-m-6}.             \tag{RX.12}
$$
The sum is over $\mathcal S_m$. At $T=0$ use (RA.10), and for the first derivative there use (RX.4). For the second derivative in $t$ throughout the segment apply the first two pulled form variations of RA4. Each direction costs $O(\eta^{-1})$ in the energy estimates through any fixed number of angular derivatives, up to polynomial factors in $a^{-1}$. For the cutoff angular flow the annular motion is radial, so differentiating its first spatial derivatives in the angle introduces no further inverse powers of $\eta$. The remote terms use (RA.6). Extract coefficients on $r<\eta/2$ as in RX2, which gives cost $C a^{-d}\eta^{-m-3}$ for the second derivative after absorbing the logarithms. This proves (RX.12) with slack by Taylor's formula, including the first $T$ derivative.

Take
$$
                    s_0=\eta^{3B/(2L_0)} .
$$
Then $R_{s_0}<\eta/4$. All entrance conditions of RZ2 can be met by the fixed choice of $D$. The strict margins come from RA6 and the small low-order variation of the fields on the initial segment. These bounds use only the indicated orders, since the reference for the first-list unchanged tube has no starting annulus in it. By (RX.12) the initial weighted error is below $s_0^{L_0}=\eta^{3B/2}$. Apply the deterministic correction RZ1–RZ2. Its first list costs at most
$$
            C a^{-d}
                  \eta^{\,\frac32 B(1-(p/2+11+2k)/L_0)}
                           =o(\eta^{4B/3})\quad\text{in } C^1_T C^k
$$
by our choices. Subsequent list budgets can have the same small sum through this order. The corrected family, with its remote changes, thus has exact (RA.1) for all $T$, and the total correction in $C^1_T C^k$ is $o(\eta^{4B/3})$. At the end pass to the interval $\eta^{11B/10}\le t\le\eta^B$.

We check the nonlinear re-evaluation of the other outputs. In the retuned chart the maps to $f_i,\gamma_\Sigma U_A,\gamma_\Sigma Y$ in $L^2$ and to the far field in $C^{k_0}$ have bounded first and second derivatives on small graph balls measured in $C^2$, up to polynomial constants of RA4. For $p_i$ the same assertion in $L^2$ follows by differentiating the layer estimate there. More explicitly the normalized frame derivatives are energy bounded by (RA.6). On this fixed layer, differentiation of the local equation once or twice gives terms consisting of differentiated chart coefficients, of size $C a^{-d}$ times the product of the $C^2$ direction norms, applied to a lower derivative of the frame. The term involving the initial frame without a derivative is supported on the central patch where its $H^2$ norm is polynomial by RA4. Use successively the layer cutoff $H^2$ estimate for each frame derivative, with nested cutoffs equal to one on that patch. All remote controls are away from the layer. This proves the derivative assertions, including the transformed conormal. The corrections on the whole family are within these balls, since $t\|h_\eta\|_{C^2}=O(\eta^{B-2})$.

Consequently for each of these outputs $W$, with initial value $W^{\rm in}$ and initial derivative $W'$ in the retuned direction, we have after correction
$$
 \begin{split}
  \|W(t)-W^{\rm in}-t W'\|
       &\le C a^{-d}\big(t^2\eta^{-4}+\eta^{4B/3}\big),\\
  \|\partial_t W(t)-W'\|
       &\le C a^{-d}\big(t\eta^{-4}+\eta^{B/3}
                                      +\eta^{4B/3-2}\big).
 \end{split}                                                        \tag{RX.13}
$$
In the second line the derivative of the correction uses $\partial_t=\eta^{-B}\partial_T$, and the last term bounds the change of the derivative map on the original direction. After increasing $D$ as already allowed, the first bound is $o(t\eta^{P_0+3})$, the second $o(\eta^{P_0+3})$. Initial trace errors, pressure discrepancies and the initial difference from the envelope far field are $O(a^\infty)$ by RA3, (RA.3) and the sphere representation. Thus (RX.9) holds for the values of the three traces divided by $t$, for $(p_i(t)-g_i)/t$, and for the respective $t$ derivatives on the **entire corrected family**, with the same leading profiles and uniform error orders. The actual far-field bounds in (RX.2) follow from (RX.4), (RX.13) and mirror invariance of the experiment on $O$.

## RX6. Computing the leading losses and prices

By (RX.8)–(RX.9) and the preceding uniform re-evaluation, $f_i/(t\eta^{3/2})$ is bounded and weakly null, and the same is true of the first $t$ derivative divided by $\eta^{3/2}$. The fixed finite-rank part of $H$ therefore has lower order in the Robin energy. Put $c'=\|N_0\|_{L^2(dx)}^2$. The Robin form identity of the question gives, for real linear combinations of its two solutions, the negative imaginary part of the quadratic form of $V$ as the $H$-weighted squared trace norm. Polarization gives
$$
       -\Im V=t^2\eta^3(c' M_0+o(1)).
$$
For its real part note the exact doublet compatibility of the Robin traces,
$$
       \int_\Sigma p_i(t)f_j(t)=0,\qquad
          V_{ij}=\int_\Sigma(g_i-p_i(t)) f_j(t).
$$
This follows by testing the homogeneous Robin solution against the Dirichlet mode, whose trace is zero, and using Green's identity. There is no conjugation in this last pairing. The two leading terms of (RX.9) are real for the pressure and Robin responses. Thus (RX.7) and (RX.8) imply $\Re V=t^2\eta^2(c M_0+o(1))$. This proves (RX.3), in particular an actual first nonzero order for the real pressure reading. Also
$$
   \kappa_1=c'\operatorname{tr}M_0,\qquad \kappa_3=\kappa_1/4,\qquad
                   \kappa_5=\|Y_0\|_{L^2(dx)}^2\operatorname{tr}M_0 .
$$
The trace assertions of (RX.2) follow by direct differentiation, using the same profiles for the derivatives. All three observed traces normalized by their leading size are weakly null by (RX.8).

For $\Psi$ write the real pair $N=(p_1(t),p_2(t))$ of the actual conormals. Let $D(t)$ minimize the actual squared distance of AF1. By independence of $g_i$ and convergence of $N$ the Gram matrix is uniformly invertible. The normal equations yield
$$
                 D(t)-\mathrm{Id}=(N^*N)^{-1}N^*(g-N)
                                        =o(t\eta^{1/2})
$$
in real two-by-two norm, since $(N-g)/(t\eta^{1/2})$ is weakly null by (RX.8)–(RX.9). Thus the best residual has the same leading profile as $N-g$, and
$$
                   \kappa_2=\|Q_0\|_{L^2(dx)}^2\operatorname{tr}M_0>0
$$
in the loss notation of (RX.2). On differentiating the squared residual the term containing $\partial_t D$ vanishes by the normal equations. The other term uses $(\partial_t N)D$ and gives the stated derivative asymptotic. This computes the full-space projection and does not constrain the minimizing real matrix. The positivity of $\Phi$ on the stated interval also proves strict positivity of the far-field difference there by the physical Robin equivalence.

Finally $l=\eta^B-t$ parameterizes the descent. In the graph norms used throughout,
$$
       \|\partial_l I\|_{C^r}\le C_r\eta^{-r}\quad(r\le k_0).
$$
For $r=0$ the annular coefficient has bounded size and the correction is negligible. The remote velocity is bounded by (RX.4), the $O(\delta^2)$ second derivative bound in (RA.6) applied on the initial segment, and the tiny $C^1_T$ correction. Its nonlinear extra cost is at most $C\delta^2(t\eta^{-2}+\eta^{B/3}+\eta^{4B/3-1})$. The same scalar parameters control each remote chart norm. For positive $r$ the announced bound follows likewise from the annular derivative cost. The graph heights and lengths through the required low orders tend to zero and remain inside all geometric margins of RA. From (RX.2), $-\partial_l\Phi\ge c_1 t\eta^3$ for $c_1>0$, whereas
$$
        \Phi^{1/2+\epsilon}\|\partial_l I\|_{C^r}
                         \le C_r t^{1+2\epsilon}\eta^{3/2+3\epsilon-r}
                                  =o(t\eta^3)
$$
by the choice of $B$. This proves (RX.1) and the length bound by integration. The ratio of the initial to the last loss is asymptotic to $\eta^{-B/5}$, so the number of complete halvings tends to infinity and every intermediate halving is attained exactly by continuity and strict monotonicity.

One may take increasing $k_0,P_0$ and decreasing positive $\epsilon$ on a diagonal sequence, making all stated finite requirements hold successively. The number of levels and starting height are still tied to the construction of the member. At fixed $\eta$ the uniform error term in (RX.13) and the residual $O(a^\infty)$ are not estimated relative to $t$ down to $t=0$. In the optional CU selection the spectral index itself precludes the exact mirror match with this placement. The theorem does not give (9) on an infinite string starting on one finite material. The full CB question remains OPEN.
