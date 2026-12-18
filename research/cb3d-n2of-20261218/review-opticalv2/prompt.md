Run_id: 20261218T102401Z_c06542c00e10. Statement: For every $k>0$ and unit direction d, the exact smooth rank-one doublets constructed in the preceding optically calibrated theorem, with distinct midpoints of the materials' axial intervals and no common horizontal reflection, fail the ordered kernel inclusion (K). There is a finite real polynomial R with $R(i)=0$, $N_R=0$ and a nonzero mixed entry of $M_R$. This excludes the physical match even though the trial angular function supplied by the entire mode after normalization passes the reflected-phase and optical tests and the entire field contains the required two axial atoms in its real projection. No realization of the trial far field by a shell pressure is asserted. These examples have exactly one lower axial eigenvalue. The existence assertion includes the calibrated construction through Lemmas 1–5, with the interval in Lemma 4 chosen by the last negative values before the onset of positive values. This is a class exclusion only.. Proof:
# Lemma 1. A family of analytic nodal shells

## statement

Fix $k>0$. Write $\beta\in(0,k)$, $\alpha=(k^2-\beta^2)^{1/2}$, $H=\pi/\alpha$, and $R_i=a_i/\beta$ for the first two positive zeros $a_1<a_2$ of $J_0$. Work in cylindrical coordinates $(\rho,z)$ with the full three-dimensional volume and energy, so meridian integration has weight $2\pi\rho$. Denote the three upper cells by
\[
 I=\{\rho<R_1,\ 0<z<H\},\quad
 L=\{\rho<R_1,\ H<z<2H\},\quad
 D=\{R_1<\rho<R_2,\ 0<z<H\}.
\]
A cell denotes its solid of revolution. The main corner in the meridian is $c=(R_1,H)$.

On each compact parameter interval in $(0,k)$ there are smooth families, for small $\epsilon>0$, of bounded connected coaxial open materials $A,B$ with connected exteriors, analytic embedded connected one-sided walls, $\overline A\subset B$, both meeting the axis. They are symmetric in $z=0$. The shell has a real entire axial Dirichlet mode
\[
 U=-J_0(\beta\rho)\sin(\alpha z)+\epsilon P_\beta,
\]
odd in $z$ and strictly positive on the upper open shell. The limiting upper material of $A$ is $I$, and the limiting upper shell is $L\cup D$, joined for positive $\epsilon$ by a shrinking passage at $c$. Convergence includes eventual membership of compact subsets of the open cells, eventual exclusion away from their closures for the respective regions, and smooth convergence of the walls away from corners. All entire fields used to generate the walls will be finite real linear combinations of
\[
 J_0(\rho\sqrt{k^2-\eta^2})\sin(\eta z),\qquad
 J_0(\rho\sqrt{k^2-\eta^2})\cos(\eta z),\qquad 0<\eta<k. \tag{5}
\]

## proof

One can prescribe arbitrary real values at finitely many distinct meridian points with $z>0$ using the odd functions in (5), and similarly at $z\ge0$ using the even ones. Indeed a linear relation on the evaluation vectors for all frequencies would give a measure on the corresponding circles (points on the axis), extended with odd or even symmetry to their reflections, whose Fourier transform vanishes on the sphere of radius $k$. Use normalized circular measures, taking the half-difference or half-sum on reflected pairs and counting equatorial circles just once. This follows from the angular average formula for $J_0$ and continuity at limiting frequencies. The outgoing fundamental solution convolved with this measure vanishes near infinity by Rellich's lemma, hence throughout the connected complement of the circles and points by continuation. It is locally integrable by local integrability of the fundamental kernel and finiteness of the measure, so vanishes as a distribution. Applying $\Delta+k^2$ kills the measure as well, contradicting a nontrivial relation. The spanning property persists for a finite choice of frequencies locally in the point parameters. On compact parameter intervals use the union of choices in a finite cover, with smooth right inverse $M^t(MM^t)^{-1}$ for the real evaluation matrix $M$.

Choose $P_\beta$ odd with values $1,-1,-1$ respectively at
\[
 c,\quad (R_1,2H),\quad (R_2,H).
\]
The unperturbed field is positive in $L,D$ and negative in $I$ and in the upper right rectangle. Its crossings at the three displayed corners are ordinary nondegenerate saddles by simplicity of the Bessel and sine zeros. At each saddle the unique nearby critical value is $\epsilon$ times the prescribed value plus $O(\epsilon^2)$. In Morse coordinates a small positive critical value joins the two positive sectors, with separate zero arcs on the negative sides, and conversely for a negative critical value. This follows directly by writing the field as the critical value plus $xy$ in local coordinates. The implicit function theorem and the Morse lemma with parameters apply uniformly on compact parameter intervals.

Thus at $c$ the positive sectors join. One negative sector gives the rounded corner of $I$ and the other the reentrant part of the outer wall. At the other two corners the positive cells are cut off from exterior positive sectors. Away from these boxes the simple grid segments persist uniquely by the implicit function theorem. At the equator use $U/z$, analytic and even, with simple radial zeros near $R_1,R_2$. At the axis the zeros near $H,2H$ are simple in $z$, giving smooth analytic graphs in $\rho^2$. More explicitly the inner upper arc runs from near $(0,H)$ along the top and right of $I$ to the equator. The outer upper arc runs from near $(0,2H)$ along the top and right of $L$, across the reentrant bend, along the top and right of $D$ to the equator. The corner resolutions and disjoint thin strips around the remaining segments make these disjoint embedded arcs. They and their reflections give the two nested walls. The bounded sides give the stated legal materials by planar Jordan separation and rotation, with connected unbounded sides. The sign inside the upper shell follows in the boxes and strips by the same description and on the remaining compact pieces by the strict signs at zero perturbation. These arguments also give the asserted convergence. For each fixed $\epsilon>0$ the walls vary smoothly with $\beta$.

# Lemma 2. Spectral separation away from the corner

## statement

Let $m^2$ be the second Dirichlet eigenvalue of the radial operator $-\partial_r^2-r^{-1}\partial_r$ on $(a_1,a_2)$ with weight $r$. There is a number $\beta_*\in(0,k)$ given by
\[
 m^2\beta_*^2+\tfrac14(k^2-\beta_*^2)=k^2 .
\]
Take a sufficiently short closed interval $J=[\beta_-,\beta_+]$ about $\beta_*$ with this point in its interior. For small $\epsilon$ the axial eigenvalue $k^2$ in $A$ is simple throughout $J$. In the shell the first odd axial eigenvalue is $k^2$, simple. On the upper shell write $\lambda_j$ for the axial eigenvalues with Dirichlet walls and Neumann equator (even sector), counted with multiplicity. Then $\lambda_2(\beta_-,\epsilon)< k^2$. In the limiting cell $D$ with Neumann equator the first eigenvalue is below $k^2$ throughout $J$, the second crosses upward at $\beta_*$, and the others are strictly above $k^2$.

## proof

The first radial eigenvalue on $(a_1,a_2)$ is one by the one-sign $J_0$, so $m>1$. We use $m<a_2/a_1$. To check this, multiplication by $\sqrt r$ gives the operator $-\partial_r^2-1/(4r^2)$. With $\ell=a_2-a_1$, comparison on the first two eigenvalues gives
\[
 \ell\ge\pi/\sqrt{1+1/(4a_1^2)},\qquad m^2\le4\pi^2/\ell^2\le4+1/a_1^2 .
\]
The elementary bounds $2<a_1<5/2$ follow from the alternating power series $\sum_{j\ge0}(-1)^j(r^2/4)^j/(j!)^2$, grouping the first two terms and then pairs for $0\le r\le 2$, and taking the upper sum through $j=4$ at $5/2$. Thus $\ell>3$ and $a_2/a_1>2.2>\sqrt{4+1/a_1^2}$.

Separation on $D$ gives the radial levels scaled by $\beta^2$, plus $(j+1/2)^2\alpha^2$ for integers $j\ge0$. This proves the assertion near the crossing. On $L$ with full Dirichlet boundary, $k^2$ is the simple first eigenvalue. For the cylinder obtained by reflecting $I$ across its base and including that base in the interior, the radial levels are $(a_j/a_1)^2\beta^2$ and the vertical levels are $j^2\alpha^2/4$ with indices starting at one in both lists. Thus $k^2$ is simple throughout a short $J$ by $a_2/a_1>m$. Separation uses the regular solution at the axis.

Here and below the spectral convergence used is as follows. Along any $\epsilon\to0$ and $\beta\to\beta_0\in J$, the spectrum of $A$ converges at every fixed axial index to that of the cylinder. The even shell spectrum converges to the direct sum on $L$ and $D$ just described. Reflect first to full three-dimensional domains and use even functions for the even problem. The full limit for the shell consists of $L$, its reflection and the annulus cylinder obtained by reflecting $D$ through its base. For the variational upper bounds approximate any fixed finite set of limit modes in $H^1_0$ by smooth compactly supported tests in the separate components, averaging for symmetry. For the lower bounds extend normalized eigenfunctions by zero into one fixed ball. Bounded energy gives weak $H^1$ compactness and strong $L^2$ compactness. Limits vanish off the closed limit cells. On each open face except the edges the trace is zero by the exterior zero values, so each restriction has zero trace on its whole Lipschitz boundary up to sets of surface measure zero. The resulting direct sum lower bound follows by the min-max principle. Testing inside the cells gives the limit eigenfunction equations. Equivalently for a Neumann equator this uses even reflection. These arguments apply as well after cutting off a fixed small corner sector by a transverse smooth arc with Dirichlet data, when the remaining limit components are Lipschitz. On compact patches of smooth convergence of the walls, convergence of bounded eigenfunctions in $L^2$ gives convergence through one derivative by local elliptic boundary estimates after straightening, and likewise in the interior. No uniform estimates in the shrinking passage are required.

Since $U$ vanishes on the wall of $A$ and is nonzero there in the material, simplicity in $A$ follows by convergence and the gap in the limiting cylinder. Positivity of $U$ on the connected upper shell gives the first odd mode and simplicity by the Dirichlet ground state theorem. The assertion at $\beta_-$ follows by convergence on $D$ and $L$.

# Lemma 3. The opposite inequality and simplicity at a crossing

## statement

For sufficiently small $\epsilon>0$,
\[
 \lambda_2(\beta_+,\epsilon)>k^2.
\]
Throughout $J$ a crossing $\lambda_2=k^2$ has $\lambda_3>k^2$ in the even sector.

## proof

We give the details of both comparisons because convergence to the cells alone leaves a level exactly at $k^2$ on $L$.

Fix a small meridian circle of radius $h$ about $c$, varying its center with $\beta$. Its two cut arcs across the shell are denoted $G_L,G_D$, according to the cell into which each opens. Use the same notation for their rotational surfaces. The region inside the circle in the upper shell is a connected passage $N$ with those two cuts and the two local wall pieces as boundary. Indeed the saddle resolution in Lemma 1 connects the two sectors and the circle meets the continuing grid curves transversely. For fixed small $h$ these cuts converge smoothly up to their endpoints, away from the corner itself. The full Dirichlet first eigenvalue in $N$ is above $k^2$, by the one-dimensional Dirichlet inequality in the vertical slab of thickness $2h$ after zero extension. Take $h$ sufficiently small also for this bound in either limiting cut-off corner sector. Thus the Dirichlet maximum principle holds there at any $\lambda\le k^2$ by testing a wrong-sign part in the energy form.

Suppose first that at $\beta_+$ there is a sequence with $\lambda=\lambda_2\le k^2$ as $\epsilon\downarrow0$. By Lemma 2 the eigenvalues converge to $k^2$, simple in the limiting direct sum and carried by $L$. Choose real normalized eigenfunctions $v$ with positive limit on $L$, zero limit on $D$. Then $v>0$ in the relative interior of $G_L$ for small $\epsilon$. This uses convergence through one derivative near the limiting cut, including the endpoints on smooth wall patches. The limiting positive mode has strictly nonzero inward derivative there by Hopf, and transversality gives strict one-sided derivatives along the cut. Also $\int v U>0$ on the upper shell for small $\epsilon$ by convergence.

Remove the bulk of $L$ at $G_L$, keeping the passage and the bulk of $D$. Call the retained domain $P$. On $P$ solve
\[
 (-\Delta-\lambda)p=0,\qquad
 p=0\ \text{on the walls and }G_L,\qquad
 \partial_n p=|\partial_n U|\ \text{on the equator }E ,
\]
where $n$ always means the outward normal of the domain used. The limiting components are $D$ and the small Dirichlet sector of $L$. Their spectra omit $k^2$ by Lemma 2 at $\beta_+$ and the slab estimate. The mixed problem is thus uniquely solvable for small $\epsilon$ by the fixed-index spectral convergence of Lemma 2 and the variational Fredholm alternative. For clarity, the traces on $E$ have a uniform $L^2$ bound by the $H^1$ norm of the even reflection extended by zero in a fixed ball. The prescribed densities extended by zero on the plane converge strongly in $L^2$ by the explicit smooth fields and converging radii. If the solutions had unbounded $H^1$ norm, normalizing by that norm would give a limit solving the homogeneous problem on the two components, hence zero. Testing by the normalized solutions themselves would then contradict normalization by strong $L^2$ convergence and the trace bound. Compactness and testing on the reflected cells now give convergence to the unique limit solution. On $D$ it is $-U_0$ with $U_0=-J_0(\beta_+\rho)\sin(\alpha z)$, since $\partial_n U_0<0$ in the open equator of $D$. Consequently $p<0$ on the open cut $G_D$ for small $\epsilon$, by the same smooth local convergence and Hopf argument. In $N$ the maximum principle and interior strictness give $p<0$, so $\partial_n p>0$ on the open cut $G_L$ with normal out of $P$.

Green's identity on $P$ gives
\[
 \int_E v|\partial_n U|=-\langle\partial_n p,v\rangle_{G_L}<0 . \tag{6}
\]
Here $v$ has homogeneous Neumann data at $E$, and $p$ extended by zero across $G_L$ is an admissible test for $v$. The displayed cut pairing is the weak normal derivative tested by the trace of $v$, using the prescribed equator data separately. To justify strict positivity even at cut edges, localize a lift of the trace near the cut and multiply it by cutoffs vanishing near the two circular edges. These cutoffs tend to one on the lift in $H^1$ because the lift can be chosen bounded and smooth near the edges for each fixed domain, and a logarithmic transition from distance $s^2$ to $s$ has gradient energy $O(1/|\log s|)$ about a smooth curve in three dimensions. The pairings away from the edges are classical, nonnegative, and bounded below by the strictly positive integral on any fixed closed subpatch in the open cut of positive area. On the other hand on the entire upper shell Green's identity yields
\[
 \int_E v|\partial_n U|=(k^2-\lambda)\int vU\ge0
\]
because $U$ vanishes on the equator with negative outward derivative. This contradicts (6).

Next suppose that there are sequences with $\lambda_2=\lambda_3=k^2$. Passing to a subsequence in $J$, the limit must be at $\beta_*$, since only there can the limiting direct sum have two modes at $k^2$. Choose two real even eigenfunctions $v,w$ at that level, taking fixed orthogonal combinations after subsequence convergence so that their limits are respectively the ground mode in $L$ and the second radial mode with lowest vertical factor in $D$, each zero on the other cell. Take the limit in $L$ positive and that in $D$ positive near the corner. The radial factor has a simple zero at the inner cylinder and no other zero sufficiently near it. Choose the cut radius $h$ accordingly. On the open cuts, for arbitrarily small fixed $\delta>0$ and late indices we have
\[
 v_L>0,\quad |w_L|\le\delta v_L,\qquad
 w_D>0,\quad |v_D|\le\delta w_D ,
\]
where subscripts mean traces. Near each endpoint the ratios are controlled by the same transverse first derivative comparison used above.

For trace $a$ on $G_L$ let $H_L a$ solve the Dirichlet problem at $k^2$ on $N$ with zero data elsewhere, and define $H_D b$ analogously. These lifts exist for the traces used here since the cuts are separated, the original functions vanish on the walls, and the Dirichlet shifted form on $N$ is coercive. Define
\[
 T(a,b)=-\int_N
 \big(\nabla H_La\cdot\nabla H_Db-k^2 H_La\,H_Db\big).
\]
This is positive on nonnegative nontrivial traces used here. Indeed it pairs $a$ with the negative outward derivative of $H_Db$ on $G_L$ by the weak equation. The maximum principle and Hopf give strict positivity, with edges handled by the cutoff argument of (6). In particular $|T(w_L,v_D)|\le\delta^2 T(v_L,w_D)$ by bilinearity and positivity, writing traces bounded in absolute value by a positive trace as differences of two nonnegative traces with that sum.

But $T(v_L,w_D)=T(w_L,v_D)$. To see this, test the equation for $v$ by $w$ on the bulk of $L$ joined to $H_Lw_L$ on $N$ and zero elsewhere, and subtract the equation for $w$ with the analogous test formed from $v$. The bulk terms cancel, as do the two terms with lifts from the same cut, since each solution in $N$ is the sum of its two lifts. This equality is impossible for $\delta<1$. This proves simplicity at the crossing.

# Lemma 4. Removing the common reflection

## statement

For any sufficiently small fixed $\epsilon$ one can perturb these fields within (5) so the analytic nested nodal walls have different midpoints of their axial material intervals, the material eigenvalue at $k^2$ in $A$ is simple, and at an appropriate $\beta$ the shell has precisely
\[
 \lambda^{\rm ax}_1<\lambda^{\rm ax}_2=\lambda^{\rm ax}_3=k^2<\lambda^{\rm ax}_4 .
\]

## proof

First choose a closed subinterval of $J$ with $\lambda_2<k^2$ at the left, $\lambda_2>k^2$ at the right, and $\lambda_3>k^2$ throughout, using even eigenvalues. For fixed small $\epsilon$, write $F_0(\beta)=\lambda_2(\beta,\epsilon)-k^2$ in the even sector. Put
\[
 r=\inf\{\beta\in J:F_0(\beta)>0\},\qquad
 l=\sup\{\beta\in J:\beta<r,\ F_0(\beta)<0\}.
\]
Continuity and the two strict endpoint signs give $\beta_-<l\le r<\beta_+$. We have $F_0(r)=0$ by the definition of r, $F_0(l)=0$ by the definition of l if $l<r$, and neither sign is possible in $(l,r)$. Lemma 3 therefore gives the strict gap $\lambda_3>k^2$ on the entire compact interval $[l,r]$, including when it is a singleton. By continuity this holds on a neighborhood of that interval. Choose a left endpoint slightly less than l with $F_0<0$ and a right endpoint slightly greater than r with $F_0>0$ inside that neighborhood. Such points exist arbitrarily close to l and r by their definitions. This choice allows earlier zeros at which the eigenvalue merely touches the level and returns below it. Here the eigenvalues are continuous by pulling forms back under smooth wall variations, using symmetric diffeomorphisms and the min-max principle. The full shell has simple axial ground state strictly below the odd ground level $k^2$ by positivity and simplicity of the ground state. The next odd level is strictly higher. Thus on the chosen compact interval the full axial first and fourth levels are separated strictly below and above $k^2$ respectively. The sum of the second and third minus $2k^2$ has opposite signs at the ends.

For fixed $\epsilon$ the odd function $U$ has an ordinary saddle at each of its two wall intersections with the equator. In fact $U/z$ has a simple radial zero there. Write their radial coordinates as $b_A,b_B$, and the north pole heights as $t_A,t_B$. Use even functions in (5) interpolating at
\[
 (b_A,0),\quad (b_B,0),\quad(0,t_A),\quad(0,t_B).
\]
Take $F$ with values $(0,0,1,0)$ and $F_A,F_B$ with the first two coordinate unit vectors as values. The choices may be smooth throughout the interval by Lemma 1. Form
\[
 V=U+sF+y_A F_A+y_B F_B .
\]
The two critical points near the equatorial saddles vary smoothly for small parameters. The derivative of their two critical values with respect to $(y_A,y_B)$ at zero is the identity because spatial gradients vanish there. The derivative with respect to $s$ is zero. Thus uniquely near zero one can take $y_A,y_B=O(s^2)$ smoothly to keep both critical values zero, uniformly on the compact interval. The transverse crossings persist by the Morse lemma with parameters. Follow the branch close to the original wall tangent at each crossing. Away from these crossings the wall zeros were regular by the construction in Lemma 1. Hence the branches fit the unique nearby regular-wall continuations and give analytic walls smoothly close to the original ones for fixed $\epsilon$, preserving their topology, nesting and axis intersections.

At the two poles of $A$ the first derivatives of their heights in $s$ are both $-1/U_z(0,t_A)$ by evenness of $F$ and oddness of $U$. At the poles of $B$ both derivatives are zero. The midpoints thus differ for uniformly small nonzero $s$, so a common horizontal reflection is impossible. The simple level in $A$ stays simple since $V$ supplies it and the adjacent gaps persist. The shell level $k^2$ remains present by $V$, and the strict first and fourth inequalities and opposite signs of the endpoint sums persist by continuity, now for the full axial spectra. Choose $\beta$ giving zero for the sum of levels two and three minus $2k^2$. As one of them is $k^2$, both are. This proves the claim.

# Theorem. Nonempty real rank-one shells excluded by the incident atoms

## statement
For every $k>0$ and prescribed direction $d$ there are legal smooth coaxial axis-touching strictly nested materials without a common horizontal reflection, with exactly one lower axial shell eigenvalue and a double axial shell eigenvalue at $k^2$. On that real doublet the map
\[
 v\longmapsto -\frac1{4\pi}\int_{\partial B}e^{-ik\omega\cdot x}\partial_{\nu_B}v\,dS_x,\qquad |\omega|=1 ,
\]
has real rank exactly one. Its kernel is spanned by the restriction of a real entire field of the form (5) with no axial endpoint frequencies. The two complete complex far fields for the coefficient-one plane $e^{ikd\cdot x}$ cannot coincide. These are excluded geometries, not counterexamples to uniqueness.

## proof
Use Lemma 4 with the axis along $d$. The field $V$ belongs to the kernel by Green's identity in $B$. For any real kernel vector $v$, the shell Green identity against planes makes the corresponding inner-wall plane integrals zero as well, using the normal out of $A$. The single layer with outgoing kernel $e^{ik|x-y|}/(4\pi|x-y|)$ and density $\partial_{\nu_A}v$ is zero in the connected exterior by Rellich and continuation. By continuity and the exterior-minus-interior normal derivative jump equal to minus this density, its interior restriction is a Dirichlet eigenfunction in $A$ with the prescribed normal derivative. The assignment is injective since zero trace and normal derivative on the inner wall give zero shell solution by extension by zero and continuation. Simplicity in $A$ forces a one-dimensional kernel.

If a physical match existed, the exterior totals would agree in the exterior of $B$ by Rellich. Their axial symmetry follows from uniqueness of the exterior problem. The two real components of $U_A$ on the shell are independent, since a vanishing projection would vanish throughout the exterior by continuation, contrary to the nondecaying sinusoid on the remote axis with a decaying scattered term. They therefore span the doublet. Some nonzero real combination equals $V$ on the shell, hence throughout the exterior of $A$ by real analytic continuation. On the positive axis this says that a finite sum of sines and cosines with frequencies strictly between zero and $k$ equals a nonzero real sinusoid of frequency $k$ plus $O(1/z)$. Multiplying by $e^{-ikz}$ and averaging from a fixed sufficiently large height to $T$ gives zero in the limit on the left and a nonzero limit on the right. This contradiction uses the exact fixed incident plane. No general exclusion for other rank-one shells follows.

# Lemma 5. Exact optical calibration with a shifted polynomial density

## statement

Use the nonsymmetric family from Lemma 4 on its whole final closed parameter interval, with the small nonzero $s$ fixed. Write $V_\beta$ for its real generating field. Fix $t_0$ so high above a common enclosing ball that the point $x_0=t_0d$ is exterior to all walls even after small perturbations, and take $kt_0\in2\pi\mathbb Z$. Put
\[
 K_\mu(x)=J_0(k\rho\sqrt{1-\mu^2})e^{ik\mu z},\qquad
 \mathcal J h(x)=-\frac{k}{2}\int_{-1}^1 K_\mu(x)h(\mu)\,d\mu .
\]
There are arbitrarily close perturbations on the enclosing ball of the generating fields, preserving the nodal walls up to arbitrarily small smooth deformation, of the form
\[
 v=\tau\cos(kz)+\mathcal J h,\quad \tau>0,\qquad
 h(\mu)=e^{-ikt_0\mu}P(\mu),\quad P(-\mu)=\overline{P(\mu)}\quad(\mu\in\mathbb R), \tag{7}
\]
where $P$ is a polynomial, and
\[
 h(1)=h(-1)>0,\qquad 2\tau\Re h(1)=k\int_{-1}^{1}|h|^2\,d\mu. \tag{8}
\]
The perturbed fields and walls can be chosen continuously in $\beta$. Closeness can be required in any fixed finite number of spatial derivatives.

## proof

Recall that $V_\beta$ has two nondegenerate zero saddles on the walls, from the two former equatorial crossings, and otherwise the wall zeros are regular. Begin with the family $V_\beta+y_1 F_A+y_2 F_B$, using the two even correcting fields of Lemma 4 and $y$ in a small closed ball about zero. Its two critical values have a uniformly invertible derivative in $y$ at zero, since this derivative was the identity before the small symmetry breaking. All frequencies are strictly interior and uniformly separated from the endpoints. The fields are finite sums of $K_t$ with coefficients at $-t$ conjugate to those at $t$, where $t=\eta/k$ or $-\eta/k$.

We first approximate this family by $\mathcal J h_0$ with $h_0=e^{-ikt_0\mu}P_0$ and $P_0$ a reflection-conjugate polynomial vanishing at both endpoints. For a summand $b K_t$ put in $P_0$ the term
\[
 -\frac{2b}{k}e^{ikt_0t}
 \frac{(1-\mu^2)(1-(\mu-t)^2/4)^n}
 {\int_{-1}^{1}(1-u^2)(1-(u-t)^2/4)^n\,du}.
\]
The paired terms give the stated reality symmetry. Each normalized nonnegative polynomial concentrates at $t$, uniformly on the compact range of $t$. Indeed the numerator decays exponentially off any fixed neighborhood, while the denominator is bounded below by a positive multiple of $n^{-1/2}$ by integrating within $n^{-1/2}$ of $t$. This proves convergence uniformly on the ball with all required spatial derivatives by uniform continuity of the kernels. The same holds for the first parameter derivatives in $y$ by linearity. The fixed shift in the exponential is harmless here.

Choose $\tau>0$ small and $n$ large so that adding $\tau\cos(kz)$ to this approximation still gives any required closeness. Fix them for the next step. Put $\chi_N=e^{-ikt_0\mu}\mu^{2N}$ and
\[
 A=\int|h_0|^2,\qquad B_0=\Re\int\overline{h_0}\chi_N,\qquad C=\int|\chi_N|^2 ,
\]
with all integrals on $[-1,1]$. The scalar $A$ here is local notation for a norm, not a material. It is strictly positive uniformly, since the approximated fields are nonzero on the ball uniformly for small $y$ by compactness. Take
\[
 M=\frac{k A}{\tau-k B_0+\sqrt{(\tau-k B_0)^2-k^2 AC}},\qquad h=h_0+M\chi_N .
\]
Indeed $B_0,C\to0$ uniformly, as do the $y$ derivatives of $B_0$, and $A$ and its first $y$ derivatives are bounded for fixed $n$. Thus for large $N$ the radical is strictly positive, $M>0$, and $M$ and its first $y$ derivatives are uniformly bounded. Since $\chi_N(\pm1)=1$, (8) holds exactly by the quadratic equation $k C M^2-2(\tau-k B_0)M+k A=0$. The additional field and its required derivatives tend uniformly to zero by $\int|\chi_N|\to0$. Increasing $N$ after choosing $\tau,n$ avoids any need for uniform estimates as $\tau\to0$.

All approximations are therefore small also in the first $y$ derivatives of the two critical values, since the Hessians at the original saddles are invertible and the spatial gradients vanish there. The implicit function theorem, uniformly by compactness, solves the two critical value equations with $y$ close to zero continuously in $\beta$. More explicitly, the fixed point map subtracting the new critical value vector multiplied by the inverse original derivative at zero is a contraction of a small closed ball into itself, first shrinking the ball and then making the approximations sufficiently accurate. This keeps (8) because the calibration held for every $y$. The saddle branch selection and regular-wall continuation of Lemma 4 give the required nearby walls. Smooth closeness follows by taking sufficiently many derivatives in the approximation and applying the Morse lemma with parameters at the crossings. One may interpolate between the original and new fields, correcting their critical values throughout by the same argument, to follow the same branches.

# Theorem. Exact doublets with both incident atoms and optical normalization

## statement
For every $k>0$ and prescribed direction $d$ there are strictly nested legal analytic coaxial axis-touching pairs with different axial midpoints, exactly one lower axial shell eigenvalue and an exact double axial shell eigenvalue at $k^2$, on which the wall plane-integral map has real rank exactly one. Its kernel is spanned by a real entire field (7) satisfying (8). Dividing this field by $\tau$ gives precisely the real part of the coefficient-one plane plus a smooth Herglotz correction. The amplitude predicted by that correction, $f_*=i h/\tau$, has nonzero forward and backward values, reflection-conjugate symmetry up to a constant phase and exact optical equality $2\Im f_*(1)=k\int_{-1}^1|f_*|^2\,d\mu$. Nevertheless the pair is excluded by a four-point determinant on the actual shell, and its complete complex far fields for this plane differ.

## proof
Take the perturbations of Lemma 5 sufficiently small to keep the uniform separation of the first and fourth axial shell eigenvalues from $k^2$, the opposite endpoint signs of the sum of the second and third minus $2k^2$, the simple level in the inner material, and the different midpoints. All these properties persist by the compact-interval argument of Lemma 4. The level $k^2$ is present in the shell and the inner material at each parameter by (7), since the field is nonzero and solves Helmholtz. Choose a zero of the eigenvalue sum minus $2k^2$ as before. The kernel and rank argument of the preceding theorem applies verbatim using $v$ in place of $V$.

For the optical interpretation, a real shell mode $w$ has
\[
 g_w(\omega)=-(4\pi)^{-1}\int_{\partial B}e^{-ik\omega\cdot y}\partial_{\nu_B}w(y)\,dS_y,\qquad \mu=\omega\cdot d .
\]
The imaginary kernel of the outgoing single layer applied to this real pressure is $\mathcal J g_w$, by spherical averaging. In a hypothetical match write $\phi=\Re(\xi U_A)$ on the shell for the kernel projection with $|\xi|=1$ and $\psi=\Im(\xi U_A)$. Thus $\phi=bv$ for some nonzero real $b$. The exterior zero-extension formula $U_A^0=e^{ikz}-S_A^+\partial_{\nu_A}U_A$ follows by comparing distributional sources and imposing outgoing uniqueness. The layer of the real kernel density has zero far field and vanishes outside $A$ by Rellich, using shell Green transfer of $g$. Consequently on the shell
\[
 bv=\Re(\xi e^{ikz})+\mathcal J g_\psi,\qquad f=i\bar\xi\,g_\psi .
\]
The first equality continues to all space. Comparing the endpoint atoms gives $\xi=b\tau=\pm1$ and hence $g_\psi=b h$, since on the axis these are Fourier transforms of finite measures on $[-1,1]$ and the densities are continuous. Injectivity here also follows by differentiating at zero and polynomial approximation. The forced amplitude would be $f_*$ as claimed. Equation (8) gives its optical equality and $f_*(-\mu)=-\overline{f_*(\mu)}$. This identifies the physical normalization of the trial correction without attributing it to any wall pressure.

In fact take any real mode $w$ independent of $v$. The angular function $g_w$ cannot be a nonzero scalar multiple of $h$. Otherwise the outgoing field minus the single layer on $B$ with this density (that is, the field $-S_B^+\partial_{\nu_B}w$) would have the same amplitude, up to that scalar, as
\[
 4\pi P(\partial_z/(ik))\,
 \frac{e^{ik|x-x_0|}}{4\pi|x-x_0|}.
\]
This follows by differentiating the outgoing expansion with constant coefficients, or directly by differentiation of the kernel. Rellich and continuation in the connected exterior punctured at $x_0$ give equality up to the same scalar. The layer is smooth near $x_0$, whereas the displayed multipole has a pole there. On the upward axis ray from $x_0$ the highest derivative of order $\deg P$ contributes a nonzero term of order $|x-x_0|^{-1-\deg P}$, impossible.

It follows that the real columns $\cos kz,\sin kz,\mathcal J g_w,v$ are independent on the open shell. A dependence would extend everywhere, then separate into its endpoint masses and its continuous density on the axis. The latter is a linear combination of $g_w$ and $h$, two nonzero nonproportional functions. Thus all coefficients must vanish. The evaluation vectors span $\mathbb R^4$, so four actual shell points give a nonzero determinant. In a match the preceding formula for $bv$ would put $v$ in the span of the other three columns because $\psi$ belongs to the real doublet and $g_v=0$. This is the announced exclusion. The trial angular amplitude meets the stated symmetry and optical tests but cannot be supplied by the same shell.

# Lemma 6. What the mixed ordered entries detect in the rank-one case

## statement

Take an axial shell with a real basis $(v,w_1)$ at $k^2$ with $g_v=0$ and $g=g_{w_1}\ne0$ as functions, using the far transforms just defined. Suppose on the shell
\[
 v=a\cos(kz)+b\sin(kz)+\mathcal J h
\]
with real constants and smooth reflection-conjugate h. This representation is an extra premise here. Set $E=\partial_z/k$, $w=1-\mu^2$, $T=1+E^2$, $A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2$ and $L=-\partial_\mu(w\partial_\mu)$. For a real polynomial R use
\[
 D_R=-A_0 T R(E)/4,\qquad
 M_R(i,j)=\frac1{4\pi}\int_{\partial B}\partial_{\nu_B}v_i D_R v_j\,dS,\qquad
 N_R(i,j)=-\tfrac14\int_{-1}^1 w\overline{L g_i}g_j R(i\mu)\,d\mu ,
\]
where $(v_1,v_2)=(v,w_1)$, and the i in $R(i\mu)$ is the imaginary unit. The following are equivalent.
* For every R with $R(i)=0$ and $N_R=0$ the two mixed entries $M_R(1,2),M_R(2,1)$ vanish.
* $h$ is a real multiple of g.

This does not test the remaining diagonal entry.

## proof

For real solutions write $[u,z]=(4\pi)^{-1}\int(u\partial_\nu z-z\partial_\nu u)$ using an interior surface parallel and close to B, oriented outward. The integral agrees with that on B by Green's formula. Transferring a rigid-motion generator from one slot to the other negates it: simultaneously applying the small rigid motion to both arguments gives the flux through the moved surface, unchanged by the divergence identity in a shell collar. Differentiate at zero. Thus the formal transpose reverses products and negates generators. It follows that
\[
 M[D]_{ij}=-[v_i,Dv_j]=-M[D^t]_{ji},\qquad D_R^t=-R(-E)T A_0/4.
\]
On the averaged plane $K_\mu$, $E$ acts by $i\mu$ and $A_0 K_\mu=L_\mu K_\mu$ by rotation invariance of the plane kernel under simultaneous rotation of x and direction, followed by azimuthal averaging. Both $D_R$ and $D_R^t$ kill the endpoint planes when $R(i)=0$. For the transpose, evaluate $L_\mu(wR(-i\mu)K_\mu)$ at the endpoints after taking the outer x derivatives, using the double zero of $wR(-i\mu)$ there. In the regular density part use self-adjointness of L under cosine integration with the endpoint weight vanishing. Also $(4\pi)^{-1}\int_{\partial B}\partial_\nu w_1 K_\mu\,dS=-\bar g(\mu)$. These give
\[
 M_R(2,1)=-\tfrac{k}{8}\int w\overline{Lg}\,h R(i\mu)\,d\mu,\qquad
 M_R(1,2)=\tfrac{k}{8}\int w\bar g\,(Lh) R(-i\mu)\,d\mu.
\]
If $h=\gamma g$ with real $\gamma$, these are opposite multiples of the sole possibly nonzero N entry (the second integral uses conjugation, and that N entry is real).

Conversely restrict to $R(X)=(1+X^2)S(X)$ for real polynomials S. If $Lg\not\equiv0$, vanishing of $M_R(2,1)$ on the kernel of the real scalar $N_R(2,2)$ implies that the former functional is a real multiple of the latter. Thus for some real $\gamma$
\[
 \int w^2\overline{Lg}\,(h-\gamma g) S(i\mu)\,d\mu=0
\]
for all S. Testing monomials and dividing by powers of i gives zero density by polynomial approximation. The function g is analytic in cosine through the poles by its compact plane integral and axial symmetry, so the isolated zeros of $Lg$ cause no loss by continuity. If $Lg\equiv0$, smoothness implies g is constant and nonzero. Then N is zero and $M_R(1,2)=0$ forces $Lh=0$ by the same polynomial argument. Both constants are real by reflection. This proves the equivalence.

# Theorem. An exact ordered exclusion even with the prescribed atoms and optical balance

## statement
For every $k>0$ and unit direction d, the exact smooth rank-one doublets constructed in the preceding optically calibrated theorem, with distinct midpoints of the materials' axial intervals and no common horizontal reflection, fail the ordered kernel inclusion (K). There is a finite real polynomial R with $R(i)=0$, $N_R=0$ and a nonzero mixed entry of $M_R$. This excludes the physical match even though the trial angular function supplied by the entire mode after normalization passes the reflected-phase and optical tests and the entire field contains the required two axial atoms in its real projection. No realization of the trial far field by a shell pressure is asserted. These examples have exactly one lower axial eigenvalue. The existence assertion includes the calibrated construction through Lemmas 1–5, with the interval in Lemma 4 chosen by the last negative values before the onset of positive values. This is a class exclusion only.

## proof

In the chosen basis on these shells h is not proportional to g by the exterior point singularity argument above. The contrapositive of Lemma 6 produces R. The change of real basis acts by simultaneous congruence on M and N. To see directly why this rules out the match, the two true components would form a real basis and their combination with coefficients c would have outgoing amplitude $g_{\rm col}^t c$ for $g_{\rm col}=(0,g)^t$. The field $D_R U_A$ is outgoing, because T kills the incident wave before the rotations. Its amplitude is $-L(wR(i\mu)g_{\rm col}^tc)/4$, zero at both poles by the double zero. Consequently the brackets of $U_A$ and $\bar U_A$ against $D_R U_A$ at infinity are respectively zero and $ik c^* N_R c=0$. Indeed an outgoing pair has zero bracket, conjugating the first wave gives $ik$ times the Hermitian cosine integral from radial differentiation, and the two incident pairings are minus the backward and forward amplitudes by the plane-wave Green formula. These evaluations use the differentiable far expansion from a fixed enclosing sphere and integration by parts in cosine. On B these same brackets are $-c^t M_R c$ and $-c^* M_R c$. Since $c,\bar c$ are independent and M real, this forces $M_R=0$, a contradiction. Neither the existence of the doublet nor optical balance alone supplies the mixed entries.


Use AGENTS.md to verify the above proof for the statement.