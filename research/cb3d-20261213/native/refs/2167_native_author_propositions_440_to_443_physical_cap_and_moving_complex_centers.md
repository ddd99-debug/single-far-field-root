# Proposition 440. Discreteness of translated quadrics admitting a multipole of bounded degree

## statement

Let \(J\) be the Fourier transform of a nonzero compactly supported finite complex measure on real three-space which is not a single point mass times a constant. Fix \(\kappa\ge0\) and an integer \(n\ge0\). On each compact set of real shifts \(c\) there are only finitely many for which
\[
   J(\zeta)=e^{b_c\cdot\zeta}P_c(\zeta)
        \quad\text{on } Q_c=\{\zeta:(\zeta-c)^2=\kappa^2\},
          \qquad b_c\in\mathbb C^3,\quad \deg P_c\le n .               \tag{440.1}
\]
The choice \(P_c=0\) is included. At \(\kappa=0\) the translates are of the null cone. Both the center of the multipole and its polynomial may change arbitrarily. In particular for all but countably many real shifts and all but countably many lines in each ruling of the corresponding quadric, the transform has infinitely many distinct zeros on the line, interpreting the lines at radius zero as generators.

## proof

Suppose there is a convergent sequence of distinct such shifts \(c_j\). Write \(q_j(\zeta)=(\zeta-c_j)^2-\kappa^2\). We use the following elementary observation. An entire function zero on all \(Q_{c_j}\) is identically zero. On the lines \(\zeta=t v\), for \(v\in\mathbb C^3,\ v^2\ne0\), the two roots stay bounded for each fixed \(v\). Generically the sums \(2v\cdot c_j/v^2\) are all distinct, since this excludes only countably many hyperplanes. There are infinitely many roots in a compact set and the restriction vanishes identically. Density gives the observation. Thus we can discard finitely many identically zero restrictions. Shrink to pair distances less than \(2\kappa\) if \(\kappa>0\).

The intersection of two different translates in this sequence is a smooth irreducible affine conic in their perpendicular bisector plane, spanning that plane. Indeed its squared radius there is \(\kappa^2-|c_i-c_j|^2/4\ne0\), also for \(\kappa=0\). On \(Q_{c_i}\) the condition of being on \(Q_{c_j}\) is just the nonconstant affine linear equation \(q_j-q_i=0\). A polynomial vanishing on that conic is divisible on \(Q_{c_i}\) by this linear factor with a loss of at least one in the degree bound on the quotient. To see this, in coordinates normal and tangential to the plane, set the normal linear coordinate to zero and divide the resulting two-variable polynomial by the circle equation. Its remainder vanishes by evaluation on both roots in one coordinate. Subtract the quotient times \(q_i\) in three variables, adjusting the constant scalar in the circle equation, and factor out the normal coordinate. All terms before this final division have degree at most the initial bound. The different bisectors at a fixed \(i\) are distinct. Factoring them successively is legitimate since any previous one is nonzero on a dense open subset of each new conic. Therefore only finitely many partners of a given \(i\) can give an identically zero restriction on the intersection.

Select an infinite subsequence with every pair having nonzero intersection restriction by discarding those finitely many partners at each choice. On each such conic (440.1) implies
\[
                         b_i-b_j\ \parallel\ c_i-c_j .                \tag{440.2}
\]
Indeed the exponential of the linear difference restricts there to a rational function. In the circle parameter \(z\in\mathbb C^*\) the exponent has form \(A+Bz+C/z\), so \(B=C=0\) by the behavior at zero and infinity. The conic spans its plane.

**Noncollinear case.** If the remaining centers contain three noncollinear ones, (440.2) gives \(b_i=b+\lambda c_i\) for every \(i\), with one vector and one scalar. Compare first on the triangle and then on a nondegenerate triangle using any additional center. The entire function
\[
           G(\zeta)=e^{-b\cdot\zeta-\lambda\zeta^2/2}J(\zeta)
\]
restricts to polynomials of degree at most \(n\) on each of these quadrics since \(c_i\cdot\zeta=(\zeta^2+c_i^2-\kappa^2)/2\) there.

Such a \(G\) is a polynomial globally. Subtract a polynomial representative on the first quadric and divide by \(q_1\). The quotient is entire by ordinary local holomorphic division at regular points. At a cone vertex this also follows by dividing the convergent power series by the monic quadratic in the third centered variable. Explicitly, in each power of that variable reduce even powers to the corresponding power of minus the sum of the first two squares and reduce odd powers with one remaining third factor. The reduction and the geometric sums giving the quotient converge on a smaller polydisk. Both remainder coefficients vanish by evaluation at the two generic roots. The new entire quotient restricts to polynomials of degree at most \(n-1\) on all remaining quadrics by the preceding bisector division, since \(q_1\) is affine there. At degree zero the restrictions of the subtracted difference vanish identically by their nonempty intersections. Induct and use the observation on infinitely many remaining quadrics. This proves polynomiality. The exponential type of \(J\) on every line through the origin now forces \(\lambda=0\) by choosing a generic direction and argument where a nonzero quadratic exponent would have positive real quadratic growth.

**Collinear case.** Translate the frequency origin to the line and rotate so \(c_j=(0,0,s_j)\) in the new coordinates. Translation preserves exponential type and modulates the original measure without changing its support. By (440.2) remove one common transverse exponential factor and call the resulting entire function \(G\). Put \(X=\zeta_1+i\zeta_2,\ Y=\zeta_1-i\zeta_2,\ t=\zeta_3\). Regroup the convergent power series of \(G\) by transverse degree difference as
\[
            \sum_{m\in\mathbb Z} X^{m_+}Y^{m_-} H_m(XY,t)
           \qquad(m_+=\max(m,0),\ m_-=\max(-m,0)).
\]
The \(H_m\) are entire by absolute convergence on compact polydisks. On \(Q_{c_j}\), comparison of Laurent coefficients in \(X\) at \(XY=\kappa^2-(t-s_j)^2\) gives
\[
         H_m(\kappa^2-(t-s_j)^2,t)=e^{a_j t}p_{jm}(t)
\]
for polynomials of degree at most \(n\), zero if \(|m|>n\). Indeed a monomial of total transverse degree \(r\) contributes a factor of degree \(r-|m|\) in \(t\) after the indicated powers of \(X,Y\) are removed. The identities extend through the two possible degenerate fibers by continuity. All \(H_m\) with \(|m|>n\) vanish identically by accumulation in the center variable \(s\).

For a remaining nonzero \(H_m\), put \(K(t,s)=H_m(\kappa^2-(t-s)^2,t)\). It has a bound
\[
                      |K(t,s)|\le C e^{C(1+|t|+|s|)} .
\]
For \(m\ge0\) integrate the Laurent series on \(|X|=\max(1,\sqrt{|XY|})\) keeping \(XY\) fixed. For \(m<0\) instead integrate in \(Y\). This proves the bound by the type estimate of \(G\). At all but finitely many of the chosen bases the slice is nonzero, because an infinite set of identically vanishing slices would give \(K=0\). Retain an accumulating subsequence with \(\deg p_{jm}\) constant. The Taylor matrix argument of Proposition 438 applies with \(s\) as base and gives \(K(t,s)=e^{a(s)t}p_s(t)\) of bounded polynomial degree at generic bases, with meromorphic \(a\). The displayed growth bound forces \(|a(s)|\le C\) independently of \(s\), so the slope is constant by removability and Liouville. This constant is common to the finitely many nonzero \(H_m\), since the respective identities hold at all bases by continuation after removing the constant exponential, and the original \(a_j\) are shared on nonzero slices.

Now \(e^{-a t}K(t,s)\) is polynomial in \(t\) of degree at most \(n\) for each fixed \(s\). In coordinates \(s,u=2t-s\) it is symmetric in \(s,u\), so polynomial of bounded degree in either variable with the other fixed. Interpolation gives a joint polynomial. It is thus a polynomial in \(t\) and \((t-s)^2\) by evenness in \(t-s\). This proves \(e^{-a t}H_m(r,t)\) polynomial in \(r,t\). Summing the finite list gives \(J\) equal on all space to one exponential of a linear form times a polynomial also in this case.

Finally a Fourier transform of a finite real-space measure is bounded on real frequency space. A nonzero exponential times polynomial of this form is bounded there only for a purely imaginary linear exponent and constant polynomial, by restriction to generic real lines. This is exactly the transform of a multiple of a single point mass, excluded by the assumption and injectivity of the Fourier transform.

The last assertion follows by taking a countable exhaustion in center and degree and applying the entire-function argument of Proposition 438 in translated coordinates. No modulation in this assertion is a change to the actual experiment.

# Proposition 441. At distant real translations the required multipole degree is at least linear

## statement

Assume the hypotheses on \(J\) in Proposition 440. Let \(h(n)\) be the support function of a compact real set of positive width in every direction, meaning \(h(n)+h(-n)>0\) for every unit \(n\). Suppose on an open dense set of directions \(n\) the following holds for both signs, locally uniformly in \(n\), as \(|t|\to\infty\) in each closed subsector \(\pm\Im t\ge\epsilon |t|,\ \epsilon>0\),
\[
          \log |J(t n)|=|\Im t|\,h(\pm n)+o(|t|).                   \tag{441.1}
\]
Fix \(\kappa\ge0\). There are \(c_0>0,\ R_0<\infty\) such that every real shift \(c\) with \(|c|\ge R_0\) requires degree at least \(c_0|c|\) in (440.1). Identical vanishing there is impossible. Consequently for each degree bound the exceptional real shifts in Proposition 440 form a finite set on all of \(\mathbb R^3\).

More precisely, on every such distant translate the restriction of \(J\) to all but finitely many lines of each ruling has at least \(\lfloor c_0 |c|\rfloor\) zeros counted with multiplicity. The analogous assertion holds for generators of translated null cones.

## proof

Suppose there is a sequence \(c=R e\) with \(R\to\infty,\ |e|=1\), with representations having degrees \(m=o(R)\). Choose orthonormal frames with third axis \(e\), converging along the sequence to a frame with last axis \(e_*\). Put \(r=(1-\kappa^2/R^2)^{1/2}\) for large \(R\). For \(0<\alpha<\pi\) and horizontal unit \(b(\phi)=(\cos\phi,\sin\phi,0)\) in the moving frame put
\[
 n=r\cos\alpha\,e+(1-r^2\cos^2\alpha)^{1/2}b(\phi),
             \qquad t_\pm=R r e^{\pm i\alpha}.
\]
Then \((t_\pm n-c)^2=\kappa^2\) exactly. Condition (441.1) applied at generic fixed \((\alpha,\phi)\) rules out the zero polynomial on all sufficiently distant members of this sequence.

In the representation write \(J(\zeta)=e^{a\cdot(\zeta-c)}P((\zeta-c)/R)\), absorbing the scalar factor and rescaling. The slopes \(a\) are bounded uniformly. Indeed for a generic null direction \(v\) the polynomial does not vanish identically along the corresponding affine line. Along it the exponential type of the fixed compact measure bounds \(|a\cdot v|\le C |v|\), by taking the large line parameter with phase making the exponent grow maximally. The shift affects only fixed constants as that parameter tends to infinity. By continuity this holds for every null direction and they span \(\mathbb C^3\). Pass to \(a\to a_*\) in fixed coordinates.

Here is a uniform estimate on the polynomial factor. Use coordinates \(X=(\zeta-c)/R,\ X_\pm=X_1\pm iX_2\) in the moving frame. Reduce the polynomial using \(X_+X_-=\kappa^2/R^2-X_3^2\) to
\[
            P=\sum_{l=-m}^m X_+^{l_+}X_-^{l_-}p_l(X_3),\qquad
                             \deg p_l\le m-|l|.
\]
Write \(B\) for the maximum modulus of all coefficients of these univariate polynomials. For either sign and every fixed nonempty closed rectangle \(I\times J_0\) of positive side lengths in the above angular coordinates, with \(I\subset(0,\pi)\), there is \(C\) independent of \(R,m\) such that
\[
 C^{-m-1}B
       \ \le\ \sup_{I\times J_0}|P((t_\pm n-c)/R)|
       \ \le\ C^{m+1}B .                                               \tag{441.2}
\]
Indeed the third coordinate is \(r^2(1+e^{\pm 2i\alpha})/2-1\), and the two transverse factors are
\[
                 r e^{\pm i\alpha}\sqrt{1-r^2\cos^2\alpha}\ e^{i\phi},
       \qquad    r e^{\pm i\alpha}\sqrt{1-r^2\cos^2\alpha}\ e^{-i\phi}.
\]
Their common modulus is bounded below on \(I\). First recover the Fourier coefficients in \(\phi\) on its fixed arc, then recover the coefficients of each \(p_l\) by interpolation on the fixed angle arc for the third coordinate. Both operations cost at most \(C^{m+1}\). Explicitly, for a polynomial of degree \(j\) on a circular arc of fixed positive sublength and bounded radius bounded away from zero, with bounded center, use \(j+1\) equally spaced angles on a subarc of angle less than \(\pi\). The denominator of the \(i\)-th Lagrange term is bounded below by \((c'/j)^j i!(j-i)!\), and the sum of moduli of the numerator coefficients is at most \(C'^j\). Summing gives the exponential cost, with degree zero immediate. For the first interpolation multiply by \(e^{im\phi}\) first. The upper bound in (441.2) follows by boundedness of the coordinates.

Take any fixed small rectangle whose limiting directions \(n_*\) are in the good open set of (441.1), with closure there. On it the logarithms of the moduli of the polynomial values divided by \(R\) converge uniformly to
\[
   g_\pm=\sin\alpha\, h(\pm n_*)-
           \Re\big[a_*\cdot(e^{\pm i\alpha}n_*-e_*)\big].
\]
By (441.2) the logarithm of the supremum divided by \(R\) differs from \(R^{-1}\log B\) by \(o(1)\). Thus the latter has a finite limit \(\gamma\), the same for both signs and every such rectangle. Shrinking rectangles gives \(g_\pm=\gamma\) on all the good directions. By continuity this extends to the full closed range of angles. Addition gives, with \(n=n_*\),
\[
      \sin\alpha\,[h(n)+h(-n)]
         =2\gamma+2\Re a_*\cdot(\cos\alpha\, n-e_*).
\]
First let \(\alpha\to0\), giving \(\gamma=0\). Then divide by \(\sin\alpha\) and take the limit along opposite horizontal unit directions. The common left limit is strictly positive while the right limits are negatives of each other. This proves the linear bound.

Finally the line argument of Proposition 438 gives degree at most \(n\) on the entire translated quadric if infinitely many nonzero restrictions in one ruling have at most \(n\) zeros. To check the degree for positive radius, the powers \(s^j t^l\) in that proof have \(j\le n+l\). Substituting the rational inverse and multiplying by \(X^n\) makes a polynomial of degree at most \(2n\). Each of the \(n\) denominator cancellations reduces that bound by one: replacing \(\zeta_3^2-\kappa^2\) by \(-X(\zeta_1+i\zeta_2)\) before division does not increase the degree. Use centered coordinates for this calculation. At zero radius the Taylor truncation already has degree at most \(n\). This gives the claimed line counts.

# Proposition 442. A differentiated test at a single physical cap against several moving complex centers

## statement

Let \(J(\zeta)=\int e^{-i\zeta\cdot y}\,d\sigma(y)\) for a finite complex compact measure. Suppose on an open set of normals \(n\) it has a unique supporting point \(y(n)\) on a smooth strictly positively curved patch of the boundary of its support, with the patch facing \(n\). Use either of the following meanings, locally near each supporting point.

* The measure there is a smooth surface density on the patch, nonzero at that point, and the patch is the supporting surface.
* The measure there is a volume density on the inward side equal in smooth coordinates to \(s^a g\), where \(s\ge0\) is inward depth from the surface, \(a\) is a nonnegative integer and \(g\) is smooth and nonzero at the point.

For fixed \(\kappa\ge0\) and fixed integer \(p\ge1\), take at most \(p\) arbitrary complex vectors \(b_j\) and positive integers \(l_j\). Put \(L=\sum l_j\). There are constants \(\delta>0,\ C>1,\ R_0\) such that for every real shift \(c\) of length \(R\ge R_0\) and \(L\le\delta R\) there exist \(\zeta,v\in\mathbb C^3\) with
\[
 (\zeta-c)^2=\kappa^2,\quad v\cdot(\zeta-c)=v^2=0,\quad
            |v|=1,\quad |\zeta|\le C R
\]
such that
\[
  \left|\left.\prod_j
       \left(\frac{\partial_t-b_j\cdot v}{1+|b_j|}\right)^{l_j}
                      J(\zeta+t v)\right|_{t=0}\right|\ \ge e^{-C R}.       \tag{442.1}
\]
One may moreover use \(v\) obtained by normalizing
\[
          V=R^{-2}\big(\kappa^2 f-(f\cdot Z)Z
                              +i\kappa Z\times f\big),
            \qquad Z=\zeta-c,                                         \tag{442.2}
\]
for some real coordinate unit vector \(f\), with \(1/C\le |V|\le C\).

These hypotheses apply to a single genuine physical wall pressure. At any distinct original match they apply to its pressure contrast, compact total difference and compact intensity difference
\[
     q_A\,dS_A-q_B\,dS_B,\qquad U_A^0-U_B^0,\qquad
                   |U_A^0|^2-|U_B^0|^2 ,
\]
with the last two understood as densities and the zero extensions taken separately. The three differences also satisfy the two-sided indicator hypothesis (441.1) with \(h=\max(h_A,h_B)\). In particular Proposition 441 applies in both nesting and crossing.

## proof

**Cap selection.** Argue by contradiction with \(R\to\infty,\ L/R\to0\), letting the demanded constant \(C\) go to infinity. More precisely failure of the assertion would permit failure for \(R_0=C=j,\ \delta=1/j\) along integers tending to infinity. Pass to a subsequence with fixed number of factors and
\[
     c/R\longrightarrow e,\qquad b_j/(1+|b_j|)\longrightarrow B_j,
          \qquad 1/(1+|b_j|)\longrightarrow r_j,\quad |B_j|+r_j=1 ,
\]
where the indices on \(b_j,B_j,r_j\) now enumerate the factors. On the open normal patch avoid \(n=\pm e\) and write
\[
       n=\cos\alpha\,e+\sin\alpha\,p(\phi),\qquad h=\partial_\alpha n
\]
where \(p(\phi)\) is the horizontal unit circle about \(e\). The limiting upper root at a parallel sample is \(\zeta/R=e^{i\alpha}n\), so
\[
               Z/R\longrightarrow Z_*=\sin\alpha(h+i n).
\]
For a fixed factor the equation
\[
                        (B_j+i r_j y(n))\cdot(h+i n)=0
\]
holds on no open normal patch. In fact \(\partial_\alpha(h+i n)=i(h+i n)\). Differentiating an identity leaves \(i r_j h\cdot(d\nu)^{-1}h=0\), impossible if \(r_j>0\) by positive curvature in the outward normal convention. If \(r_j=0\), variation in the angle \(\phi\) shows that the complex vectors \(h+i n\) span \(\mathbb C^3\) on every open patch, again impossible. Avoid the finitely many closed exceptional sets and fix one such normal \(n\), point \(y_0=y(n)\) and angle \(\alpha\). Choose \(f\) with \(f\cdot Z_*\ne0\). Formula (442.2) tends to a nonzero multiple of \(Z_*\), and on the indicated quadric it is null and perpendicular to \(Z\) by the cross product identity.

**Adjustment of the testing point.** Use a real orthonormal tangent frame at \(y_0\) and decompose \(\zeta/R=\tau n+u\), \(u\cdot n=0\), with both tangent coordinates of \(u\) complex. The equation
\[
                   (\tau n+u-c/R)^2=\kappa^2/R^2
\]
solves holomorphically for \(\tau\) near \(u=0\) on a fixed small disk, tending at zero to \(e^{i\alpha}\), since the limiting derivative in \(\tau\) is \(2i\sin\alpha\ne0\). Use \(V=V(u)\) from (442.2) without normalization. Put
\[
     g_j(y,u)=\frac{(-iy-b_j)\cdot V(u)}{1+|b_j|}.
\]
In a fixed neighborhood of \(y_0,u=0\) these are bounded above and away from zero, with bounded derivatives in all fixed orders, by the selection just proved. The differential in (442.1) with \(V\) in place of \(v\) inserts \(\prod g_j^{l_j}\) into the integral.

Write the surface as \(Y(x)=y_0+x-H(x)n\), with \(x\) in the real tangent plane, \(H(0)=0,\ H'(0)=0,\ H''(0)>0\). Choose \(u\) so that the derivative at zero in the two real tangential variables of the following complex phase is zero:
\[
  \Psi(x,s)=-i(\tau n+u)\cdot(Y(x)-s n-y_0)
      +\sum_j\frac{l_j}{R}\log\frac{g_j(Y(x)-s n,u)}{g_j(y_0,u)} .
\]
Use local logarithms and \(s=0\) in the surface case. Vertical depth can replace any smooth defining depth by changing the nonvanishing factor in the volume density. The equation is \(-i u+E(u)=0\) where \(E\) and its derivative are bounded by \(C_1 L/R\) on a common smaller disk. A contraction gives \(u=O(L/R)\). This makes the tangential derivative vanish **before** asymptotic estimation, even for very large complex centers.

**Lower bound.** Factor out \(e^{-i\zeta\cdot y_0}\prod g_j(y_0,u)^{l_j}\), of modulus at least \(e^{-C_2 R}\). On a sufficiently small fixed chart the remaining phase obeys
\[
                    \Re\Psi(x,s)\le-c_1(|x|^2+s)
\]
with \(c_1>0\). Indeed the tangential Hessian at \(s=0\) approaches \(i e^{i\alpha}H''(x)\) and the derivative in \(s\) approaches \(i e^{i\alpha}\), with strictly negative real part in the latter case. Outside this chart the real support gap is strict by uniqueness. The normalized polynomial factors there grow by at most \(C_3^L=e^{o(R)}\), so that contribution to the factored integral is exponentially small.

Scale \(x=X/\sqrt R,\ s=S/R\). In the surface case multiply the factored integral by \(R\), in the volume case by \(R^{a+2}\). Dominated convergence gives the nonzero density coefficient times the Gaussian integral with phase \(i e^{i\alpha}H''(0)[X,X]/2\), with the additional factor \(\int_0^\infty S^a e^{i e^{i\alpha}S}dS\) for volume. Both integrals are nonzero by diagonalizing the real positive Hessian and using the elementary Gaussian and exponential integrals in the right half-plane. Normalizing \(V\) to \(v\) costs at most another factor \(C_4^L\). The resulting lower bound and the fixed upper and lower bounds for \(|V|\) contradict the failing sequence. The same calculation with no factors and \(u=0\) gives (441.1) for any such patch in every closed subsector by taking converging normalized parameters \(t/|t|\). It is uniform on compact smaller patches.

**Application to the original pair.** As in Propositions 241 and 245 the two support heights differ on an open dense set. Use directions with a unique nondegenerate maximum on the higher wall and nonzero pressure there, also for the opposite direction. These form an open dense set by the Gauss map and boundary uniqueness arguments there. For the pressure difference there is only one charged surface near such a maximum. Inside that higher wall near the maximum, the other field is defined and smooth across the patch, equal to the outer field on its exposed side. It therefore vanishes simply on the patch with the same nonzero derivative. The compact field difference has inward degree \(a=1\) there, and the intensity difference has degree \(a=2\). On the outer side both vanish. All three supports stay inside the convex hull of the two materials, since its exterior lies in \(E\). This gives the asserted support indicators and positive widths. Arbitrary hidden components are retained in the compact measures.

# Proposition 443. Quantitative lower bound on any fixed real angular aperture, with unbounded complex centers and coefficients

## statement

Use \(J\) and \(p\) of Proposition 442. Fix \(\kappa>0\) and a nonempty open observation patch \(O\subset S^2\). There are \(\delta>0,\ C,\ R_0\) such that for every real \(c\) of length \(R\ge R_0\),
\[
 \left\|J(c+\kappa\theta)-
       \sum_{j=1}^p e^{b_j\cdot(c+\kappa\theta)}P_j(c+\kappa\theta)
 \right\|_{L^2(O)}\ge \exp(-C R\log R)                               \tag{443.1}
\]
whenever \(\sum_j(\deg P_j+1)\le\delta R\), omitting zero terms. There is no bound on coefficients, no separation of the \(b_j\in\mathbb C^3\) and no condition on their size. This applies to the prescribed-plane pressure and to all three fixed contrasts of Proposition 442. In particular the modulations of the complete compact volume difference cannot all be silent or have finite multipole replacements of fixed total degree at distant real shifts.

## proof

We may add a zero summand with assigned degree zero for an empty list. Use \(l_j=\deg P_j+1\), decrease \(\delta\le1\), and use \(V\) in (442.2) on the whole translated quadric with the same fixed coordinate vector \(f\) chosen by Proposition 442 for this comparison. For a restriction \(g\) to that quadric put
\[
 {\cal D}g(\theta)=
    \left.\prod_j\left(\frac{\partial_t-b_j\cdot V}{1+|b_j|}\right)^{l_j}
                  g(c+\kappa\theta+t V)\right|_{t=0}.
\]
This uses **constant** \(V=V(\theta)\) along the line at the point of differentiation. The line lies on the quadric. The expression annihilates the entire trial sum, since the \(j\)-th differential factor repeated \(l_j\) times annihilates its term on the line. Write \(H={\cal D}J\). At the complex point \(\theta_*=(\zeta-c)/\kappa\) of Proposition 442,
\[
                |\theta_*|\le C_1 R,\qquad |H(\theta_*)|\ge e^{-C_1 R}
\]
by homogeneity in \(V\). On the real sphere all derivatives in this definition can be taken as complex linear combinations of real derivatives in a chart.

Here are the quantitative bounds for recovering this test. For a polynomial \(T\) of degree at most \(D\) on the unit quadric and a fixed small angular disk \(O'\Subset O\),
\[
   \sup_{S^2}|T|\le C_2^{D+1}\|T\|_{L^2(O')},\qquad
   |T(\xi)|\le C_2^{D+1}(1+|\xi|)^D\|T\|_{L^2(O')}\quad(\xi^2=1).     \tag{443.2}
\]
For the first, along every great circle through the center of \(O'\) apply the arc interpolation of Proposition 441 on a smaller disk to control the full sphere supremum by the smaller disk supremum. The gradient on the real sphere is bounded by \(C(D+1)^2\) times the full supremum by the finite Fourier series on every great circle. A subdisk in \(O'\) of radius at least \(C^{-D-1}\) thus retains at least half the smaller disk supremum after increasing \(C\). This proves the first estimate. Take the complexified great circle in the plane of the real and imaginary parts of \(\xi\), which are orthogonal with squared lengths differing by one. Both exponential coordinates of the angle have absolute values at most \(C(1+|\xi|)\), so the same finite Fourier series gives the second estimate.

In the integral for \(H\) keep the polynomial factors from (442.1) with \(V\) exactly and Taylor truncate only \(e^{-i\kappa\theta\cdot y}\) through degree \(N=\lceil A R\rceil\), for a large fixed \(A\). Call the polynomial \(T\), of degree at most \(D=N+2L\), since \(V\) is polynomial of degree at most two. On the real sphere \(|V|\le C/R^2\), while at \(\theta_*\) it is bounded by a constant. Thus with constants independent of \(A\) and the centers, for \(A\) sufficiently large,
\[
 \begin{split}
  |H-T|(\theta_*)&\le C_3^{L+1}(C_3 R/N)^N,\\
  \sup_{S^2}|H-T|&\le C_3^{L+1} R^{-2L}(C_3/N)^N .
 \end{split}                                                         \tag{443.3}
\]
Indeed the residual exponential series is bounded by twice the first omitted absolute majorant when its successive ratios are at most \(1/2\), and \(|e^{-ic\cdot y}|=1\).

Choose \(A\) sufficiently large, first so that \(|T(\theta_*)|\ge e^{-C_1 R}/2\), and then so that
\[
  \|T\|_{L^2(O')}\ge e^{-C_4(D+1)-C_1 R} R^{-D},\qquad
   \sup_{S^2}|H-T|\,\|T\|_{L^1(S^2)}\le\tfrac12\|T\|_{L^2(O')}^2 .     \tag{443.4}
\]
The first bound follows from (443.2) with \(C_4\) fixed independently of \(A\). For the second use (443.2) again. After cancelling \(R^{-N-2L}\) the factor \((C_3/A)^N\) beats every fixed \(\exp(C_5(D+1)+C_1 R)\) by increasing \(A\), since \(L\le R\). Keeping \(R^{-2L}\) in the real error is essential here.

Choose \(O'\) and a slightly larger patch in one fixed analytic chart compact in \(O\). Take a smooth cutoff \(0\le\chi_L\le1\) in the larger patch, one on \(O'\), with derivatives to order \(L\) bounded by \((C(L+1))^{L+1}\). This follows by convolving an intermediate indicator with \(L+1\) smooth probability kernels of radius a small fixed constant divided by \(L+1\), putting each derivative on a separate kernel. Equations (443.4) give
\[
             \left|\int\chi_L H\bar T\,d\theta\right|
                        \ge\tfrac12\|T\|_{L^2(O')}^2 .
\]

For clarity, in chart coordinates the coefficients of \({\cal D}\) and their derivatives of order at most \(L\) are bounded in sum by \((C(L+1))^{C(L+1)}\). Use a chart obtained by real orthogonal projection to two coordinates on a small graph of the sphere. The two coordinates of the line are affine in \(t\), and its third coordinate takes the same local holomorphic square root as the graph. Expansion of the line derivatives uses the multinomial formula with bounded analytic coefficients on a fixed complex neighborhood, since \(b_j/(1+|b_j|)\) is bounded. The derivatives of these coefficients obey the stated bound by Cauchy estimates. On this neighborhood the order at most \(L\) derivatives of \(T\) on a smaller chart are bounded by \(C^{D+1}(C(L+1))^{C(L+1)}\|T\|_{L^2(O')}\), by (443.2) and Cauchy, also for conjugate derivatives on the real chart. The area density has the same fixed analytic bounds. Substitute the discrepancy for \(J\) under \({\cal D}\) and integrate by parts to move all derivatives to the test and coefficients. Cauchy-Schwarz bounds the pairing by
\[
       e^{C_6 R\log R}\|T\|_{L^2(O')}\,
                 \|\text{discrepancy}\|_{L^2(O)} .
\]
This and (443.4) prove (443.1). No analytic norm estimate of the approximating exponentials was used.

The parameter \(c\) is a shift of the Fourier variable of the **frozen** source, not of the measured incident plane. For the measured pressure difference at \(c=0,\ \kappa=k\) the restriction is zero under the match hypothesis. The proof here uses that its two complex normal sampling roots have opposite large imaginary parts at a distant real shift. Those roots are real at this unshifted experiment.
