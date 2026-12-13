# Proposition 420. A strict matrix pressure inequality on every affine family of simultaneous sections

## statement

Suppose a distinct pair realizes the prescribed column. Make \(m\) choices, allowing repetitions, of nonempty connected components \(W_j\) of \(G_{D_j}\setminus\overline E\) for either body \(D_j\). In each one take the actual two real fields \(u_j=(\Re U_{D_j},\Im U_{D_j})\) as a row, extended by zero outside that component. Fix arbitrary unit directions \(n_j\). With \(s=n_j\cdot x\), put
\[
 K_j(s)=\int_{n_j\cdot x=s}u_j^t u_j\,dA,\qquad
 P_j(s)=\int_{\partial W_j\cap\{n_j\cdot x>s\}}
       (n_j\cdot\nu_{W_j})\,q_j^t q_j\,dS,\qquad
 q_j=\partial_{\nu_{W_j}} u_j .
\]
Normals are out of the component. In strict nesting this subtracts the inner pressure from the outer one. In crossings only the actual faces of the indicated component enter.

Prescribe \(s_j(y)=b_j+a_j\cdot y\), where \(y\in\mathbb R^r\), \(r\ge1\), all \(a_j\ne0\) and they span \(\mathbb R^r\). Let \(I\) be the nonempty bounded polytope defined by requiring each \(s_j\) to lie strictly between the extreme heights of \(W_j\). In tensor products below evaluate all matrices at these heights. Define
\[
 K=\bigotimes_j K_j,\qquad
 P=\sum_{j=1}^m |a_j|^2 K_1\otimes\cdots\otimes
                  P_j\otimes\cdots\otimes K_m .
\]
For every real \(C^2\) function \(h\) near \(\bar I\), let \(\lambda_h\) be the least Dirichlet Rayleigh quotient on \(I\) of
\(-2\Delta_y+\tfrac12\Delta_y h\). Then in strict positive-definite order
\[
             \int_I e^h P\,dy\ >\ \lambda_h\int_I e^h K\,dy.       \tag{420.1}
\]
Here \(\int_I e^h K\,dy\) is positive definite, so the left side is positive definite whenever \(\lambda_h\ge0\). In particular when \(r=1\) and \(h=0\) the constant is \(2\pi^2/|I|^2\). No factorizability of the \(2^m\) test coefficients is required. This compares even unrelated hidden banks without identifying their fields.

## proof

We give the pressure calculation. By the exposed crossing alternative of reference 27 the walls facing \(E\) are smooth or meet transversely at exposed seams. In \(G_{D_j}\) the boundary of \(E\) is part of the other wall, and the remaining boundary of an omitted component lies on the own wall. Locally at a point of the own wall in \(\partial E\), either there is no omitted side or it is a transverse sector. At an own-wall point off \(\partial E\) adjacent to an omitted component it is just the own half-neighborhood. This accounts also for buried portions of either wall. Thus face integration suffices, with seams of area zero, and the fields vanish on the whole component boundary. On an accessible face the derivative is taken from the component's own field by continuation from \(E\). The zero extensions are compact \(H^1\), with bounded first weak derivatives.

For one component suppress \(j\), and view \(X(s)c=u(\,\cdot+sn)c\) as a map from \(\mathbb R^2\) into \(L^2(n^\perp;\mathbb R)\). It is Lipschitz in \(s\) with \(K=X^*X\). The Wronskian current of any two real solutions has zero divergence and zero boundary flux. Hence the skew part of \(X^*X'\) is constant, so zero. The following formulas hold in distributions and almost everywhere:
\[
 X^*X'=K'/2,\qquad P=2X'^*X'-K''/2.                                 \tag{420.2}
\]
Indeed for \(w=uc\) the divergence-free stress in the component is
\(2\nabla w\otimes\nabla w+(k^2 w^2-|\nabla w|^2)\mathrm{Id}\).
Its traction is \(\nu|\partial_\nu w|^2\). Flux through the portion above the section gives the integral of the \(nn\) stress on the section as \(c^tPc\). Equivalently one can integrate the zero-extended divergence in the height variable, with zero value beyond the top. The distributional Laplacian of \(w^2\) is \(2|\nabla w|^2-2k^2 w^2\) with no surface term. This proves (420.2) by integrating away transverse derivatives and polarizing. In particular \(K\in W^{2,\infty}\).

We detail the strictness fact for each actual field. On almost every interior slice the four columns of \((X,X')\) are independent. This uses the transverse jet argument of native 69-AP8. In an open product box in the component, take all four-row determinants of transverse derivatives of \(U,\partial_n U,\bar U,\partial_n\bar U\). If all vanish identically there they vanish throughout the connected own fluid by spatial analyticity of Helmholtz solutions. Thus on every whole plane above the body these four analytic functions would be dependent, since their Taylor coefficient rows at one point would have rank less than four. In transverse Fourier variables \(\eta\) with \(|\eta|<k\), \(v=(k^2-|\eta|^2)^{1/2}\), away from the incident atoms, the rows for these four columns are
\[
 \left(A(\eta)e^{ivs}(1,iv),\ \overline{A(-\eta)}e^{-ivs}(1,-iv)\right),
 \quad A(\eta)=i F((\eta+vn)/k)/(2v).
\]
This follows by transforming the outgoing source layer in the transverse variables, solving the scalar normal equation with outgoing kernel \(i e^{iv|s|}/(2v)\). The pattern vanishes on no open angular patch by analyticity, Rellich and the nonzero incident trace. Choose four such frequencies with both amplitudes nonzero and strictly decreasing \(v\)'s. In the determinant the term of largest frequency in \(s\) comes only from the first two rows in the first two columns. Its coefficient is nonzero by the two distinct pairs of normal frequencies. This contradicts dependence for all high planes. Consequently some transverse determinant in the box is nonzero at some point. At that fixed transverse point it can vanish only at discrete heights in the box. A countable box cover proves the assertion even for bounded sections. The complex and real column lists differ by an invertible constant change.

Let \(Y(y)=\bigotimes_j X_j(s_j(y))\) with values in maps to the tensor product of the transverse real Hilbert spaces. It vanishes on \(\partial I\), is Lipschitz, and has \(Y^*Y=K\). Expanding the product gives
\[
             P=2\sum_\ell (\partial_\ell Y)^*(\partial_\ell Y)
                                      -\tfrac12\Delta_y K .           \tag{420.3}
\]
The diagonal terms are (420.2). For each unordered pair \(i,j\), the two mixed terms of the first sum with its factor two give \(a_i\cdot a_j\) times the tensor with \(K_i',K_j'\) inserted, by \(X_j^*X_j'=K_j'/2\). The product Laplacian removes precisely that term. The nonzero \(a_j\) ensure null exceptional height sets pull back to null sets.

For any nonzero fixed vector \(c\), integration by parts using zero boundary values of \(K\) and its first derivatives now gives
\[
 \int_I e^h c^tPc
 =\int_I 2|\nabla_y(e^{h/2}Yc)|^2
                +\tfrac12(\Delta_y h)|e^{h/2}Yc|^2 .
\]
The Hilbert norm is used inside the integrals. This gives the non-strict bound, with \(\int e^h c^tKc>0\) by independence. Equality would force all scalar components of \(e^{h/2}Yc\) to be multiples of one scalar ground state. Indeed on the connected polytope a scalar minimizer has absolute value again minimizing, strictly positive inside by the strong minimum principle, so every nonzero real minimizer has constant sign and two independent ones are impossible. Expanding in an orthonormal basis then proves the claim. In particular all derivatives of \(Yc\) would be collinear with \(Yc\) almost everywhere. Project the derivative in direction \(a_j\) in factor \(j\) orthogonally off \(\operatorname{ran}X_j\). Only the term differentiated in that factor survives, with coefficient \(|a_j|^2\). The projected \(X_j'\) is injective almost everywhere by the four-column result, and every other \(X_i\) is injective there. Their tensor product cannot kill \(c\). This proves strictness.

The calculation uses the section current of 68-SL2 and the pressure contrast of 69-CG1. The stationary identity above follows directly, without a dispersive assumption or an estimate at another incidence.

# Proposition 421. Negative pressure across a whole interval of sections despite every strict simultaneous inequality

## statement

For two complete concentric hard spheres there is a common nonzero scattered field under a smooth Herglotz incidence with just two spherical degrees. The independent real quadratures in the genuine shell obey all of (420.1), for all directions and numbers of factors. Nevertheless on an open interval of sections and an open set of normals the \(2\times2\) matrix \(P\) has one negative and one positive eigenvalue. Even its trace can be strictly negative there. Thus localization of the interaction inequalities to nonnegative tails fails. The incident field in this countertest is different from the original unit plane.

## proof

Work at \(k=1\). Use a degree zero and degree four shell as in the native 72-JXW4 resonance, giving an elementary existence argument here. Set \(b=a+2\pi\), \(a>0\). The first Dirichlet eigenvalue of
\(-\partial_r^2+20/r^2\) on \((a,b)\) is continuous in \(a>0\) by translation to a fixed interval and sup-norm comparison of the potentials. It tends to \(1/4\) at infinity. For small \(a>0\) it exceeds one. Indeed the positive function \(v=r^5(b-r)\) satisfies
\[
          (-v''+20v/r^2)/v=10/[r(b-r)]\ge40/b^2>1
\]
there, and writing a compact test as \(v\) times a function gives the lower bound by integration by parts. Choose \(a\) with first eigenvalue one and a positive ground state \(w\). Its endpoint derivatives are strictly positive at \(a\), strictly negative at \(b\), by ODE uniqueness. Take a unit vector \(e\), \(L(t)=(35t^4-30t^2+3)/8\), and
\[
             f(x)=\sin(r-a)/r,\qquad
             g(x)=(w(r)/r)L(e\cdot x/r),\qquad r=|x|.
\]
Continue \(w\) by its ODE to all \(r>0\). Both fields solve Helmholtz and vanish on the two spheres. For each real radial solution its representation in spherical Bessel functions \(A j_l+B y_l\) has incident coefficient \(A+iB\) in \(j_l\) and outgoing coefficient \(-iB\) in \(j_l+i y_l\). The regular terms are smooth Herglotz waves by integrating the plane expansion against the degree \(l\) harmonic. The outgoing parts for the two independent modes cannot both vanish. Otherwise the regular radial functions \(j_0,j_4\) would both vanish at \(a\). A positive zero of \(j_0\) is \(a=m\pi\), and there
\(j_4(a)=\cos a\,(10/a^2-105/a^4)\ne0\)
by the spherical recurrence (already \( \pi^2<10<10.5<4\pi^2\)). Thus for every nonreal \(\zeta\), \(f+\zeta g\) is a true two-sphere match for its indicated regular incidence, with nonzero scattering.

Take the cut normal \(e\) at height zero, first in the basis \(f,g\). The scalar \(P_{ff}\) is zero, since \(b f'(b)=a f'(a)=1\). But
\[
          P_{fg}=2\pi(w'(b)-w'(a))\int_0^1 tL(t)\,dt\ne0 ,
          \qquad \int_0^1 tL(t)\,dt=-1/48 .
\]
Thus the matrix is indefinite. In the basis of the real and imaginary parts of \(f+\zeta g\), its trace is \(2\Re\zeta\,P_{fg}+|\zeta|^2P_{gg}\). Take \(\Re\zeta\) of small opposite sign to \(P_{fg}\) and \(\Im\zeta=|\Re\zeta|\). Both strict signs persist on a neighborhood of the chosen normal and height by continuity.

It remains to check strictness in Proposition 420 despite the changed incidence. We need only independence of \(f,g,\partial_n f,\partial_n g\) on almost every section for each fixed \(n\). Suppose first \(n\ne\pm e\) and \(0<|s|<b\). At the outer boundary circle, the two value columns vanish. The two derivative columns are \(s/b\) times the outer radial derivatives, a nonzero constant and a nonconstant function on this circle. Thus a dependence cannot involve them. On any interior circle of positive radius with \(f\ne0\), \(g\) likewise varies and \(f\) is constant, proving independence. For \(n=\pm e\) the four columns are analytic functions of \(r\) at fixed \(s\) on the open radial interval in the section, with analytic formulas for all \(r>0\) using \(L(s/r)\). In the normal derivative use \((s/r)\partial_r+(1-s^2/r^2)r^{-1}\partial_\mu\) on functions of \(r,\mu\), evaluated at \(\mu=s/r\). An identity can therefore be evaluated at both \(a,b\), even if \(|s|>a\). After removing the common factor \(s/r^2\) the derivative rows at those two radii are
\((1,w'(a)L(s/a))\) and \((1,w'(b)L(s/b))\).
Their determinant is a polynomial nonzero at zero, so except for finitely many heights the derivative coefficients vanish. The same two rows result from differentiating the remaining value identity in \(r\) at the two endpoints and multiplying by \(r\). This proves independence in all axes up to null height sets. An invertible change of the real mode basis preserves the four-column assertion, and the rest of Proposition 420 applies verbatim.

Scaling spatial arguments by \(k\) restores any frequency for this test. No adjustment of its two regular harmonic coefficients turns the incident measure into \(\delta_d\).
