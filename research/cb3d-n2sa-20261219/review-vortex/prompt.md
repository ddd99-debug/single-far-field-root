Run_id: 20261219T094703Z_3d4f02a40d20. Statement: Fix any $k>0$, real unit direction $d$, and only the unit plane wave $p(x)=\exp(ikd\cdot x)$. An obstacle is a nonempty bounded connected open material in three dimensions with compact connected embedded one-sided $C^\infty$ complete boundary and connected own exterior. Its exterior Helmholtz total $U$ at frequency $k$ has zero Dirichlet trace on the entire wall, $v=U-p$ satisfies the three-dimensional Sommerfeld condition and the far coefficient is that of $\exp(ik|x|)/|x|$. For a solid $A$ rotational about an axis parallel to $d$ and meeting the axis in its open material, use the positive-radius meridian exterior with coordinates $(r,z)$, $z=d\cdot x$. Set
\[
 \mathcal D=\{|v_A|>1\},\qquad
 S(r,z)=\int_0^r x\,\Im(\overline{U_A(x,z)}\,\partial_z U_A(x,z))\,dx
\]
using the zero-extended current. A vortex is a zero of $U_A$ with nonzero real Jacobian in this ordered plane, and its index is the sign of this Jacobian. Its adjacent component is defined by relative closure in the open meridian fluid.

For every pair of integers $m\ge1$, $\ell\ge2$ there exists such a smooth ball-like $A$ with at least $m$ distinct components of $\mathcal D$, each having at least $\ell$ distinct vortices in its relative fluid closure. At the designated vortices of each component the index and $S$ have opposite strict signs, alternating in radial order. Each of these components contains a zero of $S$ and contains an open path with one endpoint limiting to the actual wall. The different components stay separate in three dimensions, with vortices generating circles. For this $A$ there is no legal $B$ with $\bar A\subset B$, identical complete complex far field and exactly one eigenvalue strictly below $k^2$ of the axisymmetric Dirichlet problem on $B\setminus\bar A$ counted with multiplicity. The symmetry of $B$ is a consequence of matching. This last implication uses the frozen one-low structure of Parts I and II of research/cb3d-n2sv-20261217/review-boundary/manuscript.md at 04f0aa8b711095db986eb09ecb07950a04cb359b.

In contrast, for the one-propagating-mode chamber of R1697 v2 at that commit, with $\mu_1>0$ as in its large-radius example and $L=(M+1/2)\pi/\sqrt{k^2-\mu_1}$, its first $2m$ designated axial levels give $2m$ distinct adjacent components, for sufficiently large $M$, then sufficiently small positive opening and sufficiently close smooth approximations of the type described there. This separation persists under sufficiently small smooth rotational perturbations. There is no claim that these lists exhaust the vortices or the components.. Proof:
# Lemma 1. Exterior access and a test on one component

## statement
Use the three-dimensional sound-soft problem with a prescribed $k>0$, real unit $d$, sole incidence $p(x)=e^{ikd\cdot x}$ of coefficient one, total $U=U_A$, scattered field $v=U-p$ satisfying the Sommerfeld condition, and zero Dirichlet trace of $U$. Each obstacle is a bounded nonempty connected open material with compact connected embedded smooth one-sided complete boundary and connected own exterior. The material $A$ meets its rotation axis parallel to $d$. Use $z=d\cdot x$ and radius $r$ about this axis. In its positive-radius open meridian exterior define
\[
 S(r,z)=\int_0^r x\,\Im(\overline{U(x,z)}\,U_z(x,z))\,dx,
 \qquad \mathcal D=\{|v|>1\},
\]
with the current extended by zero in the material. A vortex here means a zero of $U$ at which the real Jacobian in $(r,z)$ is invertible. Its index is the sign of that Jacobian.

At each vortex exactly one component of $\mathcal D$ has it in relative closure. Suppose some component $D$ has a point joined to $\partial A$ by a continuous path otherwise in the open positive-radius exterior with $U\ne0$ except at the wall endpoint. If $D$ contains a zero of $S$ or has two distinct vortices in relative fluid closure, no legal $B$ with $\bar A\subset B$, the same complete complex far field and exactly one axisymmetric Dirichlet eigenvalue strictly below $k^2$ counted with multiplicity on $B\setminus\bar A$ is possible. Coaxial symmetry of a putative $B$ follows from the data.

## proof
At $U=0$ one has $|v|=1$ and $d|v|=-\Re(e^{-ikz}dU)$. At a vortex this differential is nonzero. The local strict side is connected in a sufficiently small coordinate chart, giving uniqueness of the incident component.

We use just the following frozen implication of Parts I and II of research/cb3d-n2sv-20261217/review-boundary/manuscript.md at 04f0aa8b711095db986eb09ecb07950a04cb359b. Under exactly the above nested matching and one-low hypotheses, $B$ is coaxial and meets the axis, the open positive-radius shell has exactly one zero of $U$, and the stream with $S_r=r\Im(\bar U U_z), S_z=-r\Im(\bar U U_r)$ and zero boundary value has strict constant sign there. The normalization agrees since the three-dimensional current is divergence free even after zero extension by the Dirichlet trace, so the displayed radial integral gives both derivatives and is zero on the axis and throughout the connected material meeting it. The shell stream agrees by its inner-wall value.

Rellich uniqueness and continuation in the connected exterior of $B$ give $U=U_B$ there, hence $U=0$ on its entire wall. The start at $\partial A$ lies in $B$. The access path cannot exit $B$, and neither can $D$, since $|v|>1$ implies $U\ne0$. Any vortex in relative fluid closure must still be in $B$, since on the positive-radius outer wall a whole meridian arc would consist of zeros, contradicting isolation. Both exclusions now follow. In particular the argument uses no assumption on the real rank of the far-field map on the shell eigenspace.

# Lemma 2. Two real coordinates and the absolute phase in a chamber

## statement
In the same coordinates take a filled smooth solid of revolution with flat top $z=L$ extending past $r=b$ and a full solid cylinder beneath it extending below $z=0$. Take the rounded cylinder geometry of R1697, with a chamber of meridian $Q=(a,b)\times(0,L)$, $0<a<b$, separated from the exterior by a Dirichlet roof at height $L$ except for an annular slit $I_\epsilon=(c-\epsilon,c+\epsilon)$. Its floor and sides are Dirichlet. This screen is an intermediate limit only. For the real normalized Dirichlet modes $\phi_j$ of $-\partial_r^2-1/(4r^2)$ on $(a,b)$, in increasing eigenvalue order $\mu_j$, take $\phi_1>0$ inside. Suppose
\[
 0<\mu_1<\cdots<\mu_h<k^2<\mu_{h+1},\quad
 \gamma_j=\sqrt{k^2-\mu_j},\quad d_j=\sin(\gamma_jL)\ne0\quad(j\le h),
 \qquad \lambda_j=\sqrt{\mu_j-k^2}\quad(j>h).
\]
Put
\[
 P(r,z;s)=\sum_{j\ge1}\phi_j(s)\phi_j(r)f_j(z),\qquad
 f_j(z)=
 \begin{cases}
 \sin(\gamma_jz)/d_j & j\le h,\\
 \sinh(\lambda_j z)/\sinh(\lambda_jL) & j>h .
 \end{cases}
\]
For the filled body's true total $U_{\rm fill}$ let $q(s)=\sqrt s\,\partial_z U_{\rm fill}(s,L)$. In any fixed interior interval of positive length we can choose $c$ with $\Im(\bar q q')(c)\ne0$. Fix $L$ and such a choice first. On every strip $[a,b]\times[z_0,H]$ with $0<z_0<H<L$, the screen's actual total satisfies
\[
 \psi=\sqrt r\,U=A_\epsilon X_\epsilon+B_\epsilon Y_\epsilon,\qquad
 (X_\epsilon,Y_\epsilon)\longrightarrow(P,P_s)(\cdot;c),
 \qquad
 \frac{\psi}{\epsilon^2 H_0 |q(c)|}\longrightarrow e^{i\chi}P(\cdot;c),
 \qquad e^{i\chi}=q(c)/|q(c)|.
\]
Both limits hold in $C^2$ as $\epsilon\downarrow0$, $H_0>0$, the two functions are real and $\Im(\overline{A_\epsilon}B_\epsilon)\ne0$ for small positive $\epsilon$.

## proof
We use the opening argument of R1697 v2 (the file beginning 1697 in research/cb3d-20261213/native/refs at the commit of Lemma 1), sections “A blind annular chamber” and “Two independent orders at the opening”. We detail why allowing several propagating modes preserves both limits. If $\Im(\bar q q')$ vanished on an interval, a nonempty subinterval with $q\ne0$ would have constant pressure phase. A real quadrature with zero Cauchy data would vanish throughout the exterior, impossible for a unit plane wave plus a decaying scattered field. The possibility $q\equiv0$ on an interval is excluded by the same continuation.

The transformed equation is $(\partial_r^2+\partial_z^2+k^2+1/(4r^2))\psi=0$. Separation gives $\psi=\int P(\cdot;s)g(s)\,ds$ for the zero-extended roof trace $g$ on the slit. There is no axisymmetric chamber resonance by the hypothesis on $d_j$. All fixed derivatives needed on these strips converge absolutely in the tail by $\lambda_j\asymp j$, polynomial mode derivative bounds from the interval equation and exponential decay with distance below the roof. At fixed $H$, as $L\to\infty$ the tail $j>h$ is $O(e^{-\lambda_{h+1}L})$ with these derivatives, factoring out the first exponential and summing for $L>H+1$.

With both Dirichlet-to-Neumann maps using outward fluid normals, the matching equation is $(T_{\rm in}+T_{\rm out})g=q$ on the slit. The exterior correction is outgoing with no incident part. The local operator here is $2|D_s|$ plus a remainder bounded on $L^2$ with smooth imaginary kernel, by the localized flat-patch elliptic factorization used in R1697. Indeed both conjugated equations have principal Laplacian and real smooth potential, with outward derivative symbol $|\xi|$ on the decaying local extension. The incoming and outgoing parametrices agree to all local orders since the local equation is real. The chamber map is real, and the finitely many multipliers $\gamma_j\cot(\gamma_jL)$ on smooth modes only give smooth kernels. Constants may depend on every fixed chamber parameter.

Writing $g(c+\epsilon y)=\epsilon H_\epsilon(y)$ gives
\[
 (T_0+E_\epsilon)H_\epsilon=q(c+\epsilon y),\qquad T_0=2|D_y|
\]
on the zero-extension space $X=\widetilde H^{1/2}(-1,1)$, as a map to its dual. The $L^2$ scaling gives $E_\epsilon=O(\epsilon)$ and the smooth imaginary kernel gains the integration length, $\Im E_\epsilon=O(\epsilon^2)$. The homogeneous half derivative norm controls $L^2$ by integrating its difference quotient against the exterior of the interval, so $T_0$ is coercive. Invert by small perturbation. Dividing by $q(c)$ and taking the imaginary equation as well gives in $X$
\[
 \Re(H_\epsilon/q(c))\to h_0=T_0^{-1}1,\qquad
 \epsilon^{-1}\Im(H_\epsilon/q(c))\to
 \Im(q'/q)(c)h_1,\quad h_1=T_0^{-1}y .
\]
The limiting functions $h_0,h_1$ are even and odd respectively. By coercivity $H_0=\int h_0>0$ and $H_1=\int y h_1>0$. The moments $A_\epsilon=\int g(s)\,ds$, $B_\epsilon=\int(s-c)g(s)\,ds$ satisfy
\[
 \epsilon^{-6}\Im(\overline{A_\epsilon}B_\epsilon)\to
 H_0 H_1 \Im(\bar q q')(c).
\]
Taylor expansion in $s$ gives $\psi=A_\epsilon P+B_\epsilon P_s+$ remainder. After division by $q(c)$ the real and imaginary remainders in $C^2$ are $O(\epsilon^4)$ and $O(\epsilon^5)$, and the two moment columns have real entries $O(\epsilon^2),O(\epsilon^3)$ and imaginary entries $O(\epsilon^3),O(\epsilon^4)$. Cramer's rule thus gives the real pair limit. The leading moment $A_\epsilon/\epsilon^2\to H_0 q(c)$ gives the asserted absolute phase limit independently of the basis change.

# Lemma 3. Selecting transverse rows of vortices

## statement
Fix $m\ge1$ and $\ell\ge2$ integers. In Lemma 2 one can choose a fixed annulus and $h=\ell+1$, then arbitrarily large lengths, followed by slit centers in a fixed compact interior interval and sufficiently small positive slit widths, so that at each of the first $2m$ levels
\[
 z_n=n\pi/\gamma_1
\]
there are $\ell$ vortices near $(\xi_j,z_n)$, $1\le j\le\ell$, where $\xi_j$ are the successive interior zeros of $\phi_h$. At the selected vortices the stream and index are nonzero with opposite signs, both alternating in radial order within each row. In addition, writing
\[
 \delta_\epsilon=\frac{\epsilon^2 H_0|q(c)|}{|d_1|},
 \qquad
 W_\epsilon=\frac{\sqrt r}{\delta_\epsilon}\Re(e^{-ikz}U),
\]
the following errors can be made arbitrarily small on the entire strip $[a,b]\times[z_1/2,z_{2m+1}]$:
\[
 \frac{\sqrt r}{\delta_\epsilon}U-
 e^{i\chi}\operatorname{sgn}(d_1)\phi_1(c)\phi_1(r)\sin(\gamma_1z)
 =o(1)\quad\text{in }C^1,
\]
\[
 W_\epsilon-\phi_1(c)\phi_1(r)F_\chi(z)=o(1)\quad\text{in }C^1,\qquad
 F_\chi(z)=\operatorname{sgn}(d_1)\sin(\gamma_1z)\cos(\chi-kz).
\]
Here and below the error is in the ordered choice of large length and then small slit for that length. The slit limit need not be uniform in $L$.

For comparison the last two approximations hold also for the one-propagating-mode choice of R1697, with $0<\mu_1<k^2<\mu_2$ and $L=(M+1/2)\pi/\gamma_1$ for a large integer $M$. In this case take one designated vortex near the unique interior zero of $\phi_2$ at each of the $2m$ levels.

## proof
Start with a fixed annulus of sufficiently large inner radius that $\mu_1^0>0$, by the interval Poincare inequality. Scaling its radii by $\alpha$ gives $\mu_j=\mu_j^0/\alpha^2$. On the nonempty open scaling interval $\mu_h<k^2<\mu_{h+1}$, we may require $k,\gamma_1,\ldots,\gamma_h$ rationally independent. Indeed no nontrivial integer linear combination of $k$ and the roots $\sqrt{k^2-\mu_j^0 t}$ can vanish identically on this interval of $t=\alpha^{-2}$. Analytic continuation to zero and Taylor coefficients of orders $1$ through $h$ would give a Vandermonde system with nonzero distinct nodes forcing all root coefficients to vanish. Exclude the countably many discrete zero sets. Fix this scale.

The phases $\gamma_j L$ modulo $2\pi$ simultaneously visit every open box for arbitrarily large $L$. For each nonconstant Fourier character the time average tends to zero by rational independence, hence the averages converge to normalized torus integrals for trigonometric polynomials and by uniform approximation for continuous functions. Apply to a nonnegative bump. Choose a sequence with
\[
 d_1,d_h>0,\qquad d_h\longrightarrow0,\qquad d_1/d_h\longrightarrow0,
 \qquad |d_j|>1/2\quad(1<j<h).
\]
For instance use successively smaller positive intervals $(t,2t)$ for $d_h$ and $(t^2,2t^2)$ for $d_1$.

Choose a compact interval of positive length in $(a,b)$ where
\[
 M(c)=\begin{pmatrix}\phi_1(c)&\phi_h(c)\\
                    \phi_1'(c)&\phi_h'(c)\end{pmatrix}
\]
has uniformly bounded inverse. Such an interval exists about any interior simple zero of $\phi_h$, by Sturm oscillation and simplicity. There $\phi_1(c)$ has a positive lower bound. Choose $c$ by Lemma 2 within this interval after fixing the filled body. Uniformly there, on the indicated strip,
\[
 \operatorname{diag}(d_1,d_h)M(c)^{-1}
 \binom{P}{P_s}
 \longrightarrow
 \binom{X}{Y}=
 \binom{\phi_1(r)\sin(\gamma_1z)}{\phi_h(r)\sin(\gamma_hz)}
 \quad\text{in }C^2.
\]
The first and last propagating terms give exactly the displayed pair. The remaining propagating terms are bounded before the diagonal factors and the evanescent tail decays by Lemma 2. Also $|d_1|P$ differs by $o(1)$ from $\operatorname{sgn}(d_1)\phi_1(c)\phi_1(r)\sin(\gamma_1 z)$ since $d_1/d_h\to0$. Lemma 2 proves both field approximations and transfers convergence of the transformed pair to the corresponding pair built from $X_\epsilon,Y_\epsilon$. All transformations used for the pair are constant real invertible matrices at the chosen parameters.

For a real pair use
\[
 \mathscr J(X,Y)=X_rY_z-X_zY_r,\qquad
 \mathscr S(X,Y)=\int_a^r (X Y_z-Y X_z)(x,z)\,dx.
\]
Both multiply by the determinant under such transformations. For $(\Re\psi,\Im\psi)$ the integral is precisely $S$ by the solid core and the factor $\sqrt r$, and at zeros the Jacobian is $r$ times the Jacobian of $U$. For the limiting pair at $(\xi_j,z_n)$ one obtains
\[
 \mathscr J=-C_n\phi_1(\xi_j)\phi_h'(\xi_j),\qquad
 \mathscr S=-C_n\int_a^{\xi_j}\phi_1(x)\phi_h(x)\,dx,\qquad
 C_n=\gamma_1(-1)^n\sin(\gamma_h z_n)\ne0 .
\]
Nonvanishing of the last sine follows from irrationality. The Wronskian derivative gives
\[
 \int_a^{\xi_j}\phi_1\phi_h
 =-\frac{\phi_1(\xi_j)\phi_h'(\xi_j)}{\mu_h-\mu_1}.
\]
Thus the zeros are simple, the two signs opposite and the radial sequences alternating. Small $C^1$ errors preserve the designated simple zeros nearby by local inversion (or nonzero local degree and persistence of the Jacobian sign), and preserve the integral signs by convergence on the full strip up to $a$. The real matrices may flip all signs together.

In the one-mode case $|d_1|=1$. Replace $\phi_h$ in the matrix by $\phi_2$, whose Wronskian with $\phi_1$ is nonzero throughout the open interval since its derivative changes sign just once and it vanishes at both ends. Apply $\operatorname{diag}(d_1,e^{\lambda_2 L}) M(c)^{-1}$. The limiting second function becomes $2\phi_2(r)\sinh(\lambda_2z)$, with the remaining modes vanishing since $\lambda_3>\lambda_2$. This gives exactly the designated simple zeros in the R1697 construction. The field approximations follow from the first mode and exponential tail, including either sign of $d_1$.

# Lemma 4. Complete cuts and whole connecting segments

## statement
For both choices of Lemma 3 the components of $\mathcal D$ adjacent to designated vortices in different rows are different. For the choice $h=\ell+1$, in at least $m$ of the $2m$ rows all the designated vortices in a row have the same adjacent component. Each such component has a path in it ending on the chamber wall (excluding the endpoint), and contains an interior point with $S=0$. These conclusions persist on suitable genuine smooth solids and under sufficiently small smooth rotational graph perturbations.

## proof
First consider the screen solution. It is essential to use the unmodified incidence, since
\[
 |v|^2-1=|U|^2-2\Re(e^{-ikz}U).
\]
The signs of the real pair in Lemma 3 alone do not determine the last term. For all possible phases $\chi$ and either sign of $d_1$, every interval $(z_n,z_{n+1})$, $1\le n\le 2m$, contains a height $b_n$ with $F_\chi(b_n)>0$. Indeed the first sine has constant strict sign there, whereas the interval has length $\pi/\gamma_1>\pi/k$ and the cosine cannot stay of either weak sign that long. The maximum on each closed interval is continuous in the phase. By compactness and the finite number of intervals there is a common strictly positive lower bound on those maxima. Take maximizing heights. These have uniform positive distance to both endpoints by the sine factor.

Let $d(r)=\min(r-a,b-r)$. There are positive constants independent of the phase such that on each of the resulting full open cuts
\[
 W_\epsilon(r,b_n)\ge c_1 d(r),\qquad
 |U(r,b_n)|\le c_2\delta_\epsilon d(r).
\]
Indeed $\phi_1(r)\ge c_3d(r)$ by the simple endpoints. The errors in Lemma 3 vanish on the sides, so their uniform first derivative bounds give errors at most $o(1)d(r)$. Choose $L$ sufficiently large and then $\epsilon$ sufficiently small, also making $\delta_\epsilon$ small. This gives
\[
 |v(r,b_n)|^2-1
 \le c_2^2\delta_\epsilon^2 d(r)^2-
 \frac{2c_1}{\sqrt b}\delta_\epsilon d(r)<0\quad(a<r<b).
\]
The first derivative toward the chamber from each end of this cut is strictly negative for $|v|^2-1$. The part of $Q$ below the cut can communicate with the rest of the fluid only through that cut, since both sides and the floor are material and the slit lies higher. The vortices are as close to their target rows as needed. Their adjacent local strict sides likewise have points arbitrarily close. Thus the components from different rows cannot be joined, even by paths leaving the chamber. The same cut rotated about the axis gives a complete annular barrier in three dimensions. No trajectory can bypass it through the axis.

Now take the several-mode choice. Since $k/\gamma_1$ is irrational, in each consecutive pair of rows $(2i-1,2i)$ the two numbers $\cos(\chi-k z_n)$ cannot both vanish. Compactness gives a uniform positive lower bound for the larger absolute value in each pair. Pick the corresponding row in each pair. For each selected $n$ there is a sign $\sigma_n=\pm1$ for which $\sigma_n F_\chi'(z_n)$ is strictly negative, bounded away from zero uniformly. Choose a small fixed $\tau>0$, so these bounds with half the margin persist for $|z-z_n|\le\tau$, the selected slabs are disjoint, lie in the strip of Lemma 3 and miss the cuts. On a fixed closed radial subinterval in $(a,b)$ containing all $\xi_j$ in its interior, the same strict sign holds for $\sigma_n\partial_z W_\epsilon$ throughout the slab, by Lemma 3. These choices are valid regardless of the phase and which rows it selects.

Starting at each actual vortex of that row, whose displacement is less than $\tau/2$ in height and sufficiently small in radius, travel vertically in direction $\sigma_n$ to the common height $z_n+\sigma_n\tau$. Since $W_\epsilon=0$ at the vortex, it is strictly negative along the whole segment after departure. At this common height $F_\chi$ is strictly negative with a uniform margin, so the same side estimate as on the cuts gives $W_\epsilon\le-c_4 d(r)$ on the entire horizontal open interval. Consequently all the segments except their initial vortex points and all of the horizontal interval belong to $\mathcal D$. The horizontal path reaches the wall in closure and $U$ is nonzero along the open path. Opposite strict signs of $S$ persist at interior points sufficiently close to successive vortex endpoints. Continuity along the joining segments gives a zero of $S$ inside that component.

To pass to smooth bodies we use the construction and variational convergence in “Passage to a legal smooth solid” of R1697 v2 at the same fixed commit. Here the slit has already been fixed with positive width. Explicitly take small outer offsets of the compact remaining solid including the screen, thicken the roof and round the joins on smaller scales, keeping the two sides parallel on the strips tested above. The meridian material has one indentation opening to the exterior, meets the axis on one interval, and has no enclosed hole. The resulting smooth rotational solid is ball-like with connected boundary and own exterior. The convergence argument there does not depend on the number of propagating modes. In a large fixed ball with exact outgoing spherical boundary operator, the zero-extended Dirichlet spaces lie in the screen space and approximate every smooth test avoiding the screen. Such tests are dense in that space by face trace density and logarithmic cutoffs near the finitely many edge circles, first truncating the function values. The common Gårding bound and volume compactness give strong $H^1$ convergence: otherwise an unbounded subsequence after normalization would have a homogeneous limit, zero by Rellich and continuation through the open slit, contradicting the bound. For the bounded sequence weak convergence to the unique limit follows by test approximation and strong convergence follows by testing against the difference from strong approximants of the limit in the moving spaces.

Interior estimates give smooth convergence near the designated vortices. On the side patches within the strips, translate the slightly shifted straight sides back. Local homogeneous Dirichlet estimates up to the sides give $C^1$ convergence on smaller closed patches from local $L^2$ convergence, since the translated coefficients are uniformly smooth away from the axis and converge. Thus convergence on each full horizontal segment holds after identifying the radial intervals by affine maps. The stream integrals converge near the vortices by this same convergence from the inner side and the solid core. After fixing the screen parameters all inequalities used above have strict margins, including a strict inward derivative at the two endpoints of every signed horizontal segment, so no loss occurs near either endpoint. The vertical derivative bounds and simple zeros persist on their compact interior strips. The wall, floor and full-cut separation is unchanged. For small smooth rotational graph perturbations use side graph coordinates instead of translations. Pullback by smooth diffeomorphisms equal to the identity near the truncating sphere gives continuity by perturbation of the invertible variational operator and the same local boundary estimates. The side walls remain graphs on the tested strips, and the strict signs and separation persist.

# Theorem. Multiple vortex circles at one scattered-amplitude component and separation across rows

## statement
Fix any $k>0$, real unit direction $d$, and only the unit plane wave $p(x)=\exp(ikd\cdot x)$. An obstacle is a nonempty bounded connected open material in three dimensions with compact connected embedded one-sided $C^\infty$ complete boundary and connected own exterior. Its exterior Helmholtz total $U$ at frequency $k$ has zero Dirichlet trace on the entire wall, $v=U-p$ satisfies the three-dimensional Sommerfeld condition and the far coefficient is that of $\exp(ik|x|)/|x|$. For a solid $A$ rotational about an axis parallel to $d$ and meeting the axis in its open material, use the positive-radius meridian exterior with coordinates $(r,z)$, $z=d\cdot x$. Set
\[
 \mathcal D=\{|v_A|>1\},\qquad
 S(r,z)=\int_0^r x\,\Im(\overline{U_A(x,z)}\,\partial_z U_A(x,z))\,dx
\]
using the zero-extended current. A vortex is a zero of $U_A$ with nonzero real Jacobian in this ordered plane, and its index is the sign of this Jacobian. Its adjacent component is defined by relative closure in the open meridian fluid.

For every pair of integers $m\ge1$, $\ell\ge2$ there exists such a smooth ball-like $A$ with at least $m$ distinct components of $\mathcal D$, each having at least $\ell$ distinct vortices in its relative fluid closure. At the designated vortices of each component the index and $S$ have opposite strict signs, alternating in radial order. Each of these components contains a zero of $S$ and contains an open path with one endpoint limiting to the actual wall. The different components stay separate in three dimensions, with vortices generating circles. For this $A$ there is no legal $B$ with $\bar A\subset B$, identical complete complex far field and exactly one eigenvalue strictly below $k^2$ of the axisymmetric Dirichlet problem on $B\setminus\bar A$ counted with multiplicity. The symmetry of $B$ is a consequence of matching. This last implication uses the frozen one-low structure of Parts I and II of research/cb3d-n2sv-20261217/review-boundary/manuscript.md at 04f0aa8b711095db986eb09ecb07950a04cb359b.

In contrast, for the one-propagating-mode chamber of R1697 v2 at that commit, with $\mu_1>0$ as in its large-radius example and $L=(M+1/2)\pi/\sqrt{k^2-\mu_1}$, its first $2m$ designated axial levels give $2m$ distinct adjacent components, for sufficiently large $M$, then sufficiently small positive opening and sufficiently close smooth approximations of the type described there. This separation persists under sufficiently small smooth rotational perturbations. There is no claim that these lists exhaust the vortices or the components.

## proof
Apply Lemmas 2 and 3 with $h=\ell+1$ and Lemma 4, choosing a genuine smooth approximation after fixing the slit. The cuts separate the selected rows and the strict paths join the adjacent components within each selected row all the way to a wall endpoint. Rotating the paths gives access in three dimensions and the rotated cuts separate the same rows. The nonzero stream and index signs follow from Lemma 3 with the convergence in Lemma 4. Lemma 1 applies to any one of these wall-accessible components, eliminating all one-low matches without a rank restriction and without designating a preferred vortex elsewhere in the exterior. The single-mode assertion follows from the comparison in Lemma 3 and the cuts in Lemma 4. The exact incidence enters both the slit forcing and the identity for $|v|^2-1$. Adding an incident field changes that identity, including its threshold term and its longitudinal oscillation. No conclusion about general nested matches follows from these particular examples.


Use AGENTS.md to verify the above proof for the statement.