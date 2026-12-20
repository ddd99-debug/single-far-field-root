# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Many continuous segments in the same outgoing wave

### 1. The physical test

Take the prescribed $k>0$, real unit $d$, plane $p=e^{ikd\cdot x}$ with coefficient one, the original smooth sound-soft materials and FF4 normalization. In the construction try any finite set of oriented real segments $y=a+t e$ with $e$ an arbitrary real unit vector, $t_0\le t\le t_1$. Allow piecewise polynomial **complex** strengths times $e^{ikt}$ on each. Directions, offsets and segment lengths are independent. Reversing an orientation allows $e^{-ikt}$ too. Include arbitrary constant-coefficient spatial derivatives, and any additional finite real point multipoles. Thus one may in particular take a collection of lines off the incident axis and add the rotated copies, retaining all even azimuths in the resulting data. This is a continuous candidate for the common outgoing wave.

**Theorem.** No field
\[
  p(x)+\sum_\lambda D_\lambda(\partial_x)
       \int_{t_{0,\lambda}}^{t_{1,\lambda}}
         \frac{e^{ik|x-a_\lambda-t e_\lambda|}}{4\pi |x-a_\lambda-t e_\lambda|}
                         P_\lambda(t)e^{ikt}\,dt
       +\sum_y D_y(\partial_x)\frac{e^{ik|x-y|}}{4\pi |x-y|}         \tag{254}
\]
vanishes on even an open smooth real surface patch off these sources. Consequently its outgoing FF4 cannot be the actual scattered column of **any** original material for this plane. In Fourier variables the segment terms in that proposed column have the exact form
\[
 D_\lambda(ik\omega)e^{-ik\omega\cdot a_\lambda}
                \int_{t_{0,\lambda}}^{t_{1,\lambda}}
                     P_\lambda(t)e^{ik(1-e_\lambda\cdot\omega)t}\,dt.
\]
The integrals are not truncated into spherical harmonics. There is no restriction on the number of segments, their intersections, or the orders of the polynomials and derivatives, apart from finiteness for each construction.

The test of [R132](../baseline/R132.md) treats finite point multipoles, including complex centers beyond the scope needed here. Frozen proof ledger lines 157 and 675 address one and two parallel lines under their own assumptions, including some much more general strengths. The new issue is the simultaneous cancellation of many **different endpoint primitives** with their complex conjugates on a surface. The proof below handles that issue without a bound on the number of directions. It builds on the differential idea of [J. Ax, On Schanuel's conjectures, Annals of Mathematics 93 (1971), 252–268](https://annals.math.princeton.edu/1971/93-2/p03). We supply the differential form argument, including the additional step for the primitives, in full. No conjecture on numerical values of exponentials is used.

### 2. A differential lemma for exponential integrals

Let $K$ be a finitely generated complex subfield of the field of meromorphic germs in $q$ complex variables. Let $f_i\in K$, $1\le i\le n$, be rationally independent modulo constants. Take distinct **nonconstant** germs
\[
              h_j=c_j+\sum_{i=1}^n m_{ji} f_i\quad (1\le j\le b)
\]
with $m_j\in\mathbb Z^n$, $c_j\in\mathbb C$. Suppose the exponentials $X_i=\exp(f_i)$ and primitives $Y_j$ with ordinary analytic differentials
\[
              \partial Y_j=e^{h_j}\,\partial h_j/h_j
\]
exist as meromorphic germs, for every germ coordinate derivative $\partial$. We can work at a regular point with all arguments away from zero. The $h_j$ may differ by constants, and opposite signs are allowed. Write
$L=K(X_i,Y_j)$ and let $r$ be the generic rank of the analytic differentials of elements of $K$. Then
\[
                  \operatorname{trdeg}_{\mathbb C} L
                               \ \ge\ n+b+r .                       \tag{255}
\]

We prove the claim in the space of **algebraic** differentials $\Omega^1_{L/\mathbb C}$ with differential denoted by $d$, distinguishing the relations among these symbols from the ordinary coordinate derivatives of germs. This space has dimension the transcendence degree, since any transcendence basis supplies a basis of differentials in characteristic zero. Coordinate derivatives need not map $L$ into itself. They do induce linear maps to the larger germ field, which is sufficient for contractions of exterior forms, after extending scalars there. The common kernel of these maps has codimension at least $r$ after scalar extension.

Put
\[
 \alpha_i=dX_i/X_i-d f_i,\quad E_j=e^{c_j}X^{m_j},\quad
 \beta_j=dY_j-E_j\,d h_j/h_j .
\]
They all lie in that kernel and
\[
     d\alpha_i=0,\qquad
     d\beta_j=-(m_j\cdot\alpha)\wedge \beta_j^{\,0},\qquad
       \beta_j^{\,0}=E_j\,d h_j/h_j.                               \tag{256}
\]
The latter identity uses $d E_j/E_j=m_j\cdot\alpha+d h_j$.

First the $\alpha_i$ are independent. Otherwise express one in terms of an independent subset, take $d$ and contract with each germ partial derivative. All coefficients have zero partials and so are complex constants. This gives a nonzero constant vector $b_i$ with
\[
                 \sum b_i\,dX_i/X_i=d f,\qquad f=\sum b_i f_i .
\]
If $f$ is nonconstant complete it to a transcendence basis. Take the trace over the rational function field on this basis and the derivative in the $f$ coordinate. The logarithmic differentials become logarithmic derivatives of rational norms, while the right side becomes the positive degree of the extension. This is impossible at $f=\infty$ since rational logarithmic derivatives tend to zero. Here the trace rule follows by summing over embeddings into a normal closure and differentiating the product, the derivative extending uniquely in a finite separable extension.

If $f$ is constant, write the coefficients $b_i$ in a rational basis of their complex span over $\mathbb Q$, clearing rational denominators. We get $\sum B_j\,dZ_j/Z_j=0$ with rationally independent constants $B_j$ and nontrivial monomials $Z_j$ in the $X_i$ with integer powers. None is constant by independence of the $f_i$ modulo constants, using ordinary differentiation of the exponential. Complete $Z_1$ to a transcendence basis and repeat the trace argument with coordinate $Z_1$. Residues at zero of the resulting rational logarithmic derivatives are integers, the first being the positive extension degree. This contradicts the independence of the $B_j$.

Next suppose that the $\beta_j$ are dependent modulo the span of $\alpha_i$. Express one in terms of a subset independent modulo that span, plus $\alpha$ terms. Apply $d$, contract by each germ derivative and reduce modulo the $\alpha_i$. By (256) all derivatives of the coefficients of the selected $\beta_j$ vanish, so there is a nonzero vector $b\in\mathbb C^b$ of constant relation coefficients (using the same letter for the number of entries and the vector only here). More explicitly let $\mathcal B$ be the complex space of constant vectors $b$ such that
\[
                    \sum_j b_j\beta_j=\sum_i C_i\alpha_i,
                     \qquad C_i\in L .
\]
The preceding argument gives $\mathcal B\ne0$. Differentiating this identity and contracting, now retaining the $\alpha_i$, gives
\[
              \partial C_i=\sum_j b_j m_{ji}\partial Y_j,\qquad
                   C_i=C_i^0+\sum_j b_j m_{ji}Y_j,\quad C_i^0\in\mathbb C .
\]
Return to the **algebraic** exterior derivative of the relation and insert this expression to get
\[
                  \sum_i\alpha_i\wedge
                         \left(\sum_j b_j m_{ji}\beta_j\right)=0 .
\]
By extending the independent $\alpha_i$ to a basis, each parenthesis lies in their span. In particular $\mathcal B$ is stable under every diagonal map $b_j\mapsto m_{ji} b_j$. Polynomials in these maps project to each fixed weight $m_j=m$. Indeed a generic linear combination of their diagonals has distinct values on the distinct weights, and one then uses finite Lagrange interpolation. Thus choose a nonzero relation supported on a single weight $m\ne0$.

Set $t=m\cdot f$, $E=X^m$, $Y=\sum b_j Y_j$ and
\[
                    A(t)=\sum_{m_j=m}\frac{b_j e^{c_j}}{t+c_j}.
\]
This rational function has at least one genuine simple pole since offsets at this weight are distinct. The algebraic relation reads
\[
           dY-E A(t)\,dt=Y(m\cdot\alpha)+C^0\cdot\alpha .
\]
The wedge identity above implies $(m\cdot\alpha)\wedge(C^0\cdot\alpha)=0$, so $C^0=C m$. It follows that $Z=(Y+C)/E$ satisfies
\[
                            dZ=(A(t)-Z)\,dt .
\]
Thus $Z$ is algebraic over $\mathbb C(t)$ by linear dependence of the two algebraic differentials. Take normalized trace from $\mathbb C(t,Z)$ down to $\mathbb C(t)$ to obtain a rational $z$ with $z'+z=A$. A rational pole of $z$ of order $l>0$ gives order $l+1$ in $z'+z$, and a regular $z$ gives no pole. Both fail at a simple pole of $A$. This proves independence of all forms and (255).

### 3. Expressing the entire segment, including its derivatives

It suffices to work on the complement of all the supporting lines and point centers. For the oriented segment $y=a+t e$ put
\[
  H=e\cdot(x-a),\qquad \rho^2=(x-a)^2-H^2,\qquad
  R_t=\sqrt{\rho^2+(H-t)^2},\qquad u_t=R_t-H+t.
\]
For real points off the line $\rho>0$, $u_t>0$. Complexify with the positive determinations. Then
\[
       dt/R_t=du_t/u_t,\qquad
       t=H+\tfrac12\left(u_t-\rho^2/u_t\right),\qquad
              R_t+t=H+u_t .
\]
In particular the exact segment integral times $4\pi$ is
\[
 e^{ikH}\int_{u_{t_0}}^{u_{t_1}}
        e^{iku}P\big(H+(u-\rho^2/u)/2\big)\frac{du}{u}.              \tag{257}
\]
Expand the Laurent polynomial, integrating the nonnegative powers as a polynomial times $e^{iku}$. For powers less than $-1$, differentiation of $e^{iku}u^{j+1}$ reduces to the next power. This leaves only the primitive with derivative $e^{iku}/u$. Take the same antiderivative on the entire positive real axis for every endpoint. Its germs in argument $h=iku$ have derivative $e^h/h$ with respect to $h$. Spatial derivatives of this term give algebraic multiples of $e^{iku}$ by the chain rule. In particular no new primitives occur no matter how high the orders in (254).

Let $y$ run over the distinct real endpoints and point centers. The radical is $R_y=|x-y|$ on real points. Grouping after (257), the equation for a zero, before dephasing, is of the form
\[
 e^{ikd\cdot x}+\sum_y A_y(x)e^{ikR_y}
       +\sum_{y,e} B_{ye}(x)e^{ik e\cdot x}
                   Y\big(ik(R_y-e\cdot(x-y))\big)=0 .             \tag{258}
\]
All coefficients are rational in $x$ and the radicals with complex constants. In the local complexification of the conjugate equation use minus signs in every exponential and conjugate coefficients. Choose the conjugate primitive on the negative imaginary arguments. Group all occurrences with the same $(y,e)$ before considering a relation.

### 4. Restriction to a wall

Suppose a smooth real zero patch existed. Shrink it to avoid the finitely many full lines and centers. These do not disconnect the complement in three dimensions, by perturbing polygonal paths. The field is analytic there and cannot be identically zero because the outgoing sum decays in real directions while the plane has modulus one. There is a point of the patch with nonzero complex gradient, since Cauchy zero data on an open patch would give vanishing by local extension by zero and interior unique continuation. Take the smooth complex hypersurface germ $V$ at this point defined by (258). The real patch is a uniqueness set on $V$: its two real tangent vectors are complex independent, so a leading nonzero holomorphic Taylor polynomial cannot vanish in all these real tangent directions. The conjugate equation consequently holds on the same complex germ.

Take $K$ generated by restricted coordinates $x$ and the finitely many radicals. Its transcendence degree is either two or three, and the differential rank is two. In (255) take a rational basis modulo constants of all exponents and primitive arguments used, including the coordinate phases $ik x_j$, divided by a common positive integer so that all original exponents are integer combinations plus constants. Constant primitive arguments can be treated separately. All others are grouped as **distinct arguments**, not just distinct weights.

#### 4.1. Coordinate transcendence degree three

In this case $K$ is the full multiquadratic field over three rational variables. The distinct polynomials $(x-y)\cdot(x-y)$ are irreducible over $\mathbb C$ (rank three in their quadratic parts) and have independent square classes by the orders at these irreducible divisors. Hence the individual radicals are linearly independent even together with one over the rational coordinate field, by the independent sign changes. In particular all the primitive arguments in (258) are distinct, nonconstant and also distinct from all arguments in its conjugate, since equality with an opposite argument would require a sum of positive-branch radical symbols to be affine. Distinct orientations at the same center give distinct linear forms.

If any $B_{ye}$ is nonzero, (258) solves for one primitive, and its conjugate solves for a **different** primitive among a disjoint list, with nonzero coefficients that use only $K$ and the exponential variables. If the number of distinct primitives in the two lists is $b$, the transcendence degree of $L$ is therefore at most $3+n+b-2$, contradicting (255). This step is where it matters that the wall is real and that the outgoing determination is used for every source.

If there is no primitive contribution, keep only the radical and coordinate phases in forming the list. After division by the nonvanishing incident factors the two equations are
\[
       1+\sum_y A_y Z_y=0,\qquad 1+\sum_y A_y^\sharp/Z_y=0,\qquad
                          Z_y=e^{ik(R_y-d\cdot x)} .
\]
We may use all $ik(R_y-d\cdot x)$ as part of the rational basis, together with a basis for the coordinate forms, by the independence of the radicals. Thus these variables can themselves be used as exponential generators, rescaling just the coordinate basis when needed. If there are at least two nonzero terms, the first equation is irreducible in the Laurent variables, being linear with constant one. The second does not vanish identically on it: choose one nonzero variable tending to zero and solve the first for another one with nonzero limit, keeping remaining variables generic and nonzero. Then only one term of the second equation has a pole. This again eliminates at least two degrees of freedom over $K$. If there is just one term, cancellation would require $A_y A_y^\sharp=1$ in $K$. On physical real points this would give modulus one for the entire scattered sum, contrary to decay on any ray avoiding the lines at large distance. With no terms there is no zero.

#### 4.2. Coordinate transcendence degree two

If an argument $ik(R_y-e\cdot(x-y))$ is constant on the surface, that surface is locally an open part of the real paraboloid
\[
           R_y=e\cdot(x-y)+b,\qquad b>0 .
\]
Positivity follows from the choice off the line. In coordinates $h=e\cdot(x-y)$ and $X_\perp=(x-y)-he$, the equation is $h=(|X_\perp|^2-b^2)/(2b)$. The paraboloid contains no straight line, so deletion of all the finitely many supporting lines and point centers removes only finitely many points. Its remaining real surface is connected and real analytic. Vanishing would continue to infinity on it, impossible by the uniform $O(1/|x|)$ decay of the actual compact outgoing potentials and their fixed derivatives.

Otherwise (255) says that all the exponential generators and all the distinct nonconstant primitives are algebraically independent over $K$. Repeated primitive arguments on the patch use the same choice of analytic antiderivative: for (258) the argument before multiplication by $ik$ is real positive. Thus they combine without an extra constant term. No primitive in the conjugate expression can have the same argument as one in (258), since the signs of the imaginary arguments on real points differ. In (258) alone, independence requires cancellation of the incident monomial by a point or endpoint exponential of the same weight. This implies $R_y-d\cdot x$ constant on the patch for some $y$. Avoiding also the finitely many lines $y+\mathbb R d$, this is again the paraboloid case just excluded.

Both possibilities for the complex surface have failed. Finally an actual material realizing the outgoing column would have its true total equal to (254) throughout the own fluid with all lines and centers deleted, by exterior far-field uniqueness and path connectivity after the deletion. Passing to the wall on a smooth patch disjoint from these sets gives the forbidden real zero. This proves the assertion for the original problem, including obstacles that would not contain the proposed sources.

### 5. Scope of the failed synthesis

There is no norm or number-of-modes hypothesis in this result. For example use distinct transverse offsets in half-turn pairs, independent segment lengths and polynomial densities on a finite subdivision, and add point and tangential derivative corrections to impose common far data with even azimuths. The missing equation $p+v=0$ already fails on every open real two-dimensional patch for the exact radiation. The obstruction includes arbitrary further repairs of this same form. Formula (257) uses the characteristic frequencies along the chosen lines. A general density on a segment, a surface density, or a limit of approximating arrays can have different analytic relations. One cannot apply finite transcendence-degree counts directly to such a limit. The result does not establish general half-turn uniqueness or solve CB.
