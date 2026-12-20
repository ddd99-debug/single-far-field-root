# A crossed grating and its obstruction on closing the two sheets

A construction test for the original three-dimensional single-plane problem. This manuscript first constructs two crossing periodic graph solutions with an actual one-sided radiation expansion. It then treats **bounded** original obstacles with the same middle cross-section, allowing errors there, the entire true field and arbitrary shapes at the ends. A longitudinal reflection that is forced in the closed difference room cannot be supplied by the real incident plane. The half-turn example is specified below. Nothing is inferred by treating a specular plane as a three-dimensional Sommerfeld wave.

## 1. An explicit crossing cell

Use unit frequency and orthonormal local coordinates $(x,y,z)$. Take
\[
           d=(0,\beta,-\alpha),\qquad \alpha=\sqrt{1-\beta^2},
                \qquad 0<\beta<1 .
\]
Let $X=\alpha x,\ Z=\alpha z$. For a positive small number $\delta$ put
\[
 q=\sqrt{1+\delta^2},\qquad b=\sqrt{3+4\delta^2},\qquad
 W=\sin Z-Ae^{-\delta Z}\cos(qX)
                      -\delta e^{-bZ}\cos(2qX).                   \tag{33}
\]
Choose $A$ and $Z_*$ near $1,\pi/2$ by $W(0,Z_*)=W_Z(0,Z_*)=0$. The Jacobian in these two unknowns at $\delta=0$ is diagonal with entries $-1,-1$. Hence this is an exact analytic choice, with
\[
       A=1+(\pi/2-e^{-\sqrt3\pi/2})\delta+O(\delta^2).
\]
For $0<qX<2\pi$ one has $W(X,Z_*)>0$: subtract its value at zero. On $Z=-\pi/2,3\pi/2$ the function is negative uniformly for small $\delta>0$. Indeed viewed as a function of $c=\cos(qX)$ it has strictly negative derivative throughout this bounded $Z$ range, by the formula with $\cos(2qX)=2c^2-1$. The maxima on the two end lines are therefore at $c=-1$. Their constant terms vanish and their linear coefficients in $\delta$ are respectively
\[
    \pi-e^{-\sqrt3\pi/2}-e^{\sqrt3\pi/2},\qquad
    -\pi-e^{-\sqrt3\pi/2}-e^{-3\sqrt3\pi/2},
\]
both strictly negative. Keeping the second harmonic is essential for the lower sign.

For $0<qX<2\pi$ there are exactly two simple real roots between these end lines. To see this, $W_Z$ is a uniformly small $C^1$ perturbation of $\cos Z$, so in fixed small end neighborhoods $W$ is strictly convex and in a fixed small middle neighborhood strictly concave. The intervals in between are increasing and decreasing respectively. There is a unique middle maximum and possible end minima only, which with the endpoint signs proves the assertion. At $qX=0,2\pi$ the two branches meet at the middle maximum $Z_*$. The Hessian is diagonal with entries opposite by the two-dimensional equation $(\Delta+1)W=0$, and $W_{ZZ}$ is negative. The two analytic crossing graphs there have slopes $\pm1$ by dividing the equation on trial lines by squared distance and applying the implicit function theorem. Reflection of $X$ about the joining point interchanges their analytic labels. Thus following the labels produces two analytic periodic graphs, exchanged after a single horizontal period $2\pi/q$, each periodic after two. We use the upper and lower **ordered** roots on one cell only.

Let $D_0$ be the bounded planar domain between the roots on one such period. It is connected Lipschitz, with two right-angle endpoints. The strictly positive Dirichlet eigenfunction $W$ puts its first eigenvalue at one and this eigenvalue is simple (ground state positivity or the identity obtained by dividing a compact test by $W$). The next eigenvalue $\lambda_2(D_0)>1$. Fix $\delta$ first. Choose $\beta>0$ sufficiently small that $\alpha^2\lambda_2(D_0)>1$. Then $D=\alpha^{-1}D_0$ in the $(x,z)$ plane has exactly one propagating longitudinal mode at unit frequency and no mode at threshold. An explicit choice can use $\beta^2=(1-1/\lambda_2(D_0))/2$.

On the straight extrusion, the field
\[
                  -2i e^{i\beta y} W(\alpha x,\alpha z)            \tag{34}
\]
solves the full three-dimensional equation, vanishes on both crossing graphs and has independent real phases. Its plane terms are precisely $e^{i\beta y-i\alpha z}-e^{i\beta y+i\alpha z}$ and the other two terms decay as $z\to+\infty$. Thus it meets the one-sided periodic radiation expansion with the one prescribed plane. Translation of the coordinates only requires multiplying (34) by the plane's unit phase at the origin of the chart. This is a crossed, obliquely illuminated variant of the infinite reflecting surface idea of [R891](../baseline/R891.md), whose rough graphs are ordered. Here the model has a branch exchange and a nonzero longitudinal current on each cell. At normal incidence the two real phases would not be independent. Even for $\beta\ne0$ the obstacles are unbounded and the reflected plane is present. We must test closure with the **actual** outgoing law.

## 2. A necessary condition for a compact closing

The following statement applies to any bounded connected Lipschitz cross-section $D\subset\mathbb R^2_{x,z}$, not just (33). For a sequence $L\to\infty$ take two legal compact scatterers in the sense of the original question. Coordinates may be translated and rotated preserving the components $d=(d_x,d_y,d_z)$ of the incidence in the local frame, with $d_z<0$. The translated incident factor is a constant of modulus one times $e^{id\cdot X}$. All polynomial bounds below mean $O(L^M)$ for some fixed finite exponents. Suppose:

* The bodies are in a ball about the local origin of polynomial radius and $A$ lies below a fixed level $z=H$. The actual physical total $U_A$ (complex valued) has polynomial $L^2$ norm on the fluid in the enclosing ball enlarged by one. This is automatic for star-shaped $A$ with a star centre of polynomial distance. In using that sufficient condition take the ball large enough to enclose the star centre.
* In $G_A\setminus\overline E$, $E$ the unbounded common fluid, there is a bounded Lipschitz component $\Omega$ containing the image of $D\times(-L,L)$ by a bi-Lipschitz map $\Psi$ on its closure. The lateral sides are on $\partial\Omega$. The map differs from the identity in $W^{1,\infty}$ by at most $C\exp(-cL^\sigma)$ with $\sigma>0$ fixed. We write the product in $(x,z),y$ order but retain Cartesian components $(x,y,z)$ throughout.
* There is a fixed interior point $(x_0,z_0)$ of $D$ with a vertical passage in $G_A$: for some fixed $\eta>0$ and all large $L$,
\[
          |x-x_0|<\eta,\quad |y|<\sqrt L,\quad z>z_0-\eta
                  \quad\Longrightarrow\quad (x,y,z)\in G_A.
\]
A sufficiently large fixed $y$ interval instead of $\sqrt L$ suffices when all longitudinal frequencies are fixed.
* There are no threshold eigenvalues $\lambda_j(D)=1$ for Dirichlet boundary. For the current argument below the strip is separating: a Lipschitz real function on $\Omega$ agrees on the image with $\chi(y)$ in the pullback and is locally constant off that image, where $\chi$ is zero on $(-\infty,-1)$, one on $(1,\infty)$ and smooth with $\int\chi'=1$. For example the two ends may be capped separately. It suffices to have a bounded $W^{1,\infty}(\Omega)$ function as described.

If the full physical far fields agree for an unbounded sequence of $L$, then
\[
              1-d_y^2\ \text{is an eigenvalue of }D.                \tag{35}
\]
For (35) the separating hypothesis can be dropped. If $\lambda_1(D)<1<\lambda_2(D)$ and $d_y\ne0$, equality is impossible for all sufficiently large $L$, **even at** the resonance (35). In particular the tilted model (34) cannot be closed by preserving such a channel. This conclusion allows arbitrary multiplicities and resonances of the full bounded room. The one-propagating-mode condition concerns the local planar section only.

### Proof. Physical estimates and reduction in the strip

Use units $k=1$. We explain the polynomial estimates directly. For the star-shaped sufficient condition, cut off the plane to equal one times the incident plane on the enclosing ball using a radial cutoff about a star centre, and add the outgoing scattered field. Denote the result by $v$ and write $(\Delta+1)v=f$ supported on a larger annulus of polynomial radius, with polynomial norm. In coordinates $X$ about this centre let $r=|X|$, $\beta_0=\max(r,T)$ for $T$ past the source annulus. Integration of the identity
\[
\begin{split}
 \operatorname{div}\{2\Re(\overline{Mv}\nabla v)+X(|v|^2-|\nabla v|^2)\}
 &=2\Re(\overline{Mv} f)+|\nabla v|^2+|v|^2+
                      2\Re(i\bar v\,\nabla\beta_0\cdot\nabla v),\\
 Mv&=X\cdot\nabla v+(1-i\beta_0)v
\end{split}
\]
gives a polynomial bound on the $H^1$ norm up to $T$. Indeed beyond $T$ the last three terms are $|\nabla v-i\hat Xv|^2$, at the inner wall the flux out of the fluid is $-(X\cdot\nu_A)|\partial_{\nu_A}v|^2\le0$, and the integrated flux at infinity tends to zero by the outgoing expansion. The source pairing is bounded by $C(1+T)\|v\|_{H^1(r<T)}\|f\|_2$. This proves the sufficiency.

Generally the polynomial local norm yields a polynomial bound on $\int_{\partial A}|q_A|$, without uniform bounds on the area of the walls. For a real component $v$ of the total, extended by zero in $A$, $(\Delta+1)v_+$ and $(\Delta+1)v_-$ are positive distributions. Test the equation by the derivative of a smooth convex approximation to the positive part, zero for nonpositive values, times a nonnegative test. The trace is zero and the resulting lower bound is the approximation minus its argument times its derivative, tending uniformly to zero. Apply also to $-v$. The two positive measures control the variation of $(\Delta+1)v$, which is precisely its true conormal on the wall. A cutoff equal to one on the enclosing ball, supported in the enlargement, bounds their masses by a constant times the local $L^1$ norm. Apply this to both components. Thus the physical representation
\[
       U_A=p-\int_{\partial A}\frac{e^{i|X-Y|}}{4\pi|X-Y|}\,
                                 q_A(Y)\,dS_Y                      \tag{36}
\]
has polynomial source variation. In bounding the incident and scattered fields separately no unknown exterior source is added.

Under matching, $w=U_A|_\Omega$ has zero Dirichlet trace on all sides. A boundary point in $G_A$ is on $\partial E$ and then lies on $\partial B$; the zero value follows from continuation from $E$. At the remaining boundary points use the own trace. The component lies inside the enclosing ball since the outside is in $E$. These facts give $w\in H^1_0(\Omega)$ and polynomial $H^1$ norm by testing its equation. No value in a hidden fluid was identified with $U_B$.

Put $v=w\circ\Psi$. With $s_0=\min(\sigma,1)$, on the product it has polynomial $H^1$ norm and zero traces on the lateral sides. For tests $\varphi\in H^1_0$ on the product,
\[
   \left|\int\nabla v\cdot\nabla\bar\varphi-v\bar\varphi\right|
              \le C e^{-c_1L^{s_0}}\|\varphi\|_{H^1}.              \tag{37}
\]
Indeed the pulled-back matrix and Jacobian differ from the identity and one by the specified small error, and polynomial factors are absorbed by reducing the exponent constant. Write $u_j$ for an orthonormal real Dirichlet basis of the section and $\beta_j=\sqrt{1-\lambda_j}$ for the finitely many $\lambda_j<1$. On $|y|\le L/2$ we have
\[
       v=\sum_{\lambda_j<1}
          u_j(x,z)\big(c_j^+ e^{i\beta_j y}+c_j^- e^{-i\beta_j y}\big)
                                    +O_{H^1}(e^{-c_2 L^{s_0}}),   \tag{38}
\]
with polynomial coefficients.

For each open coefficient the equation on $(-L,L)$ is $a''+\beta_j^2 a=f_0+f_1'$ with $L^2$ norms of the $f_i$ bounded by the right-hand error of (37), by testing with $u_j$ times a scalar test and the $H^{-1}$ representation. Extend the $f_i$ by zero and convolve with the forward kernel $\mathbf 1_{y>0}\sin(\beta_j y)/\beta_j$. This yields a particular solution of exponentially small $H^1$ norm on $(-L,L)$ by Young's inequality, with only polynomial losses (the second derivative of the kernel has an additional delta). The homogeneous coefficients are polynomial by the mass bound and linear independence on a fixed interval. For the full closed-mode component $v_c$ project orthogonally off the open modes. A longitudinal cutoff $\zeta$, compactly supported in $(-L,L)$ with bounded first derivative, gives
\[
      c_D\|\zeta v_c\|_{H^1}^2
           \le \int|\zeta'|^2|v_c|^2 +C e^{-c_3 L^{s_0}} .
\]
Indeed test with $\zeta^2 v_c$ in (37), complete the square and use the strictly positive section gap above 1. The complementary projection is bounded for the form norm. Choose cutoffs equal to one on $|y|<l$ and zero beyond $l+1$ with uniform derivative bound. Thus the energy up to $l$ is bounded by a fixed multiple of the **difference** of energies at $l+1$ and $l$, plus the small error. Rearranging gives a fixed contraction and iteration over order $L$ layers proves (38).

The approximation holds also in the original coordinates on any fixed compact interior cylinder about $(x_0,z_0)$, with fixed bounded $y$ range. Such a cylinder with closure in the product is contained in the image for large $L$ by uniform closeness and the interior degree, or contraction of $X\mapsto X_{\rm target}-(\Psi(X)-X)$ on small interior balls. The smooth modes have bounded derivatives there and composition of the error costs a bounded factor. Writing $S_L$ for the modal sum,
$w-S_L=(v-S_L)\circ\Psi^{-1}+(S_L\circ\Psi^{-1}-S_L)$ gives the physical $L^2$ estimate. In particular any fixed interior differential estimate for the physical error follows on a smaller cylinder by the homogeneous equation, since both the exact and modal fields satisfy it there.

### Construct a field with an exponentially small interior ball

For (35) suppose $d_y$ is different from both signs of all $\beta_j$. Apply
$\mathcal P=\prod_{\beta_j\ \mathrm{distinct}}(\partial_y^2+\beta_j^2)$ to $U_A$, with the empty product the identity. The field $V=\mathcal P U_A$ has norm $O(e^{-c_4 L^{s_0}})$ on a fixed ball in the passage by (38), with a nonzero plane term and a differentiated outgoing correction. This uses all the open frequencies, regardless of multiplicity.

Suppose instead that there is just one open mode, $d_y\ne0$, and that the strip is separating. By current conservation using the real cutoff of the separating hypothesis (take the imaginary part of the equation tested with that cutoff times $w$),
\[
             \int \chi'(y)\Im(\bar v\partial_y v)
                                    =O(e^{-c_5 L^{s_0}})
\]
on the product, again by the matrix and Jacobian bounds. Inserting (38) gives $\beta_1(|c_1^+|^2-|c_1^-|^2)=O(e^{-c_6 L^{s_0}})$ because the section vector has norm one and the mixed terms have real longitudinal product after differentiation. Therefore $\big||c_1^+|-|c_1^-|\big|=O(e^{-c_7 L^{s_0}})$. Choose $|y_*|\le\pi/(2\beta_1)$ so $c_1^+ e^{i\beta_1 y_*}$ and $c_1^- e^{-i\beta_1 y_*}$ have the same argument, with any choice allowed if one is zero. Then
\[
          V(X)=U_A(x,y,z)-U_A(x,2y_*-y,z)
\]
is exponentially small in a fixed interior ball about $(x_0,y_*,z_0)$ by (38). The field is defined on the intersection of the two involved own fluid sets, with the required shared passage. Its incident terms have opposite longitudinal frequencies. This reflection plane is produced by **closing the current**, not prescribed by the half-turn. Even an arbitrarily small coefficient on both modes would give the same conclusion.

### Transfer from the fixed ball to a widening patch

Both versions of $V$ solve Helmholtz along the clear passage and above the supporting plane. There their local norms are polynomial on polynomial-sized balls staying a fixed distance from the associated walls by (36) and its fixed-order derivatives. For the first finite chain of balls starting inside the passage this uses the fixed lateral clearance. Lift to the harmonic function $e^{s'}V$ in one more variable and use the $L^2$ three-ball inequality for concentric radii $r,2r,4r$ with exponent $1/2$, which follows by expanding in homogeneous harmonic polynomials and applying Cauchy–Schwarz. A fixed chain of overlapping balls transfers the bound to a fixed ball well above $H$. All centres have $s'=0$. The initial smallness on a three-dimensional ball gives the corresponding lifted bound by integration.

More explicitly after that initial chain take radius $r_0>0$ and centre at height $H+6r_0$. Increase the radius by factor $1+1/8$ at each step, maintaining height $H+6r$ and the same horizontal centre. Each next ball fits in the preceding doubled ball since $6/8+9/8<2$, and all quadrupled balls stay clear. The lifted norm on these larger balls is $\le L^{C}\exp(Cr)$ for $1\le r\le L^\gamma$ (fixed smaller radii need only polynomial bounds). Thus at the largest step of radius $D\asymp L^\gamma$ the logarithm of the norm is bounded above by
\[
      -c L^{s_0-\gamma\log 2/\log(9/8)}
                                   + C(\log L+L^\gamma).
\]
Choose $\gamma>0$ so $s_0>\gamma(1+\log 2/\log(9/8))$. Interior harmonic estimates then give smallness faster than any power of $L$ for $V$ and every fixed number of derivatives on the horizontal disk of radius $D/2$ through the centre. No continuation into either material is involved.

### Physical incoming coefficient on that disk

Write $X'=(x,y)$, $u=(d_x,d_y)$ and $\gamma_0=-d_z>0$. Choose a real polynomial $P_N(\xi)$ agreeing through order $N$ at $u$ with $\sqrt{1-|\xi|^2}$ (positive there). Apply
$\partial_z-iP_N(-i\nabla_{X'})$ to $V$ and test at the height of the disk against
\[
    D^{-2}\chi_1((X'-X'_0)/D)e^{-iu\cdot X'},\quad
       \chi_1\in C_c^\infty(B(0,1/2)),\quad \int\chi_1=1 .
\]
The result tends to zero for fixed $N$. But the original incident term contributes $-2i\gamma_0$ times a factor of modulus one, also times the nonzero fixed multiplier $\prod(\beta_j^2-d_y^2)$ in the differential case. In the reflection case the second plane contributes $O(D^{-N'})$ for every $N'$ by the nonzero frequency difference, independently of $y_*$. 

For completeness, on this plane the horizontal Fourier transform of a layer from (36) is
\[
   \frac{i}{2\omega(\xi)}
       \int e^{-i\xi\cdot Y'+i\omega(\xi)(z-Y_z)} q_A(Y)\,dS_Y,\qquad
       \omega(\xi)=\sqrt{1-|\xi|^2}
\]
with positive imaginary root outside the unit disk. The convention transforms by $e^{-i\xi\cdot X'}$. For $k=1+i\varepsilon$ solve the one-dimensional transformed equation with derivative jump $-1$ and decay at both ends. Passing to the limit gives the formula since on compact frequency sets the integrable singularity is bounded by $C|1-|\xi|^2|^{-1/2}$, and at infinity the positive height gap gives exponential decay. The same bound holds for the reflected layer, and the fixed differential operator in the first case adds a polynomial. The test multiplies the transform by $i(\omega-P_N)$ and a Fourier factor bounded by $C_s(1+D|\xi-u|)^{-s}$ for every $s$. On a fixed small neighborhood of $u$ the first factor is $O(|\xi-u|^{N+1})$. Away from it the singular circle is integrable and all polynomial growth can be paid by choosing $s$ large. Since the full source variation is polynomial, choosing $N$ large enough makes the total outgoing contribution $o(1)$. This is a contradiction in both cases, proving the asserted obstructions.

In particular for incidence as in §1 the obstruction is not a spectral detuning: the first section eigenvalue is exactly $1-\beta^2$, and it was a travelling solution that realized both walls. Without a cap on the incoming longitudinal flux, the reflection construction is unjustified. A returning channel can invalidate the separating condition.

## 3. Compact half-turn candidates realizing the geometry

Here are details that prevent the channel hypotheses from assuming a fictional way of cutting off the unbounded graphs. We may choose the global direction $d=-e_3$, and take $R$ the half-turn about $e_3$. Let
\[
        n=(0,\beta,\alpha),\quad e=(0,\alpha,-\beta),\quad e_x=(1,0,0).
\]
Thus $d$ has the required components in the $(e_x,e,n)$ frame. We use a large smooth convex background with two planar disks normal to $n,Rn$. For an explicit dimensionless version start with the three constraints $|X|^2-1<0$, $n\cdot X-c<0$, $Rn\cdot X-c<0$, where $c<1$ is sufficiently close to one that the two cut regions of the unit sphere are disjoint and lie strictly in the respective signed halves of the global second coordinate, denoted $Y$. Replace the maximum of the three left sides on $\mathbb R^3$ of their three values by its convolution with a radial nonnegative smooth kernel in the three constraint values of integral one, mean zero and sufficiently small support. This smooth maximum is convex, nondecreasing in each argument, and exactly the winning entry when separated from the others by more than twice the support radius. The negative sublevel is convex, contains a fixed ball at zero, has a smooth boundary since the outward radial derivative on the zero level is strictly positive by convexity, and preserves planar patches about $cn,cRn$. It is invariant under the half-turn and symmetric under $Y\mapsto-Y$. In the notation here $cRn$ means $c$ times the vector $Rn$.

Scale the background by $S=C_*L$ for a sufficiently large fixed constant $C_*$. Use normal graphs over this boundary:
\[
      A:\ m-h,\qquad B:\ m+h,\qquad m\circ R=m,\quad h\circ R=-h ,
\]
where the graph values are outward offsets. They will be uniformly bounded with uniformly bounded first derivatives independent of $L$. On the first flat disk use $(x,y,z)$ with origin at $Scn$ and basis as above. Centre the periodic cell at $x=0$ by translating its original horizontal coordinate by half a period. Let $-l<x<l$ be its interval, $2l=2\pi/(\alpha q)$, and $m_0(x),h_0(x)$ the mean and positive half-difference of its two $z$ heights. Both are even, $m_0(\pm l)=Z_*/\alpha$, $m_0'(\pm l)=0$, $h_0(\pm l)=0$ and $h_0'(\pm l)=\mp1$. The analytic branches give smooth continuations of this mean and signed difference across each endpoint. Thus for $0\le v\le l^2$ they are smooth functions $M(v),H_0(v)$ of $v=x^2$, by even analyticity at zero. Continue beyond $l^2$ with $H_0<0$, and with $M=0,H_0=-1$ for $v\ge l^2+1$, using a cutoff after a short analytic continuation.

Choose a smooth nonnegative function $\psi$ of $|y|-2L$ which is zero for nonpositive argument, strictly increasing until it exceeds $l^2+1$, and constant above $l^2+2$ (the cutoff in its argument can be enlarged). Arrange $\psi'>0$ at the $l^2$ level. Set
\[
        v=x^2+\psi(|y|-2L),\qquad m=M(v),\qquad h=H_0(v).
\]
The set $v<l^2$ is a single disk. The gradient of $v$ never vanishes on its rim. One can and here does multiply $h$ by a positive smooth factor, equal to $2l/|\nabla v|$ **on** that rim, and one throughout $|y|\le L$. For example in a sufficiently small fixed neighborhood of the level use
$\sqrt{4v}/|\nabla v|$ near it and blend to one off the neighborhood. This equals one on its overlap with $|y|\le L$. The gradient of $h$ then has length one along the rim, where the mean gradient is zero, giving a right angle everywhere. These functions equal the constant offsets $0,-1$ outside a strip of fixed width and length $4L+O(1)$. They fit in the interior of the first disk by the choice of $C_*$. On the opposite disk prescribe the half-turn images with $h$ negated. Elsewhere use $m=0,\ h=-\vartheta(Y)$, with $\vartheta$ smooth odd, strictly positive for positive argument, equal to its argument near zero and one above a fixed positive value. This glues smoothly. Its additional zero curve is transverse with unit slope by reflection symmetry of the background at $Y=0$.

Normal graphs of these bounded offsets are embedded and one-sided for large $L$ by the scaled tubular neighborhood. They can also be made strictly star-shaped. In the strip the outward graph normal is proportional to $n-\nabla(m\pm h)$. The position has normal component $Sc+O(1)$ and tangent component bounded by $2L+O(1)$. The derivative bounds there do not depend on $C_*$, so choose $C_*$ large enough. The same applies to the rotated strip. On the rest where the offset is constant, positivity follows from the background support bound of order $S$. In the fixed band at $Y=0$ the background is on the sphere, and the scalar product of position with tangent derivatives of the graph height is zero since the position is radial. This proves the strict sign. Radial projection gives a single positive smooth graph: it is a local diffeomorphism of the connected compact surface onto the simply connected sphere. The bodies include the origin. Thus all original material, wall and own exterior requirements hold and the common fluid is connected.

The positive disk component on the first patch gives a bounded Lipschitz difference room, with the required product on $|y|<L$. Indeed the normal coordinate fibers join the ordered graphs there and collapse on the regular disk rim. Other components cannot connect to it across the rim or outside the tube, since all differences are between the graphs within that tube. Take $\chi(y)$ in this disk with constant values at the ends for the separating function. In particular
$|A\triangle B|\ge 4L|D|$ by including the rotated component as well. The uniform upper support and clear vertical passage follow from the flat chart, the convex supporting plane and the bounded offsets. Specifically a point strictly between the two graphs at the centre of the strip is exterior to $A$, with fixed clearance in a small horizontal neighborhood and all further heights to above $H$. This verifies the hypotheses of §2. This construction uses additional rooms as permitted in the unrestricted test; no assertion that one open patch controls all rooms is made.

One may additionally change the two heights on compact substrips away from the two folds by smooth functions of $W^{1,\infty}$ size $\le e^{-L^\sigma}$ with supports a fixed positive distance from the folds, and make the paired changes on the opposite disk. Choosing supports also away from the strip ends, the affine interpolation between the old and new height intervals has the smallness required of $\Psi$. This allows nonanalytic changes breaking the exact translation pattern of both faces. The cap closures themselves need not be analytic. In this example further geometric tests may also defeat particular cap designs. The reflection proof in §2 uses neither prescribed cap jets nor an extension of the analytic grating through the cap.

## What is missing

A bounded double wall in this experiment would have to return the travelling current, perhaps through additional channels or through a nonseparating loop, or avoid the local geometry used above. The open grating does not do this. The proof does not treat a general returning guide, a section with multiple open channels at an illuminated resonance, threshold modes, or potentially superpolynomial fields. It does not give a counterexample or a uniqueness assertion for arbitrary original solids.
