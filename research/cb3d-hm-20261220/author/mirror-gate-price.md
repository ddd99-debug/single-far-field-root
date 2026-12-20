# An explicit improvement of the real affine price for the shrinking gate

Author extension of (G4). We use (G2), (G5), the actual polynomial exterior estimates of gate-power.md, and the pressure compactness mechanism of gate-tail.md §1. The spherical comparison needed here is the all-radii theorem in mirror-ball-law.md, including (B3). The transfer in gate-transfer.md is used with a slower shrinking scale and a growing multipole order. The growing order requires quantitative control of the **entire** pressure law.

## 1. Result

Use the family and physical conventions of gate.md, in particular the actual unit incident plane $p=e^{iz}$, the smooth real velocity $h$, and the outgoing derivative $V_h$ with full trace $-h q_A$. Assume just the global cost (G2). Put
$$
                A=\log(1/a),\qquad T=A^{14/15}.
$$
For all sufficiently small $a$ the following lower bound holds with a fixed planar patch as there and arbitrary unit measurement phase:
$$
       \min\big(\mathcal R_\eta(U+V_h),\mathcal F(U+V_h)\big)
             \ \ge\ \exp\{-\exp(\exp(3T))\}.                    \tag{K1}
$$
This applies for every fixed outer radius $b$ in the stated interval. For a fixed real algebraic $b$ in that interval, or for almost every such $b$, one can use $T=A^{7/8}$. Constants and smallness thresholds may depend on the fixed geometry and budgets. Since $\exp(3T)=o(a^{-\gamma})$ for every fixed $\gamma>0$, this is stronger than (G4) as a lower bound. It remains a weak price. There is no assertion of asymptotic optimality.

We first give a quantitative form of the spherical independence, in which $b$ may be any real number in $[1,100]$. This interval covers all the radii needed here.

## 2. A polynomial length of Legendre rows suffices

Use the notations $Q,Q^\sharp,q_l$ of (B2) and abbreviate $h_l=h_l^{(1)}(b)$, $\tilde h_l=\overline{h_l}$. For polynomials of degree at most $N$, $N\ge2$, let
$$
     f(t)=A_1(t)Q(t)+A_2(t)Q^\sharp(t)+
          A_3(t)e^{ibt}+A_4(t)e^{-ibt}+A_5(t).
$$
We will prove
$$
 \max_{1\le j\le4}\|A_j\|_{\rm coeff}
     \le \exp(C N^{14}\log N)\,\|f\|_{L^\infty[-1,1]},             \tag{K2}
$$
where $\|\cdot\|_{\rm coeff}$ denotes maximum absolute monomial coefficient. For fixed algebraic or almost every $b$, the exponent $14$ is replaced by $7$. The fifth polynomial is allowed without restriction other than degree.

Take Legendre rows $l>N$. The fifth column vanishes on them. Split $j_l=(h_l+\tilde h_l)/2$ in the plane columns. Use the enlarged six sequences
$$
 \begin{gathered}
 (2l+1)i^l q_l,\qquad (2l+1)(-i)^l\bar q_l,\\
 (2l+1)(\pm i)^l h_l,\qquad (2l+1)(\pm i)^l\tilde h_l.
 \end{gathered}                                                    \tag{K3}
$$
For each sequence include its images by multiplication by $1,t,\ldots,t^N$ in the Legendre basis. For the individually growing $h_l$ sequences this means only the finite-band operations of the three-term recurrence on coefficient sequences. No divergent Legendre function is being defined.

These $m=6(N+1)$ columns have no nonzero combination vanishing on all sufficiently large indices. Indeed write $\tilde h_l=2j_l-h_l$ in the last two groups. If the remaining two polynomial multipliers of $(2l+1)(\pm i)^l h_l$ are not both zero, let $d$ be the largest of their degrees. Divide the row by $i^l h_l l^{d+1}$. For each multiplier of degree $d$ the only nonvanishing limit comes from shift $+d$, since $h_{l+r}/h_l\sim(2l/b)^r$ for fixed integer $r$. The Legendre descent factor tends to $2^{-d}$. The leading coefficients therefore contribute nonzero constant multiples of themselves with a factor $(-1)^l$ for the second group. Neither the $j_l$ nor the inverse Hankel columns contribute to this limit. Even and odd subsequences force both leading coefficients to vanish, a contradiction. With these growing parts removed the remaining sequence is a combination of the four genuine entire functions from (B3). Eventual vanishing means this entire function is a polynomial by its Legendre series. The independence in (B3) forces all multipliers to vanish. Undoing the split in the enlarged column space proves the assertion.

We next show that the consecutive rows
$$
                       N<l\le L,\qquad L=C_1 N^5                 \tag{K4}
$$
already have full column rank, taking $C_1$ a sufficiently large integer independent of $b$. The argument works for an arbitrary fixed combination of the columns.

Factor $i^l$ from the row and multiply by the common nonzero factors
$$
        \prod_{r=-N}^{N}(2(l+r)+1)^N,\qquad
        \prod_{r=-N}^{N} h_{l+r}\tilde h_{l+r}.
$$
The first clears every Legendre descent or ascent denominator, since a path uses at most $N$ steps within these shifts. By the order recurrence (B4), each $h_{l+r}$ is a linear form in $h_l,h_{l-1}$ with polynomial coefficients of degree at most $N$ in $l$, and the same is true of the tilded pair. Put $n=2N+1$. The cleared row is
$$
                              C(l)\,v_l ,
$$
where $v_l$ contains monomials in the two pairs $(h_l,h_{l-1})$, $(\tilde h_l,\tilde h_{l-1})$ of bidegrees $(n\pm1,n)$ and $(n,n\pm1)$, with and without a factor $(-1)^l$. The inverse columns remove one factor and the growing columns add one. Thus the dimension $d_0$ of $v_l$ is $O(N^2)$. The polynomial row $C(l)$ has degree $O(N^2)$, including the Legendre factor. There is a polynomial matrix of degree $O(N)$ with $v_{l+1}=T_0(l)v_l$ by (B4).

Set $C_0(z)=C(z)$ and $C_{j+1}(z)=C_j(z+1)T_0(z)$. These rows have degree $O(N^2+jN)$ and $C_j(l)v_l$ is the cleared row at $l+j$. Let $r$ be the first index with $C_r$ in the span of the preceding rows over $\mathbb C(z)$. If $C_0=0$ every cleared row vanishes, so by eventual independence the combination is zero. Otherwise $1\le r\le d_0$. All later rows are in the same span, since shifting the rational coefficients by one and multiplying on the right by $T_0$ preserves that inclusion. A nonzero $r$-row minor of the first $r$ rows has degree at most
$$
                     O(rN^2+r^2N)=O(N^5).
$$
If the block (K4) vanishes, take $l$ in it with $l+r-1\le L$ and this minor nonzero, possible by the degree bound with a large fixed $C_1$. At this same $l$ every subsequent row is in the evaluated span, since all larger minors vanish identically. Thus all rows from $l$ onward vanish. By eventual independence the combination was zero. The choice of $r$ and the minor may depend on the combination. Their uniform degree bound gives a single length in (K4).

## 3. Quantitative rank at fixed and arbitrary radii

For real $b$ write
$$
      h_l=e^{ib}H_l(b),\qquad
      H_l(b)=\frac{(-i)^{l+1}}b
                  \sum_{j=0}^l
                  \frac{i^j(l+j)!}{j!(l-j)!(2b)^j}.
$$
The conjugate expression uses $e^{-ib}$ and coefficientwise conjugation. Strip the corresponding unit-modulus exponential from each column of (K3), also in the reciprocal columns. It is constant through all shifts. For $l\le L+N$, each stripped $h_l,\tilde h_l,q_l,\bar q_l$ is a quotient of Gaussian integer polynomials in $b$ of degree $O(L)$ and log coefficient-sum norm $O(L\log L)$, with no denominator zero at real $b>0$. This follows by multiplying the displayed finite sum by $2^l b^{l+1}$, using $(l+j)!/(j!(l-j)!)$ integral, and interchanging numerator and denominator for the reciprocals with their $b^{-2}$ factor.

For each selected row take one common polynomial denominator from the four types of shifted functions at all $2N+1$ indices and the Legendre factors in §2. The Legendre factors alone cost $O(N^2\log L)$ in log size. Each row multiplier and every cleared entry have degree $O(N L)=O(N^6)$ and log coefficient-sum norm $O(N^6\log N)$. Indeed products add degrees and log norms, and the at most $2^N$ paths for each column add only $O(N)$ to the latter apart from the polynomial path weights already bounded. Evaluation on $[1,100]$ costs at most the same log order.

Each maximal minor $M$ of this cleared matrix belongs to $\mathbb Z[i][b]$ with
$$
             \deg M\le C N^7,\qquad
             \log(1+\|M\|_1)\le C N^7\log N.                     \tag{K5}
$$
Here $\|\cdot\|_1$ is coefficient-sum norm. There are at most $\exp(CN\log N)$ minors by (K4). Hence
$$
                   P(z)=\sum_M M(z)\overline{M(\bar z)}
$$
is an integer polynomial with the same degree and log norm bounds up to constants. It is strictly positive on the positive real axis by (K4) and the nonvanishing row multipliers.

On $[1,100]$, $P$ has minimum at least $\exp(-C N^{14}\log N)$. At the endpoints a positive integer is at least one. A positive constant polynomial has the same property. For an interior minimum of a nonconstant polynomial take
$$
                   S(w)=\operatorname{Res}_z(P(z)-w,P'(z)).
$$
It is a nonzero integer polynomial, since the nonconstant $P$ has just finitely many critical values. Its roots include the critical values. Equivalently use the determinant of the Sylvester matrix, which is singular exactly when the two polynomials share a root by polynomial division. That determinant has size $O(N^7)$ and entries of log coefficient-sum norm $O(N^7\log N)$, giving $\log(1+\|S\|_1)\le C N^{14}\log N$. Every nonzero root has modulus at least $\min(1,1/\|S\|_1)$ by dividing out any zero roots and comparing the nonzero constant term to the remaining terms. This proves the minimum estimate.

Thus at least one evaluated maximal minor has modulus at least $\exp(-C N^{14}\log N)$. Cramer's rule for its rows, with the preceding entry and row-multiplier bounds, gives the inverse estimate of that same log order. The raw Legendre coefficients through $L$ of the true combination have size at most $C(L+1)\|f\|_\infty$ by orthogonality. The two genuine plane columns split into equal halves of the corresponding enlarged columns, and the stripped phase factors have modulus one. This proves (K2).

For a fixed algebraic $b>0$ in the interval choose a nonzero evaluated minor for each $N$. Take an integer $d\ge1$ with $db$ algebraic integral. Then $d^{\deg M}M(b)$ is a nonzero algebraic integer in the fixed field $\mathbb Q(i,b)$. Its norm has modulus at least one and each conjugate has log size bounded above by $C_b N^7\log N$ by (K5). This gives the improved exponent $7$. For the almost-everywhere assertion choose one nonzero polynomial minor for each $N$. Exclude the points of the real interval within $N^{-10}$ of any of its complex roots. The total lengths at order $N$ are $O(N^{-3})$, so almost every point is excluded only finitely often. The modulus of the leading Gaussian integer is at least one, hence factoring the polynomial gives the desired lower bound for all large $N$ at such a point. Finitely many initial orders use (K2) with a changed constant.

We will also use the following elementary continuation estimate. For functions bounded by $B$ on a fixed complex disk, smallness $\epsilon\le B$ on a fixed nonempty interior real interval gives $C B^{1-\theta}\epsilon^\theta$ on any fixed smaller compact set in the disk, for $\theta>0$ independent of the function. Apply the two constants principle on the upper and lower half disks about a subinterval with that diameter. On a smaller concentric disk the diameter has harmonic measure bounded below. Continue from there by overlapping disks and the three-circle inequality. This applies to (K2) when the available data are on a fixed subinterval, provided an upper bound on the complex disk is supplied.

## 4. Rates for the true pressure on a fixed outer patch

Use the explicit completed surfaces $D_a$ in gate.md, identified with $D=B_b(be_x)$ by the sphere charts, and identify remote outer patches by that same map $\Phi_a$. On the entire completed body this identification and a fixed smooth ambient extension differ from the identity by $O(a)$ in each fixed smooth norm. Indeed the displayed reference surface in gate.md has this property. The extra cut-in difference and its derivatives are smaller than every power of $a$, since the transition uses $r\asymp\sqrt a$ on the lower branch with $\sigma\gtrsim1/a$ and the remaining remote parts have at least that decay. These statements concern the completed body only.

On each compact outer patch away from zero we can write, for every fixed $m$,
$$
 q_A(\Phi_a X)=q^a(X)+O_m(a)\quad\text{in }C^m,\qquad
 q^a=Q+\partial_\nu u_{f_a},                                   \tag{K6}
$$
where $f_a$ is a bounded combination of a fixed finite list of point jets at the pole of $D$. The same coefficients work on all these patches. Here $u_{f_a}$ is the outgoing Poisson solution on the sphere. In particular the incident coefficient in $q^a$ is exactly one.

To verify the rate, repeat gate-tail.md §1 with the source Taylor order of gate-power.md §2 chosen for error $O(a)$ in the separated norms and far field. The initial cutoff uses radii $3\sqrt a,4\sqrt a$ in the true outer fluid. Its commutator cost is polynomial by (P1). The chosen order is fixed by the number of source derivatives and the cost, independently of the fixed observation derivative order. The list coefficients are bounded by the optical identity and uniform injectivity in the far norm as there. Explicitly a diverging coefficient norm would yield a nonzero limiting far field after division by that norm, with bounded point values by the smooth far expansion, whereas the optical equation divided by its square forces zero $L^2$ norm in the limit.

In addition the completed-body kernels differ from their sphere limits by $O(a)$ through every fixed derivative on separated sets. Here is the rate argument. Pull back the zero-Dirichlet outgoing variational problem to the fixed truncated exterior, taking the extension to be identity near the outer sphere. The coefficient changes are $O(a)$ in every fixed smooth norm. The inverses obey the resolvent difference identity and hence differ by $O(a)$ from energy dual to energy space. With $L^2$ tests in one of two separated patches as load, prescribed in pulled-back volume coordinates, this gives an $O(a)$ energy difference times the load norm. On the other patch both equations are homogeneous before subtraction. Uniform local elliptic estimates give all fixed derivative bounds there. The subtracted equation has local source given by coefficient differences acting on a uniformly smooth solution, so the same bounds on the difference gain $O(a)$. This works up to the smooth zero wall on smaller charts. Dualizing over the load gives $O(a)$ bounds in $L^2$ of the first variable for each separated derivative in the other. Reciprocity and the subtracted local equation in the first variable give the mixed derivative bounds by shrinking both patches once more. The same reasoning with a smooth lifting handles the completed plane total. The normals, point chart and Jacobian factors also vary by $O(a)$, proving (K6).

## 5. Slower shrinking and a growing multipole order

Assume along a sequence that either measured error at $W=U+V_h$ is smaller than the right side of (K1). Use
$$
              D'=W-W\circ M,\qquad d=\exp(-T).
$$
The difference is outgoing. All the polynomial bounds used below come from (P4) and fixed-order interior estimates for the true field. In particular $d\ge a$ for small $a$. We detail the changes in the propagation of gate-transfer.md.

On the fixed free annulus of that proof the complex difference through one derivative has bound
$$
                     \exp\{-\exp(\exp(9T/4))\}.                 \tag{K7}
$$
For the planar observation the real projected Cauchy data on a fixed subdisk give the projected field with a fixed power of the error times a polynomial loss there, by analytic continuation in the two planar variables and the zero-value Cauchy expansion. Fixed ball chains give the same type of estimate on a free annulus. As in gate-transfer.md §1, recover the complex low modes using the radial Wronskian at a middle sphere. For the far observation the low modes follow directly from the complex far data. Take cutoff degree $L_*=\lceil\exp(\exp(5T/2))\rceil$. The cost $\exp(C L_*\log(L_*+2))$ times a fixed positive power of the assumed error is below half (K7) even with polynomial losses. The high tail $Ca^{-C}\exp(-cL_*)$ from the smaller sphere is also below half (K7), with room for a further derivative on a smaller annulus. This use of the real projection requires both radial value and radial derivative after continuation. A trace at a single sphere would not suffice.

On the plane $d\le |u|\le r_0$ use the same radial chains as in gate-transfer.md §2. There is clearance at least $c d^2$ from both walls since the lower graph has height at least $c r^2$ for small lateral radius $r\gtrsim d$ and $d\gg\sqrt a$. The number of links is at most $C d^{-2}$. The negative log of (K7), after multiplication by the chain power, is bounded below by
$$
                      \exp\big(\exp(9T/4)-C e^{2T}\big).
$$
This dominates every fixed power of $1/a$. The polynomial a priori losses are harmless. Thus $W_x(0,u)$ is smaller than every power of $a$ on that plane annulus since $D'_x=2W_x$. The same smallness of $D'$ holds in fixed remote exterior collars down to normal distance $a$ by geometric chains of length $O(1+A)$, with the reflected points free.

Use the negative half of the true solution outside $B_d$, its even reflection inside the fixed large sphere of radius $r_0$, and a radial cutoff zero in $B_d$, one off $B_{2d}$. Outside that sphere keep $W$. The plane single layer and the jumps on the large sphere in the resulting free-space representation are smaller than any power by the preceding estimates. This gives their negligible contribution in all fixed smooth norms on compact negative-side sets strictly inside that sphere and off the plane. The volume terms of the cutoff have $L^1$ norm at most $C a^{-P}$ with $P$ fixed independent of $T$ and the later Taylor order. Indeed on this shell one uses only true negative values and their reflections. Either $-x\gtrsim d$ on the negative side or the lateral distance $\gtrsim d$ allows the plane clearance bound, so (P4) applies using distance at least $c a^2$. The derivatives of the cutoff cost at most $C a^{-2}$. Green testing across the two Lipschitz partitions gives exactly these volume and surface terms, with no circle term.

Put
$$
                   J=\left\lceil (P+5)\frac{A}{T}\right\rceil .
$$
On any fixed compact set of the indicated negative region the free kernel as a function of source position is holomorphic on a fixed complex neighborhood of zero, with the same statement after each fixed number of observation derivatives. The Taylor tail of the volume contribution after degree $J$ is bounded there by
$$
                     C_m a^{-P}(C_m d)^{J+1}=O_m(a^3).
$$
Indeed $JT\ge(P+5)A$ and $J=o(A)$. The Taylor polynomial gives a single finite outgoing point multipole $v_a$ of order at most $J$, for all these sets. This follows by differentiating the free outgoing kernel at the origin, each derivative adding at most one angular order. The representation therefore gives
$$
                   W=p+v_a+O_m(a^3)                             \tag{K8}
$$
in each such fixed compact smooth norm. The incident plane is unchanged at the outer sphere.

Use orthonormal angular harmonics and the outgoing radial factors $h_l^{(1)}(|X|)$ in $v_a$, with coefficient vector $\mathbf c_a$. Set
$$
         L_a=\max(1,\|\mathbf c_a\|_2),\qquad
         \lambda_a=L_a^{-1},\qquad
         Y_a=\lambda_a p+L_a^{-1}v_a\circ M .
$$
Reflection preserves the coefficient norm. Thus the normalized multipole has coefficient norm at most one, and has norm one if $L_a>1$. All fixed derivatives of $Y_a$ on compact subsets off the origin are bounded by $\exp(C_m J\log(J+2))=a^{-o(1)}$, by the finite Hankel and spherical harmonic formulas. This estimate is used after normalization, so no bound for $L_a$ is needed.

## 6. A small true phase error on one belt

Fix a compact smooth patch on the sphere away from the pole. The trace comparison from gate-transfer.md §4 gives, for some fixed integer $m$,
$$
             \left|\int D'\varphi_a\,dS\right|
                     \le C a^2\|\varphi_a\|_{C^m}                \tag{K9}
$$
for tests supported inside the corresponding outer patch. To see the finite-norm loss, solve the finite normal Taylor recursion for a collar function with zero value and prescribed normal derivative $\varphi_a$, making its Helmholtz residual vanish to order $N_0$ on the wall. The $C^{s+2}$ norm of this residual times the cutoff of the layer of width $2a$ is at most $C a^{N_0-s-2}\|\varphi_a\|_{C^m}$ by Taylor's formula and the cutoff derivative bounds, for a fixed $m$ depending on $N_0,s$. Use (P4) there for $W$, the interior bound for $W\circ M$, and take $N_0$ larger than their fixed losses plus $s+5$. Outside normal distance $a$ the previous negligible bound applies. Green's identity gives (K9).

The exact wall value of $W$ is $-h q_A$ with $h$ real. In (K9) test the two real components of the phase law using this actual pressure, normalized by $L_a$. The transported $q_A$ has uniform $C^m$ bounds by (K6). The points $M\Phi_a X$ lie in a fixed compact negative region on each such patch, so (K8) applies. After transport, replacing $\Phi_a X$ by $X$ and $q_A$ by $q^a$ costs at most $a^{1-o(1)}$ times a fixed test norm by (K6) and the derivative bounds for $Y_a$. Absorb surface Jacobians in the tests. This gives
$$
 \left|\int_{\partial D}\Im(\overline{Y_a}q^a)\,\varphi\,dS\right|
                 \le C a^{1/2}\|\varphi\|_{C^m}                  \tag{K10}
$$
on every fixed remote patch. The integrand has $C^1$ bound $a^{-o(1)}$. Testing with normalized smooth mollifiers of radius $a^{1/(4m+12)}$ in the two surface variables gives
$$
          \|\Im(\overline{Y_a}q^a)\|_\infty\le C a^\kappa          \tag{K11}
$$
on any fixed smaller patch for some $\kappa>0$. Only a finite covering is needed for a fixed closed belt.

Choose the belt $b\le s_0\le 3b/2$ on the sphere, now writing $s_0=|X|$ for the distance to the tangency point. It stays away from that point and both axis poles. At each $s_0$ use $x=s_0^2/(2b)$, $z=bt$, $y^2=s_0^2-s_0^4/(4b^2)-b^2 t^2$. There is a fixed real interval $[-t_0,t_0]$ about zero on which both signs have $|y|$ bounded below, uniformly throughout this belt.

## 7. Quantitative separation on that belt

For brevity write $s_0=\rho$ on the belt. As in mirror-ball-law.md §5 we have
$$
 \begin{aligned}
  Y_a&=\lambda_a e^{ibt}+B(\rho,t)+y\,C(\rho,t),\\
  q^a&=Q(t)+D_0(\rho,t)+y\,D_1(\rho,t).
 \end{aligned}
$$
The pressure corrections $D_0,D_1$ are polynomials in $t$ of fixed bounded degree $K$ with uniformly bounded coefficients, because (K6) uses bounded coefficients of a fixed finite list of pole pressures. Their azimuthal expansions around the $x$ axis have bounded order, and the latitude radius is bounded below. The multipole polynomials $B,C$ have degree at most $J$ and coefficients bounded by $\exp(C'J\log(J+2))$.

We record also their precise dependence on $\rho$. Use normalized complex spherical harmonics about the $x$ axis. For order $l$ and azimuthal character $j$, each term apart from its normalization and multipole coefficient is of the form
$$
       h_l^{(1)}(\rho)\,
       P_l^{(|j|)}\big(\rho/(2b)\big)
                \left(\frac{z\pm iy}{\rho}\right)^{|j|},
$$
where the superscript on $P_l$ means an ordinary derivative. This is the associated Legendre formula at $\omega_x=\rho/(2b)$. Expanding powers and substituting the displayed $y^2$, each of $e^{-i\rho}B$ and $e^{-i\rho}C$ is a Laurent polynomial in $\rho$ with exponents from $-2J-1$ through $J-1$. Indeed the Hankel factor contributes $-l-1$ through $-1$, the derivative polynomial at most $l-|j|$, and the last factor after removing any single $y$ contributes from $-|j|$ to at most $|j|$. The coefficients in both variables are bounded by $\exp(C'J\log(J+2))$, by the factorial formulas for the Legendre coefficients and harmonic normalization, the finite Hankel expression, and the normalized multipole bound. The number of terms contributes at most the same log order.

Subtract the two sign choices in $\bar Y_a q^a-Y_a\bar q^a$ and divide by $2y$. By (K11) we obtain a function of size $O(a^\kappa)$ on $[-t_0,t_0]$ with coefficients on $Q,Q^\sharp$ equal to $\bar C,-C$ and those on $e^{-ibt},e^{ibt}$ equal to $\lambda_a D_1,-\lambda_a\bar D_1$, plus a polynomial. Bars on polynomials mean conjugation of their coefficients. Also take the even part and subtract its value at another fixed latitude $\rho_*$ in the belt at the same real $t$. The plane-pressure products cancel exactly, and the two pressure coefficients are now
$$
                  \bar B(\rho,t)-\bar B(\rho_*,t),\qquad
                 -B(\rho,t)+B(\rho_*,t).
$$
The exponential coefficients are the corresponding signed differences of $\lambda_a D_0$ and its conjugate. All remaining terms, including the $y^2$ products, are polynomials. For both tests all five polynomial degrees are at most $N=J+K+2$. There is no need to bound a near-kernel of the full trace map of arbitrary smooth data.

Both functions extend to a fixed complex disk containing $[-1,1]$ with bound $\exp(C J\log(J+2))=a^{-o(1)}$ by the preceding coefficients and the fixed entire functions. The continuation estimate of §3 gives sup bounds $O(a^{\kappa_1})$ on $[-1,1]$ for some $\kappa_1>0$ independent of latitude. Apply (K2). For $T=A^{14/15}$ one has $N^{14}\log N=o(A)$, and for $T=A^{7/8}$ one has $N^7\log N=o(A)$ in the improved case. Therefore for some $\kappa_2>0$
$$
     \|C(\rho,\cdot)\|_{\rm coeff}
        +\|B(\rho,\cdot)-B(\rho_*,\cdot)\|_{\rm coeff}
                      \le C' a^{\kappa_2}                        \tag{K12}
$$
uniformly on the belt. The estimate retains the whole driven pressure. The finite list belongs only to its point-source correction.

## 8. A constant trace costs a full multipole coefficient norm

It remains to bound the undifferenced part of $B$. Fix $|t|\le1$ real. By (K12),
$$
   \rho^{2J+1} e^{-i\rho} B(\rho,t)-
       B(\rho_*,t)\rho^{2J+1}e^{-i\rho}
$$
is bounded by a fixed positive power of $a$ on $[b,3b/2]$, since the extra exponential-in-$J$ factor is $a^{-o(1)}$. The first term is a polynomial of degree at most $3J$. On a fixed complex disk containing that interval and $|\rho|\le1$, the whole difference is bounded by $\exp(CJ\log(J+2))$. Continue to $|\rho|\le1$ as in §3 and take Taylor coefficient $3J+1$ at zero. Its modulus is exactly $|B(\rho_*,t)|/J!$. Since $J!\le a^{-o(1)}$, this forces $B(\rho_*,t)$ to be small by a fixed positive power of $a$, uniformly for $|t|\le1$. By (K12) the entire multipole trace on the belt is then $O(a^{\kappa_3})$ for some $\kappa_3>0$.

Take each azimuthal coefficient on each latitude. Divide by
$$
           (1-\rho^2/(4b^2))^{|j|/2}\,e^{i\rho}/\rho .
$$
This costs at most $\exp(CJ)$ on the belt. The result is a Laurent polynomial. Multiplying by $\rho^{2J+1}$ gives an ordinary polynomial of degree at most $3J$, still bounded on $[b,3b/2]$ by $a^{\kappa_3-o(1)}$. Its coefficients have the same type of bound by interpolation at $3J+1$ equally spaced nodes, costing at most $\exp(CJ\log(J+2))$ by the Lagrange product formula.

For this fixed character, before multiplying by $\rho^{2J+1}$ the degree $l$ term has highest power $\rho^{l-|j|}$, with a nonzero coefficient multiplier of modulus at least $\exp(-C J\log(J+2))$. Indeed the outgoing radial polynomial in $1/\rho$ has unit-modulus constant after the division, and the leading coefficient of $P_l^{(|j|)}(\rho/(2b))$ is
$$
     2^{-l}\binom{2l}{l}\frac{l!}{(l-|j|)!}(2b)^{-(l-|j|)}.
$$
The normalized harmonic factor has magnitude
$\big((2l+1)(l-|j|)!/(4\pi(l+|j|)!)\big)^{1/2}$.
All entries have the upper bound $\exp(CJ\log(J+2))$ by the same formulas. The corresponding triangular system with indices $|j|\le l\le J$ thus has inverse norm at most $\exp(C J^2\log(J+2))$, by cofactors or descending substitution. This is $a^{-o(1)}$. Summing over the $O(J^2)$ coefficients gives
$$
                  \|\mathbf c_a\|_2/L_a\le C a^{\kappa_4}          \tag{K13}
$$
for some $\kappa_4>0$.

Hence $L_a=1$ for all sufficiently small members of this sequence, and $\lambda_a=1$. On every fixed compact remote patch the multipole field and its fixed derivatives tend to zero, by (K13) and the factorial upper bounds on the modes of order at most $J$. Extract a convergent subsequence of the bounded pole-jet coefficients in (K6). On all remote sphere patches (K10) now gives
$$
              \Im\big(\bar p\,(Q+\partial_\nu u_f)\big)=0
                             \quad\text{off the pole}.
$$
The same finite list and coefficient subsequence work on every patch. This contradicts (B1) with $\lambda=1$ and $v=0$. It proves (K1).

The global polynomial budget on the true wall was used throughout. No uniform upper bound on velocity frequencies or a separate macroscopic trace estimate was imposed. This excludes affine residuals in the indicated range on the shrinking family only. The nonlinear conclusion and the separate question about a pressure input without return retain the scopes in gate.md.
