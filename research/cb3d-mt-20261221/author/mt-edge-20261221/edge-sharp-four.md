# A four-arm obstruction at all Fourier orders on an analytic meridian reference

## 1. A physical identity and the scope of the linear statement

Keep the single fixed mirror experiment with a circular orthogonal seam. Use $(x,y,z)$ with polar angle chosen by $z+iy=\rho e^{i\theta}$ and center at the seam center. The reflection changes the sign of $x$. If there is an actual match, the two totals agree in the visible common fluid. Locally at this seam the two own fluids overlap only in the visible sector, so the true local union field is defined. It vanishes on all four wall arms, with smooth one-sided values on the hidden arms and interior zeros on the exposed arms. It is even in $x$. Its coefficients in the Taylor expansion at the seam are the same from both sides by passage from the common fluid. No other common chamber is used.

Suppose all its jets agree along the seam with $e^{i\theta}V(x,\rho-b)/\sqrt\rho$, $V$ real. Then
$$
           W=\Im((z-iy)\mathcal U),\qquad
           (\Delta+k^2)W=2\Im((\partial_z-i\partial_y)\mathcal U)
                                                                  \tag{F1}
$$
is flat there, even, and zero on all four arms. In particular $(\Delta+k^2)^2 W=0$ in the actual union. These are exact facts for the true wall, even when that wall differs from the reference to arbitrary smooth flat order. The remaining theorem below proves a rigidity of the **linearization** in the reference domain.

Take a rotational analytic reference meridian wall through the seam with tangent $\rho-b=x$, its mirror with tangent $\rho-b=-x$, and the union of their fluid sides with larger $\rho$. Only their germs are used. They bound a local region consisting of the approximately $270^\circ$ sector between the two hidden arms, including the two exposed arcs. The four arms are the two whole reference wall arcs. For example (AR3a) in **airy-collar.md** gives the reference solution $e^{i\theta}V/\sqrt\rho$ vanishing on both reference walls and a nonzero real transverse slope of the amplitude pressure.

Consider any smooth complex Helmholtz field $Y$ in this reference sector times the whole circular seam, with smooth traces to the hidden arms, flat to all orders at the seam, mirror even. Assume
$$
         \Im(e^{-i\theta}Y)=0
                     \quad\text{on all four reference arms}.    \tag{F2}
$$
No assumption is made on the real part there. In a genuine smooth first variation of a matching union at the reference, with full field jets fixed, the Euler derivative has just this condition: the differentiated total trace is minus the real displacement times the reference normal derivative. To use this interpretation the Euler derivative must exist in the common local interiors with the smooth traces and flatness stipulated above. We do not postulate a physical matched base point or a path to a new material.

**Theorem.** Every such $Y$ is $e^{i\theta}$ times a real rotational meridian amplitude near the seam. Each nonzero frequency of the scalar real displacement in the indicated linearized trace is therefore zero on all four arms wherever the reference pressure is nonzero. This holds for an arbitrary analytic rotational reference meridian with the given tangent, without a symmetry of its curvature under reversal of arclength. The differential equations include the exact three-dimensional radial potentials at the original $k$. The proof is mode by mode and needs no uniform estimate as frequency tends to infinity.

## 2. Splitting a flat meridian mode into characteristic parts

Use complex characteristic coordinates $\zeta=\rho-b+ix$, $w=\rho-b-ix$. In this section the real slice has $w=\bar\zeta$. In a small disk, let $\Omega$ denote the open sector-shaped meridian region described in §1. Its straight tangent angles are $-3\pi/4$ and $3\pi/4$ about the positive real bisector, and reflection is conjugation. Its points are joined to the vertex by arcs of length at most $C|\zeta|$ staying at distance at most $C|\zeta|$ from zero. For example straighten only the angular variables on each small circle by linear interpolation between the two analytic boundary angle functions of radius, and take radial segments in the resulting parameters.

The coefficient of $e^{im\theta}$ in $\sqrt{\rho}\,Y$ solves, with Wirtinger derivatives,
$$
        y_{\zeta w}+c_m(\zeta,w)y=0,\qquad
 c_m(\zeta,w)=\frac14\left(k^2+
             \frac{1/4-m^2}{(b+(\zeta+w)/2)^2}\right).
                                                                  \tag{F3}
$$
The coefficient $c=c_m$ is holomorphic and symmetric in a fixed small bidisk. For the rest of this section $m$ is fixed and no bound uniform in $m$ is needed. The function $y$ is flat in the closed sector at zero, and even under conjugation of its argument without conjugating its values.

There is a decomposition
$$
               y(\zeta,\bar\zeta)=
             F(\zeta,\bar\zeta)+F(\bar\zeta,\zeta),              \tag{F4}
$$
where $F$ is holomorphic in $\zeta\in\Omega$ and $w$ in the small disk independently, flat in the first variable up to the boundary uniformly on smaller second disks, and solves $F_{\zeta w}+c F=0$. In particular, for $f(\zeta)=F(\zeta,0)$ one has
$$
  F(\zeta,w)= f(\zeta)-
         \int_0^\zeta\!\int_0^w c(\xi,\eta) F(\xi,\eta)\,d\eta\,d\xi .
                                                                  \tag{F5}
$$
The first integral follows a path in the sector. We include the construction to avoid assuming analytic continuation of the field through the vertex.

Let $H(\xi,\eta;\zeta,w)$ solve
$$
      H=1-\int_\xi^\zeta\int_\eta^w c(p,q) H(p,q;\zeta,w)\,dq\,dp .
$$
The ordered iterated integrals converge locally absolutely in a bidisk for the four variables, with bounds $C^j|\zeta-\xi|^j|w-\eta|^j/(j!)^2$ for term $j$. In each term the two orderings of the independent integration variables pair the same increasing indices. Taking the largest pair first gives the equivalent formula with integrand $c(p,q)H(\xi,\eta;p,q)$. Hence $H_{\xi\eta}=-c(\xi,\eta)H$ and $H_{\zeta w}=-c(\zeta,w)H$. Also $H=1$ on $\xi=\zeta$ or $\eta=w$ and the simultaneous interchange of the two coordinates leaves $H$ invariant.

Define
$$
 F(\zeta,w)=\int_{0}^{\zeta}
             H y_\xi\,d\xi+H_\eta y\,d\eta,\qquad\eta=\bar\xi .
$$
The parameters in $H$ are $(\zeta,w)$. All field values in this integral are true real-slice values. The differential form is closed by (F3) and the equation for $H$ in its first pair, so the integral is well-defined by simple connectivity and flatness at zero. Differentiation in the endpoint yields no antiholomorphic derivative since $H_\eta=0$ at $\xi=\zeta$. The holomorphic endpoint term is $y_\zeta$, independent of $w$. The equation in the target pair now gives $F_{\zeta w}=-c(\zeta,w)F$. The path lengths, flatness and smooth traces give the asserted uniform bounds. For $w=\bar\zeta$ add the corresponding formula with coordinates interchanged. By mirror evenness the sum is the integral of $d(Hy)$ and equals $y$ at the endpoint. This proves (F4), and the differential equation with $F(0,w)=0$ gives (F5).

## 3. The two boundary identifications

Let $R$ be the Schwarz function of the first analytic meridian wall, so $R(\zeta)=\bar\zeta$ on that wall and $R'(0)=-i$. Explicitly if $g(s)$ is its analytic complex parametrization with $g(0)=0$, $g'(0)$ a positive multiple of $1+i$, use $R=\bar g\circ g^{-1}$ where $\bar g$ denotes coefficient conjugation. The Schwarz function on the mirror is $R^{-1}$. These are holomorphic inverses on local neighborhoods, and no finite order of the composition of geometric reflections is assumed.

For $n\ge1$, compare the two solutions $y_+$ and $y_-$ of (F3) given respectively by the coefficient of order $1+n$ and the **value conjugate** of the coefficient of order $1-n$ in $\sqrt{\rho}Y$. The coefficients of the equation on the real slice are real, so value conjugation preserves it. Denote by $c_\pm,F_\pm,f_\pm$ the corresponding quantities from §2. Write $D=F_+-F_-$. By (F2), $y_+=y_-$ on both reference walls including both the visible and hidden arms. Define on the first-variable sector
$$
       C_+(\zeta)=D(\zeta,R(\zeta)),\qquad
       C_-(\zeta)=D(\zeta,R^{-1}(\zeta)).
$$
On the first wall the identity (F4) gives
$$
                C_+(\zeta)+C_-(R(\zeta))=0.                    \tag{F6}
$$
The two terms are holomorphic on $\Omega$ and $R^{-1}\Omega$, respectively. Their open overlap near zero is connected and contains the positive, exposed part of the first wall. To check this, intersect with circles of radius $r$ sufficiently small. $\Omega$ has angular interval with endpoints $\alpha_-(r),\alpha_+(r)$ tending to $-3\pi/4,3\pi/4$. The two endpoints are the hidden arcs. $R$ takes the first hidden arc exactly to the second, preserving radius on the arc. The inverse sector therefore runs from the inverse image of the first hidden arc, at angle tending to $-\pi/4$, to the first hidden arc itself at angle $\alpha_-(r)+2\pi$. The orientations follow from $R'(0)=-i$. These are simple angular graphs for small radii. In particular the overlap is the interval from near $-\pi/4$ to $\alpha_+(r)$, and the union is the whole punctured disk except the first hidden arc, after shrinking the disk past the outer radial cutoffs.

Equation (F6) on the exposed part identifies $C_+$ with $-C_-\circ R$ throughout the overlap. On the omitted hidden arc the same formula identifies the two continuous boundary values. Thus the two parts give a holomorphic function on the whole punctured disk, by Morera across that arc. It is flat at zero from both sides by §2, so the removable extension is zero. Consequently
$$
              D(\zeta,R(\zeta))=D(\zeta,R^{-1}(\zeta))=0          \tag{F7}
$$
in a smaller first-variable sector. The identification on the hidden arc is essential. Using only the exposed trace would give a flat function on a slit domain.

## 4. The unequal angular potentials

Use a still smaller closed straight cone inside $\Omega$ around the positive real bisector. In that cone let $M(r)$ be the maximum of the two $|f_\pm|$ for $|\zeta|\le r$. In (F5) take straight radial segments for such $\zeta$ and $|w|\le C r$ including both Schwarz values and their connecting segment. For $r$ small, (F5) gives $|F_\pm|\le 2M(r)$ and
$$
      |F_\pm-f_\pm|\le C_m r^2 M(r),\qquad
      |\partial_w F_\pm|\le C_m r M(r).
$$
The same estimates use only finite constants for the two indices at hand. In particular (F7) implies $|f_+-f_-|\le C_m r^2 M(r)$. Subtract the two instances of (F7) and divide by $R(\zeta)-R^{-1}(\zeta)=-2i\zeta+O(\zeta^2)$. By (F5) this yields
$$
 \int_0^\zeta\!\!\int_0^1
         (c_+F_+-c_-F_-)(\xi,w_t(\zeta))\,dt\,d\xi=0,\qquad
 w_t(\zeta)=t R(\zeta)+(1-t)R^{-1}(\zeta).
$$
Differentiate in $\zeta$. The derivative inside at fixed $\xi$ contributes at most $C_m r M(r)$ after integration, by the derivative bound and holomorphic coefficients. At the endpoint replace $c_\pm$ by their values at zero and $F_\pm$ by $f_\pm$. Hence
$$
 |c_+(0,0)f_+(\zeta)-c_-(0,0)f_-(\zeta)|\le C_m r M(r).
$$
By (F3) the difference of the two constants equals $-n/b^2\ne0$. The preceding estimate on $f_+-f_-$ therefore gives $M(r)\le C_m r M(r)$, forcing zero for small $r$. Holomorphic continuation and (F5) give $y_\pm=0$ locally, then throughout the common meridian region by interior continuation for (F3). Thus the region in the conclusion can be fixed independently of $n$, although the contraction radius was not.

For $n=0$ take $y$ to be the imaginary part of the coefficient of order one. It has zero trace on all arms. The same gluing, this time with $D=F$ of this single solution, gives $F(\zeta,R(\zeta))=0$. The bound $|F-f|\le C r^2 M(r)$ already gives $f=0$. This proves the theorem by Fourier uniqueness. The remaining real amplitude is not ruled out by the linear equations.

## 5. What remains for an actual deformation

If the true wall depends on angle, the fields at fixed meridian points do not have the same meridian domain up to each hidden arm for all angles. Nor would (F2) hold on the undeformed wall for a finite difference from the comparison. Thus the angular projection and the two pointwise identities (F6) have only been justified here for the stated linearized configuration. An exact version of (F1) holds without those restrictions. A nonlinear argument needs to control the traces and variable domain before applying a four-arm continuation. The proof gives no parameter-uniform high-frequency inverse for such errors.
