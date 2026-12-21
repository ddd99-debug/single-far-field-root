# Widening the angular range beyond the reciprocal analytic radius

## HW1. Statement and scales

Use HS, HP, HN and HE with the same fixed analytic SN member, taking $\omega'$ with simple zeros in addition to the low conditions there, for each of its two leading pressure pairs. This is available with the leading pair sufficiently close in $C^3$ to the normalized $(1,\cos\theta)$ up to a fixed nonsingular real transformation. In fact then $\omega'$ is close after constant normalization in $C^1$ to $-\cos\theta$. The analytic signed finite-grade choices can retain this strict property.

**Theorem HW.** Fix $3/4<\sigma<1$ and put
$$
           \delta=M^{-\sigma},\qquad
           K=\left\lceil M^\sigma\log M\right\rceil .
$$
Use the full list of HE1 through grade $M$ with these frequencies, both real components, normalized as there. For every $\zeta>0$ the actual simultaneous derivative has a right inverse of cost at most $\exp(\zeta M\log M)$ in any fixed smooth norm for sufficiently large $M$. The normalized nonlinear increments contain a ball of radius $\exp(-\zeta M\log M)$ with a possibly different choice of the charts, with room for a sufficiently small fixed positive decay rate on the same scale in the actual analytic and smooth movements. The positive analytic margins, signed radius $c\delta$, exact doublet and physical conventions are as in HE. In particular $K(c\delta)\to\infty$. One consequence is that for any fixed $0<\alpha<1$ the high-block conclusion of HE holds with the above bandwidth and range $\alpha M\le n\le M$, preserving all the indicated lower measurements. The smaller starting grade of HE at its **smaller** bandwidth is a separate estimate.

The analytic radius here concerns the final graph, and can differ from the smallest radius used to test its linear derivative on the logarithmic covering. The theorem only solves a block. The cost does not by itself supply the low prefix of HT. All constants can depend on the fixed member, $\sigma$ and, where specified, $\zeta$.

We give the proof over three chapters HW, HJ and HQ. HW obtains the graded estimates, HJ proves the two-phase contour separation, and HQ transfers to the real family and solves the finite nonlinear system. Use an arbitrarily small fixed $\eta>0$ with
$$
                    0<\eta<\tfrac14(\sigma-1/2),\qquad
       r_0=\delta M^{-\eta},\qquad T=\eta\log M.
                                                               \tag{HW.1}
$$
The positive support centers and buried support centers will range from $\delta$ to $\delta M^\eta$, with a fixed multiplicative margin. The smaller radius $r_0$ is only for the preliminary contour bound. All constants **in the final exponential rate multiplying $T M$** can be fixed independently of $\eta$ for $\eta$ in this range, though the starting $M$ can depend on $\eta$.

## HW2. Angular order of the logs

We first justify a cancellation needed only at high angular frequencies. Use the straight conformal chart (HS.5) for either quadrant. For terms of relative index $i$, count angular differential order on the arbitrary leading test or regular pressure input. A factor of order $d$ introduced at a shift $j$ has difference $j-d\ge0$. Think of a coefficient expansion with a formal variable tagging these differences. Angular derivatives falling on coefficients can only lower the order on the input.

**Log estimate.** In the singular recursion with leading degree $-n$ all coefficients of positive log degree at relative index $i\le n$ have angular order at most $i-4$. In the regular recursion for a response to a new ordinary pressure coefficient at degree $l$ as in HP2, the corresponding bound holds at every relative index. These statements hold before summing the different angular inputs. They include analytic pressure multipliers, shifts of the real parameter tangent to the identity and the fixed powers of the log occurring in such substitutions.

Here are details, including the reason for the saving of four. The only operator terms relevant at cumulative difference at most two are the constant and angular second derivative in $P_2$, the linear angular second derivative in $P_3$ and the quadratic angular second derivative in $P_4$. They have constant angular coefficients. The meridian terms from the last additive chart start at relative four with two transverse derivatives or lower. In particular no mixed derivative of relative four is introduced, since $f_i=O(r^5)$ there. Terms of difference three can enter only via an angularly constant meridian polynomial of odd degree multiplying the angular second derivative or the order-zero part of $P_3$. This follows again from (HS.5) and the fixed rotational jets.
The scaled Cartesian potential coefficient of $\partial_\theta^2$ after the conformal change is $|\Phi'|^2 R_c^{-2}$. Write $\tau=+1$ in the exterior, $\tau=-1$ in the chamber. Its mixed quadratic term is
$$
                          (3\tau-12k_3) S T=0,
$$
since $k_3=\tau/4$. Thus the lower operator through difference two is **separable** in $S,T$. More precisely substitute a scalar frequency for $\partial_\theta$ and multiply each term of difference $d_0$ by $z^{d_0}$ for a formal parameter $z$. After dividing by the common $r^2$, the retained operator is the Cartesian Laplacian plus $V_1(S)+V_2(T)$ for polynomial potentials. The scaled constant-order part of $P_2$ may be assigned to either potential.

For any such potentials there are regular polynomial series with zero axes and every even positive leading sine. To see this solve
$$
   f''+(V_1+\lambda)f=0,\qquad g''+(V_2-\lambda)g=0,\qquad
                f(0)=g(0)=0,\quad f'(0)=g'(0)=1.
$$
The coefficient of $\lambda^a$ in $f(S)g(T)$ starts at degree $2a+2$, since the first occurrence of $\lambda^h$ in either factor has degree $2h+1$ with nonzero factorial coefficient by the recursion. The product coefficient has a nonzero monomial $S^{2a+1}T$. Its leading polynomial is harmonic and zero on the rays, so gives the required sine. These series span the regular recursions with arbitrary successive free constants by triangular substitution and uniqueness at subsequent degrees. No choice of those constants forces a log.

The singular solutions for this separated operator have no logs through degree zero. If a first log occurred at negative degree $-v$, $v>0$ even, it would be linear in the log and a pure Dirichlet sine of order $v$. Pair with the regular series starting at degree $v$ just constructed. In the conserved radial Wronskian in the zero-side quadrant the constant radial power would contain a nonzero coefficient of $\log r$ from this pair of leading sines, with factor $2v(\pi/4)$ up to sign. Earlier terms have no logs, and later ones cannot contribute to this power. This is impossible by the formal Green identity.
 For example one can truncate both formal recursions far enough that the derivative of their angularly integrated radial Wronskian is $o(1/r)$, giving the same contradiction. There is no kernel at degree zero. This proves the cancellation in the polynomial parameters. Odd relative shifts in a pencil starting with an even degree are nonresonant. A first log created by one of the missing difference-three shifts followed only by shifts of difference zero is therefore impossible, since such shifts have odd relative order and the difference-zero shift has order two. The same applies to any product of odd total difference less than four since the operator terms just listed have even angular order. Changes of the ordinary pressure normalization at a regular homogeneous sine only prescribe free constants and create no logs for the separable lower operator. At a prior log-free stage they cannot create a new logarithm. Analytic multipliers and parameter shifts only combine already present log terms at equal or lower indices.

For clarity, to apply this proof to numerical estimates one may expand each finite recursion into monomials of the angular derivatives and discard the **sum** of all contributions with total difference less than four in each log coefficient. At these differences the operator coefficients are independent of $\theta$. The scalar-frequency argument therefore gives cancellation of precisely the relevant coefficients of the differential polynomial, including their possible additions from propagating homogeneous choices. For an input derivative hitting a multiplier, the lower resulting order also counts its order drop in the total difference. Up to difference three the coordinate and pressure multipliers are rotational on the given jets. This proves the log estimate.

## HW3. Graded analytic bounds for the true pressure coordinates

In HP2 and HE3 replace the strip scale by the following one. Fix $K$ in HW1 and set
$$
             B_n=(n+K)\log M,\qquad N_n=B_n/\sqrt n .
$$
We use a small fixed constant $c_1>0$ and strip loss $c_1(n-l)/B_n$ in a dual step from $n$ down to $l$, $\Delta=n-l$. The estimates hold in supremum norms and in the norm
$$
            \|f\|_a=\sup_{|\tau|\le a}
                         \|f(\theta+i\tau)\|_{L^2(d\theta)} .
$$
All coefficient functions have bounded norms on a larger fixed strip. The latter analytic norm has the same Cauchy inequalities by integrating the translations in the Cauchy formula with the Banach-space norm. In the symbol calculation of HP2 use the $L^2$ strip norm on the singular input and suprema on all regular coefficients after extraction of the test exponential.
For both the ordinary conversion (HP.2) and the conversion of $e_n/\nu_n$ to exterior ordinary readings in HE3, each strictly lower operator has bound
$$
                               (C N_n)^\Delta .
                                                               \tag{HW.2}
$$
For (HP.2) repeat the calculation through (HP.3) with this $B_n$ in place of $L n^{1+\xi}$. Its only uses were $B_n\ge n$, a cost $C B_n$ per derivative and the indicated total strip loss before taking the symbol adjoint. The multiplication costs in the passage to the physical $q$ are $\le C^j n^{j/3}$ and fit in $(C N_n)^j$.

We give the additional estimate for the log step in order to avoid a loss at small $n$ and large $K$. The raw shift through the log coefficient is $d=\Delta+4$. Before dividing by $\nu_n$ we need a saving $n^3/B_n^4$ over the estimate $(C N_n)^d$. Work with the extracted Fourier exponential and complex symbol variable $|k|\le B_n$ as in HP2. Along a chain a shift of relative order $j$, with $a$ angular differentiations and $m$ transverse differentiations, costs at most
$$
                C^j\,\frac{n}{v}\, n^{m-1}B_n^a ,
                                                               \tag{HW.3}
$$
where $v$ is the positive output degree at this inversion, $m+a\le2$. Here derivatives of $L$ use the divided log norm and transverse derivatives cost $C n$. The product of ratios $n/v$ is at most $C^d$ as before. Relative to $N_n^j$ the remaining factor in (HW.3) is bounded by
$$
                           (n^{3/4}/B_n)^{j-a}
$$
because $4m+3a\le j+4$. For $j=2,3$ use that these terms are purely angular or scalar, and for $j\ge4$ use $m+a\le2$.
We clarify the counting of operator and normalization steps. Decompose the regular solution into the homogeneous input at its first grade, propagated with **zero free sine constants** at later grades, plus the analogous propagations from all later inserted sine constants. Their ordinary pressure normalizations cost $(C N_n)^j$ at total increase $j$ by the regular half of the argument of HP2. The shift of parameter and multiplication of the pressure are included in these estimates. In each term of the final log reading there must be a positive-log coefficient in the last such zero-free propagation. By HW2 its contributing operator shifts have total $\sum(j-a)\ge4$ after cancellation. Here one can count all angular differentiations in each operator step as costing $B_n$, regardless of where they fall. In the cancelled cases the operator coefficients of that part are angularly constant, so the vanishing applies to any inserted sine datum and no derivative of an intervening variable coefficient can invalidate it. This gives the desired factor $n^3/B_n^4$ without using the endpoint normalizations or analytic parameter multipliers for the saving. The ratio $(n+4)/l$ at the pressure derivative and fixed powers of $d$ cost at most $C^d$. Division by $|\nu_n|\ge c n$ and the symbol adjoint of HP2, including its remaining half strip loss, now give (HW.2). The number of compositions and of splits into chains is at most exponential in $d$. All divided polynomial norms used here can be taken uniform in the angular width.

Along a descending path the strip losses sum to at most
$$
        \frac{c_1}{\log M}
                        \sum_{j=2}^M \frac{1}{j+K}\le 2 c_1.
$$
More locally the loss in a path of total drop $d$ is at most $c_1 d/(K\log M)$. These two estimates permit both a fixed-strip estimate and a sharper bound near the real angle for the transformed test vector.

In either system at the normalization radius $r_0$ take initial dual trigonometric inputs $\psi_n^0$ through $K$, normalized by $\sum_n\|\psi_n^0\|_2^2=1$. For the exterior always first use the divided pressure readings $e_n/\nu_n$. In both lists include the fixed overall $\pi/2$ and the signs of (HP.1) in defining the test coordinates for the derivative argument, likewise absorbing the fixed two-face factor of HE2 when comparing the density. This fixed diagonal renormalization is undone in the conclusions. Perform HP3 or HE3 to obtain cylinder inputs $\psi_n$. On every width $0\le a\le a_0$ for a sufficiently small fixed $a_0$ we have
$$
 \begin{split}
    \|\psi\|_{\ell^2\|\cdot\|_a}&\le C e^{K a},\\
    \|\psi-\psi^0\|_{\ell^2\|\cdot\|_a}
             &\le C e^{K a}(r_0 K\log M)^2 .
 \end{split}                                                     \tag{HW.4}
$$
Indeed $N_n\le C K\log M$ since $K\ge\sqrt M$. Apply (HW.2) along paths as in HP3. Their input width costs at most $e^{K a+C d}$ by orthogonality and the local path-loss estimate. The first drop has size at least two and $r_0 K\log M\to0$. Summing paths in $\ell^2$ proves (HW.4). In particular the real combined norm tends to one and the fixed-strip supremum norms on a smaller strip are at most $C e^{C K}$ by Sobolev or Cauchy. None of these results asserts that the converted functions are Fourier polynomials.

## HW4. Estimates at all indices on the smaller contour

We need two versions of the finite expression of HS5. On a fixed angle strip with collective input bound $C e^{C K}$ use (HS.19) directly with that factor. The remainder estimate on any annulus of radius $r_1$ in $[\delta,\delta M^\eta]$, with the test normalized at $r_1$, still holds with $e^{-c M\log M}$ by its proof. In fact $K=o(M)$ and $r_1\sqrt M\le M^{-(\sigma-1/2-\eta)}$. The cutoff and expansion radii in HS4 are larger than these for large $M$.

At the real angle we have the further estimate
$$
            \|A_{n,i}\|\le M^{C_0} C^{i+1} K^i,\qquad 0\le i\le 2M,
                                                               \tag{HW.5}
$$
where the norm is the polynomial norm in (HS.19), and $C_0$ is an absolute fixed power independent of $\eta$. Here are details of the estimate for the actual bulk-corrected test. For $i\le n$ take an input strip width $c(i+1)/(K+n)$ for the singular recurrence through that index. By (HW.4) the input costs $M^C e^{C i}$ in a slightly smaller supremum norm. Each angular differentiation costs $C(K+n)$ by sharing this width over the $i$ steps. In (HS.8) the resulting gain per shift of at least two is bounded by $C (K+n)^2/(1+n)$ times the factorial ratios there. Thus the endpoint trace divided by $n$ costs at most $M^C C^i K^i$ using $(K+n)/\sqrt n\le C K$. The regular field coefficient through this calculation has the smaller bound $C^{i+1}(1+i)^{i/2}$ as in HS5.

For $i>n$ one can compute the same test with singular cutoff at $c/K$ in place of $h_n$. Changing this cutoff adds a regular compactly supported function off the rim and away from the frame tests. Its operator image is orthogonal to the chamber modes by Green's formula, and its pairing with the fixed frame tests is zero by support. Thus the regular subtraction changes by precisely that function and the remote adjustment is unchanged. In the exterior this is immediate by uniqueness. In particular the actual test is independent of this auxiliary cutoff.

Take now the input strip width $c(i+n+2)/(K+i+n+2)$. The initial angular cost is $M^C e^{C(i+n)}$. In the construction of the singular cutoff test through $n+2$ the angular derivative costs at most $C(K+n)$, with a fixed remaining fraction of the strip. As in (HS.9), at radius $c/K$ the residual has norm at most $M^C C^{i+n+1} K^n$. Indeed each relative index $j$ costs at most $C^{j+1} K^j$, paid by $r^j$ on the cutoff support, including the geometric operator tail. Fixed extra derivatives cost powers of $M$ only.

By the shifted inverse in HS3 the same bound applies to the regular correction and the remote constants. Fixed Sobolev or angular derivatives here and below cost $M^C$ by reserving a small fixed fraction of the working strip at each of the finitely many stages. On annuli $r\asymp s\le c/K$, after shrinking $c$, the proof of (HS.11) now gives $M^C C^{i+n+1}s^{-n}$. This includes the harmless factor $s^{-1/A}$ for nonconstant logs since $(K s)^j s^{-1/A}\le K^{1/A}(Ks)^{j-1/A}$ for $j\ge1$.

For the circle of radius $1/4$ about $-n+i$, repeat (HS.12) with the cutoff for the Mellin transform also at $c/K$. The angular cost shared over the recurrence is at most $C(K+i+n)$ per derivative. On all visited circles with centers $x\ge -n$ the factors per shift $j$ in the norm of HS4 are bounded by
$$
                       C^j (K+i+n)^2/(1+|x|).
$$
This follows by the same pencil inverse estimate there, with the $j$-loss moving weights from one circle to the next absorbed into $C^j$. The product of the ratios $(1+i+n)/(1+|x|)$ over the distinct visited integer centers in $[-n,-n+i]$ is at most $C^{n+i+1}$ by the factorial bound. Moreover
$$
                  (K+i+n)^2/(1+i+n)\le C K^2
$$
by $K^2\ge M$. Thus a path dropping a total of $a$ units costs at most $C^{n+i+1}K^a$ using shifts of at least two. A final unshifted application of the pencil to the commutator costs at most $M^C$. If $a\le i$, the cutoff commutator at the terminal circle costs at most $M^C C^{n+i+1} K^{i-a+1}$ by the preceding annular bound.
 For $a>i$ use the integral in the original half-plane at the last circle with bound $M^C C^{n+i+1}(1+a)^C (c/K)^{a-i-1}$, retaining the geometric tail $\sum_{a>i}(C c)^{a-i}(1+a)^C$. In this last shift the count of pencil applications is at most $\lfloor i/2\rfloor+1$, so the factors $K^2$ just estimated cost at most $K^{i+2}$ before the tail. This proves the bound $M^C C^{i+1} K^i$ on the final circle since $i>n$. Residues in the divided polynomial norm and multiplication by the regular factor and analytic Jacobian now prove (HW.5), increasing the fixed power $C_0$ as necessary.

Consequently at $r=r_0 e^{iv}$ on any fixed number $I+4$ of turns the sum over $n$ of the tails $i>I$ in (HS.18) without its remainder has $L^2(d\theta)$ norm bounded by
$$
            C_I M^{C_0+4} (C r_0 K)^{I+1}.
$$
Indeed evaluation of the divided polynomials costs at most $e^{|\log r_0+iv|/A}$ with $A$ fixed sufficiently large. Since $r_0 K=O(M^{-\eta}\log M)$ we can choose $I=I(\eta)$ so that this upper bound is at most $M^{-50}$ for large $M$. We take $I\ge12$.
