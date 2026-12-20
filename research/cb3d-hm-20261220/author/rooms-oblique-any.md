# Reciprocal tests through every fixed finite order at a circular parabolic rim

HM author proof for the mixed experiment in focus-jets.md. This generalizes rooms-oblique-two.md. It allows signed azimuthal frequencies of every size, including zero, arbitrarily many **fixed** corner rows, resonant logarithms, and the local inverse and angular twist of (F16)–(F17). The central field and all reciprocal solutions use the actual mixed apparatus, including any fixed cloud and connecting walls. Only the indicated local inverse bounds enter the estimates. No assertion of a bound uniform in the number of corner rows is intended.

## 1. Setup and conclusion

Use $\rho=|(y,z)|$, $x$ the vertical variable and $\ell=\arg(z+iy)$. In a fixed local collar of the unit circle the reference wall is $x_0=(\rho^2-1)/2$ on the inner side, Dirichlet. The outer plane $x_0=0$ has Neumann data. The mixed domain lies below these faces. The physical height in the chart is obtained from $x_0$ by a vertical translation $x=x_0+e(\rho,\ell)$ with $e$ flat at $\rho=1$ and extended by zero outside the disk. We use fixed finite smoothness and finite jet orders specified below. A local angular twist is allowed. It is a constant translation throughout the chart of all active supports and the singular cutoff, with its transition outside as in (F17). Interpret $e$ in the shifted coordinates. Take smaller open collars with fixed margins for all local estimates and cutoffs. The coefficients in complex parameters are holomorphic pullbacks on the fixed real domain, including the bilinear metric coefficients. Take $e$ small in the required fixed norms. Away from this patch the actual geometry need not be axisymmetric.

Assume the mixed outgoing inverse on compact energy-dual loads in the chart controls the energy on the chart, including its uniform continuation for the small complex changes, as in (F16). For real parameters it solves the physical mixed problem with homogeneous Dirichlet conditions on all actual walls and Neumann on the exterior plane. Use the true three-dimensional outgoing condition at the even free end. The symmetry needed in the Green pairing is bilinear symmetry of the equation and boundary conditions. For a real shape derivative the incident field is fixed and the derivative outgoing. In particular the large remote part of the body is not rotated, differentiated or replaced by an incident correction in these assertions.

Use the chart
$$
 \rho+i x_0=1+z_*+z_*^2/4,\quad z_*=t e^{-i\theta},\quad
 H^2=|1+z_*/2|^2,\quad
      0<\theta<\alpha=3\pi/4 .
$$
On the graph $\theta=\alpha$, $t=\sqrt2(1-\rho)$, and the Neumann ray is $\theta=0$. Write
$$
       \nu_j=(2j+1)2/3,\qquad
       \phi_j=\sqrt{2/\alpha}\cos(\nu_j\theta),\qquad
       \lambda=\nu_0 .
$$
The conjugate of a pulled-back field $Y$ in the sense of the cylindrical weight is denoted $\widehat Y=\sqrt\rho\,Y$. This hat does not denote complex conjugation. In the reference chart the equation for $\widehat Y$ is
$$
       (\Delta_{\rm tr}+B+A\partial_\ell^2)\widehat Y=0,\qquad
       A=H^2/\rho^2,\qquad B=k^2H^2+A/4.                          \tag{AC1}
$$
Here $\Delta_{\rm tr}$ is the flat transverse Laplacian in $z_*$. This follows by removing the cylindrical first derivative and using conformality. The weight preserves mixed conditions since its normal derivative on the plane is zero. The reference outward normal pressure on zero trace is $A_*(t)t^{-1}\partial_\theta\widehat Y$, $A_*=(H\sqrt\rho)^{-1}$, as in (W1)–(W3). On the true graph multiply by $J_f/J_*$ with $J_f^2=1+\nabla f\cdot\nabla f$ and $J_*=J_{f_*}$. In particular $A_*(0)=1$. Write $A_r,B_r$ for the homogeneous Taylor polynomials of $A,B$ in the transverse real variables of degree $r$, with negative indices zero, and $A_r^\circ,B_r^\circ$ for their values at $z_*=e^{-i\theta}$. Thus $A_0=1$.

Fix $N\ge1$, $0\le j<N$, write $\nu=\nu_j$, and let $n\in\mathbb Z$ be the signed test frequency. The actual outgoing singular test $Z_{j,n}$ with angular carrier $e^{in\ell}$ is prescribed by the scaled construction below. Its first term after conjugation is $e^{in\ell}t^{-\nu}\phi_j$. Write $Q_{j,n}$ for its normal pressure on the open graph. Fix integers $K\ge1$, $d\ge0$. On the active wall we will prove
$$
 \begin{split}
  &(1+|n|)^{\lambda-\nu} M^{-1-\lambda}
            e^{-in\ell}Q_{j,n}(s/M,\ell)
        = Q^{\rm mod}_{j,n,M}(s)+O_{C^d_{s,\ell}}(M^{-K}),
             \quad 1\le s\le2,\quad M/2\le |n|\le3M/2,\\
  &Q^{\rm mod}_{j,n,M}(s)=\kappa_j\,K_\nu(s)/s+
                           O_{C^d_s}((1+||n|-M|)/M),\\
  &\kappa_j=2^{1-\nu}\phi'_j(\alpha)/\Gamma(\nu)\ne0.             \tag{AC2}
 \end{split}
$$
Here $M$ is a large scale and $K_\nu$ denotes the modified Bessel function. The model is **real**, independent of the remote geometry and the current perturbations, and given by a finite sum in (AC13) below. On $0<t<t_*$ in the active region the all-frequency estimate for fixed $a_0>0$, $M\ge1$ is
$$
      \|e^{-in\ell} Q_{j,n}\|_{H^d_\ell L^2(a_0/M<t<t_*)}
                    \le C_{a_0}(1+M^{\nu+1/2}).                  \tag{AC3}
$$
The exponents of the rough bound do not increase with $d$. All estimates hold for complex parameters, with derivatives and Lipschitz estimates on smaller balls. The Green pairing with the free coefficients at positive powers $\nu_h$, $h<N$, gives a real frequency-wise triangular matrix, with row $j$ using only $h\le j$ and diagonal one after division by $2\nu_j$. After conjugation by the weights in (AC2) this matrix and its inverse are uniformly bounded over all frequencies.

## 2. Strip recursion for ordinary solutions

Let $\tau=\log t$. For a real $q$ and a polynomial in $\tau$ with smooth angular coefficients, solve
$$
        [(\partial_\tau+q)^2+\partial_\theta^2]P=R
$$
with the same mixed angular endpoints. On the complement of the angular kernel of $q^2+\partial_\theta^2$, solve in descending polynomial degree by its bounded inverse. On the kernel, present only when $|q|=\nu_i$, solve by $\partial_\tau^2+2q\partial_\tau$ with polynomial right side, setting the constant in that line to zero. This is possible since $q\ne0$ at resonance. At $q=0$ the angular operator is invertible. We always use this convention for particular polynomials, denoting the solution map by $\mathfrak S_q$.

In azimuthal frequency $n$, the expansion from a positive free coefficient of index $h$ has leading angular function $\phi_h$ and subsequent polynomials
$$
 \begin{split}
       P^+_{h,0}&=\phi_h,\\
       P^+_{h,r}
       &=\mathfrak S_{\nu_h+r}
          \left(\sum_{b=0}^{r-2}
                (n^2 A_b^\circ-B_b^\circ)P^+_{h,r-2-b}\right)
                                                \qquad(r\ge1).
 \end{split}                                                       \tag{AC4}
$$
The power multiplying this polynomial is $t^{\nu_h+r}$. Empty sums vanish. The polynomials are real and even in $n$ of degree at most $r$. A term of degree exactly $r$ requires $r$ even and all steps to use $n^2 A_0^\circ=n^2$. It is therefore a constant multiple of $\phi_h$ without logarithms, since none of the shifted exponents on that same angular line is resonant. In physical azimuth use $-\partial_\ell^2$ in place of $n^2$ on the free function $C_h(\ell)$.

For clarity the expansion of a homogeneous energy solution holds through any fixed nonexceptional weight $\beta>\nu_{N-1}$ with a $t^\beta H^2(d\tau\,d\theta)$ remainder, also with any prescribed fixed number of azimuthal derivatives in $L^2(d\ell)$. Choose $\beta$ outside all $\nu_h+r$ with nonnegative integer $r$. To verify this, the localized tangential energy estimates and the single-face dyadic estimate of rooms-oblique-two.md §2 first give the unweighted strip $H^2$ estimates. In detail, differences in $\ell$ preserve both face conditions in the weak formulation. Testing by the localized difference bounds the new energy by previous energy and the coefficient bounds. On annuli $t\asymp r_*$, scaling balls of radius $c r_*$ and using the equation for the normal second derivative on single-face balls controls $r_*D^2$ of these solutions by the local energy and $r_*$ times their volume loads. Summation and the angular Poincaré inequality for the Dirichlet endpoint give the strip estimate. The graph errors in the physical operator on the collar are
$$
       -2\nabla e\cdot\nabla_u\partial_{x_0}
       +(\nabla e\cdot\nabla e)\partial_{x_0}^2
                                  -(\Delta e)\partial_{x_0}.
$$
They vanish to any fixed required finite order given the corresponding jets. After multiplication by $t^2$ and change to strip variables, they can be put in $t^\beta L^2$ with the needed azimuthal derivatives using the initial estimates.

Cut off in $t$. Raise strip weights from zero to $\beta$ by a finite sequence of steps less than two avoiding the exceptional powers. At each step subtract the particular terms (AC4) needed below the new weight. Indeed the strip potential has a factor $t^2$, so previous remainders produce loads above the new weight. The remaining strip equation with load in $t^b L^2$ at new weight $b$ can be inverted by Fourier transform in $\tau$ and the mixed angular expansion with denominators $(b+i\xi)^2-\nu_i^2$ bounded below in modulus by $c_b(1+\xi^2+\nu_i^2)$. The difference from the cutoff solution is homogeneous. Energy excludes negative exponents at $-\infty$, the new weight excludes positive exponents above $b$ at $+\infty$, and the old remainder bound excludes already extracted exponents. This recovers the free terms with bounds by comparison on a finite strip. The same argument with $\ell$ derivatives commutes with the strip inversions. Allow two extra azimuthal derivatives per weight step and per potential factor in a retained term. This proves the expansion and that its coefficients are bounded by local energy for fixed orders. The proof uses finitely many local coefficient bounds, and it applies to the complex pullbacks without separating the actual global geometry into modes.

## 3. Real scaled profiles with all required negative powers

On the flat infinite mixed wedge in $v,\theta$ let
$$
  \begin{split}
      L&=-\Delta_{\rm wedge}+1,\qquad D_r=A_r-B_{r-2},\\
      z_0&=2^{1-\nu}K_\nu(v)\phi_j/\Gamma(\nu),\\
      L z_l&=-\sum_{r=1}^l D_r(v e^{-i\theta}) z_{l-r}
                                              \qquad(l\ge1).
  \end{split}                                                       \tag{AC5}
$$
The $z_l$ are independent of $n$ and of all geometric perturbations. We impose exponential decay at infinity and prescribe the expansion at zero by the following rule. Set $Q=\lfloor\nu\rfloor$, $\sigma=\log v$. Keep all powers $v^{-\nu+q}$ with $0\le q\le Q$, including the zeroth power when present. Define polynomials $P^-_{l,q}(\sigma,\theta)$ by
$$
 \begin{split}
 P^-_{0,0}&=\phi_j,\\
 P^-_{l,q}
 &=\mathfrak S_{q-\nu}
       \left(P^-_{l,q-2}
             +\sum_{r=1}^l
                 [ A_r^\circ P^-_{l-r,q-r-2}
                       - B_{r-2}^\circ P^-_{l-r,q-r}]\right)
                       \qquad ((l,q)\ne(0,0)).
 \end{split}                                                        \tag{AC6}
$$
Use $\sigma$ for the log variable in $\mathfrak S$, with all out-of-range terms zero. The recursion follows from multiplying (AC5) by $v^2$ and putting the strip Laplacian alone on the left. In particular $P^-_{l,q}=0$ unless $l\le q$ and $q-l$ is even. For $l=0$ these polynomials are constant multiples of $\phi_j$ with no logs, since the resonance $q=2\nu$ of that same angular line is beyond the retained powers. Negative resonances on other lines for $l>0$ are handled by $\mathfrak S$.

For each $l$ we claim
$$
   z_l(v,\theta)=
      \sum_{q=0}^Q v^{-\nu+q}P^-_{l,q}(\log v,\theta)
                     +O(v^{1/4})\quad (v\downarrow0),                \tag{AC7}
$$
where the error bound holds with any fixed number of scaled derivatives $v\partial_v,\partial_\theta$. For $l=0$ the real decaying solution is obtained from
$$
      \frac{2^{1-\nu}}{\Gamma(\nu)}K_\nu(v)
       = \frac{v^{-\nu}}{\Gamma(\nu)}
            \int_0^\infty s^{\nu-1}e^{-s-v^2/(4s)}\,ds .
$$
It solves the Bessel equation by differentiation and integration by parts. Expand the last exponential through order $b=\lfloor\nu/2\rfloor$ in $v^2/(4s)$. The coefficients are
$$
        \frac{(-1)^a\Gamma(\nu-a)}
                     {4^a a!\Gamma(\nu)}\qquad(0\le a\le b)
$$
at $v^{-\nu+2a}$, exactly (AC6). For the remainder take any $\eta$ with
$$
          (\nu+1/4)/2<b+\eta<\min(b+1,\nu).
$$
Such a number exists for the listed exponents. The Taylor error at $u=v^2/(4s)$, after any fixed number of $u\partial_u$ derivatives, is bounded by $C u^{b+\eta}$ on $u\ge0$, by Taylor at zero and polynomial bounds at infinity. Integration gives the desired scaled remainder. This covers integer $\nu$ without discarding possible logarithms at higher positive powers. The integral also gives exponential decrease with derivatives at infinity.

For $l\ge1$, subtract the displayed finite sum in (AC7) with a smooth radial cutoff equal to one near zero. By (AC6), in the equation for the remainder its load after multiplication by $v^2$ is bounded near zero by $C v^{1/3}(1+|\log v|)^c$ with fixed scaled derivatives. Indeed the first unretained integer step has exponent $Q+1-\nu\ge1/3$. Terms involving earlier remainders in (AC5) gain $v^2$ times a polynomial regular at zero. The load before multiplication belongs to the wedge energy dual by $v$ times this load in $L^2(v\,dv\,d\theta)$ and the angular Poincaré inequality. Use the coercive energy inverse of $L$ for the remainder. After cutoff the strip Laplacian of the remainder has load of weight $1/4$, also including its own mass term times $v^2$. The strip calculation of §2 now gives the remainder in $v^{1/4}H^2$ without free terms, since $1/4<\nu_0$. Embedding and the scaled single-face derivative estimates give (AC7) with derivatives. These estimates also justify the induction for the loads. At infinity the energy solutions are exponentially decreasing. Test outside a fixed annulus with the localized solution times $e^{2c\min(v,S)}$. Completing the square costs only $c^2$ times the weighted mass. Use $c>0$ small and decrease it at each of finitely many orders to absorb polynomial factors. Interior and single-face estimates on unit balls give exponential bounds for every fixed derivative. Existence and uniqueness of each $z_l$ with this singular convention follow, since the difference of two such solutions would be an energy null solution of $L$.

## 4. Normalization in physical coordinates and the exact Green map

For $m=|n|\ge1$, define the physical singular part in hatted coordinates by
$$
 \begin{split}
   \widehat S^-_{j,n}
      &=e^{in\ell}\sum_{q=0}^Q t^{-\nu+q}
                                     U^-_{q,n}(\log t,\theta),\\
   U^-_{q,n}(\tau,\theta)
      &=\sum_{l=0}^q m^{q-l}P^-_{l,q}(\tau+\log m,\theta).
 \end{split}                                                       \tag{AC8}
$$
These are the nonpositive powers of the scaled profiles after multiplication by $m^\nu$ and summation with factors $m^{-l}$. This prescription does not mix in any more singular free coefficient. It agrees with the local physical equation at every retained order. In fact in (AC6) the term without a sum rescales to $m^2 U^-_{q-2,n}$. The $A_r$ terms supply the other $m^2 A_r^\circ$ potential terms, and the $B_{r-2}$ terms supply $-B_{r-2}^\circ$ at their actual degrees. Thus
$$
 [(\partial_\tau+q-\nu)^2+\partial_\theta^2]U^-_{q,n}
       =\sum_{b=0}^{q-2}(n^2 A_b^\circ-B_b^\circ)U^-_{q-2-b,n}.
$$
There may be free components on less singular angular lines induced by changing the scale inside the logarithms. Keep them. For $n=0$ use this last recursion with $U^-_{0,0}=\phi_j$ and $\mathfrak S_{q-\nu}$ for $1\le q\le Q$, without logs of a frequency.

Cut off $\rho^{-1/2}\widehat S^-_{j,n}$ in the local chart. Its residual off the rim multiplied by $t$ belongs to volume $L^2$ for each fixed $n$. The strip residual starts at positive exponent $Q+1-\nu$ up to logs, and the graph errors have arbitrarily high fixed vanishing order as needed. Consequently the residual defines a bounded energy-dual load on graph-zero tests, without applying a distributional Laplacian through a nonintegrable negative power. Correct using the true outgoing inverse. This defines $Z_{j,n}$ uniquely modulo the prescribed singular part, since the difference of two constructions is energy and solves the homogeneous weak equation even through the rim. For the latter point cut bounded tests off logarithmically at distances $\epsilon^2,\epsilon$ with squared gradient cost $O(1/|\log\epsilon|)$, then use value truncation for general tests. The same construction and the angular derivative estimates work uniformly for any finite list of low $n$, with constants allowed to depend on that list.

Let $C_h$ be the free coefficients in the convention (AC4), and $q_U$ the outward pressure of the ordinary mixed total. For a height velocity $h_*$ compactly supported off the rim in the active chart,
$$
        [T_n (D_f C[h_*])_n]_j
           =\frac1{2\nu_j}\int h_* q_U Q_{j,-n}\,
                                               \frac{du}{2\pi}.    \tag{AC9}
$$
The subscript on the left denotes Fourier coefficient with $e^{-in\ell}d\ell/(2\pi)$. The matrix is determined by the following local rule. For entry $(j,h)$ use the formal positive series from (AC4) at signed order $n$ and the negative series from (AC8) at order $-n$, suppressing their opposite carriers. Denote them by $P$ and $S$. Then
$$
       (T_n)_{jh}=\frac{1}{2\nu_j}
           [t^0(\log t)^0]\int_0^\alpha
                         (S\,t\partial_tP-P\,t\partial_t S)\,d\theta .
                                                                    \tag{AC10}
$$
Only coefficients of $P$ through weight $\nu_j$ are needed.

Indeed the Eulerian derivative $Y$ is outgoing with trace $-h_* q_U/J_f$ on the support and all other conditions homogeneous. This follows by differentiating the ordinary weak pullback supported away from the rim and subtracting transport there, as for (W9) of rooms-oblique-two.md. Its corner coefficients are the differentiated ones since the chart is fixed near the rim for this velocity. In Green's identity for $Y\partial_{\rm out}Z-Z\partial_{\rm out}Y$ the end term vanishes by the bilinear outgoing identity and all remote walls have homogeneous data. The graph term is $-\int h_* q_U Q_{j,-n}\,du$. The inner surface at $t=\epsilon$ has decreasing radius as outward direction. In the reference chart its term is exactly
$$
      \int(\widehat Z\,t\partial_t\widehat Y
                  -\widehat Y\,t\partial_t\widehat Z)\,d\theta\,d\ell .
$$
The conformal factors cancel, and the two weights remove $\rho$ from the area pairing with their derivatives canceling. The metric changes cost an arbitrarily high prescribed power of $t$ multiplying products of the fields and first scaled derivatives. Use a normalized average in $dt/t$ on $\epsilon<t<2\epsilon$. The energy correction of the singular test and its strip first derivatives have bounded $L^2$ norm there by the angular Dirichlet endpoint, as does $t\partial_\ell$ of the correction. The primal terms vanish with positive powers. The ordinary remainder at weight $\beta>\nu_j$ has strip norm $O(\epsilon^\beta)$ with first derivatives against at worst $\epsilon^{-\nu_j}$ times log powers. These estimates show that the remainder terms and sufficiently flat metric changes vanish in the average. In the finite expansion the angular integral in $\ell$ selects exactly order $n$. The averaged Green flux has a finite limit, so every negative-power polynomial and every term of positive log degree at power zero must cancel in the sum. Indeed averaging $t^a P(\log t)$ preserves the degree of the polynomial and multiplies its top coefficient by a positive number, for every real $a$. The surviving limit is exactly the constant in (AC10). This proves (AC9) for real parameters and hence for its holomorphic pullback.

There is no interaction from $h>j$. The equal-order entry is one by the leading powers and unit angular norm. For $h<j$ an entry requires $\Delta=\nu_j-\nu_h$ to be an integer, necessarily a positive multiple of four. Its factors have indices $q+r=\Delta$ from negative and positive powers. By (AC4),(AC6),(AC8), for $m\ge1$ the entry is a polynomial in $m^2$ and $\log m$ of degree at most $\Delta$ in $m$. A term of degree exactly $\Delta$ must use $l=0$ in (AC8) and the top term in (AC4). Both are log-free and on the original angular lines $\phi_j,\phi_h$. Their pairing is zero. Thus the actual degree in $m$ is at most $\Delta-2$. The matrix is real and the same for either sign of $n$. Let $D_n$ be the diagonal matrix with entries $(1+|n|)^{\lambda-\nu_j}$. For some finite $b$ depending only on the rows,
$$
 \begin{split}
       D_nT_nD_n^{-1}&=I+O((1+m)^{-2}\log^b(2+m)),\\
       D_nT_n^{-1}D_n^{-1}&=I+O((1+m)^{-2}\log^b(2+m)).
 \end{split}                                                       \tag{AC11}
$$
The second assertion follows by finite triangular elimination and the zero mode is harmless. This gives the exact normalized row change, including any lower free powers in the scaled convention. One should use (AC9) for the transformed outputs if one wants unmodified Bessel profiles through arbitrary orders.

## 5. The complete local model and its error

Fix the target precision $K$ and derivative order $d$ of (AC2)–(AC3). For all rows together let $L_0$ be an integer greater than $2\nu_{N-1}+K+2d+12$. Use a cutoff $\chi$ supported in the local translation chart and equal to one in a smaller collar. For $m=|n|\ge1$ put
$$
    S_{j,n}=\chi(t)\rho^{-1/2} e^{in\ell}m^\nu
                                 \sum_{l=0}^{L_0}m^{-l}z_l(mt,\theta).
                                                                    \tag{AC12}
$$
By (AC7)–(AC8) this has exactly the prescribed singularity modulo energy. For (AC2) the real reference profile is
$$
 \boxed{\displaystyle
    Q^{\rm mod}_{j,n,M}(s)=
        \frac{(1+m)^{\lambda-\nu}m^{1+\nu}}{M^{1+\lambda}}
        A_*(s/M)\sum_{l=0}^{L_0}m^{-l} g_l(ms/M),
             \qquad g_l(v)=v^{-1}\partial_\theta z_l(v,\alpha).
 }                                                                  \tag{AC13}
$$
The cutoff is one here for large $M$. The model is real since the recursion is real. In particular $g_0=\kappa_j K_\nu(v)/v$. Smoothness on compact positive intervals and $A_*(0)=1$ give the second assertion of (AC2), with the stated derivatives. Taylor expansion of (AC13) in $M^{-1}$ and $m/M-1$ is available through any chosen fixed order by taking $L_0$ sufficiently large.

We give explicit latitude for the regularity choices. For (AC2)–(AC3) take graph jets zero through order $P-1$ with $P>L_0+4$ and $C^{P+2d+12}$ bounds. For the strip expansions used in (AC4), enlarge $P$ to exceed $\beta+6$ if necessary and enlarge the number of controlled derivatives as in §2. For instance with $J$ shifts, one may start the initial energy estimates with $d+4J+4\lceil\beta\rceil+20$ angular derivatives and bound the graph through $P+d+4J+4\lceil\beta\rceil+30$ in addition to the first requirement. These are fixed finite choices. The graph jets hold pointwise along the whole rim; the indicated tangential derivatives of those identities also vanish.

Let $R_{j,n}$ be the classical local Helmholtz residual of (AC12) away from the edge, extended by zero outside the model chart. Then
$$
          \|\partial_\ell^b R_{j,n}\|_{L^2(\text{volume})}
                       \le C m^{\nu-L_0+b}
                          \qquad(0\le b\le d).                    \tag{AC14}
$$
For the reference equation the scaled potential is $A(z_*)-m^{-2}B(z_*)$, $z_*=(v/m)e^{-i\theta}$. Its Taylor expansion through $L_0$ is $1+\sum_{r=1}^{L_0}m^{-r} D_r(v e^{-i\theta})$, with remainder at most $C m^{-L_0-1}(v^{L_0+1}+v^{L_0-1})$. The scaled operator is $-\Delta_{\rm wedge}$ plus this potential. The equations (AC5) cancel terms through $L_0$. For remaining products $D_r z_l$ with $r+l>L_0$ the scaled area norm is finite. When $l>Q$ the profile is already in energy at zero. For $l\le Q$ the polynomial vanishes at least to order $L_0-Q-1>\nu$, which absorbs every singularity of (AC7). The Taylor remainder also absorbs them. At infinity use exponential decay for the fixed finite list. Thus the scaled reference residual is $O(m^{-L_0-1})$ in scaled area norm. Restoring $m^{\nu+2}$ and the norm volume factor $m^{-1}$ gives (AC14) at $b=0$. Derivatives of the cutoff cost only exponentially small terms in this estimate. This argument never estimates the unsubtracted singular test in volume $L^2$.

For the geometry error use the formula in §2. Its bound is a constant times
$$
                   t^{P-1}|D^2 S_{j,n}|+t^{P-2}|D S_{j,n}|.
$$
The same coefficient powers hold after the indicated angular derivatives. For $v\le1$, every physical derivative of fixed order $h$ on the model is bounded by $C m^{\nu+h} v^{-\nu-h}$ by (AC7). Logarithms there are multiplied by strictly higher powers than $v^{-\nu}$. For $v\ge1$ use $C m^{\nu+h}e^{-c v}$. The scaled worst factor at zero is therefore $v^{P-3-\nu}$, square integrable in scaled area by our choice of $P$. The volume norm costs $O(m^{\nu+2-P})$. Each additional angular derivative can cost at most one power of $m$, proving (AC14) for the full residual. Smooth bounded factors relating classical and weak volume loads do not change the estimates.

On a graph band where $v=mt$ belongs to a fixed compact positive interval, every derivative through order $d+3$ of this residual **in coordinates scaled by $m$** is $O(m^{\nu+1-L_0})$. This follows by the differentiated Taylor expansions on fixed scaled annuli and $m^{-h}|D^h e|\le C m^{-P}$ there for $h\le P$. All balls can be chosen so their doubles still have $v$ bounded above and away from zero and meet at most one boundary face.

Solve for $Y_{j,n}=Z_{j,n}-S_{j,n}$ by the outgoing inverse on the opposite load. Its local energy is $O(m^{\nu-L_0})$ by (AC14). This is the correct correction by (AC8) and energy uniqueness. On an $m^{-1}$-scale graph band as above, its rescaled $H^1$ norm in a unit ball is at most $C m^{1/2} m^{\nu-L_0}$ by local $H^1\hookrightarrow L^6$ before scaling. The rescaled load, now including $m^{-2}$ from the equation, is $O(m^{\nu-1-L_0})$ with its available derivatives. On a smaller ball the $H^{d+3}$ norm is bounded by $C m^{\nu+1/2-L_0}$ by the smooth homogeneous Dirichlet estimate. To see the uniformity, flatten the fixed face. In rescaled coordinates the coefficients and needed derivatives have uniform bounds and the real part of the principal form remains positive for the complex parameters. Tangential differences with a cutoff first give the second derivative estimate, recovering the normal second derivative from the equation. Induction on tangential differences and then on the number of normal derivatives gives the estimate through the stated order. The same estimate applies to the fixed finite low modes on compact patches away from the rim. By embedding, returning to normal pressure gives
$$
    m^{-1-\nu}\partial_{\rm out}Y_{j,n}
            =O(m^{1/2-L_0})
$$
in scaled derivatives through order $d$. Ordinary angular derivatives and removal of the carrier cost at most $C m^d$ altogether. Dropping $J_f/J_*$ from the demodulated model costs $O(m^{1-P})$ in this normalization with the indicated angular and scaled radial derivatives. Indeed the graph variation is flat to order $P$, and tangential derivatives leave the vanishing powers of its coefficients intact. The fixed chart pressure of (AC12) is thus (AC13) with the error in (AC2), using $m\asymp M$. This proves both parts of (AC2).

## 6. Control away from the diagonal

The demodulated model pressure on $0<t<t_*$ is bounded by $Ct^{-1-\nu}$ with its $d$ angular derivatives. Indeed for $mt\le1$ every profile has $|g_l(mt)|\le C(mt)^{-1-\nu}$ by (AC7), including possible log terms above the leading power. For $mt\ge1$ the exponential bounds are stronger. After removal of $e^{in\ell}$ the angular derivatives in the model meet only smooth coefficients. All constants apply also to the cutoff. Integration in $dt$ on $t>a_0/M$ gives the contribution $C_{a_0}M^{\nu+1/2}$ in (AC3).

For the correction the localized angular derivative estimates of §2 with (AC14) give
$$
     \|\partial_\ell^bY_{j,n}\|_{H^1(\text{inner chart})}
                      \le C m^{\nu-L_0+b}\qquad (b\le d).
$$
The differentiated loads are $L^2$ by (AC14), and derivatives of the coefficient matrix multiply previous energy derivatives in the weak estimates. Use cutoffs in successively smaller charts, all containing the active region with fixed margins. No derivative with respect to a global rotation of the apparatus is taken.

On $t\asymp r_*$ use balls of radius comparable to $r_*$ meeting the Dirichlet face alone. Scaled $H^2$ and the first-derivative trace bound give
$$
   \|\partial_\ell^b\partial_{\rm out}Y_{j,n}\|_{L^2(\text{wall annulus})}
                 \le C r_*^{-1/2}m^{\nu-L_0+b}\qquad(b\le d).
$$
Indeed the costs in the trace after scaling are $C r_*^{-1/2}$ times the sum of the first derivative norm, $r_*^{-1}$ times the volume norm and $r_*$ times the load norm on the enlarged volume annulus. Dirichlet Poincaré controls the middle term on face balls. The operator commutators require at most $r_*D^2$ of earlier angular derivatives, bounded on slightly larger annuli by the same scaled estimates and induction. The metric factors are smooth, and $dt\,d\ell$ is uniformly comparable to surface measure there. Bounded overlap gives the displayed bound. Demodulation costs at most the same power of $m$ by the product rule. Sum squares on dyadic annuli with $r_*\gtrsim a_0/M$, where the sum of $r_*^{-1}$ is $O_{a_0}(1+M)$. Since $\nu-L_0+d<0$, this proves (AC3) for nonzero orders. For $n=0$ use the fixed singularity from §4 and the bound $t R_{j,0}\in L^2$ with the needed angular derivatives in place of (AC14). Angular Poincaré then gives a bounded dual load for the angular energy estimates, and $r_*\|R_{j,0}\|_2$ is bounded on each annulus. The explicit finite singularity has the same $Ct^{-1-\nu}$ pressure bound. This proves (AC3) also at zero.

All coefficient estimates in the active region hold in the complex neighborhoods described above. The residuals are holomorphic in their asserted load spaces by the fixed-profile formulas. The operator inverse gives energy holomorphy of the corrections. For the stronger local norms, Cauchy integrals on smaller parameter balls satisfy the same estimates by the uniform local Hilbert estimates and weak compactness, giving holomorphy and then the corresponding estimates after Sobolev embedding. In particular differences are bounded by the stated orders times the size of the parameter difference on smaller balls. For any fixed finite set of test orders on compact patches off the rim, operator-norm comparison of the localized inverses also gives continuity of those pressures: use the cutoff of §4 and the local estimates on smooth faces, applying the difference equation in the presence of coefficient changes.

Under a real local rotation (F17) with constant shift $\eta$ near the cutoff and all active supports, the translated test normalized by $e^{in\ell}$ is the pullback of the original one multiplied by $e^{-in\eta}$ by (AC8) and uniqueness. For complex parameters solve with the same prescribed carrier in the shifted coordinates. There is no exponential cost in (AC2)–(AC3), as the estimates apply directly to those shifted problems. Holomorphic variation of the two real output components also uses the partner $\overline{Q_{j,-n}(\bar e,\bar\eta,\ldots)}$ at frequency $n$, conjugating all parameters. This is holomorphic by conjugation of Taylor coefficients and has the very same real model with carrier $e^{in\ell}$. This step changes no physical incident data.

All orders in this result are finite and fixed before choosing regularity and neighborhood bounds. The dependence of the constants and widths on these choices is not eliminated by triangularity or by angular demodulation.
