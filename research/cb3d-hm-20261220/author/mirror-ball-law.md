# The tangent-sphere pressure law at every positive radius

HM author proof. This strengthens the countable-exception version of (L1)–(L3) in the author's tangent-sphere comparison. The proof works at a fixed radius. It does not require a complex deformation of the radius, nor a uniform bound on pole order.

## 1. Statement and normalization

Take $b>0$, $D=B_b(be_x)$, $p=e^{iz}$ and wavenumber one. Write $\nu$ for the normal from $D$ to its exterior and $U_b$ for the actual sound-soft exterior total for $p$. Permit an additional outgoing field $u_f$ whose Dirichlet trace $f$ on the sphere is any distribution supported at the origin. Use the Poisson solution defined by the outgoing spherical expansion, or equivalently by transposition with the exterior Dirichlet Green kernel. Put
$$
   q=\partial_\nu(U_b+u_f),\qquad Y=\lambda p+v,
$$
where $\lambda\in\mathbb R$ and $v$ is any finite outgoing multipole at the origin. Its coefficients and the boundary distribution $f$ are independent.

**Theorem.** For **every** $b>0$,
$$
             \Im(\overline{Y}q)=0
              \quad\hbox{on }\partial D\setminus\{0\}
             \quad\Longrightarrow\quad v=0,\quad\lambda=0.       \tag{B1}
$$
When $Y=0$ the law gives no restriction on $f$.

On $\partial D$ write $t=z/b$. Let $j_l$ be the spherical Bessel function, $h_l=h_l^{(1)}$ the outgoing spherical Hankel function, and $P_l$ the Legendre polynomial with $P_l(1)=1$. Define
$$
 q_l=\frac{-i}{b^2 h_l(b)},\qquad
 Q(t)=\sum_{l\ge0}(2l+1)i^l q_l P_l(t),\qquad
 Q^\sharp(t)=\sum_{l\ge0}(2l+1)(-i)^l \bar q_l P_l(t).          \tag{B2}
$$
Here $Q=\partial_\nu U_b$ and $Q^\sharp=\bar Q$ on real arguments. Indeed the plane has no phase offset at the translated center. Its radial coefficient $j_l$ acquires the outgoing correction $-j_l(b)h_l(\cdot)/h_l(b)$. The Wronskian $j_l h_l'-j_l'h_l=i/b^2$ at $b$ gives (B2), and ensures $h_l(b)\ne0$ for real $b>0$.

We prove that for this fixed $b$ the five functions
$$
            Q(t),\quad Q^\sharp(t),\quad e^{ibt},\quad e^{-ibt},\quad 1
                                                                    \tag{B3}
$$
are linearly independent over $\mathbb C[t]$. The proof uses order shifts of the two inverse Hankel sequences in (B2).

## 2. A formal ratio at infinity

In §§2–4 the variable $z$ in rational functions is an order variable. All Bessel and Hankel functions in sequences indexed by $l$ are evaluated at the fixed $b$. Their order recurrence is
$$
 h_{l+1}=a(l)h_l-h_{l-1},\qquad a(z)=\frac{2z+1}{b},               \tag{B4}
$$
and likewise for $j_l$. The finite outgoing expression is
$$
 h_l=-i(2l-1)!!\,b^{-l-1} e^{ib}
       \sum_{n=0}^{l}\frac{(-2ib)^n}{n!}
                    \prod_{s=0}^{n-1}\frac{l-s}{2l-s}.
$$
For instance it follows by the recurrence with $h_0=-ie^{ib}/b$ and $h_1=-e^{ib}(1+i/b)/b$. The sum tends to $e^{-ib}$ by dominated convergence. In particular (B2) converges normally on compact complex $t$ sets by the Legendre recurrence. Also
$$
 r_l=\frac{h_{l-1}}{h_l}\sim\frac{b}{2l-1},\qquad
 \frac{\bar q_l}{q_l}=-\frac{h_l}{\bar h_l}
                     =1-\frac{2j_l}{\bar h_l}
                     =1+O_M(l^{-M})\qquad\text{for every }M.      \tag{B5}
$$
For the last estimate use
$$
           \frac12\int_{-1}^1 e^{\pm ibt}P_l(t)\,dt=(\pm i)^l j_l(b).
$$
Indeed testing the plane equation in spherical coordinates against $P_l$ gives the regular radial ODE. The leading term of the integral on the left, by the Rodrigues formula and $l$ integrations by parts, is $(\pm i)^l b^l/(2l+1)!!$. This fixes the displayed normalization, gives the Legendre coefficients used in (B2), and bounds $|j_l(b)|$ by $(2l+1)^{-1/2}$ by Cauchy–Schwarz.

Write $\mathbb C((z^{-1}))$ for the Laurent series field at infinity with only finitely many positive powers of $z$. There is a unique formal solution $X(z)=O(z^{-1})$ of
$$
             X(z+1)=\frac{1}{a(z)-X(z)}.                         \tag{B6}
$$
Use the iteration $\mathcal F(g)(z)=1/(a(z-1)-g(z-1))$ starting from zero. For two inputs of order $O(z^{-1})$, a difference $O(z^{-m})$ becomes $O(z^{-m-2})$. Thus the coefficients stabilize, the leading term is $b/(2z)$, and all coefficients are real. The exact recurrence is $r_l=1/(a(l-1)-r_{l-1})$ for large integer $l$. For each fixed $n$, comparing its last $n$ steps with the same iteration from zero gives
$$
              r_l-(\mathcal F^n0)(l)=O_n(l^{-1-2n}).
$$
This follows because the initial difference is $O_n(l^{-1})$ and the two denominators at each step have size comparable to $l$. Hence $r_l$ and $\bar r_l$ have the same complete asymptotic series $X$.

**Claim.** $X$ is transcendental over $\mathbb C(z)$.

Suppose it is algebraic. Put $\tau=1/z$ and $\mathsf X(\tau)=X(1/\tau)$. Choose a polynomial $P(\tau,w)$ annihilating $\mathsf X$ with $P_w(\tau,\mathsf X)\ne0$ as a formal series, by minimality in characteristic zero. Let $d$ be the order of this derivative at $\tau=0$. Take an integer $N>d$ and truncate $\mathsf X$ just before degree $N$, obtaining $A(\tau)$. Then
$$
         G(\tau,w)=\tau^{-N-d}P(\tau,A(\tau)+\tau^N w)
$$
is analytic at zero and $G(0,w)$ is affine in $w$ with nonzero slope. Indeed $P_w(\tau,A)$ has order $d$, the second and higher powers of $\tau^N$ have order greater than $N+d$, and $P(\tau,\mathsf X)=0$ forces $P(\tau,A)$ to have order at least $N+d$. The analytic implicit function theorem and uniqueness of the formal recursion now yield convergence of $\mathsf X$ near zero.

Consequently $X$ is holomorphic near infinity and satisfies (B6) there. Beginning in a sufficiently far right half-plane, define successively on leftward enlarged half-planes
$$
                  X(z)=a(z)-\frac{1}{X(z+1)} .                    \tag{B7}
$$
Each expression is meromorphic and agrees on the overlap by continuation. The resulting meromorphic function on $\mathbb C$ agrees with the original germ throughout a connected exterior region by the identity theorem. It is therefore rational, being meromorphic on the sphere. Equation (B7) says that each finite pole occurs precisely one unit to the left of a finite zero with the same multiplicity. Hence the total numbers of finite poles and finite zeros are equal, counted with multiplicity. This is impossible since $X$ has a simple zero at infinity. This proves the claim.

## 3. Distinct denominators for all shifts

Over $\mathbb C(z)$ define affine polynomials in an indeterminate $w$ by
$$
 H_{-1}(z,w)=w,\qquad H_0(z,w)=1,\qquad
 H_{r+1}(z,w)=a(z+r)H_r(z,w)-H_{r-1}(z,w),\qquad r\in\mathbb Z .
$$
The recurrence goes both ways. For each fixed integer $r$ and all sufficiently large $l$,
$$
        \frac{h_{l+r}}{h_l}=H_r(l,r_l),\qquad
        \frac{q_{l+r}}{q_l}=\frac1{H_r(l,r_l)}.                   \tag{B8}
$$
Any two of the $H_r$ are nonproportional over $\mathbb C(z)$. Consecutive coefficient vectors have determinant of modulus one by the recurrence. For $s>r$, writing $H_s$ in the basis $H_r,H_{r+1}$ gives coefficient of $H_{r+1}$ a polynomial in $z$ of degree $s-r-1$ with leading coefficient $(2/b)^{s-r-1}$. This follows by induction starting at $s=r+1$. Thus only $H_0$ is constant in $w$, and the other forms have distinct zeros in $\mathbb C(z)$. For any finite set of shifts, the $1/H_r(z,w)$ are therefore linearly independent over $\mathbb C(z)$, by clearing the denominators and evaluating at their individual zeros. Their evaluations at $w=X(z)$ remain independent because $X$ is transcendental.

In particular each denominator at $X$ has a finite first nonzero Laurent term. The complete expansions in §2 justify taking reciprocals in (B8), also for negative shifts. The expansion of $\bar q_{l+r}/q_l$ is identical to that of $q_{l+r}/q_l$ by (B5), the real coefficients of $H_r$, and the reality of the formal series $X$.

It follows that a rational-coefficient relation
$$
       \sum_r F_r(l) q_{l+r}
          +(-1)^l\sum_r G_r(l)\bar q_{l+r}=0                     \tag{B9}
$$
for all sufficiently large $l$, with finite sums, has only zero coefficients. Divide by $q_l$, then take the full Laurent expansions separately along even and odd indices. Each expansion must vanish identically since a first nonzero Laurent term cannot vanish down an unbounded sequence. Hence
$$
        \sum_r\frac{F_r(z)\pm G_r(z)}{H_r(z,X(z))}=0
$$
for both signs. The preceding independence proves the assertion. Taking both parities is essential here. The ratio correction in (B5) is smaller than every power of $1/l$ and cannot alter either Laurent series.

## 4. Eliminating the incident columns

Suppose a polynomial combination of (B3) vanishes on some nonempty open real interval. By analyticity it vanishes identically. Write $A,B$ for the polynomial multipliers of $Q,Q^\sharp$. For all sufficiently large $l$ the Legendre coefficient of the polynomial term vanishes. Divide the remaining coefficient by $i^l$. By
$$
           tP_m=\frac{m+1}{2m+1}P_{m+1}+\frac{m}{2m+1}P_{m-1}
$$
the relation has the form
$$
        \sum_r F_r(l)q_{l+r}
          +(-1)^l\sum_r G_r(l)\bar q_{l+r} + u_l=0,              \tag{B10}
$$
where $F_r,G_r$ are rational functions of $l$ and the sums are finite. Here $u_l$ is a rational-coefficient combination of fixed shifts of $j_l$ and of $(-1)^l j_l$ from the two exponential terms.

If $A\ne0$ and $\deg A=d$, the greatest shift in its group is $d$ with nonzero coefficient. Indeed the only contribution to this shift comes from $t^dP_{l+d}$ descending one order at every step. Its coefficient after normalization contains the factor
$$
        (2l+2d+1)i^d\prod_{s=1}^d\frac{l+s}{2l+2s+1},
$$
which is nonzero. The same statement with $(-i)^d$ holds for $B$.

All five shifted terms $u_{l+h}$, $0\le h\le4$, can be written over $\mathbb C(l)$ in the four sequences
$$
             j_l,\quad j_{l-1},\quad (-1)^l j_l,\quad (-1)^l j_{l-1}
$$
by (B4). Their four-component coefficient vectors have a nontrivial rational relation. Thus some rational functions $d_h(l)$, with largest nonzero index $H$, give $\sum_{h=0}^H d_h(l)u_{l+h}=0$ for all large $l$. Apply this same combination to the shifts of (B10). The result has form (B9), with the factor $(-1)^h$ absorbed in the second group. If $A\ne0$, its new largest shift $H+\deg A$ still has nonzero coefficient $d_H(l)F_{\deg A}(l+H)$. If $B\ne0$ the same applies to the second group, with an additional sign $(-1)^H$. This contradicts (B9) in either case. Therefore $A=B=0$. The two exponentials and the polynomial term are independent over polynomials by growth at $t=\pm iR$ as $R\to+\infty$. This proves (B3) for every fixed $b>0$.

## 5. Separating the two pole corrections

On each latitude $0<x<2b$ on the sphere,
$$
      s=|X|=\sqrt{2bx},\qquad
      y^2=2bx-x^2-b^2t^2 .
$$
The restrictions are
$$
      Y=\lambda e^{ibt}+A(x,t)+y\,C(x,t),\qquad
      q=Q(t)+B(x,t)+y\,D_1(x,t)
$$
with polynomials in $t$ for each fixed latitude. For the finite multipole this follows from fixed $s$ and the angular polynomial expansion. For the pressure of $u_f$, a distribution supported at a point is a finite jet. Its rotations about the $x$ axis span finitely many angular orders. The spherical exterior Dirichlet and pressure maps commute with these rotations. Thus the correction on each open latitude is a trigonometric polynomial around the axis, with smooth coefficients there by local regularity. Expressing each trigonometric mode by powers of $z\pm iy$ on the circle and reducing $y^2$ gives the form claimed. There is no finite-mode assumption on $Q$.

Subtract the two sign choices of $y$ in $\bar Y q-Y\bar q=0$ and divide by $2y$ on the open latitude. The result is
$$
 \bar C Q-C Q^\sharp +\lambda e^{-ibt}D_1-\lambda e^{ibt}\bar D_1
             +\bar C B+\bar A D_1-C\bar B-A\bar D_1=0 .
$$
Conjugation of the polynomials here acts on coefficients. By (B3), $C=0$ and $\lambda D_1=0$. In the even part of the law the product of the plane and $Q$ is independent of the latitude. Subtract the even equations at any two latitudes on their common nonempty interval of $t$ near zero. The coefficients of $Q,Q^\sharp$ are $\Delta\bar A,-\Delta A$ and those of $e^{-ibt},e^{ibt}$ are $\lambda\Delta B,-\lambda\Delta\bar B$. The rest is a polynomial. Thus $A$ is independent of latitude and so is $B$ when $\lambda\ne0$.

The trace of $v$ is now a single polynomial in $t$. Fix $0<|t|<1$, and vary $s$ over the available open interval. The even part of the finite multipole equals $e^{is}$ times a rational function of $s$ because $x=s^2/(2b)$, $z=bt$ and $y^2=s^2-s^4/(4b^2)-b^2t^2$. Such a function cannot equal a nonzero constant on an interval, by continuation and growth on an imaginary ray. The trace polynomial must vanish identically.

The finite multipole itself vanishes. To see this, expand it around the origin using axis $x$. On $X=s\omega$ the off-pole sphere intersection has $s=2b\omega_x$ for $0<\omega_x<1$. Separate each azimuthal character $j$ and divide its zero trace by $(1-\omega_x^2)^{|j|/2}e^{is}/s$. The term of degree $l$ becomes its coefficient times a nonzero constant, a polynomial of exact degree $l-|j|$ in $s/(2b)$ from the associated Legendre function, and a polynomial in $1/s$ with nonzero constant term from the outgoing Hankel function. The largest degree with nonzero coefficient gives a unique largest power in the Laurent polynomial. This contradiction for every $j$ proves $v=0$.

## 6. Boundary point data and the last real comparison

Assume $\lambda\ne0$. The preceding argument gives $\partial_\nu u_f=B(t)$ off the pole, with $B$ a polynomial. Thus the distribution
$$
                    g=\partial_\nu u_f-B(t)
$$
is supported at the same pole as $f$. The pressure map in sphere-centered harmonics has multiplier
$$
              \Lambda_l=\frac{h_l'(b)}{h_l(b)}
                         =-\frac{l+1}{b}+r_l
                         =-\frac{l+1}{b}+O(l^{-1}).
$$
The harmonic coefficients are well defined as distributions, since this multiplier has polynomial growth and the Poisson solution uses the outgoing radial factors. The polynomial $B$ has finite harmonic support.

For a fixed azimuthal character $j$ about the pole axis, the coefficients of any distribution supported at that pole have the form
$$
               c_{lj}D_j(l(l+1)),\qquad l\ge |j|,
$$
with a polynomial $D_j$ depending on the jet and the **same** nonzero factor $c_{lj}$ for every jet. Indeed in geodesic coordinates at the pole the corresponding angular harmonic is a transverse monomial of degree $|j|$ times an even radial series. Divide by its leading coefficient, including any normalization and pole sign. In angular distance $\theta$ the radial equation is
$$
 a''+\cot\theta\,a'+
             \big(l(l+1)-j^2/\sin^2\theta\big)a=0 .
$$
Putting $a=\theta^{|j|}$ times an even series gives the successive divisors $(|j|+2n)^2-j^2$ for $n\ge1$. Thus the divided coefficients are polynomials in $l(l+1)$, and the leading factor is nonzero since otherwise the harmonic would vanish. Evaluation by any fixed jet gives the asserted form, also for conjugated harmonic tests.

Apply this to $f,g$ with polynomials $D_j,R_j$. For all sufficiently large $l$,
$$
                 R_j(l(l+1))=\Lambda_l D_j(l(l+1)).
$$
If $D_j$ were nonzero the right side would have growth of exact odd degree $2\deg D_j+1$ in $l$, impossible on the left. Thus $D_j=0$ for every character and $f=0$, including all low degrees. The extra outgoing field is zero.

Finally write $U_b=p+w$. Since $w=-p$ on the sphere, the actual pressure satisfies
$$
 \Im\int_{\partial D}\bar p\,Q\,dS
  =-\Im\int_{\partial D}\bar w\,\partial_\nu w\,dS
  =-\frac{1}{16\pi^2}\int_{S^2}|F_w|^2\,d\omega<0 .
$$
The incident flux is zero by the interior Green identity. The outgoing flux follows by Green on the exterior annulus and the stated $e^{ir}/(4\pi r)$ convention. It is strictly positive for $w$ since the plane is nowhere zero on the wall and an outgoing field with zero far field vanishes. This contradicts (B1) with $v=0$ and $\lambda\ne0$, completing the proof.

This comparison uses the true spherical pressure plus the allowed pole data. Its application to a moving family still requires the corresponding limit fields, their normalization and a nontrivial limit in the compared component.
