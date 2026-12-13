# A moving common graph for two equations with different transverse coefficients

## Statement

Let \(a,b,t\) be independent complex variables. In local products of disks in \(a,t\) and the open side of a smooth plane arc in \(b\), let two holomorphic pairs \(Y_i=(u_i,v_i)^{\mathsf T}\), \(i=1,2\), smooth up to the edge, solve
\[
               Y_{i,ab}=V_i(a,b)Y_i+W_i(a,b)Y_{i,tt}.                 \tag{1}
\]
The scalar coefficients are holomorphic across the edge with \(W_1-W_2\not\equiv0\). On the same moving graph \(a=A(b,t)\), holomorphic on the open side and smooth to the edge, assume
\[
     Y_i=0,\quad u_{i,a}\ne0,\qquad
             \frac{v_{1,a}}{u_{1,a}}=\frac{v_{2,a}}{u_{2,a}}=p(b,t)
\]
also at the edge. Assume \(A_t\not\equiv0\) and \(p\) nonconstant. Then one of the following holds:

* Both pairs extend holomorphically across the edge near graph points over a relatively open nonempty subarc and transverse disk.
* The two derivative ratios coincide identically as **ambient** germs,
\[
                       u_{1,a}v_{2,a}-v_{1,a}u_{2,a}=0.                \tag{2}
\]

All statements allow local shrinking. The same alternatives hold when starting over any smaller open subarc.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Here is a physical application with explicit continuation hypotheses. Choose any axis at the prescribed \(k>0, |d|=1\). Write \(a=r+iz,\ b=r-iz,\ t=\) azimuth in local cylindrical coordinates, with \(r\ne0\); one may reverse \(a,b\). Use continuations \(\mathcal U_i\) of the physical total and its physical conjugate together, starting from the real end of the same single experiment. Let \(h\) be a biholomorphic germ, not the identity, and form
\[
    Y_1(a,b,t)=\sqrt{(a+b)/2}\,\mathcal U_1(a,b,t),\qquad
    Y_2(a,b,t)=\sqrt{(h(a)+b)/2}\,\mathcal U_2(h(a),b,t) .
\]
We may apply the same constant invertible component change to both. Suppose the preceding graph and regularity hypotheses hold. The roots in the original coordinates are thus paired by an analytic function of the interior coordinate alone. Impose the following condition at large \(b\).

For all interior \(a,t\) in small open disks the two germs with first coordinates \(a,h(a)\) can be continued simultaneously in \(b\) from the local side to infinity. This continuation is joint on small parameter neighborhoods. For large \(|b|\) both pairs of **unweighted scattered terms** (the two planes removed in the original basis) are holomorphic for \(|s|\) large with \(b=s^2\), bounded locally uniformly in the parameters by \(C\exp(C |s|)\). The paths to this region use the regular coordinates. Section 5 gives sufficient product hypotheses for this estimate.

Then the extension alternative is compulsory. Nonconstancy of \(p\) follows if at least one graph has a noncharacteristic open part for its equation. This result treats the specified pairing, with no restriction on azimuthal dependence except the stated continuation and genuine motion of the root. Neither the existence of such a product nor this pairing is inferred for general data.

## Proof

### 1. A quantitative analytic evolution observation

Write \(l=a-A(b,t)\), and center \(t\) at a fixed point, denoted by zero. Subscripts on functions of \(b,l,t\) use these variables fixed except for the one differentiated. Denote integration from 0 to \(l\) by \(I\), evaluation at \(l=0\) by \(E\), and \((f-Ef)/l\) by \(S f\), regarding an evaluated function as independent of \(l\). We give the estimates for the analytic evolutions used below.

For coefficients \(f_{jm}\) of \(l^jt^m\) take
\[
 \|f\|_R=\sum_{j,m\ge0}|f_{jm}|\frac{j!\,m!}{(j+m)!}R^{j+m}.
\]
This is a Banach algebra by the binomial inequality (choose \(j\) and \(j'\) elements in two separate groups before allowing arbitrary choices of \(j+j'\)). It is bounded by the absolute series norm and dominates that norm at \(R/2\). Use the same space for functions of \(t\) only by inclusion. Evaluation \(E\), constants and extraction of finitely many fixed Taylor coefficients at \((0,0)\) are bounded uniformly when \(R\) ranges in \([R_0,R_1]\) with \(0<R_0<R_1\) small, as are multiplication by \(l\), \(I\) and \(I f/l\). The following operators from radius \(R\) to radius \(s\), \(R_0\le s<R\le R_1\), have norm at most \(C/(R-s)\):
\[
          \partial_l,\quad\partial_t,\quad S,\quad
                  I\partial_{tt},\quad
                  l^{-1}I(l\,\partial_{tt}\,\cdot\,).                \tag{4}
\]
For total degree \(n=j+m\) each lowers degree by one and has coefficient cost at most \(n\) after including the factorial weights. For instance \(S\) has ratio \(n/j\) when \(j>0\); the last two operators have weighted ratios \(n\) and \(n(j+1)/(j+2)\) on monomials with \(m\ge2\). Use \(n s^{n-1}(R-s)\le R^n\). These estimates are for a full transverse disk. Treating \(I\partial_{tt}\) as a bounded operator in a fixed ordinary sup norm would not be justified.

Here is a precise consequence. For an unknown finite tuple \(X\) in these spaces let
\[
                      X_b=G(b,X).                                   \tag{5}
\]
It suffices that \(G\) be holomorphic on a fixed small ball about the initial data at every radius \(R\) above, taking values at the smaller \(s\) with bound \(C/(R-s)\), compatibly on restriction. All balls may have a common radius as measured at their respective \(R\). Then one has analytic solutions with a positive time radius at some smaller fixed spatial radius, uniformly if these constants, radii and the time disk for the right side are uniform. We include the series argument for this observation.

Let \(\zeta=b-b_*\), \(X=X_*+\sum_{j\ge1}X_j\zeta^j\). Expand \(G\) at \((b_*,X_*)\). Its \((p,h)\)-term (power of \(\zeta\), multilinear degree in \(X-X_*\)) has operator bound \(C D^{p+h}/(R-s)\) by Cauchy estimates and polarization. Indeed the multilinear norm is at most \(h^h/h!\) times the homogeneous polynomial norm by taking the coefficient of the product of \(h\) scalar variables of radii \(1/h\). The constants can thus be fixed uniformly. Compute \(X_{n+1}\) from the degree \(n\) coefficient divided by \(n+1\). With \(R_1\le1\), suppose
\(\|X_j\|_s\le M_j/(R_1-s)^j\) for the earlier positive indices, at every \(s<R_1\). Estimate the right side at input radius \(R=s+(R_1-s)/(n+1)\) for \(n\ge1\), and \(R=R_1\) for \(n=0\). For \(p+\sum j_i=n\) this costs, after division, at most
\[
           \frac{e C D^{p+h}}{(R_1-s)^{n+1}}\,\prod_i M_{j_i}
\]
because \((1+1/n)^n\le e\). Choose the \(M_j\) from the scalar power series
\[
              M(x)=\frac{x e C}{(1-Dx)(1-D M(x))},\qquad M(0)=0.
\]
It converges by the analytic implicit theorem and has nonnegative coefficients. This proves the bounds, convergence at all smaller radii for small \(\zeta\), and (5) by substitution, leaving a radius margin to apply the right side. Recursion gives uniqueness among analytic germs.

We shall always start at interior \(b_*\) close to a chosen smooth edge point. All initial functions in our applications are uniformly holomorphic on fixed spatial polydisks and converge there on smaller disks up to the edge. Thus taking \(R_1\) sufficiently small gives uniform norm bounds, also for inverses of the required functions with nonzero central values. Analytic functions of bounded unknowns near their central values are defined by convergent algebra series, since the nonconstant coefficient tails can be made uniformly small and we can use a small ball about the data. Time-dependent analytic coefficients are uniform for \(b\) near the edge point. The evolution agrees with the given solution near \(b_*\) by recursion, using smaller spatial radii if needed. Taking \(b_*\) along the inward normal sufficiently close to the edge gives extension across it. More explicitly the uniform time disk contains a fixed small edge chart and the segment from \(b_*\) to the edge, and the base and chart can be taken in a common small connected one-sided chart. Analytic identity there identifies the incoming branch. One may always shrink spatial disks so the inverse shift \(l=a-A(b,t)\) and the given functions are defined on common neighborhoods during this comparison.

### 2. Velocities at the graph

Continue to write \(l=a-A(b,t)\) and put
\[
 B=A_t,\quad L=A_b,\quad T=p_t,\quad M=p_b,\qquad
 Q_i=Y_{i,a}(A+l,b,t),\quad Y_i(A+l,b,t)=I Q_i .
\]
Set \(q_i=Q_{i,1}\) and \(g_i=(Q_{i,2}-p q_i)/l\), analytic at \(l=0\) with smooth one-sided dependence by the graph condition. Use
\[
           r_i=\frac{Eg_i}{Eq_i},\qquad w_i=W_i(A,b).
\]
Thus \(r_i\) is the \(a\)-derivative at the graph of the ambient derivative ratio. Temporarily suppress \(i\) in computations, and write \(w=W_i(A+l,b),\ v_*=V_i(A+l,b)\). The fixed original \(a\) derivative in \(t\) becomes \(\partial_t-B\partial_l\). Equation (1) then yields
\[
        Q_b=(L+w B^2)Q_l-2w B Q_t-w B_t Q
                       +v_* I Q+w I Q_{tt}.                         \tag{6}
\]
Subtract \(p\) times the first component from the second, accounting for the derivatives of \(p\):
\[
 \begin{split}
 l g_b={}&(L+w B^2)(g+l g_l)-2wB l g_t-wB_t l g+
              v_* I(l g)+w I(l g_{tt})\\
       &+w(T_t I q+2T I q_t-2 B T q)-M q .                           \tag{7}
 \end{split}
\]
At \(l=0\) this is precisely the pair of scalar equations
\[
               M=(L+w_i B^2)r_i-2w_i B T,\qquad i=1,2.               \tag{8}
\]

Throughout the proof, finitely many factors holomorphic on the connected side product and smooth to its edge, none identically zero, can be made nonzero together at a boundary point. Otherwise the product vanishes on the edge times a transverse disk; fixing \(t\) and extending by zero, the distributional Cauchy-Riemann equation has no jump term. Thus the product vanishes identically by holomorphic uniqueness.

If \(r_1-r_2\not\equiv0\), select such an edge point and solve (8) for \(L,M\). They are bounded holomorphic functions of the state \(A,B,p,T,q_i,g_i\) on the balls of Section 1. Evolve
\[
      A_b=L,\qquad B_b=\partial_t L,\qquad
      p_b=M,\qquad T_b=\partial_t M                                  \tag{9}
\]
and use the first component of (6) and the right side of (7) with \(S\) applied for \(g_b\). These equations hold on the given solution. They define the evolution even for free state variables on a full small norm ball. The derivative losses in (5) hold: use (4) on \(L,M\) for (9); (6) has only the losses in (4); in (7) cancel the explicit \(l\) when present, use \(S\) on \((L+wB^2)g-2wBTq-Mq\), and divide the integrals by \(l\). In particular \(I q/l\) is bounded with no loss, and \(I q_t/l\) and \(I(l g_{tt})/l\) have one loss. There is no product of two losses. This proves extension by Section 1, integrating \((q_i,pq_i+l g_i)^{\mathsf T}\) in \(l\).

### 3. Identical first ratios

Suppose \(r_1=r_2=r\) on the graph. Since \(A_t\not\equiv0\), \(w_1-w_2\not\equiv0\) by the open image of \((b,t)\mapsto(A,b)\) at a regular point. Equation (8) gives
\[
                        Br=2T,\qquad M=L r.                          \tag{10}
\]
In particular \(r\not\equiv0\) by the nonconstant phase hypothesis. Equality of the mixed derivatives of \(p\) now gives
\[
                  \partial_t L=\frac{B}{r}\,r_b-\frac{2L}{r}\,r_t .  \tag{11}
\]
We use this on small disks with \(r\ne0\).

Suppose (2) does not hold. Write \(R_i=v_{i,a}/u_{i,a}\) in the original variables. There is a first \(m\ge2\) for which \(\partial_a^m(R_1-R_2)\) on the graph does not vanish identically, by Taylor expansion and the lower equalities. Choose an edge point where this and \(r\) are nonzero and center \(t\) there. Differentiating the preceding vanishing jet at \(t=0\) gives
\[
 L(b,0)=
 -\frac{\partial_a^{m-1}\partial_b(R_1-R_2)}
              {\partial_a^m(R_1-R_2)}
                            \bigg|_{a=A(b,0),\,t=0}.                  \tag{12}
\]
The numerator takes the partial \(b\)-derivative at fixed \(a,t\). In particular \(\partial_b R_i\) is computed by the quotient rule on the two \(a\)-derivatives, replacing their \(b\)-derivatives by (1). In moving variables \(Y_i=I Q_i\) and the second transverse derivatives at fixed \(a\) are
\[
                   I Q_{i,tt}-2B Q_{i,t}+B^2 Q_{i,l}-B_t Q_i .
\]
Every extraction in (12) is at \(l=t=0\); even the \(t\)-derivatives here require only fixed Taylor coefficients. Consequently the right side of (12) is a bounded holomorphic scalar function of the state of Section 2 on the chosen balls. It does not require \(L\) or \(M\).

To solve (11) on the full transverse disk, define \(r=Eg_1/Eq_1\) even off the incoming solution. Compute \(r_b\) by its quotient rule with (6) for \(q_1\), and (7) followed by \(S\) for \(g_1\), using \(M=Lr\). The result has the form \(f_0+f_1L\), with no derivatives of \(L\): it only occurs linearly, and \(S\) and \(E\) commute with multiplication by it. We specify the estimates ensuring that solving (11) actually avoids a derivative loss. In the transverse variable put
\[
                |f|_{-,R}=\sum_{j\ge0}|f_j|\,R^j/(j+1).
\]
Multiplication by a function with the ordinary scalar series norm at \(R\) is bounded in this weaker norm by that series norm. The primitive \(J\) from zero in \(t\) takes the weaker norm to the ordinary one with cost \(R\). For each of the one-loss operations in (4), composition on the left with \(E\) maps the two-variable norm at \(R\) to the weaker norm at the **same** radius with cost at most \(1/R\). This follows from the monomial calculation, since after evaluation the degree \(n-1\) surviving is entirely in \(t\). The same bound holds up to constants with bounded analytic coefficients outside the operation, using multiplicativity of \(E\). It also holds for \(E(I q_t/l)\), which is \(\partial_t E q\). Thus \(f_0,f_1,r_t\) are bounded holomorphic maps on the full state balls to the weaker scalar space at the same radius. In detail, (7) after division uses \(S\) of products of regular factors, first derivatives times regular factors, and the primitives accounted for in Section 2. There is never multiplication of two weak factors. The same applies when the coefficient of \(L\) is extracted by subtracting the expressions for \(L=1\) and \(L=0\).

Write \(F=(B f_1-2r_t)/r,\ G=B f_0/r\). These are bounded in the weaker space. Set
\[
                 L=e^{JF}\left(L(b,0)+J(e^{-JF}G)\right),\qquad M=Lr
\]
with (12). The resulting functions take values boundedly and holomorphically in the **ordinary** space at the same radius. On the incoming solution this is (11) with the correct initial value. Hence the evolution (9), (6), (7) for the state in Section 2 now satisfies exactly the same one-loss estimates. Extension follows again. This proves the stated alternatives, including all finite orders of coincidence.

### 4. The two physical exponentials

With the indicated cylindrical variables, multiplying the Helmholtz equation by the square root of the radius gives (1) with
\[
    V_1=-\tfrac14(k^2+(a+b)^{-2}),\quad W_1=-(a+b)^{-2},\qquad
    (V_2,W_2)=h'(a)(V_1,W_1)(h(a),b).
\]
Indeed in cylindrical coordinates the Laplacian is
\(\partial_r^2+r^{-1}\partial_r+\partial_z^2+r^{-2}\partial_t^2\), and in the second equation only the first coordinate is changed. Equality of the two \(W\)'s identically would give equality of their double poles as rational functions of \(b\), forcing \(h(a)=a\). If \(p\) is constant, in each pair the second component minus \(p\) times the first has vanishing value and full differential on the graph by tangential differentiation. At a noncharacteristic point this implies zero as a germ by successive differentiation of the equation solved for the second normal derivative. Continuing to the physical end contradicts independence of the opposite incident planes modulo decaying remainders, as can be seen along sequences with different squared plane phases.

Suppose (2) holds. Undo the common change of basis and absorb a constant translating phase by a common invertible diagonal change. Write \(a_1=a,\ a_2=h(a)\), and \(d_r(t)=d_x\cos t+d_y\sin t\) in coordinates with the chosen axis vertical. The planes are
\[
 e^{\pm(\alpha a_i+\beta b)},\qquad
 \alpha=ik(d_r(t)-i d_z)/2,\quad\beta=ik(d_r(t)+i d_z)/2 ,
\]
with the coefficients interchanged for the reversed order. Both are nonzero for generic \(t\), since \(d\) is a real unit vector. Define
\[
 \begin{split}
 D_i&=\partial_{a_i}+\frac1{2(a_i+b)},\\
 P_i^\pm&=\left(\pm\alpha+\frac1{2(a_i+b)}\right)e^{\pm\alpha a_i},
 \qquad S_i^\pm=D_i(\text{unweighted scattered entry } \pm).
 \end{split}
\]
The derivative in \(D_i\) is taken before substitution. Cancel the nonzero square roots and the factor \(h'\) in (2). By continuation we have
\[
       (P_1^+ e^{\beta b}+S_1^+)(P_2^- e^{-\beta b}+S_2^-)
       -(P_1^- e^{-\beta b}+S_1^-)(P_2^+ e^{\beta b}+S_2^+)=0.         \tag{13}
\]
For fixed generic parameters the coefficients of \(1,e^{\beta b},e^{-\beta b}\) are holomorphic outside a disk of \(s\) and bounded by \(C e^{C|s|}\), by the growth hypothesis and Cauchy estimates in the parameters (with \(h'\ne0\)).

Each coefficient vanishes separately. In a fixed sector of positive aperture with \(\Re(\beta s^2)\ge c|s|^2\), (13) bounds the coefficient of the positive exponential by \(C e^{-c|s|^2+C|s|}\). A nonzero holomorphic function on the exterior has circular mean of log modulus bounded below by an affine function of log radius at large radii, since this mean is finite and convex in log radius by subharmonicity. One can see convexity by rotational averaging and comparison with the radial harmonic interpolant on annuli, first for the regularized log modulus \(\log(|f|^2+\epsilon)/2\), then by local integrability at isolated zeros on circles. The sector bound and global bound contradict this lower bound. Use the opposite sector for the negative exponential, then (13) for the constant term.

Set \(\lambda_\pm=P_2^\pm/P_1^\pm\) at large \(|s|\). Thus
\[
     S_2^-=\lambda_+ S_1^-,\qquad S_2^+=\lambda_- S_1^+,\qquad
      (\lambda_- -\lambda_+)(P_1^+P_1^--S_1^+S_1^-)=0.                 \tag{14}
\]
The last second factor cannot vanish identically in the joint variables. Otherwise continue its identity back on the first path to the physical real end. There \(P_1^+P_1^-=-\alpha^2+1/(4(a+b)^2)\), and \(S_1^+S_1^-=O(r^{-2})\) at fixed height and generic real azimuth as \(r\to+\infty\). This follows from the real exterior Green representation on a fixed enclosing sphere, differentiating its kernels once. The opposite plane entries here are the original physical pair even if the two determinations used different paths: this comparison uses only the first germ and retraces its own continuation. Either radial convention yields the contradiction (changing radial sign interchanges the two variables up to signs and shifts azimuth by \(\pi\)). Hence the first factor vanishes identically. For fixed generic parameters send \(b\) to infinity in \(\lambda_+=\lambda_-\). This gives \(e^{\alpha(a_2-a_1)}=e^{-\alpha(a_2-a_1)}\). After cancellation the same equality as a rational identity in \(b\) gives
\[
                  \frac{1}{a_1+b}=\frac{1}{a_2+b}
\]
by cross multiplication and \(\alpha\ne0\). This contradicts the stipulated nonidentity. The weight in the derivative is essential for this last inference.

### 5. A sufficient condition for the growth hypothesis

Here is a way of checking the large-coordinate condition using a transverse neighborhood of fixed positive width. Work separately on each branch reached jointly in \(b\) as in the statement. Suppose for \(|b|\) sufficiently large the continued unweighted scattered entries are holomorphic in the exterior of \(s\) with \(b=s^2\) and in the first coordinate along a compact piecewise smooth path from a sufficiently large positive \(a_*\) to the desired first coordinate, also in small neighborhoods. Assume the continuation there is joint with \(t\) in a fixed complex disk about the chosen azimuth, uniformly for large \(|b|\) and along the path. At \(a_*\) assume it is a large-product determination of the ordinary exterior Green representation, using the outgoing and incoming kernels with the continued sign of their common distance. Here sufficiently large means large relative to a fixed enclosing sphere and the azimuth disk as detailed below. A compact family of final short path extensions can cover a smaller first-coordinate neighborhood. These are sufficient conditions for the growth bound; no boundedness over the unbounded product is included in them.

At \(a_*\) the bound follows directly. For real source \(y\) on the fixed enclosing sphere centered at the chosen origin the squared distance to the complex target \(x\) is
\(a_* b-2 x\cdot y+y^2\) with \(|x|\le C(|a_*|+|b|)\) on the azimuth disk, using ordinary norm in the estimate. Choose \(a_*\) and then the lower bound of \(|b|\) large enough that the error from \(a_* b\) has modulus at most half its modulus. On either sign the complex distance has size comparable to \(|s|\) with fixed \(a_*\). Kernels and first source derivatives are bounded by \(C e^{C|s|}\), which suffices by integration. The same bound holds for the weighted scattered entry. Along the path and for uniformly large \(|b|\), a holomorphic square root of \((a+b)/2\) can be taken as \(s\sqrt{1+a/b}/\sqrt2\) up to sign.

Write \(Z\) now for one weighted scattered component before any reparametrization by \(h\), satisfying (1) with \(V_1,W_1\). Let the first-coordinate path have length at most \(H\), also allowing a short final extension. At \(b=R e^{i\theta}\) with the chosen lift integrate the mixed equation from \(a_*, b_0=D e^{i\theta}\) on the first path and the radial segment, where \(R\ge D\) and \(D\) is a large fixed constant. The input
\[
         Z(a_*,b)+Z(a,b_0)-Z(a_*,b_0)
\]
is bounded uniformly by \(C_D e^{C_D\sqrt R}\) on a slightly smaller azimuth disk along these paths, by compactness at fixed \(D\). The integral operator is a double primitive along the paths of \(V_1+W_1\partial_{tt}\) acting on \(Z\). We have \(|V_1|\le C,\ |W_1|\le C/|b|^2\) with \(C\) independent of large \(D\).

Iterate the equation. At order \(n=j+m\) with \(j\) scalar terms and \(m\) transverse second derivatives, the coefficients are independent of \(t\). At a further reduced disk with fixed margin \(\rho>0\), Cauchy estimates give the bound
\[
     C_D e^{C_D\sqrt R}
       \frac{(CH)^{j+m}}{(j+m)!}
          \frac{R^j}{j!}\frac{D^{-m}}{m!}
                   \frac{(2m)!}{\rho^{2m}} .
\]
Indeed order the first path variables, then sum the radial ordered integrals over all interleavings. The separate radial simplexes give the indicated factors by integrating \(1\) and \(x^{-2}\) from \(D\) to \(R\). Since \((j+m)!\ge j!m!\) and \(\binom{2m}m\le4^m\), take \(D\) so large that \(4CH/(D\rho^2)<1/2\). The sum in \(m\) is geometric and the sum in \(j\) is bounded by \(e^{2\sqrt{CHR}}\) by comparison with the square of a scalar exponential series. For each fixed \(R\) the iteration remainder tends to zero by the same estimate with the actual supremum on the compact product paths and larger closed azimuth disk in place of the input bound. Thus the series gives the required \(C e^{C|s|}\) bound. Dividing by the weight preserves it. This proves the sufficient condition and completes the proof.

