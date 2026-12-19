Run_id: 20261219T051009Z_7284d7a38129. Statement: At every prescribed frequency and direction, the construction of Lemmas 1–4 above can be made so that the smooth background obstacle itself has four ordered alternating pressure signs of a single projection on the side of its indentation. It simultaneously exhibits the two opposite current signs of Lemma 4. Consequently it cannot be either material of an axial strictly nested match of exactly one lower axial shell eigenvalue, irrespective of the real rank. The exclusion uses only the frozen pressure order and span facts and does not use the ordered-window transfer premise in the previous theorem. The conditional fixed-material test of Lemma 5 is also valid without referring to any approximation sequence.. Proof:
# Lemma 1. A nonconstant pressure phase jet on a flat cap

## statement
Let $D_H=\{\rho<2,-H<z<0\}$ be the closed-off reference cylinder (we use its open interior as material), $H>0$. Use the sole plane $e^{ikz}$, exterior Dirichlet total and outgoing correction in three dimensions. At the center of the top face write the exterior vertical derivative as
\[
 q(\rho)=q_0+q_2\rho^2+O(\rho^4).
\]
There are parameters with $\Im(\bar q_0 q_2)\ne0$ in every nonempty open subset of the positive $(H,k)$ quadrant.

## proof
Here and below the nonsmooth cylinders are auxiliary Lipschitz domains. We detail the usual exterior solution facts used for this approximation. Enclose the domain in a fixed large sphere locally in the parameters. On the sphere use the outgoing Dirichlet-to-Neumann operator $\Lambda$ with radial derivative. On the region between the boundaries the weak form for the total, on $H^1$ functions of zero obstacle trace, is
\[
 \int \nabla U\cdot\nabla\bar v-k^2 U\bar v
       -\langle\Lambda U,v\rangle
 =\langle(\partial_r-\Lambda)e^{ikz},v\rangle .
\]
The sphere of radius R has multipliers $k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)$ with value $-(l+1)/R$ at zero, bounded in modulus by $C(1+l)$ locally, with real parts bounded above independently of l. They depend analytically in operator norm $H^{1/2}\to H^{-1/2}$ near each real $k\ge0$. Indeed after removing the leading constant times $x^{-l-1}$, the finite Hankel formula gives $e^{ix}$ times a polynomial of degree l with coefficients
\[
 \frac{(-2i)^j}{j!}\prod_{s=0}^{j-1}\frac{l-s}{2l-s},\qquad 0\le j\le l .
\]
The normalized functions converge locally uniformly to 1, also with derivatives, by the exponential majorant. For finitely many low orders use the Wronskian at positive x and normalization at zero. This also gives $\Lambda'(0)$ constant-valued since the normalized derivative at zero vanishes for $l\ge1$. Trace compactness into surface $L^2$ and volume compactness give coercivity up to a compact term. Outgoing uniqueness by Rellich (decaying uniqueness at zero) gives invertibility. This argument applies to compactly supported forcing as well. In varying H one may pull back by a vertical stretch near the cylinder, smoothly localized away from the enclosing sphere. For small relative changes use identity plus a scalar multiple of a smooth vector field equal to $z e_z$ near the cylinder. The forms and the inverse are locally analytic. The flat patch stays fixed. Analyticity of the jet follows by local Dirichlet regularity or odd reflection and interior estimates. In the pulled-back coordinates near the patch the operator has constant coefficients analytic in H, with a scaled vertical derivative. For instance the convergent analytic dependence in $H^1$ persists in higher interior norms by applying local elliptic estimates to the equation (also for nearby complex parameters, by small perturbation of the principal part), and Cauchy integration on smaller parameter neighborhoods. Rotation invariance gives the displayed expansion.

Let $w_H$ be the static solution with limiting constant one, and $v_H$ the static exterior solution zero on the cylinder with $v_H-z$ decaying. Differentiating the weak equation at zero shows
\[
               \partial_k U|_{0}=i v_H+c_H w_H
\]
for a constant $c_H$. Indeed the first derivative of $k^2$ vanishes, and after subtracting $i v_H$ the only boundary source is $\Lambda'(0)(w_H-1)$, a constant on the sphere, while the source for $w_H$ is the nonzero constant $1/R$. Thus the derivative of $\Im(\bar q_0 q_2)$ at zero is the real two-by-two determinant of the pressure jets (constant and quadratic coefficients) of $w_H,v_H$.

These static jets tend as $H\downarrow0$ to the jets of the thin disk solutions. For clarity use the capacitary potential of the radius-two disk. In oblate coordinates $\rho=2\sqrt{1+\xi^2}\sqrt{1-\mu^2}$, $z=2\xi\mu$, $\xi>0$, $|\mu|\le1$, the static total $w_0=(2/\pi)\arctan\xi$ equals zero continuously on the disk and tends to one at infinity. It is harmonic off the disk since for a function of $\xi$ the Laplacian there is $\partial_\xi((1+\xi^2)\partial_\xi)/(4(\xi^2+\mu^2))$, with regular extension on the exterior axis. Its top derivative on the disk interior is $2/(\pi\sqrt{4-\rho^2})$. The other total is $v_0=z$. By maximum principle on the cylinder exterior,
$\|w_H-w_0\|_\infty\le\sup_{\partial D_H}|w_0|\to0$ and $\|v_H-z\|_\infty\le H$. Odd reflection near the common top patch gives jet convergence. The limiting determinant is nonzero since the second top derivative profile is constant 1 and the first has a nonzero quadratic coefficient. Consequently the analytic determinant cannot vanish identically on the connected positive quadrant. This proves the assertion.

# Lemma 2. Transfer through a small centered disk

## statement
Inside the cylinder of Lemma 1 take the empty chamber $C=\{\rho<1,-L<z<0\}$ with $0<L<H$. At the top allow communication through the disk $\rho<\epsilon$, leaving a zero-thickness Dirichlet screen on the rest of the chamber top. This auxiliary model means that the exterior of $D_H$ and the chamber have common trace on the aperture, zero on the remaining material surfaces and screen, and the same vertical derivative weakly across the aperture. Use axial fields. Let $j_l$, $l=1,2,\ldots$, be the increasing positive zeros of the ordinary Bessel function $J_0$. Assume
\[
 j_1<k<j_2,\qquad \beta=\sqrt{k^2-j_1^2},\qquad \sin(\beta L)\ne0 .
\]
Then for small $\epsilon$ the coupled solution exists and its aperture trace $u_\epsilon$ has the following expansion. Write $x'\in\mathbb R^2$ and $X=x'/\epsilon$. On the unit disk let $\mathcal H$ be the closed space of $H^{1/2}(\mathbb R^2)$ functions supported in the closed disk. Let $\mathcal A$ be twice the form of the Fourier multiplier $|\xi|$ on this space. Let $F_0=1,\ F_2=|X|^2$ as dual elements on the disk. There are real functions $P_\epsilon,Q_\epsilon$ converging in $\mathcal H$ to $\mathcal A^{-1}F_0,\mathcal A^{-1}F_2$ respectively, for which
\[
 u_\epsilon(\epsilon X)=\epsilon\big(q_0 P_\epsilon+
             \epsilon^2 q_2 Q_\epsilon+O_{\mathcal H}(\epsilon^3)\big). \tag{R1}
\]

## proof
Use zero extension and the unitary Fourier transform. The norm from the form of $|\xi|$ controls $L^2$ on $\mathcal H$: the Fourier transform is bounded by a constant times the $L^2$ norm by the fixed support, so a sufficiently small low-frequency disk contains at most half the squared norm. This gives equivalence to the $H^{1/2}$ norm and invertibility of $\mathcal A$ by coercivity. Smooth functions compactly supported inside the disk are dense, first shrinking the support by dilation, then smoothing. All data and constructions can be restricted to the axial subspace without changing the inverse applied to axial data. Dirichlet solutions with specified aperture trace are well-defined separately by the exterior problem and by the axial chamber spectral condition, since the separated chamber eigenvalues are $j_l^2+(n\pi/L)^2$, $n\ge1$.

Let $\mathcal T_\epsilon$ be the sum of the two outward-from-fluid normal derivative maps for homogeneous solutions with the prescribed aperture trace, zero elsewhere on those walls and outgoing in the unbounded fluid. The unperturbed exterior total contributes $-q$ in this convention, so $\mathcal T_\epsilon u_\epsilon=q$. For data $u(x')=P(x'/\epsilon)$, test against $Q(x'/\epsilon)$ and divide the boundary pairing by $\epsilon$. The resulting operator $\mathcal A_\epsilon$ on the unit disk is $\mathcal A+O(\epsilon)$ in norm to its dual and has imaginary part $O(\epsilon^3)$ (real and imaginary operator parts refer to real data).

Here are the estimates. In each half-space the outgoing extension has transverse Fourier multiplier $\exp(-|z|\sqrt{|\xi|^2-k^2})$ with negative imaginary square root on the propagating side. This follows by the one-dimensional transformed equation with outgoing choice, or from the Poisson kernel $-2\partial_{|z|}(e^{ik|(x',z)|}/(4\pi|(x',z)|))$. The latter follows by Fourier transformation of the outgoing fundamental solution, or by differentiating its one-dimensional Green function. The outward normal multiplier at the boundary after scaling the form is $\sqrt{|\xi|^2-\epsilon^2 k^2}$, differing from $|\xi|$ by at most $C\epsilon$ everywhere, with imaginary part supported on a disk of radius $\epsilon k$. The Fourier supremum estimate above yields $O(\epsilon^3)$ for the imaginary form. To pass to either actual region, multiply the half-space extension by a smooth cutoff equal to one near the aperture and supported in a fixed small ball centered at zero where the relevant fluid is a half-ball. On the transition annulus the extension and its fixed derivatives are $O(\epsilon^2\|P\|_{\mathcal H})$ by the smooth separated Poisson kernel and $L^1$ of the scaled data. The commutator is a volume forcing of this order. The correction with homogeneous Dirichlet data has local $H^1$ norm of this order by the fixed resolvent bounds, hence normal derivative of this order near the aperture by flat patch regularity. Its contribution to the rescaled form is $O(\epsilon^3)$ by the area and division factor. These estimates extend by density. They prove the norm assertions, including the presence of the screen by use of the two separate flat Dirichlet problems.

The real part of $\mathcal A_\epsilon$ has a uniformly bounded inverse by perturbation. Apply this real inverse to $F_0,F_2$ to define $P_\epsilon,Q_\epsilon$. The complex inverse differs by $O(\epsilon^3)$. The rescaled right hand side is $\epsilon(q_0 F_0+\epsilon^2 q_2 F_2+O(\epsilon^4))$, proving (R1). Uniqueness also follows directly by outgoing flux, zero exterior field and Cauchy uniqueness through the open aperture.

# Lemma 3. Opposite strict currents in a single open axis segment

## statement
One can choose $H,L,k$ in Lemma 2, with $\Im(\bar q_0 q_2)\ne0$, such that for all sufficiently small positive $\epsilon$ the resulting axial chamber field at two fixed interior heights has strictly opposite values of the sign of $\Im(\bar U\,\partial_z U)$. This means signs at two points of the same geometrically free axial interval. It does not require a nonvanishing complex field on the entire interval.

## proof
Use depth $t=-z$. Let $\phi_l=J_0(j_l\rho)/(\sqrt\pi |J_1(j_l)|)$ be orthonormal radial disk modes with physical area and $c_l=\phi_l(0)^2$. The top-to-depth multipliers are
\[
 H_1(t)=\frac{\sin(\beta(L-t))}{\sin(\beta L)},\qquad
 H_l(t)=\frac{\sinh(\alpha_l(L-t))}{\sinh(\alpha_l L)},\
 \alpha_l=\sqrt{j_l^2-k^2}\quad(l\ge2).
\]
The real kernel taking the aperture trace to the axis at depth t is
\[
 \sum_l c_l H_l(t)J_0(j_l\rho)
       =A(t)-\tfrac14\rho^2 B(t)+O(\rho^4),\quad
 A=\sum_l c_l H_l,\quad B=\sum_l c_l j_l^2 H_l .
\]
This expansion and its first t derivative are uniform on compact interior depth intervals by exponential convergence. Here $j_l\sim\pi l$, $c_l=O(l)$ by the standard large-argument Bessel asymptotics at its simple zeros, and real-argument derivatives of $J_0$ are bounded at any fixed order by the angular plane average. Separation of variables with the given top trace justifies the kernel by the disk spectral expansion and interior convergence.

Write $a_i=\int F_iP_\epsilon$ and $b_i=\int F_iQ_\epsilon$ for $i=0,2$, in unit disk area. The determinant $a_0 b_2-a_2 b_0$ tends to a strictly positive value by positive definiteness of the Gram matrix for two independent dual elements with the inverse of $\mathcal A$. Inserting (R1) and changing variables, divide the axial field by $\epsilon^3$. Its coefficients on $A,B$ respectively are
\[
 x=q_0 a_0+\epsilon^2 q_2 b_0+O(\epsilon^3),\qquad
 y=-\tfrac14\epsilon^2\big(q_0 a_2+\epsilon^2 q_2 b_2+O(\epsilon^3)\big).
\]
The remaining field is $\epsilon^4 q_0$ times a real uniformly $C^1$ bounded function plus $O_{C^1}(\epsilon^6)$ on the fixed depth interval by the kernel remainder. This real-aligned term contributes $o(\epsilon^4)$ to the current of the divided field. Therefore its depth current equals
\[
 -\tfrac14\epsilon^4 \Im(\bar q_0 q_2)
       (a_0 b_2-a_2 b_0)(A B'-B A')+o(\epsilon^4).                   \tag{R2}
\]

Choose k in a compact interval with interior strictly between $j_1,j_2$, take L sufficiently large with $|\sin(\beta L)|>1/2$, and consider $t_n=L-n\pi/\beta$, $n=1,2$. There $H_1=0$, $H_1'$ has opposite signs and modulus bounded below. At either point
\[
 A B'-B A'=c_1 H_1'\sum_{l\ge2} c_l(j_1^2-j_l^2)H_l+O(e^{-2\alpha_2 L}).
\]
All terms of the sum are negative and the second mode contributes magnitude at least a constant times $e^{-\alpha_2 L}$. The error uses only products of evanescent terms, since the sums of each of the evanescent parts and first derivatives are $O(e^{-\alpha_2 L})$ at these depths. These bounds are uniform on the compact k interval by the spectral asymptotics and the bounded positive distances $n\pi/\beta$ from the bottom. The signs are strictly opposite. The open parameter conditions can be met by first taking a large L with a nonempty open range of such k, then choosing $H>L$ and k therein using Lemma 1. Freeze all three before taking $\epsilon$ small. Formula (R2) proves the assertion, with reversal of both signs for the derivative in increasing z.

# Lemma 4. Restoring complete smooth material

## statement
The opposite strict currents of Lemma 3 occur on the open axis north of the northern pole of a single legal smooth bounded axial material for the one prescribed plane. No screen is part of this smooth material.

## proof
Fix the parameters and aperture giving the strict signs. In the half-meridian take the polygonal solid consisting of the outer cylinder minus the chamber and aperture, now with a roof of thickness $\delta>0$. More precisely the outer profile runs from the bottom axis at $-H$ to radius 2, up to zero, inwards to radius $\epsilon$, down to $-\delta$, out to radius 1, down to $-L$ and back to the axis. Round each off-axis corner in a disk of radius less than $\delta^2$ with a smooth simple bend agreeing to all orders with its straight pieces outside. Use $\delta$ sufficiently small for these disks to be disjoint and avoid the chosen points. Such bends follow, for example, by replacing the graph of an absolute value in diagonal coordinates by its smooth convolution with an even compactly supported mollifier of small width, with the appropriate sign and rotation. The horizontal axis ends remain unchanged. Rotation of the simple arc gives a smooth embedded sphere bounding a connected material with connected exterior and open axis intersection. Its upper pole is at $-L$. The free axial segment of the chamber remains in the exterior.

Here are convergence details for the thin roof. Use a fixed enclosing ball with free collar and the same variational equation as in Lemma 1 on $H^1$ functions extended by zero in the smooth material. One may work throughout in the axial subspace. In the limit take the closed space of such functions zero a.e. on the solid bulk (the cylinder below the chamber and its surrounding side material), and with zero trace on the flat annular screen $\epsilon<\rho<1,\ z=0$. Weak limits belong to this space by compact interior inclusion in the material and by the trace on compact subscreens, which is zero for each sufficiently small $\delta$. Conversely smooth tests vanishing near the closed limiting bulk and screen are dense in this space, with no restriction at the enclosing sphere. To see this, first truncate real and imaginary parts to bounded values in $H^1$. Remove neighborhoods of the finitely many circular edges by cutoffs rising logarithmically between distances $s^2$ and s, at squared gradient cost $O(1/|\log s|)$ in tubular coordinates. Boundedness and absolute continuity give convergence in $H^1$. Away from the edges, use a partition of unity and flatten the smooth faces. On each side with zero trace use zero extension followed by a small translation away from the plane and smoothing. The two sides of the screen are treated separately and pieces already in free space can be smoothed directly. The smooth exterior sphere needs only ordinary extension. Averaging rotations preserves the required properties. Such tests are admissible on all sufficiently late domains by the explicit geometry.

The limiting variational solution is the coupled one of Lemma 2. Indeed the two fields have common trace on the opening and zero traces elsewhere, so they glue in $H^1$ with zero bulk extension, and the normal derivative sum cancels at the opening. This can first be tested away from all edges and then by density. Conversely weak solutions give the two homogeneous equations and transmission across the opening. Homogeneous uniqueness follows by the imaginary flux identity on the enclosing sphere, Rellich and continuation through the aperture. If the approximating norms were unbounded, normalize in $H^1$ and pass to a weak limit. The dense tests show it solves that homogeneous problem, hence is zero. Strong volume and surface $L^2$ convergence to zero by compactness and the upper real-part bound on the sphere map in Lemma 1, in the equation tested with the normalized field, force gradients to zero, a contradiction. Thus the actual solutions converge weakly to the stated limit and smoothly on interior free compact sets by the equation. Both strict current signs persist at the two points of Lemma 3 for a sufficiently small fixed positive roof thickness.

# Theorem. A thick non-ball background with axial phase reversal

## statement
At any prescribed $k>0$ and axial direction there is a smooth bounded connected rotational sound-soft body $D_0$ with compact connected embedded one-sided full boundary, connected exterior and open axial intersection, whose true total for the single unit plane has strictly positive and strictly negative axial currents $\Im(\bar U\partial_z U)$ at two points of the free axis north of the upper pole. Take $Z$ above both points and H' at least Z. For smooth legitimate axial bodies $D_n$ meeting the axis, containing the inner $\epsilon_n$-parallel core of $D_0$, with closures in the $\epsilon_n$-neighborhood of $\bar D_0\cup[z_+,H']e_z$, $\epsilon_n\to0$ and $\operatorname{dist}(Ze_z,D_n)\to0$, use the ordered-window transfer lemma specified below. Then all sufficiently late $D_n$ cannot be either member of an axial strictly nested equal-far-field pair for this plane having exactly one lower axial shell Dirichlet eigenvalue. The exclusion is independent of the real rank of the shell far transform.

## proof
Lemmas 1–4 give the reference example at the selected frequency $k_0$. Dilate by $k_0/k$ and rotate the coordinates so the incident phase agrees under pullback, keeping the origin on the axis at height zero. This scales both currents by a positive common factor. The body has a cylindrical indentation and is not a ball.

The input used for the last assertion is the ordered-window implication: under the given two inclusions and touching condition, if the nonzero physical pressures of a subsequence have monotone phase lifts of a fixed direction and span at most $2\pi$ on their south-to-north meridians, the reference total on every nonzero open subinterval of $(z_+,Z)$ has a phase lift nondecreasing in that same direction. This is Lemma 4 of the companion windows manuscript, conditional here as stated. The frozen one-lower matching structure gives those physical pressure assumptions after selecting a direction subsequence, since equality implies coaxiality and the two phase spans sum to less than $2\pi$. At either of the two points the field is nonzero and the phase derivative equals the current divided by squared modulus. The two strict signs in free neighborhoods contradict either possible direction. There is no assertion that the reference body by itself is a matching wall, or that the local signs alone characterize its full nodal set.

# Lemma 5. Side pressure of an open fluid tube in a fixed material

## statement
Use the Bessel notation of Lemma 2 and depths t increasing down the axis. Suppose that an actual smooth rotational material as in the preceding theorem has a straight fluid cylinder $0<\rho<1,\ 0<t<D$ with the axis also free, the side an open part of its wall with material normal $-e_\rho$, and no restriction past the two ends. Use its true unit plane Dirichlet total and $j_1<k<j_2$. In the unit disk measure let $g_l^-,g_l^+$ be its trace coefficients at depths 0 and D in the basis $\phi_l$ of Lemma 3. Put
\[
 d_l=-\phi_l'(1),\qquad
 b(t)=\int_{\rho<1} U(\rho,t)\phi_1(\rho)\,dx',\qquad
 E(t)=\sum_{l\ge2}|d_l|
 \frac{|g_l^-|\sinh(\alpha_l(D-t))+|g_l^+|\sinh(\alpha_l t)}
      {\sinh(\alpha_l D)} .
\]
If four depths $t_i=t_0+i\pi/\beta$ ($0\le i\le3$) in this cylinder satisfy
\[
                   \max_i E(t_i)<|d_1 b(t_0)|,                    \tag{R3}
\]
the material cannot participate in a strictly nested axial match for the sole incident plane with just one lower axial shell eigenvalue, on either side and at either real rank. Here the frozen one-lower pressure order and span properties are assumed as in the application of the preceding theorem.

## proof
Projecting the three-dimensional equation using disk area gives $b''+\beta^2 b=0$ by the Dirichlet side data, so $b(t_i)=(-1)^i b(t_0)$, even at a resonant tube length. Each higher projection satisfies $b_l''-\alpha_l^2 b_l=0$ and is given by the displayed hyperbolic interpolation without the absolute values. The derivative series converges on compact interior depth intervals up to the side since $|d_l|=j_l/\sqrt\pi$, the data coefficients are bounded by the end $L^2$ norms, and the hyperbolic factors are exponentially small. Indeed differentiated radial modes grow at most polynomially by the Bessel estimates already used. Thus the pressure on the side differs from $d_1 b(t_i)$ by at most $E(t_i)$. Project onto the complex direction $d_1 b(t_0)$. The projected signs alternate four times in the sense of four successive values $+,-,+,-$. Reversing the order if necessary preserves alternation. The cylindrical patch is a connected subarc of the generating meridian. Three different zeros of a real projection of a nowhere vanishing pressure of strictly monotone phase require span at least $2\pi$, contradicting the frozen hypothesis. The series test needs only the stated end traces and first projection, and a finite partial sum can use the end norms to bound the remaining exponentially summable tail.

# Theorem. Fixed smooth examples without adding an axial extension

## statement
At every prescribed frequency and direction, the construction of Lemmas 1–4 above can be made so that the smooth background obstacle itself has four ordered alternating pressure signs of a single projection on the side of its indentation. It simultaneously exhibits the two opposite current signs of Lemma 4. Consequently it cannot be either material of an axial strictly nested match of exactly one lower axial shell eigenvalue, irrespective of the real rank. The exclusion uses only the frozen pressure order and span facts and does not use the ordered-window transfer premise in the previous theorem. The conditional fixed-material test of Lemma 5 is also valid without referring to any approximation sequence.

## proof
In the construction of Lemma 3 increase the lower threshold on L if necessary, still taking k in a compact interval strictly between the first two radial frequencies and $|\sin(\beta L)|>1/2$. In the screen model take
\[
                 t_i=L-(9/2-i)\pi/\beta,\qquad i=0,1,2,3 .
\]
These have uniformly bounded positive distances from the bottom, and $H_1(t_i)$ alternates with modulus at least one. The side pressure for the aperture data $u_\epsilon$ is
\[
       \sum_{l\ge1} d_l H_l(t_i)\int_{\rho<\epsilon} u_\epsilon(x')\phi_l(\rho)\,dx' .
\]
The sign of $d_l$ here uses the material normal pointing radially into the cavity. As in Lemma 3 the mode series is differentiable in the lateral direction near this side strip by exponential convergence. For fixed $k,L,H$ divide by $\epsilon^3$ and take $\epsilon\downarrow0$. By (R1), the limit is
\[
 q_0 a_* \sum_{l\ge1} d_l \phi_l(0) H_l(t_i),\qquad
 a_*=\langle F_0,\mathcal A^{-1} F_0\rangle>0 .
\]
Termwise convergence holds also in the absolute majorant for the evanescent terms since $|J_0|\le1$ on the real axis, and $u_\epsilon(\epsilon X)/\epsilon$ is bounded in $L^1$ on the unit disk. In the limiting sum the first term has modulus at least $|d_1\phi_1(0)|>0$, while the absolute sum from $l=2$ on is $O(e^{-\alpha_2 L})$ uniformly before choosing the parameters, by the bounded bottom distances and the same estimates as for (R2). Thus take L large enough to make this at most half the lower bound. Select k and H as in Lemma 3 with $q_0\ne0$. Projection along $q_0d_1\phi_1(0)$ now gives four alternating strict signs for every sufficiently small positive aperture, simultaneously with the opposite axial currents.

Keep one such aperture. For the positive thickness roofs of Lemma 4 the actual side is exactly unchanged in fixed neighborhoods of the four points for sufficiently small thickness. Local Dirichlet estimates on these smooth fixed patches upgrade the weak convergence in Lemma 4 to $C^1$ convergence up to the patches: local $L^2$ convergence follows by compactness, and the homogeneous equation with zero data on the common patch gives all smaller-patch derivative bounds by boundary regularity. Therefore all signs persist for some fixed smooth legal material. No thin extension is now added. The phase-order contradiction is the same as in Lemma 5. Scaling and rotating as in the previous theorem preserve the signs with an overall positive pressure factor. No claim is made that arbitrary indentations have (R3), nor that the constructed shape attains any prescribed shell spectrum.


Use AGENTS.md to verify the above proof for the statement.