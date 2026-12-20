# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Arbitrarily many compact continuous lines with polynomial–exponential densities

### 1. Result

Take the original experiment with real $k>0$, real $|d|=1$, only $p=e^{ikd\cdot x}$ with coefficient one, the physical three-dimensional outgoing condition, whole smooth sound-soft walls and FF4. In (254) of [segments.md](segments.md) replace the factor $e^{ikt}$ on each oriented segment by
\[
                            e^{i\lambda t},\qquad\lambda\in\mathbb C .
                                                                    \tag{259}
\]
The numbers $\lambda$ are unrestricted and independent, so this includes **arbitrary finite exponential polynomials** on each part of each segment, with all repetitions allowed. Retain all the spatial derivatives and point multipoles in (254). All centers and all lines are real. **The resulting total cannot vanish on any real smooth surface patch disjoint from the sources. Its scattered far coefficient cannot agree exactly with the physical column of any legal material.** In particular, using both members of each half-turn source orbit and any such continuous strengths cannot give the requested nonsymmetric obstacle. The prescribed physical plane is unchanged.

We use the algebraic differential argument from [segments.md](segments.md), and include a matrix version because now an irreducible order-two equation enters. A related method for flat connections is developed by [Blázquez-Sanz, Casale, Freitag and Nagloo, A differential approach to the Ax–Schanuel, I](https://arxiv.org/abs/2102.03384), in particular §3. The independent exponentials here require care with tori. We prove the needed rank bound directly and do not assume a sparsity property for arbitrary tori.

### 2. The exact two-dimensional systems

Choose one orientation $e$ of each full supporting line, reversing signs of modulation frequencies as necessary. Divide the segments at the finitely many polynomial changes. Write $a$ for an endpoint and set
\[
       t=e\cdot(x-a),\quad \rho=|(x-a)-t e|,\quad R_a=|x-a|.
\]
Take real positive determinations away from the lines and analytically continue locally. For $\sigma=\pm1$ and $\lambda^2\ne k^2$ put
\[
       f=i(\sigma k R_a-\lambda t),\qquad E=e^f,\qquad
       c=k^2-\lambda^2 .
\]
Here $\sigma$ distinguishes outgoing and conjugate terms. In the conjugate of the specified problem the frequency entering these formulas is $-\bar\lambda$ if the original frequency is $\lambda$. The following endpoint functions may be chosen consistently for a given $(e,\lambda,\sigma)$ on each line:
\[
       \partial_t Y=E/R_a,\qquad
       Y_{\rho\rho}+\rho^{-1}Y_\rho+cY=-Y_{tt}-2i\lambda Y_t .       \tag{260}
\]
For example integrate the first equation from $t=0$, adding a function of $\rho$ found by solving the second equation there. Use the same initial choice at every endpoint on a line with given parameters. The $\partial_t$ derivative of the second equation holds because $e^{i\lambda t}Y_t$ is the radial fundamental wave apart from a constant. Hence (260) holds for all $t,\rho>0$ and also for $t\le0,\rho>0$.

Write $y=(Y,\rho Y_\rho)^t$ as a column. In analytic differentials
\[
 \partial y=A y+\eta E,\qquad
 A=\begin{pmatrix}0&1/\rho\\-c\rho&0\end{pmatrix}\partial\rho .
                                                                    \tag{261}
\]
Here $\eta$ is an algebraic two-entry column of one-forms. Its $t$ coefficients are $1/R_a$ and $\rho\,\partial_\rho(E/R_a)/E$, and its $\rho$ coefficients are $0$ and $-\rho(\partial_t(E/R_a)+2i\lambda E/R_a)/E$. In particular the combined connection on $(y,E)$ is flat, since $d A-A\wedge A=0$ and the compatibility of (260) gives $d\eta-A\wedge\eta-\eta\wedge d f=0$. These latter identities are identities of algebraic forms on the independent spatial variables.

To see that the systems suffice, put $H=e\cdot(x-a_{\rm ref})$ for a common coordinate origin on the line. For a point of source coordinate $s$ use $t=H-s$, $u=\sqrt{t^2+\rho^2}-t$. A uniform segment after division by $e^{i\lambda H}$ is the difference of the two endpoint $Y$'s, up to constant normalization. For polynomial strength the integrand in $u$ after this division is
\[
    \exp\{i(a_1 u+a_2\rho^2/u)\}\,
            P\left(H+(u-\rho^2/u)/2\right)\frac{du}{u},
      \quad a_1=(\sigma k+\lambda)/2,\quad a_2=(\sigma k-\lambda)/2 .
\]
Both $a_i$ are nonzero. Differentiating a Laurent monomial times the exponential reduces all integral powers to the two powers $-1,-2$, plus rational endpoint multiples of $E$. Indeed the derivative at exponent $j$ has terms of powers $j,j-1,j-2$ with nonzero extreme coefficients. The power $-2$ integral follows by a $\rho$ derivative of the $-1$ integral at fixed $H$, dividing by $2ia_2\rho$ and accounting for the two endpoint derivatives. Thus all these segments and their spatial derivatives reduce to algebraic linear combinations of $e^{i\lambda H}y$ and $e^{i\sigma kR_a}$. The characteristic frequencies $\lambda^2=k^2$ are already reduced by (257) using either orientation. They give scalar primitives with
\[
      f=i\sigma k(R_a-t),\qquad \partial Y=E\,\partial f/f .
\]
Here $t$ uses the orientation in (257), so the modulation along it has sign $\sigma$. In every case the additive initial term of a primitive cancels between the endpoints or is carried consistently by the derivative of their difference.

### 3. Two algebraic differential obstructions

We give the details used for the homogeneous system in (261). All algebraic differentials in this proof are over $\mathbb C$.

**(i) Invariant lines.** The scalar equation $h''+\rho^{-1}h'+ch=0$ for $c\ne0$ has no algebraic logarithmic derivative, even in any larger finitely generated field with algebraic differential understood in every direction and $\rho$ nonconstant. Indeed the logarithmic derivative would have
\[
          d w=(-w^2-w/\rho-c)d\rho .
\]
By dependence of algebraic differentials it is algebraic over $\mathbb C(\rho)$. At an ordinary finite point every unbounded branch has a simple pole with residue one, by comparing the first terms in Puiseux expansions of $w'+w^2+w/\rho+c=0$. At zero no branch has a pole: a power more singular than $-1$ leaves $w^2$ dominant, a power strictly between $-1$ and zero leaves $w'+w/\rho$ dominant, and at $-1$ those last terms cancel at leading order leaving $w^2$. At infinity no leading nonzero power other than zero can balance the constant and square. The constant is a nonzero root of $w_0^2=-c$ and the next term is $-1/(2\rho)$ by the linear term $2w_0(w-w_0)$ and $w_0/\rho$. The normalized trace is rational, with nonnegative finite residues but coefficient $-1/2$ of $1/\rho$ at infinity, impossible by partial fractions. Thus no nonzero column $v$ over such a field satisfies $dv=A v+\chi v$ with a scalar one-form $\chi$. The first component cannot vanish identically by the first row, and $w=v_2/(\rho v_1)$ would be the forbidden solution. The same assertion holds for the dual system because a traceless two-by-two matrix preserves the alternating form infinitesimally.

**(ii) Intertwiners.** Work with three algebraically independent spatial coordinates. For different pairs (supporting line, $c$), no invertible matrix $B$ in a finitely generated extension satisfies the algebraic identity $dB=A_1 B-B A_2$. For different lines the two distances $\rho_i$ are algebraically independent. The perpendicular gradients of their squares are generically not parallel: for parallel distinct axes use the displacement of their centers in the transverse plane; for nonparallel axes take $x$ very far along a direction whose projections onto the two perpendicular planes are not parallel. For instance choose a direction in the plane perpendicular to the first axis with nonzero dot product with the second and not parallel to it. The differential equation implies $B$ algebraic over $\mathbb C(\rho_1,\rho_2)$ entrywise by passing to relative differentials. Specializing the second argument at a generic constant now yields an invertible algebraic horizontal frame for the first, contrary to (i). This specialization can be made in a local holomorphic branch away from poles, ramification and determinant zeros, keeping a nonzero defining polynomial for each entry.

For the same line, $B$ must be algebraic in its one radius. Pass on both sides from $(h,\rho h')$ to $(h,h')$. The two connection matrices in this frame tend at infinity to
\[
                      M_j=\begin{pmatrix}0&1\\-c_j&0\end{pmatrix}.
\]
At the leading Puiseux power of the transformed matrix, differentiation lowers the power, so the leading nonzero coefficient $B_0$ must satisfy $M_1 B_0=B_0 M_2$. Squaring and using $c_1\ne c_2$ contradicts this.

### 4. A real zero patch and the algebraic case

As in §4 of [segments.md](segments.md), a smooth real zero patch produces a smooth complex surface germ $V$ on which both the original equation and the conjugate equation hold. We may avoid all the finitely many lines and centers. Let $K$ be the field generated by the restricted coordinates and all radicals used, including $\rho$. Its transcendence degree is two or three.

Suppose first it is two. If one of the distances $\rho$ in use is constant, the real patch is part of a circular cylinder of positive radius. The total cannot vanish on such a patch. Indeed the cylinder minus all lines and centers is a union of unbounded connected pieces: lines contained in it are parallel generators, and other lines remove only finitely many points. The field is analytic there and decays after subtraction of the unit plane. This contradicts analytic continuation along the cylinder. Constant characteristic primitive arguments are ruled out by the paraboloid argument in [segments.md](segments.md). Thus assume all used $\rho$ and characteristic arguments nonconstant.

The coordinate derivatives on $V$ may be taken with respect to two independent restricted spatial coordinates, shrinking at a generic regular point. Since $K$ is then algebraic over the rational functions in these two coordinates, it is stable under these derivatives, and equality of ordinary differential forms with coefficients in $K$ is equality in $\Omega^1_{K/\mathbb C}$. Consider finite-dimensional $K$-spaces of meromorphic germs stable under the two derivatives, with their induced differential systems. A subspace below means a stable one. Let $D$ be the span of the endpoint exponentials $e^{ikR_a}$, which are one-dimensional systems individually. Work first modulo $D$.

By (261), modulo $D$ the components of each $e^{i\lambda H}y$ for a noncharacteristic segment in the original equation span either zero or a simple system of dimension two. Indeed the free two-symbol system in that basis has derivative matrix $A+i\lambda\,dH\,I$, with a stable line of combinations only if there is a projective solution for the dual, impossible by §3(i). The actual components modulo $D$ form a quotient of this system. The sum of these images thus has only simple factors of rank two. For clarity, on successively adding a simple subspace, it either lies in the previous sum or intersects it in zero. Every subspace of the sum then has a filtration with the same types of nonzero factors, by intersection with this chain and injection of successive quotients into simple systems.

On the other hand the incident plane and all the **twisted** characteristic primitives in (258) span, modulo $D$, a sum of rank-one systems, since differentiating the primitive contributes just its endpoint exponential after the twist. Thus the two sums intersect in zero. Any cancellation in the full field would require the incident plane plus characteristic contributions to belong to $D$. The independence argument of §4.2 of [segments.md](segments.md) rules this out: the primitive terms cannot cancel a pure exponential unless their total coefficients vanish after identical arguments are grouped, and no endpoint exponential has the plane weight except on a paraboloid, already excluded. This treats the case of an algebraic wall germ without assuming the segment strengths have aligned frequencies.

### 5. Algebraically independent coordinates on the wall

Assume henceforth that the restricted coordinates are algebraically independent, so $K$ embeds the full spatial algebraic function field generated by all the indicated roots. All algebraic identities of spatial differential forms can be used in algebraic differentials of the germ field, since the three independent coordinates are still part of a transcendence basis even on this two-variable analytic germ.

As in (255) choose phases $f_i$ in $K$, rationally independent modulo constants, spanning all arguments in use, including coordinates times $ik$, such that all needed exponentials are monomials in $X_i=\exp f_i$ times constants. For the noncharacteristic systems, use **one** fundamental matrix $H_l$ with determinant one for each distinct (line, $c$), indexed by $l$, solving the homogeneous system in the radius. Local existence follows from the regular ordinary equation and zero trace of its coefficient matrix. For each endpoint system indexed by $j$ use
\[
      \partial y_j=A_{l(j)} y_j+\eta_j E_j,\qquad
                   E_j=e^{c_j} X^{m_j},\quad f_j^*=c_j+m_j\cdot f .
\]
Here $f_j^*$ is the endpoint argument from §2, $m_j$ an integer weight, $c_j$ a constant offset, and repeated systems are combined using the same choice of primitive. For a characteristic primitive use scalar $H=1$, $A=0$, $\eta_j=d f_j^*/f_j^*$. Include both signs for the two zero equations, with the conjugate choices for the reflected equation. One may choose the initial data in (260) real zero for $Y(0,\rho)$ and its $\rho$ derivative at one fixed value of $\rho$ in the inhomogeneous initial ordinary equation. This ensures consistency under conjugation.

Every weight $m_j$ is nonzero. For the same homogeneous block $l$ and the same weight there is just one system after combining. Indeed the radical in the argument specifies $(a,\sigma)$ by independent square classes as in [segments.md](segments.md), and then the fixed line orientation and the linear part specify $\lambda$. For characteristic scalar blocks the linear term instead specifies the oriented direction. A given point and oriented direction determine the line. In particular no outgoing endpoint system is also a conjugate system, even when both are used on the same line.

Let $L$ be generated over $K$ by the $X_i$, all entries of the $H_l$ and all $y_j$. Write $N$ for the number of torus variables $X_i$, $b$ for the number of distinct two-dimensional homogeneous blocks and $m$ for the total number of scalar entries of all the $y_j$. We claim
\[
                    \operatorname{trdeg}_{\mathbb C}L
                                     \ge 2+N+3b+m .                \tag{262}
\]
The proof below uses matrices of algebraic differential forms in $L$. Their ordinary analytic images on the germ vanish; we will prove they are independent before taking those images.

#### 5.1. Passing from relations to a Lie subalgebra

The forms are
\[
 \begin{split}
 \alpha_i&=dX_i/X_i-d f_i,\qquad
 \Gamma_l=H_l^{-1}(dH_l-A_l H_l),\\
 \Theta_j&= H_{l(j)}^{-1}\big(dy_j-A_{l(j)}y_j-\eta_j E_j
                                          -y_j(m_j\cdot\alpha)\big).
 \end{split}                                                       \tag{263}
\]
Each $\Gamma_l$ has trace zero. These are the entries of a form $\Omega$ with values in the Lie algebra
\[
 \mathfrak g=
 \left(\mathbb C^N\oplus\bigoplus_l\mathfrak{sl}_2(\mathbb C)\right)
          \ltimes\bigoplus_j V_j,
 \qquad
 (a,B)v_j=B_{l(j)}v_j-(m_j\cdot a)v_j.
\]
Here $V_j$ has dimension two for (261) and one for a scalar primitive, using zero $B$ in that case. The last summand is abelian. Equivalently take the scalar diagonal forms and, for each $j$, the upper triangular block
\[
 \begin{pmatrix}\Gamma_{l(j)}&\Theta_j\\0&m_j\cdot\alpha\end{pmatrix}
   =G_j^{-1}(dG_j-\mathcal A_j G_j),\quad
 G_j=\begin{pmatrix}H_{l(j)}&y_j\\0&E_j\end{pmatrix},\quad
 \mathcal A_j=\begin{pmatrix} A_{l(j)}&\eta_j\\0&d f_j^*\end{pmatrix}.
\]
In algebraic differentials $d\mathcal A_j=\mathcal A_j\wedge\mathcal A_j$ as in §2, also directly for the scalar primitive. Therefore $d\Omega=-\Omega\wedge\Omega$ by differentiation, in the indicated block realization.

Consider all scalar entries with only three independent positions per traceless block. Express each dependent entry over $L$ in terms of an independent sublist. Exterior differentiation followed by contraction with each ordinary germ derivative kills the terms from $d\Omega$ since all entries vanish on those derivatives. Independence then makes all relation coefficients constant. This is the same scalar-extension argument as in (256). Consequently there is a complex linear subspace $\mathfrak h\subset\mathfrak g$ such that
\[
                \Omega=\sum_\ell h_\ell\,\xi_\ell ,
\]
where the $h_\ell$ are a basis of $\mathfrak h$ and the scalar algebraic forms $\xi_\ell$ are independent over $L$. It is a Lie subalgebra: for any linear functional annihilating $\mathfrak h$, apply it to $d\Omega=-\Omega\wedge\Omega$. Independence of the wedges of pairs of the $\xi_\ell$ shows it kills every $[h_\ell,h_{\ell'}]$.

#### 5.2. The reductive part is full

The torus projection is full by the logarithmic differential proof in §2 of [segments.md](segments.md), valid in any of these finitely generated fields. The projection to each $\mathfrak{sl}_2$ is full too. Otherwise a proper complex Lie subalgebra has an invariant line. For dimension one use an eigenline. For dimension two the derived algebra has dimension at most one. In the noncommuting case it is generated by a nonzero matrix $N$ with $[B,N]=\lambda N$ for some $B$ in the subalgebra and $\lambda\ne0$ (the centralizer of a nonzero traceless two-by-two matrix in $\mathfrak{sl}_2$ has dimension one). Taking the trace after multiplication by $N$ gives $\operatorname{tr}N^2=0$, so its kernel is an invariant line. Given such a line with vector $v$, the algebraic differential of $H_l v$ equals $A_l H_l v$ modulo its own span by (263). This contradicts §3(i).

A Lie subalgebra projecting onto each of a product of simple $\mathfrak{sl}_2$ factors must be the whole product unless two projections are related by an automorphism. Indeed proceed by induction. Once the previous projection is full, the kernel in the last factor is an ideal, zero or the entire last factor. In the zero case there is a surjective homomorphism from the previous product to the last factor; by simplicity and commutation it factors by an isomorphism through one previous factor. Every automorphism of $\mathfrak{sl}_2(\mathbb C)$ is conjugation by an invertible two-by-two matrix: conjugate the image of the diagonal generator to $\operatorname{diag}(1,-1)$ using its adjoint eigenvalues $0,2,-2$, then rescale the two root generators by reciprocal factors via a diagonal conjugation. Thus if two projections were linked we would have $\Gamma_1=C\Gamma_2 C^{-1}$ for a constant invertible $C$. The matrix $H_1 C H_2^{-1}$ is then an algebraic differential intertwiner as excluded in §3(ii). This proves fullness of the simple part. The derived algebra of the projected subalgebra now contains that whole simple part with zero torus projection, since the simple part is perfect. Together with the torus projection this proves surjectivity onto the full first summand $\mathfrak r$ of $\mathfrak g$.

#### 5.3. The endpoint translations are full

The kernel of the projection of $\mathfrak h$ to $\mathfrak r$ is an $\mathfrak r$-invariant subspace of the translation summand. It is a direct sum of whole $V_j$'s. Indeed use polynomial projections from a generic torus element to separate distinct weights. Within one weight, each two-dimensional block occurs at most once and an element of its own $\mathfrak{sl}_2$ acting invertibly separates it from all other blocks, after which the full standard action generates the block. At most one scalar block remains by the uniqueness above.

If $V_j$ were absent from the kernel, the projection to $\mathfrak r\ltimes V_j$ would be the graph of a linear map $b:\mathfrak r\to V_j$ with
$b([x,y])=x b(y)-y b(x)$. Choose a central torus element $a$ acting on $V_j$ by a nonzero scalar. Then $b(x)=x v$ with $v=b(a)/(a|_{V_j})$ constant. In terms of forms this gives $\Theta_j=\Gamma_{l(j)}v-v(m_j\cdot\alpha)$. It follows that
\[
     Z=(y_j-H_{l(j)}v)/E_j
          \quad\text{satisfies}\quad
           dZ=A_{l(j)}Z+\eta_j-Z\,d f_j^* .                        \tag{264}
\]
All differentials on the right are over the spatial base, so the entries of $Z$ are algebraic over $K$ by relative differentials in characteristic zero. For a scalar primitive this would give $dZ=(1/f_j^*-Z)d f_j^*$, excluded by the rational-trace argument at the end of §2 of [segments.md](segments.md).

For a two-entry block take the first component and differentiate in $t$ keeping the two transverse coordinates fixed. This is allowed in (264) because the restricted three spatial coordinates are algebraically independent and the equations here are **algebraic differential identities**. With $u=R_a-t$, $dt/R_a=-du/u$ and $f_j^*=i(a_1u+a_2\rho^2/u)$, it would give
\[
     \frac{dZ_1}{du}+i(a_1-a_2\rho^2/u^2)Z_1=-1/u .               \tag{265}
\]
The unknown is algebraic over the rational functions in $u$ with the transverse coordinates as constants, since $t,R_a$ are rational in $u$ over these constants. The normalized field trace again gives a rational solution. No finite nonzero pole of this rational solution is possible, since its derivative would give an uncanceled highest pole, also over an algebraic closure of the constants. At zero its first power must be $1$ because $a_2\ne0$ and the double pole in the coefficient dominates differentiation. At infinity its leading power must be $-1$ since $a_1\ne0$. This is impossible for a rational function regular on the whole finite line. Thus every endpoint translation belongs to the kernel.

We conclude $\mathfrak h=\mathfrak g$. All $N+3b+m$ indicated scalar forms are independent in $\Omega^1_{L/\mathbb C}$. The ordinary derivatives of the hypersurface coordinates still have rank two after passing to the germ field. Since the forms vanish on both those derivatives, extending scalars gives (262).

### 6. Two real rows of the physical wall

By §2, after collection the zero equation consists of the plane exponential, endpoint exponentials with algebraic amplitudes, and linear combinations of the components of $y_j$ with coefficients in $K(X_i)$. Use the consistent choices in §5 for equal endpoints. If any coefficient of a $y_j$ is nonzero, the original identity eliminates one entry and the conjugate identity eliminates another in a disjoint set. The nonzero coefficient is an algebraic spatial amplitude times a nonvanishing twist, because the orientation, modulation and line are fixed for that endpoint system up to a constant change of coordinate origin. The conjugate coefficient is nonzero as well. The field then has transcendence degree at most $3+N+3b+m-2$ since every $H_l$ has determinant one. This contradicts (262).

If all these terms have canceled, the remaining equations are just the two Laurent equations of §4.1 of [segments.md](segments.md) with arbitrary algebraic amplitudes on the spatial base. That argument requires only independence of the endpoint radical phases with respect to the linear phases, and real decay of the full scattered sum if a single term remains. These hold here: one can apply (255) with no primitives using a basis consisting of the dephased endpoint phases $ik(R_a-d\cdot x)$ and the coordinate phases; the three independent coordinates and the radicals generate the base of transcendence degree three. Thus even this case is impossible. This proves the patch assertion. The same removal of finitely many lines along paths in the true connected exterior as after (258) proves the assertion for full physical far data.

The proof specifically uses finite linear systems over an algebraic spatial base. A density may have excellent angular decay and still have no such finite description. The argument neither passes to limits of the tested sources nor presumes that all physical columns have this representation.
