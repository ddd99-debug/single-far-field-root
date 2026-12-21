# A sharp angular reach required at a true zero, and what can go wrong with entire curves

## AR1. Universal angular reach in the nonzero quadratic case

Take the circular mirror model. Scale lengths by the seam radius $b$ in this proof, so the wave number becomes $b$. On the open interface use the reflected coordinates
$$
       u=(\rho-1-x)/\sqrt2,\qquad a=(\rho-1+x)/\sqrt2,
                     \qquad z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}
$$
in those scaled units. The interface is $a=H(u,\theta)$ and the physical boundary of $A$ near it is $u=H(a,\theta)$. Assume the actual exterior quadratic coefficient of the field, written as a multiple of $ua$, is nonzero everywhere on the rim. This is true in the U construction, where after fixed normalizations $c$ is close to $1+i\cos\theta$.

In a physical match, for **each** $0<\lambda<1$, for all sufficiently small positive $u$ the graph $H(u,\theta)$ extends holomorphically to
$$
             |\Im\theta|<\lambda u,\qquad
                    |H(u,\theta)|\le C_\lambda u^2.                \tag{AR.1}
$$
The coefficient one here is the length normalization at the rim. We also use a chart version. Fix a real label $s>0$ and analytic rotational reference with real coordinates $(u_0(s),a_0(s))$, $u_0=s+o(s)$ and $a_0=O(s^2)$. Consider the presentation used in V and Y,
$$
        (u,a)=(u_0(s),a_0(s))+(\ell(s),1+\ell(s))\,P(s,\theta)
                                                                 \tag{AR.2}
$$
with $\ell(s)=o(1)$, the angle unchanged, and $P=O(s^2)$ for real arguments. Under the same matching hypothesis
$$
           |\widehat P_n(s)|\le C_\lambda s^2 e^{-\lambda |n|s}
                         \quad(n\in\mathbb Z).                    \tag{AR.3}
$$
No lower bound on the thickness of the room away from the seam is needed. Constants and the starting radius can depend on the actual completion.

To prove this, work in the **true** fluid of $A$. At a match $U_A$ agrees with $Z$ on $E$ by Rellich, continuation, the two zero traces and uniqueness of the outgoing exterior problem. On the interior face $\Sigma$ it is zero. The two-jet at the seam point of angle $\theta_0$ is the nonzero complex multiple $c(\theta_0)ua$ of the product of the two linear coordinates there. Indeed smoothness up to the original wall gives those derivatives. Restriction to the exterior fixes their values: the two independent traces give zero constant and linear terms and force divisibility of the quadratic by both linear forms. Here use Cartesian tangential coordinates at the point, so $\rho-1$ is linearized as displacement along the radial vector. The coefficient satisfies $\min|c|>0$.

Take the point of the real meridian $\theta_0$ at $u=u_0(s),a=0$. For any fixed $0<\beta<1$ the ball of radius $\beta s$ about this point is in the original fluid for small $s$, uniformly in $\theta_0$. Indeed the wall in the orthonormal linear coordinates is a graph with zero gradient on the rim, with deviation $O(s^2)$ over this ball's tangential range. The entire local description is uniform by compact smooth embedding. Use the harmonic lift $e^{b\tau}U_A$ in four dimensions, on the ball of the same radius with last center coordinate zero. Its difference from the harmonic quadratic $c(\theta_0)ua$ in the **linear** coordinates is bounded by $C s^3$ on this ball by Taylor's formula up to the smooth physical boundary (one may first use a smooth extension). The linear directions are orthogonal and the quadratic is harmonic in four dimensions too.

In the complexification about the ball center the error remains holomorphic and bounded by $C_\epsilon s^3$ wherever the real and imaginary offsets $X,Y$ satisfy
$$
                |X|+|Y|\le(\beta-\epsilon)s .
$$
Indeed in the four-dimensional Poisson integral over the real sphere the complexified squared-distance denominator before squaring has real part at least $(\beta s-|X|)^2-|Y|^2\ge\epsilon^2s^2$, and the numerator scales as the square of the radius after normalizing the surface average, with the remaining radius factor from surface normalization. Equivalently scale to the unit ball first, whose continued kernel is $(1-w\cdot w)/(1-2 w\cdot n+w\cdot w)^2$ against normalized surface measure.

Choose $\lambda<\lambda'<\beta<1$. For complex angle $\theta=\theta_0+i\eta$ with $|\eta|\le\lambda' s$, use (AR.2) with unknown scalar $P$ now called $p$. For $|p|\le C_0s^2$ with any fixed $C_0$, the real offset is $O_{C_0}(s^2)$ and the imaginary offset is at most $\lambda' s+O_{C_0}(s^2)$ by the circular sine and cosine formulas. The same holds with a small additional margin in real angle of order $s$ (allowing that size also in the real offset). In these coordinates the linearized $u,a$ at $\theta_0$ equal the chart values plus $O(s^2)$ from the cosine term, with bound independent of fixed $C_0$ once $s$ is small. Thus on $|p|=C_0s^2$ the term $c(\theta_0)u_0(s)p$ dominates the sum of the errors for large enough fixed $C_0$, then sufficiently small $s$. More explicitly the pure real reference term costs $O(s^3)$, the cosine corrections cost $O(s^3)$, the harmonic remainder costs $O(s^3)$ with constants chosen using a fixed strict margin, and the errors with factors $\ell p$ or two factors $O_{C_0}(s^2)$ are $o_{C_0}(s^3)$. By Rouché there is exactly one simple zero inside. Increase $C_0$ initially to contain the real graph. The local holomorphic roots agree with that graph on real intervals and glue by overlapping angular rectangles, giving the strip. The choice $\ell=0$, $u_0=s$, $a_0=0$ gives (AR.1), and contour shift gives (AR.3).

## AR2. Insertion on the same members as the complete-circle readings

Here is an optional selection in Y18. It leaves all of Theorem Y in force but the resulting envelope, separately for **each** final finite member of U, forbids **every** legal smooth buried completion in the indicated one-room setting. This conclusion is independent of all reservoir parameters one might choose in a replacement. We do not presume that the unmodified Y procedure must have this obstruction.

Use the fixed positive reference of Y2, signed seam charts of V1 and its scalar $P$ in (AR.2). This is the U geometry: spectral retuning takes place only on the buried reservoir. The angular parameter on the actual graph remains precisely the reference angle. Write $s=U_*$ on the rotational reference and $\sigma(s)=\log(R_*/R_c)$ as in Y2. Fix for example $\lambda=3/4$ in (AR.3) and a coefficient $d_*=1/4$. Choose $d_{\max}$ in Y18 smaller than $d_*/4$ and retain the positive lower bound there. If necessary shrink the fixed complex neighborhoods off the seam once, so that on them $\Re s>0$ with positive margin and
$|T_l|\le\exp((d_*/2)|l|\Re s)$.
This uses the regularized analytic factors of (V.1), of real modulus at most one, and compactness.

At a new insertion of radius $R\to0$ in Y18 take the same $N_{\rm in}=\lceil R^{-4}\rceil$ and initial angular truncation as in (Y.32). **After** that truncation before solving any equations, add to the positive scalar the real even function
$$
 L_R=\lfloor R^{-7/4}\rfloor,\qquad
   \pm e^{-1/\sqrt s} e^{-d_* L_R s}
         (T_{L_R}+T_{-L_R}) .                                  \tag{AR.4}
$$
Here $T_{\pm l}$ denote (V.1), not separate physical fields. It is flat at the rim, extended by zero on the buried side. It is analytic on the open arm including its axis points. Its bandwidth in the collar is below $\lfloor\sqrt{N_{\rm in}}\rfloor$.

At the reference reading $s=R$ choose the sign so that the modulus of the **total** scalar coefficient at frequency $L_R$ at this point is at least
$$
       m_R=\exp[-R^{-1/2}-(d_* R+\sigma(R)) L_R] .                 \tag{AR.5}
$$
Such a sign exists by the triangle inequality, regardless of the previous coefficient. On real coordinates, and on all shifted charts through $d_{\max}$, the costs of (AR.4) in every fixed required norm are smaller than every power of $R$. Indeed the factor $e^{-\sigma L_R}$ cancels the corresponding shift growth and one retains $\exp[-1/\sqrt s-c L_R s]$. Differentiation costs polynomial factors in $L_R$ and $1/s$, absorbed by fractions of these two exponents; the minimum of their sum is at least $c' L_R^{1/3}$. Away from the collar use the compact bounds above, with the same conclusion. On the complex disk of Y9, $\Re(1/\sqrt s)\ge c/\sqrt{|s|}$ and $\Re s$ is bounded below by a positive multiple of $|s|^2$. The regularization exponent $\sigma$ is exponentially flat there by V1. Hence a fixed fraction of $\exp(-d_* L_R\Re s)$ remains even on $|\Im\theta|\le c_1\Re s$ for a sufficiently small $c_1>0$. For each fixed weight $|s|^{-A}$ and fixed derivative order, the bound is still superpolynomially small since $|s|^{-1/2}+c_2 L_R |s|^2\ge c_3 L_R^{1/5}$. Use the narrower disk margins for differentiating. These complex allowances are of the Y9 type, not the larger sector norm used for the separate central V profiles.

Consequently every fixed-order starting estimate of Y15–Y18 still holds. In particular at this already fixed working grade, the additional errors in the new reading and the old readings, in the actual shifted data norms, are superpolynomially small by the polynomial map estimates there. The actual seam rows and the three-control retuning satisfy the same assertion, by the finite smooth estimates. The two strict inverse conditions of Y14 persist by their polynomial margins for the new insertion. In the finite-band parts of Y15 the marker is part of the initial truncation with the required real derivative bounds and bandwidth. On subsequent, larger starting indices one can make the prescribed trigonometric truncations also on previously added markers, just as for the Y9 terms. Their absolute weighted convergence, smooth real bounds and smaller shifted strip estimates prove the same tail statements: at any fixed positive radius there are finite angular frequencies in each marker, and the angular order-$k$ tails on the real or narrowed shifted charts are bounded by the norm with any additional finite number of derivatives times the corresponding inverse power of the cutoff. The old infinite collection is only encountered as a final limit; each insertion starts with finitely many such markers. None of the unknown directions in the line operator needs to be changed.

It remains to control the much smaller quantity (AR.5) at the **end** of the iteration. During Y16 every line control, including those correcting a basis direction, has exactly zero value at $s=R$. For the new reading this follows from the zero there of the three radial profiles; for the older ones use (Y.20). The reservoir controls do not change the positive scalar. The only remaining changes in this finite-grade iteration are the central V controls implemented at $\delta=N^{-D_0}$. By V2–V3 their total contribution at $s=R$ in absolute value at step $N$ is at most
$$
              C N^B\exp[-c\sqrt{R N^{D_0}}] .                    \tag{AR.6}
$$
Here the constants are fixed at that grade and list before the insertion scale is sent to zero. Indeed the moments and jets at large argument decay by this exponential times fixed powers of the argument and logarithms, the amplitudes and bandwidth cost at most fixed powers of $N$ in Y15–Y16, and $R^{-1}\le N$. The regularized angular factors on the real surface have modulus at most one. Allowing larger fixed polynomial powers of $R^{-1}$ changes only $B$. Take $D_0>6$ as in V, enlarging the original lower bound if necessary before fixing the other exponents. For $N\ge R^{-4}$ the exponent in (AR.6) is at least $c N^{D_0/2-1/8}$. Even the sum over all integers from that starting value is $o(m_R)$. The finite-grade iteration does not re-truncate the whole updated scalar, only the solved central amplitudes; the truncations of line directions in the tail estimates are auxiliary estimates. Thus this bound concerns the actual updated graphs.

Now keep this $R$ fixed. Y17 allows the subsequent changes for higher grades in each prescribed finite norm to be made arbitrarily small, so require the total change at this reading to be less than $m_R/8$. At later insertions allocate summably small further changes of total size less than $m_R/8$ for this same scalar, alongside the previous requirements of Y18. These are finite lists of strict tolerances at every step. Make each new radius sufficiently small for the corresponding finite list including (AR.6). It follows that in the final smooth geometry for this member,
$$
            |\widehat P_{L_R}(R)|\ \ge\ m_R/2
$$
at infinitely many radii tending to zero. This violates (AR.3), since $\sigma(R)$ is exponentially flat, $R L_R\asymp R^{-3/4}$ and $R^{-1/2}=o(R L_R)$. The actual leading coefficient is nonzero everywhere by the preserved open low-order conditions of U, W and Y. In particular no completion can match. Applying this construction separately at each U member, with the initial tolerance margins in Y18, preserves the genuine doublet, jets, whole-face convergence, topology, and all the readings. No sign or value of a nonzero pressure discrepancy was put into a control. The additional choice is a constraint on the angular frequencies of the **wall**, and creates a corresponding obstruction; these selected examples should not be used to seek an exact completion with their envelopes fixed.
