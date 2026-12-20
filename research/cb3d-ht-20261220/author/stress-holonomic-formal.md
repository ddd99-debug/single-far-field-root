# Does a single prescribed plane wave and its full complex far field determine a legal three-dimensional sound-soft obstacle?

## Author-side stress test of the formal projection and forward calculation

I checked [holonomic.md](holonomic.md), primarily §§4–6, first with SHA-256
`2015ae4264e15439564c80df125a3599a6c52d920ac1bf732a684693ae3d235f`
and then with §7 added in
`bf887eb82b9af58e99a29580cc87484cdc65385428e86534233f1c8c66679924`.
This is an internal calculation only. It neither certifies all the algebraic group arguments in §§1–3 nor supplies a formal review verdict. I find no fatal coefficient or branch error in §§4–6 if the full spatial identity (289) and the descriptions of $a,b$ in §3 are available. The locality of the formal projection merits a precise convention, detailed below.

### 1. Input needed from the preceding reduction

Write $u=x/r$, $H=1-d\cdot u$, and fix a generic angular chart off $H=0$. I used the following inputs.

1. The two actual functions $V_\sigma$ have the convergent expansion (282) in integer inverse powers, starting at order at least one. Their coefficients extend holomorphically to a common complex neighborhood of the real sphere including $d$. This follows for the outgoing solution by factoring out $e^{ir}$ in the compact Green representation and for the other sign by conjugating the coefficients on real directions. No outgoing estimate for another column of a fundamental matrix is needed.
2. The coefficients $W_{\sigma,j}$ of the finite polynomial $V_{\sigma,s}=\sum_j W_{\sigma,j}s^j$ are in the linear span of the fundamental matrix entries, each solves (283) for the indicated sign, and $W_{\sigma,0}=V_\sigma$. The coefficient equation follows by keeping $s$ independent of $x$ while differentiating. Substitution of $-a(x)$ is performed only after the coefficient equations have been extracted.
3. The functions $a,b$ are rational in the two prescribed derivative columns over a finite algebraic spatial extension, with $b\ne0$, and on a full spatial germ
\[
 T^m b=e^{ma},\quad T=e^{irH},\quad 0\ne m\in\mathbb Z,\qquad
 \sum_j W_{\sigma,j}(-a)^j=-\exp\{\sigma(a-irH)\}.                 \tag{F1}
\]
The sign check is that after the two right actions the multiplicative block has changed to $T'=Te^{-a}$. Thus the $+$ field entry is $-1/T'$ and the $-$ entry is $-T'$. Both equations must be continued with the **same** $a$ and the same spatial determination. If these equations held only on the wall, the calculation below would not apply.

At a generic angle the spatial algebraic coefficients have convergent Puiseux expansions at infinity. Indeed after clearing denominators and choosing a square-free polynomial, avoid the angular zeros of the leading terms in inverse radius of its leading coefficient and discriminant. A sufficiently divisible power substitution kills the permutation of the finitely many roots in a punctured product chart. The elementary polynomial root bound then gives a pole bound, and Laurent expansion gives the required convergence. This applies to finitely many algebraic generators simultaneously. The two derivative columns are meromorphic in inverse radius by the first input and the polar chain rule. Hence $a,b$ are Laurent germs after the same substitution, upon taking a generic chart for any nonzero denominators. They are not required to be algebraic functions of $x$.

In fact before any projection, with $\tau=r^{-1/N}$ and $c=a-irH$, (F1) gives
\[
                         m c_\tau=b_\tau/b .
\]
For a nonzero Laurent germ $b=\tau^\nu b_0$ with $b_0$ a unit, the right side has order at least $-1$ and residue $\nu$. A derivative of a Laurent germ has zero residue. Any polar term of $c$ would give order at most $-2$ in its derivative. It follows that $\nu=0$ and $c$ is regular in $\tau$. Consequently the right side of the second identity of (F1) is already a convergent unit. This justification works for negative $m$ as well. It avoids assigning any exponential of a formal pole to the coefficient field.

### 2. Formal projection, including the change of angular point

Let $F$ be the fraction field of holomorphic germs in the two angular variables and $\tau$ at the chosen base point, embedded by Laurent expansion in $K=K_0((\tau))$, where $K_0$ is the angular meromorphic germ field. Let $\delta=\tau\partial_\tau$, and write $\partial_1,\partial_2$ for angular derivatives at fixed $\tau$. Form the actual finite-dimensional $F$-space spanned by 1 and the finitely many matrix entries on a sector, and extend scalars abstractly to $K$. Denote this differential space by $M$. The three derivatives commute by the actual flat system. The symbol $1$ is a horizontal vector. All the identities to be tested have finite coordinate descriptions over $F$ in a basis from that space. In particular (F1) is a **linear** identity in $M$ because powers of $a$ and the convergent right side are scalars. The projection we seek will not be multiplicative on auxiliary solutions.

#### 2.1. The radial part

Put $L=\log\tau$ with $\delta L=1$ and $\partial_i L=0$. Choose a filtration by $\delta$-stable subspaces starting at $K\cdot1$, extending one cyclic quotient at a time. The choices may first be made over $F$ by repeatedly adjoining a vector outside the previous subspace and all its $\delta$-derivatives until the first dependence modulo that subspace. Independence persists after extension of scalars. For a lifted cyclic generator $y$ the relation is
\[
 P(\delta)y=y_{\rm old},\qquad
 P(\delta)=\sum_{i=0}^d c_i(\tau)\delta^i,\qquad c_d\ne0 ,
\]
with the coefficients on the left of the operators and with the first $d$ iterates independent modulo the old space. A map commuting with $\delta$ on the old space extends if $P(\delta)Z$ can be prescribed in $K[L]$. One then sets the images of the first $d$ iterates to the corresponding iterates of $Z$. The displayed relation is precisely the remaining commutation condition on the new basis elements.

Multiply the equation by a power of $\tau$ so the least coefficient order of the operator is zero. Write $P=\sum_{l\ge0}\tau^l P_l(\delta)$ with $P_0\ne0$. With $Z=\sum_j\tau^j Z_j(L)$ and right side $\sum_j\tau^j B_j(L)$, the recursion is
\[
 P_0(j+\partial_L)Z_j
     =B_j-\sum_{l\ge1} P_l(j-l+\partial_L)Z_{j-l}.                  \tag{F2}
\]
The shifted argument $j-l$ in the lower terms matters. Starting at a finite lower index no greater than the order of the right side and all integral roots of $P_0$, set earlier coefficients to zero. The sum in (F2) is finite. At a nonroot the leading operator on polynomials in $L$ is invertible and preserves the degree bound. At a root of multiplicity $b$ it is $\partial_L^b$ times an invertible polynomial in $\partial_L$ with nonzero constant term. This operator is surjective and admits solutions of degree increased by at most $b$. Only finitely many integer indices are roots in $K_0$. The degrees in $L$ are therefore bounded uniformly over all $j$, and the solution belongs to $K[L]$. No $\tau$-convergence of this series is required.

A homogeneous solution can start only at an integral root, and choices at a root have dimension at most its multiplicity. Thus
\[
 \mathscr H=\operatorname{Hom}_{K,\delta}(M,K[L])
\]
is finite-dimensional over $K_0$ by the filtration. The constants of $\delta$ in $K[L]$ are exactly $K_0$, since $(j+\partial_L)P=0$ with $P$ polynomial forces $j=0$ and constant $P$ if nonzero. Evaluation at $1$ maps $\mathscr H$ onto $K_0$ by extension.

#### 2.2. Two angular derivatives

Define
\[
 (\nabla_i\phi)(y)=\partial_i(\phi(y))-\phi(\partial_i y).
\]
The right side is $K$-linear in $y$, since the product derivatives of the scalar cancel. It still commutes with $\delta$, by the two commutations with $\partial_i$. These operators are a flat connection on $\mathscr H$ because the two angular derivatives commute on both sides. Evaluation at 1 respects this connection. Hence on a small ordinary angular polydisk a horizontal section with initial value evaluating to 1 continues to evaluate to 1. In matrix coordinates the horizontal system can be solved first in variable one along the second-coordinate center, then in variable two. The first equation remains valid by the homogeneous second-variable equation for its defect, using zero curvature.

**Locality precaution.** An abstract field of all meromorphic germs at one point need not act by restriction at a different prescribed point. A precise way to read the local assertion in §4 is to use a finite presentation of the part being retained, and to re-form the coefficient field at an ordinary angular point as follows.

* Choose the basis, filtration, derivative matrices, finitely many marked vector coordinates including the $W_{\sigma,j}$, and the identities (F1) over $F$ first. Evaluate no arbitrary extra element of the abstract completion at a second point.
* On a smaller angular patch the Laurent coefficients of these finitely many meromorphic data are holomorphic after avoidance of the leading denominators. The coefficients in a basis of radial maps constructed by (F2) can be taken meromorphic on a common patch. In fact avoid the poles and zeros of leading coefficients of the finite indicial polynomials, and pass to a relatively compact chart. All their roots are then bounded there. Only a finite set of integer evaluations can still vanish at some point. Avoid the zero sets of those which are not identities. Integral roots and multiplicities that hold identically can be handled by the same triangular choices on a smaller open chart. Formula (F2) now uses no further uncontrolled denominator loci.
* The matrices of $\nabla_i$ can be computed using finitely many coefficient evaluations on the images of the finite basis of $M$. Indeed arbitrary coefficient evaluations separate $\mathscr H$, so a finite subfamily has full rank. Avoid the zero of a nonzero minor. All the finite data, recursions and flatness identities are now available on a common chart. At an ordinary point of this chart use the local field of germs there, with $M$ presented by the same matrices and basis symbols. This suffices even if the analytic solution functions acquire extra relations over a newly chosen local field. The old vector identities remain valid. The horizontal section just constructed defines the required $K$-linear map there.

This is a clarification of the generic-angle qualification, not a counterexample to it. For a test of why such a qualification is useful, an abstract differential space on $1,h$ with $\delta h=0$, $\partial_y h=1/y$ is flat. At the fixed center $y=0$ a horizontal retraction fixing $1$ would require a meromorphic primitive of $1/y$, impossible by residue. At an ordinary center $y\ne0$ the obstruction disappears. This test need not arise from a physical field.

### 3. Leading order and the polynomial in the displacement

The polar derivative satisfies $\partial_r=-\delta/(Nr)$. Thus the map in §2 preserves both $\partial_r$ and $\Delta_{S^2}$ on the marked identities. Acting on a physical demodulated equation, the conjugated radial operator is
\[
 \mathscr P_\sigma
 =\partial_r^2+2r^{-1}\partial_r+r^{-2}\Delta_{S^2}
                       +2\sigma i(\partial_r+r^{-1}).
\]
The signs follow directly from applying $\Delta+1$ to $e^{\sigma ir}Y$.

Write $\ell=\log r=-N L$. For a leading $r^\beta P(\ell)$ the term at $r^{\beta-1}$ is $2\sigma i((\beta+1)P+P')$, so $\beta=-1$ and $P$ is constant in $\ell$ for a nonzero solution. Subsequent steps in the lattice of powers with denominator $N$ force every intermediate fractional term to be zero: the operator at such a term is invertible on polynomials in $\ell$ and the forcing comes only from the exponent one unit higher. At exponent $-1-j$, $j\ge1$, its polynomial solution is again constant because the forcing is constant and the leading operator invertible. Equivalently
\[
 Y=\sum_{n\ge0} A_n r^{-1-n},\qquad
        A_{n+1}=\frac{\Delta_{S^2}+n(n+1)}{2\sigma i(n+1)}A_n .       \tag{F3}
\]
This formula follows by applying the two parts of $\mathscr P_\sigma$ to $A_n r^{-1-n}$. They contribute $(\Delta_{S^2}+n(n+1))A_n r^{-3-n}$ and $-2\sigma i n A_n r^{-2-n}$ respectively. In particular a nonzero solution always has $A_0\ne0$ as an angular germ. Special zeros of $A_0$ at individual angles do not change that conclusion.

Project (F1) as a vector identity. The coefficient $W_{\sigma,0}$ is unchanged because it is the actual convergent $V_\sigma$ times 1. The right side is unchanged by §1. Since $a=irH+O(1)$, any highest surviving displacement degree $j$ contributes
\[
               (-iH)^j A_0\,r^{j-1}
\]
with nonzero angular germ, and no lower displacement degree can reach that power. The projected polynomial cannot vanish and its right side has order zero. Hence $j=1$ in each sign. Setting $Y_\sigma=\sigma\Pi(W_{\sigma,1})$, with $\Pi$ the projection, gives
\[
                   V_\sigma=-e^{\sigma(a-irH)}+\sigma aY_\sigma .   \tag{F4}
\]
This argument requires neither injectivity of $\Pi$ nor that $W_{\sigma,1}$ itself be outgoing. In particular it does not remove a possible nonzero higher degree **before** projection.

If $a-irH$ had a first nonintegral power $r^{-\alpha}$ with $\alpha>0$, the exponential in (F4) would contain a nonzero coefficient there, from that term and the exponential of the constant term. Lower nonintegral orders in $a-irH$ are absent, and additions of integer orders cannot give that first nonintegral order from integer orders alone. Since $Y_\sigma$ starts at $r^{-1}$ and has integral exponents by (F3), $\sigma aY_\sigma$ has no term at $r^{-\alpha}$. The actual $V_\sigma$ also has none. This proves the required integrality for $a-irH$.

### 4. Independent two-sign calculation

Put
\[
 a=i(rH+f+g/r+h/r^2+\cdots),\quad B_\sigma=-e^{\sigma if},
 \quad Y_\sigma=r^{-1}(C_\sigma+D_\sigma/r+E_\sigma/r^2+\cdots).
\]
In the next display abbreviate the sign-indexed letters by $B,C,D,E$ at that sign. The constant and first two inverse orders of (F4) are
\[
 \begin{array}{rl}
 0 &= B+\sigma i H C ,\\
 v_{\sigma,1} &= B\,\sigma i g+\sigma i (H D+f C),\\
 v_{\sigma,2} &= B(\sigma i h-g^2/2)+\sigma i(H E+ f D+ g C).
 \end{array}
\]
The coefficient $-g^2/2$ is the same in both signs, with no complex conjugation. Thus $C=\sigma i B/H$, $D=\frac12\Delta_S(B/H)$, $E=(\Delta_S+2)D/(4\sigma i)$, and
\[
 \begin{split}
 v_{\sigma,1}/B &= \sigma i g-f/H+\sigma i H D/B,\\
 v_{\sigma,2}/B &= \sigma i h-g^2/2-g/H+\sigma i fD/B+\sigma i H E/B .
 \end{split}                                                       \tag{F5}
\]
These reproduce (293).

#### 4.1. What actually continues to the forward chart

Only the finitely many scalar coefficients $f,g,h,B_\sigma$ need algebraic continuation over the angular meromorphic field. The coefficients of the true derivative columns are holomorphic on a connected complex neighborhood of the real sphere by the compact Green expansion. The polar chain rule expresses spatial derivatives by radial derivatives and tangential derivatives with rational coefficients in $u$ and $r$. Laurent coefficients of algebraic spatial elements are algebraic over the rational angular field. This can be proved recursively by substituting $\tau$ into the finite polynomial equation, taking the lowest nonzero power to determine a polynomial for the leading coefficient, subtracting that term and repeating over the resulting finite extension. Such extraction to a fixed order takes finitely many steps. Sums, products and inversion of Laurent germs require finitely many input coefficients for any single output coefficient. Hence $f,g,h$ are algebraic over the angular meromorphic field as asserted. Also $B_\sigma$ is, since the constant coefficient $b_0$ of $b$ is nonzero and $( -B_\sigma)^m=b_0^\sigma$ by (F1). This is the point where algebraicity of the exponential coefficient follows from the character relation.

Avoid the finitely many discriminant and pole loci and $H=0$ when continuing the simultaneous germs into the forward sector. A proper analytic hypersurface in a connected complex manifold can be detoured around locally in a complex line transverse at a smooth point, or by taking generic small complex lines in local coordinate balls and avoiding isolated intersections. This allows continuation of a chosen branch along a common path. No single-valuedness on the full complement is required. Equalities such as $B_\sigma=-e^{\sigma i f}$ continue along that path, and (F3) gives all the needed coefficients of $Y_\sigma$ in terms of $B_\sigma/H$. The formal map $\Pi$ itself never has to be continued to $d$.

Use the tangent chart $(y_1,y_2)=(s,st)$ at $d$, based on the two direction cosines orthogonal to $d$. Near a generic real $t_0$, $H=\tfrac12(1+t^2)s^2+O(s^4)$. For each of the finitely many meromorphic polynomial equations, take a square-free equation, clear the analytic denominators near $d$, and avoid the exceptional directions where the leading homogeneous parts of a leading coefficient or discriminant vanish. In a small product of the punctured $s$ disk and a disk about $t_0$, the leading coefficients and discriminants are then powers of $s$ times units. As in §1 a finite power substitution in $s$ gives simultaneous Laurent series with coefficients analytic in $t$ and a uniform bound on polar order on smaller disks. If $f$ had a polar term, fix a generic $t$ where its coefficient is nonzero. The differential identity $\sigma i\,df=dB_\sigma/B_\sigma$ in the substituted coordinate would give a pole of order greater than one equal to one of order at most one. Hence $f$ has a finite limit $f_0(t)$ and $B_\sigma$ has nonzero limit.

The argument that $f_0$ is constant is valid. It is important here to have polynomial equations with meromorphic coefficients **before** the substitution $(s,st)$. For any such equation after clearing analytic denominators, let $a$ be the least vanishing degree of its analytic coefficients at $y=0$. Divide by $s^a$. At $s=0$ the coefficients of the resulting equation are polynomials in $t$, given by their homogeneous parts at $(1,t)$, and not all are zero. For a bounded branch the resulting polynomial annihilates its limiting value. This gives algebraicity over $\mathbb C(t)$ both for $f_0$ and $e^{if_0}$.

A proof of constancy avoiding compact algebraic curves is also available. If $f_0$ were nonconstant, $t$ would be algebraic over $\mathbb C(f_0)$ by the polynomial relation and the transcendence of the nonconstant germ $f_0$ over $\mathbb C$. Thus $e^{if_0}$ would be algebraic over $\mathbb C(f_0)$. For some nonzero polynomial $P$ we would have $P(f_0,e^{if_0})=0$. The open mapping theorem and entire continuation then imply $P(z,e^{iz})=0$ identically. At $z=-iR$ with $R\to+\infty$, the term of highest exponential power dominates the remaining polynomial factors, impossible. This argument shows that the lead-in about algebraicity of $da$ in §5 can be dropped. The argument with both polynomial equations suffices.

As a negative test, $f(y)=y_2/y_1$ has bounded expansion on such a sector with $f_0(t)=t$. Even $df$ is rational. Its exponential has the bounded sectorial expression $e^{it}$, but cannot satisfy the required polynomial equation over meromorphic germs at $y=0$ by the same open mapping argument. Thus a proof using only boundedness of two sectorial germs would lose the constancy conclusion.

#### 4.2. Exact forward constants

On a smaller sector, for some $\kappa>0$, $B_\sigma=B_{\sigma,0}+O(|s|^\kappa)$ with nonzero constant $B_{\sigma,0}$. The ordinary tangent derivatives are $\partial_{y_1}=\partial_s-(t/s)\partial_t$ and $\partial_{y_2}=s^{-1}\partial_t$. The convergent series on the power cover thus gives
$\partial_y^\alpha B_\sigma=O(|s|^{\kappa-|\alpha|})$ for $1\le|\alpha|\le4$. Also $\partial_y^\alpha H^{-p}=O(|s|^{-2p-|\alpha|})$ for $p=1,2$ on the same sector. The spherical Laplacian has analytic coefficients in $y$ at the pole. For any function of $H$ alone it acts by
\[
                  \Delta_S\phi(H)= H(2-H)\phi''(H)+2(1-H)\phi'(H).
\]
In particular
\[
 \Delta_S H^{-1}=2H^{-2},\qquad
 \Delta_S H^{-2}=8H^{-3}-2H^{-2},\qquad
                   (\Delta_S+2)H^{-2}=8H^{-3}.
\]
The two formulas for $D,E$ from (F3) now give
\[
         D/B=H^{-2}+O(|s|^{-4+\kappa}),\qquad
         E/B=\frac2{\sigma i}H^{-3}+O(|s|^{-6+\kappa}).
\]
In the second calculation expand $(\Delta_S+2)\Delta_S(B/H)$ directly. Every term where at least one derivative lands on $B$ has the displayed lower order. This avoids differentiating an unquantified little-oh term.

The left sides in (F5) are bounded because $B$ tends to a nonzero limit and the true coefficients continue holomorphically through the forward angle. Multiplying the first line by $H$ gives
\[
                        0=\sigma i(Hg+1)-f+o(1).
\]
Use the two signs with the same $f,g$ to obtain $f=o(1)$ and $Hg=-1+o(1)$. Multiplying the second by $H^2$ gives
\[
  o(1)=\sigma i H^2 h
        -\tfrac12(Hg)^2-Hg
        +\sigma i f\big(H^2D/B\big)+\sigma i H^3 E/B.
\]
The four terms other than $\sigma iH^2h$ tend in order to $-1/2$, $1$, $0$, $2$. Each sign gives $5/2$ after removal of its signed unknown. Add the two lines before passing to the limit. This yields $0=5$. No bound on the pole order of $h$ is needed for this cancellation. The computation fails with a single sign or unrelated displacements $a$.

### 5. The smooth wall continuation in §6

I checked the analytic-root step in [one-patch.md](one-patch.md) §1 and the smooth algebraic graph argument in [no-enclosure.md](no-enclosure.md) §3. The first applies off the exceptional spatial algebraic locus because there the flat system extends the physical components to an analytic neighborhood by transport from a nearby own-fluid point. The total is nonzero as a function there. In tangent coordinates its first nonzero real harmonic Taylor polynomial $H_m$ has $H_m(y,0)=0$ and $(H_m)_t(y,0)\not\equiv0$, or else the harmonic recursion gives zero. Rescaling along an arc of nonsingular directions gives uniformly convergent line expansions for the smooth graph. Polynomial interpolation of the homogeneous jets produces the convergent full series. The possible flat difference is excluded as in that note by analytic division by the candidate graph and the nonzero derivative polynomial. This justifies local analyticity even at an exceptional point of the field's own zero set off the system singularities.

In the graph chart of §6 let $P$ describe the exceptional set. If it vanishes identically on the graph there is already an algebraic relation. Otherwise choose a point where it is nonzero. The argument from §§1–5 gives a nonzero polynomial relation $Q$ on an open subpatch there, taking a nonzero real or imaginary part as necessary. For lines through the point the exceptional directions on which $Q$ restricts to the zero polynomial in line parameter and free height have empty interior. In fact each is a zero direction of a fixed nonzero homogeneous coefficient in the translated polynomial expansion.

On a nonexceptional line take a maximal open interval of analyticity with the relation $Q$, containing the chosen point. If the interval ends inside the graph disk, the branch on this side has an analytic extension. In detail remove any common factor in the univariate polynomial coefficients and take the square-free part over the rational field of the line parameter. Near the endpoint the leading coefficient and discriminant have only finitely many zeros. On a punctured neighborhood excluding the endpoint the continuous root on a real side lies on one branch. The same finite power-cover argument as in §1 gives its convergent Puiseux expansion. Since the actual height is smooth up to the endpoint, no negative or noninteger power can be first among the terms violating smoothness. Thus the branch extends by a convergent ordinary power series.

The restriction of $P$ along this extension is analytic and has finite vanishing order at the endpoint since it was nonzero at the chosen initial point. The smooth graph on the opposite side has the same Taylor jet there, so $P$ remains nonzero on a sufficiently short punctured interval beyond. The graph is analytic on this open interval by the first step. Select a polynomial relation on **a subpatch meeting this line** on that side. If it becomes identically zero upon restricting to the line times the free height, it is divisible by the linear equation of the line in the two base variables. Divide out its largest such power. The relation persists off the line, then on it by continuity, and the restriction is now nonzero. The restricted relation continues throughout the short open interval by analyticity. Applying the one-sided Puiseux step a second time gives an analytic extension through the endpoint with the same jet as the original extension. The two extensions therefore coincide, contradicting maximality. This uses the known analytic side to rule out a flat crossing back into the exceptional locus.

It follows by density of directions and continuity that $Q$ vanishes on the whole graph disk. Compactness gives a finite product polynomial on the wall. At any graph point the homogeneous Taylor polynomials $G_j(1,t)$ satisfy a geometric bound $M(t)^{j+1}$ along each nonexceptional line by the same Puiseux argument. On a closed interval of nonexceptional slopes the sets on which all those bounds hold with a fixed positive integer $M$ are closed and cover the interval. Baire gives a uniform bound on a smaller interval. Interpolation at $j+1$ equally spaced slopes then bounds the sums of absolute coefficients by $C^{j+1}$, since the denominators at index $i$ are $(\ell/j)^j i!(j-i)!$ in absolute value for interval length $\ell$. The full graph series converges on a disk. It equals the actual height there along each nonexceptional line by uniqueness of real analytic continuations on that line, and everywhere by continuity. I find no missing global branching condition in §6.

### 6. Check of the added angular formula

I also checked the normalization in (295). Let $M_j(u)=\partial_s^jM(u,1)$. The circular averaging operator commutes with rotations for real $-1<s<1$ and hence with $\Delta_S$. In the polar coordinates of the point being averaged with axis $u$, the azimuthal derivative integrates to zero. This gives
\[
 \Delta_S M=(1-s^2)M_{ss}-2s M_s,\qquad
       (\Delta_S+j(j+1))M_j=-2(j+1)M_{j+1}.
\]
Therefore $A_j=i^j M_j/(4\pi)$ satisfies (F3) with $\sigma=+1$ and $A_0=F(u)/(4\pi)$. The Laplace integral has precisely these coefficients since the Taylor factor $i^jt^j/j!$ integrates to $i^j/r^{j+1}$. Entire exponential type gives $|M_j|\le C^{j+1}$ by the Cauchy estimate at radius proportional to $j$, allowing termwise integration for large $r$. For $F(u)=u_3$ this explicitly gives $V=(u_3/4\pi)(1/r+i/r^2)$, the outgoing degree-one sign.

The dimension count for eliminating $w$ from a differential operator uses the normal ordered family $x^\alpha\partial_{x_i}^p\partial_w^q$ with $|\alpha|+p+q\le M$ and count of order $M^{n+2}$. Applying it to the finite derivative basis and clearing a common denominator of power $M$ leaves only polynomials in $n+1$ variables of degree $O(M)$ in each basis coordinate. A common left power of $\partial_w$ can be removed since the coefficients are free of $w$. The resulting expression on the integrand is a polynomial in $w$. It integrates to zero on the closed contour, and is identically zero on the decaying half-line. The positive $w$ derivatives on the half-line yield only fixed endpoint derivatives. Analytic restriction of those endpoint derivatives is valid by taking pure equations in the remaining variables and removing common powers of the coordinate being set to zero. This reasoning uses single-valuedness of the integrand on a neighborhood of the contour and the actual exponential bounds on the half-line in §7.

**Outcome.** In the examined parts, the finite-data interpretation of changing angular charts and the need for both meromorphic polynomial equations before blowing up the forward angle are the main precautions. The calculation yields $5/2$ per sign, and the unknown next coefficient cancels exactly. These checks do not supply the finite-rank hypothesis for a general physical field or prove nonexistence of an algebraic pair.

An additional symbolic check, using unconstrained complex symbols and retaining only the leading constant of $B$ in the differentiated terms after §4.2, gives $D_0=B/H^2$, $E_0=-2\sigma iB/H^3$. With $\nu=Hg$, the first scaled expression is $-f+\sigma i(\nu+1)$. After $f\to0$, $\nu\to-1$, the second is $\sigma iH^2h+5/2$ up to a vanishing error. The leading-term calculation agrees with the direct differentiation above.
