# The sum of the two wall offsets must reverse sign too

Author argument for the same true exposed sheet and simple slope as in (U1) of **edge-plane-turn.md**. The discrepancy $H(u,s)-H(-u,s)$ was treated separately. Here the subject is
$$
                              H(u,s)+H(-u,s),\qquad u>0 .          \tag{W1}
$$
We show it takes both strictly positive and strictly negative values in every neighborhood of the origin. The closing exclusion of exact antisymmetry uses the case $c=-1$ of **edge-plane-ratio.md**. The new local step does not require any of the weighted transfer estimates: a one-sided order of the sum forces **exact** local antisymmetry. The proof works on a comparison wedge of angle $\pi/4$. We give details of the angular weights at the two ends of its crease.

## 1. A different true discrepancy

Let $V$ and $H$ be as in (U1), so $V$ is one genuine real projection with $V_{au}(0)>0$ after a possible sign reversal. In this note we also assume the formal exchange symmetry $V(a,u,s)=V(u,a,s)$ at the vertex, as supplied by the actual exposed mirror match. Indeed equality on the open common sector implies equality of all one-sided derivatives there and hence at the vertex. Both $V$ and its exchange have the corresponding formal oddness across each coordinate plane by the zero wall jets and Helmholtz recursion. The conclusion concerns actual matching, not only the formal rows.

Put $h(u,s)=H(-u,s)$ and use the true comparison
$$
       Z_{\rm ph}(a,u,s)=V(a,-u,s)-V(u,-a,s),\qquad
            a>h(u,s),\quad u>h(a,s).                             \tag{W2}
$$
It is flat at zero by the stated parities, is odd under exchanging $a,u$, and solves Helmholtz throughout this comparison side. Straighten the two faces by
$$
                     x=a-h(u,s),\qquad y=u-h(a,s),\qquad s=s .
$$
This is a smooth diffeomorphism near zero with identity jet, respecting the exchange. Write $v$ for the new field in these variables. We use the part $0<x<y$ of the quadrant. Its diagonal boundary has zero trace. Write
$$
                     g(y,s)=v(0,y,s),\qquad y>0.
$$

Factor $V(a,u,s)=(a-H(u,s))Q(a,u,s)$ with smooth $Q$ and $Q_u\ge c>0$ locally, using a smooth extension only to identify the jets and the zero curve of $Q$. Write $\gamma(s)=H(\gamma(s),s)$, $c_0(s)=h(c_0(s),s)$. The implicit zero curve of $Q$ has form $u=K(a,s)$ and (U1) gives
$$
          K(a,s)=H(a,s)\quad(a\ge\gamma(s)),\qquad K_a(0)=0 .
$$
On $x=0$ the coordinate $u$ is determined by $y=u-h(h(u,s),s)$ and is strictly above $c_0(s)$. Taking the trace of (W2) gives
$$
   g(y,s)=-V(u,-h(u,s),s)
          =y\,[h(u,s)+K(u,s)]\,B(u,s),\qquad B\ge c>0,           \tag{W3}
$$
where $B$ is the smooth average of $Q_u$ on the indicated segment. The factor $y$ is exact.

Suppose (W1) has a fixed weak sign. Then $g$ has that sign. In fact $a_0(s)=H(0,s)$ has the same weak sign, and $c_0,\gamma$ each equal $a_0$ times a smooth positive factor tending to one. This follows by writing the fixed-point equations using the mean value integrals from zero. For $u>0$ with $u\ge\gamma$ the claim is immediate from (W3). The rest of $u>c_0$ lies in $|u|\le C|a_0|$. There $h(u,s)=a_0+o(|a_0|)$ and $K(u,s)=\gamma+o(|a_0|)$ by the small derivatives in the first argument and $K(\gamma,s)=\gamma$. If $a_0=0$ the remaining strip is empty apart from the endpoint. This proves the sign assertion without extending a physical field into a hidden component. Multiply $v$ by $-1$ if needed so $g\ge0$.

We also record a derivative estimate at the crease. Formula (W3) gives
$$
       v_y(0,0,s)=c_0(s) B_0(s),\qquad |B_0(s)|\ge c>0,          \tag{W4}
$$
with smooth $B_0$. Indeed $h(c_0,s)=c_0$ and $K(c_0,s)=\gamma+(c_0-\gamma)\int_0^1 K_a(\gamma+t(c_0-\gamma),s)\,dt$. The smooth positive factors relating $c_0,\gamma$ to $a_0$ show that this is an exact smooth factorization even where $a_0=0$. In addition,
$$
          |h_u(c_0,s)|+|h_s(c_0,s)|
                       \le C\big(|c_0(s)|+|c_0'(s)|\big).        \tag{W5}
$$
For this, at the actual crossing $(\gamma,\gamma,s)$ the normals of the two sheets are orthogonal. One way to see this is to factor $V$ locally by the two graph factors $a-H(u,s)$ and $u-K(a,s)$ times a nonzero smooth function. The zero trace on the second graph for $a>\gamma$ gives the equality of the $K$ and $H$ derivatives at the endpoint. Evaluation of the Helmholtz equation at the crossing therefore gives $2H_u(\gamma,s)=H_s(\gamma,s)^2$ from the product Laplacian. Now $H_s(\gamma,s)=(1-H_u(\gamma,s))\gamma'$, and $|\gamma'|\le C(|c_0|+|c_0'|)$ by the smooth factors. Changing the graph argument from $\gamma$ to $-c_0$ costs $O(|c_0|)$, giving (W5).

## 2. A positive spherical weight of the correct order

On the unit sphere write $(X,Y,S)$ for the angular coordinates in the $(x,y,s)$ frame and $\varrho=(X^2+Y^2)^{1/2}$. We use the spherical wedge $0<X<Y$. For all sufficiently large integers $n$ divisible by four there is a real spherical harmonic $J_n$ of degree $n$, vanishing on both faces, with
$$
  \partial_X J_n(0,Y,S)\ge c Y^3\quad(Y>0),\qquad
  |\nabla^j J_n|\le C n^C\varrho^{4-j},\quad 0\le j\le2 .         \tag{W6}
$$
The boundary derivative is the inward unit derivative at $X=0$. The vanishing weights in (W6) are needed at **both** ends of the spherical wedge.

Let $P_n$ be the ordinary Legendre polynomial normalized at one and put $A=-P_n''(0)=n(n+1)P_n(0)>0$. The formula $P_n(0)=2^{-n}\binom n{n/2}$ in the indicated congruence class gives $A\ge c n^{3/2}$. Take
$$
    J_n=X P_n'(Y)-Y P_n'(X)
                          + C_0 n^2\,\Im (Y+iX)^n/n .
$$
The first two terms are derivatives of zonal harmonics under rotations and the last term is a planar harmonic. All are zero on $X=0$ in combination, and the combination changes sign on interchanging $X,Y$ because $n$ is divisible by four. The polynomial is odd in each of $X,Y$, and its lowest possible nonzero degree in these variables is four by antisymmetry. The derivative bounds in (W6) follow from the polynomial Markov inequalities for $P_n$ through five derivatives and elementary differentiation of the last term on the unit disk, followed by Taylor's formula at the poles.

The derivative on $X=0$ is $P_n'(Y)+A Y+C_0 n^2 Y^{n-1}$. We verify positivity quantitatively. Put $f(t)=P_n'(t)/t$ with its even smooth value $-A$ at zero. With $\lambda=n(n+1)-6$,
$$
     (1-t^2)f''+(2/t-6t)f'+\lambda f=0,\qquad
      ((1-t^2)(f')^2+\lambda f^2)'=(10t-4/t)(f')^2 .
$$
On $0\le t\le c_1/n$, $f'(t)\ge c_2 A n^2 t$ for sufficiently small fixed $c_1$ and all large $n$. For instance the coefficients of $t^{2j}$ satisfy
$$
     (2j+2)(2j+3) f_{j+1}=
              -\big(\lambda-2j(2j+5)\big) f_j .
$$
Up to termination the numerator in absolute value is bounded by $C n^2$. The first nonconstant coefficient is $\lambda A/6$, and the differentiated tail is bounded by $C A n^4 t^3$ there. Thus $P_n'(t)+At\ge c A n^2 t^3$ on this interval. The energy loses a fixed positive fraction of $\lambda A^2$ from zero to $c_1/n$ by the displayed derivative estimate, and it is nonincreasing through $t=1/2$. Hence $P_n'(t)+At\ge c A t$ on $[c_1/n,1/2]$.

For $1/2\le t\le1-C_1/n$ the polynomial Bernstein inequality $|P_n'(t)|\le n/\sqrt{1-t^2}$, using $\|P_n\|_\infty\le1$, gives $|P_n'(t)|\le A t/2$ when $C_1$ is a sufficiently large fixed constant. Finally on $1-C_1/n\le t\le1$, $t^{n-1}\ge e^{-2C_1}$ for large $n$, and $|P_n'(t)|\le n^2$ by Markov. A sufficiently large fixed $C_0$ completes (W6).

## 3. Removing the tiny nonorthogonality of the comparison crease

Use $r=|(x,y,s)|=e^{-t}$ and angular variables in the wedge. The scaled equation for $v$ is
$$
      P v=0,\qquad
      P=\partial_t^2-\partial_t+\Delta_{S^2}+k^2e^{-2t}+\mathcal E .
$$
We write perturbations in nondivergence form in smooth local product charts. All coefficients of $\mathcal E$ and all fixed derivatives on unit slabs are $O_M(e^{-Mt})$ for every $M$, since the graph change has identity jet. In the two polar charts $(t,X,Y)$ the second-order coefficient perturbation at $\varrho=0$ has size at most $C(|c_0|+|c_0'|)$ evaluated at $s=\pm e^{-t}$ by (W5) and the displayed coordinate change. This is because the Cartesian inverse metric of $(x,y,s)$ has entries given by the pairwise products of $\nabla x,\nabla y,\nabla s$; at the crease its deviation from the identity is controlled by the wall slopes at $c_0$. Passing to the scaled cylindrical principal matrix only changes the frame by bounded angular matrices.

For $t$ large modify the principal perturbation in these charts by subtracting its polar value times a smooth cutoff equal to one at $\varrho\le r^6$ and zero at $\varrho\ge2 r^6$, constant near the pole. Call the resulting operator $\widetilde P$; keep the lower-order terms unchanged. All fixed derivatives of its coefficient perturbations remain $O_M(e^{-Mt})$ for each $M$, since the differentiated cutoffs cost fixed powers. Its second-order deviation from the free cylinder matrix is now
$$
                          O_M(e^{-Mt}\varrho).                   \tag{W7}
$$
Near a pole this follows from the zero value and the derivative bound, elsewhere from flatness. We have $\widetilde P v=F$ where $F$ is supported in $\varrho\le2r^6$. We show that for all $M$ there,
$$
 |F(t,\theta)|\le C_M r^M I(t),\qquad
 I(t)=\int_{B((0,0,\pm r),\, r^5)\cap\{0<x<y\}}
                  \frac{(x'^2+y'^2)^{3/2}}{|(x',y',s')|^3}
                         |v(x',y',s')|\,dx'\,dy'\,ds' .          \tag{W8}
$$
Take the sign of the given pole. This integral is flat in $r$. All Cartesian derivatives of $v$ through order two, at the center and at any point in the indicated support, are bounded by $C I(t)^{2/3}$. To verify this, use a fixed interior cone from each evaluation point in the wedge, in directions strictly away from its edges and its axis. On the outer half of such a cone of radius $\rho<r^5/2$ the weight in the integral is bounded below by $c\rho^3$ (the small denominator could only improve this lower bound). The cone lies in the ball in (W8), since the shifted points are within $O(r^7)$ of its center. Taylor-expand to degree seventeen in that cone. Norm equivalence for finite-degree polynomials on its scaled outer half gives a bound
$$
                C(\rho^{-6-j} I(t)+\rho^{18-j})
$$
for a derivative of order $j\le2$. Take $\rho=I(t)^{1/24}$ by flatness or pass to the limit if the integral is zero. This proves the claimed exponent. By (W4), both $c_0$ and $c_0'$ are then bounded by $C I(t)^{2/3}$ at the central point. Cylindrical second derivatives on the support cost at most a constant times the fixed Cartesian derivative bounds there. Multiplication gives $C I(t)^{4/3}$, proving (W8). In particular the change of the principal part was not a replacement of the physical equation by an exactly orthogonal one without an error.

## 4. The weighted cylinder inverse

Let $n$ be large and divisible by four, $T=(\log n)/4$ and $\tau=n-1/2$. Cut off the potential and perturbations of $\widetilde P$ below $T$ as in **signed.md**, §2, preserving their formula for $t\ge T$ and making them zero at $t\le T-1$. Write $\chi$ for the solution cutoff, zero for $t\le T$, one for $t\ge T+1$, nonnegative throughout. Put
$$
 \begin{gathered}
 Z=e^{\tau t}\chi v,\qquad
 N_n=\int_{t\ge T} e^{-t}\varrho^3 |Z|\,dt\,d\theta,\qquad
 M_n=\int_{\{X=0,Y>0\}} e^{nt}\chi\,Y^3 g\,dt\,d\sigma,\\
                             A_n=C_2^n n^{n/4}.
 \end{gathered}
$$
Here $d\theta$ is spherical area, $d\sigma$ angular length on the face, and $C_2$ can be increased by fixed factors. All the norms are finite by flatness. For $t\ge T+2$ the integral (W8) satisfies
$$
                         I(t)\le C r^{3+\tau-1} N_n .              \tag{W9}
$$
Indeed the physical radius $r^5$ gives a log-radius shift $O(r^4)$, so $n r^4\le1$ keeps the exponential weights comparable. Formula (W9) follows from the exact cylinder volume factor and $\chi=1$ at these points.

The following bound suffices:
$$
               N_n\le C n^C (M_n+A_n)+O(n^{-10})N_n.              \tag{W10}
$$
To prove it, solve the zero Dirichlet adjoint problem for $\widetilde P_\tau=e^{\tau t}\widetilde P e^{-\tau t}$ against smooth compactly supported interior data $f$ with $|f|\le e^{-t}\varrho^3$ on $t\ge T$, supported there. The direct and adjoint zero-boundary inverses have $L^2\to H^2$ norms at most $C n$ and $L^2\to L^2$ norms at most $C/n$. For the free operator these are the multipliers of (S3) of **signed.md**: odd reflection in each wedge face tiles the full sphere by eight copies, with the alternating sign representation of the dihedral group. The free solution on the sphere has the two zero traces and the required restriction. Uniqueness on the wedge follows from the odd extension of a weak Dirichlet solution, by antisymmetrizing the tests. The smooth lower and principal perturbations and their formal adjoints are treated by the same Neumann series, since $n^3 e^{-MT}$ is arbitrarily small for sufficiently large fixed $M$ and the potential costs $O(e^{-2T}/n)$. For the adjoint, one may solve the formal adjoint with the same zero boundary by this argument and identify it by Green's identity. In particular the adjoint solution $z$ obeys $\|z\|_{H^2}\le C n$.

We need the stronger face estimate
$$
       |\partial_\nu z|\le C n^C\varrho^3,\qquad |z|\le C n^C.    \tag{W11}
$$
The value bound follows already from $H^2$. Away from polar distances smaller than $R_n=n^{-4}$ the ordinary local interior and single-face Dirichlet estimates give $|\nabla z|\le C n^C$. In detail use balls of radius $c R_n$ touching at most one face and rescale them to unit size. The leading matrices are uniformly elliptic, with bounded first derivatives there; the right side and lower-order terms have polynomial $L^4$ bounds by the $H^2$ estimate and three-dimensional Sobolev embedding after scaling. The $W^{2,4}$ bound and then the $C^1$ bound are polynomial as well. Single smooth-face charts have uniform scaled bounds. This proves (W11) off the pole regions after increasing the polynomial power, and on their outer circles gives
$$
                   |z|\le C n^C \sin(4\phi),\qquad
     X=\varrho\sin\phi,\quad Y=\varrho\cos\phi,\quad 0<\phi<\pi/4 .
$$

For the inside comparison choose $\alpha=1/2$ and a smooth function $\psi$ solving
$$
         \psi''+(4+\alpha)^2\psi=1,\qquad
                     \psi(0)=\psi(\pi/4)=0 .
$$
This is nonresonant. For $\varrho\le R_n$ use
$$
            B=\varrho^4\sin(4\phi)-\varrho^{4+\alpha}\psi(\phi).
$$
It is comparable to $\varrho^4\sin(4\phi)$ for large $n$ because $|\psi|\le C\sin(4\phi)$. The negative flat two-dimensional Laplacian of $B$ is $\varrho^{2+\alpha}$. In the smooth polar-end charts $(X,Y)$ the angular Laplacian differs from the flat one by $O(\varrho^2)$ on second derivatives and $O(\varrho)$ on first derivatives. By (W7) the adjoint principal perturbation has a further $O(\varrho)$ factor with a bounded coefficient. The first derivatives of its coefficients are bounded, also after the cutoff. The conjugated free drift acts only in $t$ and $B$ is independent of $t$. All remaining lower coefficients aside from the free $O(n^2)$ potential are bounded by arbitrary negative powers of $n$ for perturbations, or uniformly for the original potential. Thus
$$
        -\widetilde P_\tau^* B
               \ge\varrho^{2+\alpha}
                       -C(\varrho^3+n^2\varrho^4)
               \ge \tfrac12\varrho^{2+\alpha}.
$$
Since the data are at most $\varrho^3$ in magnitude, comparison with $C n^C B$ of either sign gives $|z|\le C n^C B$ inside. Here comparison on the infinite $t$ cylinder follows by testing the positive part of $\pm z-C n^C B$ against the inequality in divergence form. The zero face and outer-circle values give $\|f_+\|_2\le C R_n\|\nabla f_+\|_2$ by the angular Dirichlet inequality, so the $O(n)$ drift and $O(n^2)$ zeroth-order terms are absorbed. For a direct justification on the infinite cylinder, first multiply the positive-part test by a squared cutoff in $t$ supported on $|t|<2J$ and one on $|t|\le J$, with derivative $O(1/J)$. The remaining terms are bounded by $C_n\int_{J\le|t|\le2J}|z|^2$ since $0\le f_+\le |z|$, which tends to zero. This also justifies the use of the nonintegrable-in-$t$ barrier. Taking inward derivatives at regular face points gives (W11) by $B=O(\varrho^3\operatorname{dist}(\cdot,\text{face}))$ there. The same bound holds for the actual conormal since the boundary gradient is normal.

Pairing $Z$ with the data $f$ now costs $C n^C M_n$ on the nonzero face by (W11), and there is zero trace on the diagonal. The commutator and source terms on $T\le t\le T+2$ cost at most $A_n$ after enlarging the constant. On the rest the pairing against $e^{\tau t}\chi F$ is bounded using (W8)–(W9) and (W11) by $C_M n^C e^{-(M+2)T} N_n$, as small as needed. Green's identity is valid by the Dirichlet $H^2$ bounds and the smooth primal field, first cutting at large $t$ and then using flatness. Taking the supremum over those tests yields (W10), by approximation of the weighted sign on compact interior subsets.

## 5. Moment, cone decay and the remaining exact identity

Use the free adjoint test
$$
           \Phi_n=e^{nt} S_n(k e^{-t}) J_n .
$$
The radial series $S_n$ in §3 of **signed.md** satisfies the same equation and uniform $1+O_k(e^{-2t})$ estimates for these even $n$ too: each of the factors $2n-1-2j$ is a nonzero odd integer. The test vanishes on both faces. The inward conormal on $X=0$ has fixed sign and is at least $c e^{nt}Y^3$ by (W6) and the positive normal-normal principal entry. In the interior the equation for this test misses only the adjoint perturbation. By (W6)–(W7) its error is bounded by
$$
            C_M n^C e^{nt} e^{-Mt}\varrho^3
$$
for every fixed $M$: second angular derivatives can cost $\varrho^2$ but their principal perturbation has the extra $\varrho$; a differentiated coefficient times a first derivative already has the required third power. The lower terms satisfy the same estimate. Consequently Green's identity for $\chi v$ and $\Phi_n$ gives
$$
                    M_n\le C A_n+O_J(n^{-J})N_n                 \tag{W12}
$$
for every fixed $J$. In detail the volume error integrated against $\chi v$ is bounded by $C_M n^C e^{-(M-3/2)T}N_n$. The term with $\chi F$ uses (W8)–(W9) as in the inverse estimate, now with the factor $e^{nt}$ instead of $e^{\tau t}$, losing only $1/2$ in the exponent. The finite cutoff slabs are covered by the constant in $A_n$. There is no boundary term with the unknown normal derivative of the solution because the test vanishes there. Since $g\ge0$, the lower bound for the conormal justifies using $M_n$ on the left. Taking $J$ larger than the fixed power in (W10) yields
$$
                           M_n+N_n\le C^n n^{n/4}.                \tag{W13}
$$

On a fixed cone of directions strictly inside the physical tangent wedge, the angular weight $\varrho^3$ is bounded below. Use the interior mean value estimate for the actual untransformed Helmholtz solution in a ball of radius $c r$ around a point at distance $r$. This estimate follows also by harmonic lifting in one additional variable. The point and ball have comparable radial scales after flattening. In that region (W13) bounds the solution by $C^n r^{\tau-1} n^{n/4}$ whenever $-\log r\ge T+C$. Choose the largest multiple of four below $\varepsilon r^{-4}$, for sufficiently small fixed $\varepsilon$. This yields
$$
                        |Z_{\rm ph}|\le C\exp(-c/r^4).
$$
The diagonal was only used to take one sign of the antisymmetric field; the true comparison domain in (W2) extends across the diagonal. Thus the cone can be chosen inside the half-wedge and arbitrarily near its diagonal so that every direction in it makes an angle strictly greater than $\pi/8$ with both actual limiting faces. The Green representation in a small box of the **full** comparison quadrant gives a holomorphic continuation along each such ray in a sector of half-angle $\psi>\pi/8$ with at most polynomial growth at the vertex, by the distance-factor argument of §4 of **signed.md**. Uniform shrinking of the box is possible by the tangent planes, and the remaining box faces are separated. The two physical graphs form a Lipschitz corner, and the compared solution is smooth on its closed side, so Green's formula applies by truncation, with bounded wall data.

Choose $\pi/(2\psi)<\alpha<4$ and compose along the ray with $(D_0+z^{1/\alpha})^{-1}$ on the right half-plane, dividing by a sufficiently large power of $1+z$. The resulting bounded holomorphic function decays as $\exp(-c R^{4/\alpha})$ along large positive $R$. The slit harmonic-measure estimate of **signed.md**, §4, is impossible for any nonzero such function, since $4/\alpha>1$. Thus $Z_{\rm ph}$ vanishes on an open cone and then throughout the local connected comparison wedge by analytic continuation.

In particular $g=0$. At the crease (W4) gives $c_0=0$, hence $a_0=\gamma=0$. Now for every small $u>0$ the point belongs to the open face $y>0$, and $K(u,s)=H(u,s)$. The exact formula (W3) yields $H(u,s)+H(-u,s)=0$ identically. This is ruled out in the original physical setting by (A1) of **edge-plane-ratio.md** with $c=-1$. The proof therefore requires no inference of exterior agreement for a possibly bounded comparison component, and it gives the claimed mandatory sign reversal of the sum.
