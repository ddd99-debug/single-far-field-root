# NFA53-5. A simultaneous shell and exterior test at the exact pure threshold

Use the actual nested match and notation of NFA53-1,2,4. Let $W$ denote the meridian exterior of $B$, and $\Omega$ the meridian shell in formulas for the stress. Write $F=F_\infty$, $E=F/|F|$. Here $\Im F>0$ by the physical optical identity and nonzero scattering. For $\alpha\ne1$ put $r=|\alpha-1|$, $n=(\alpha-1)/r$, $n^\perp=in$. Define a continuous piecewise smooth correction
\[
 \Phi(\alpha)=
 \Im(\bar\alpha F)\arg_{(0,2\pi)}(\bar E\alpha)
  -\Im(\overline{\alpha-1}F)\arg_{(-\pi,\pi)}(\bar E(\alpha-1)).
\]
Extend each product by zero on its own cut. For $C\ge\mathscr P$ from NFA53-2 and any $\beta>0$ put
\[
                   Q=D_B+\Phi-C/r+\beta\log r .
\]
It tends to $-\infty$ at 1, even at $C=\mathscr P$. For $C<\mathscr P$ it is unbounded above at 1 in all directions instead. This is a test calibrated to the prescribed incident wave. For mixed incident corrections the cubic pole is the different one of NFA53-3.

Take a closed disk $L$ centered at 0 containing 1 and the support of $D_\Omega$ strictly inside. Choose $\alpha_*\ne1$ with $d_*=D_\Omega(\alpha_*)-D_\Omega(0)>0$, possible by NFA53-4. For every $\lambda>0$ satisfying
\[
                    \lambda(\sup_L Q-Q(\alpha_*))< d_*               \tag{1}
\]
there is a nonempty open disk in $L$, off both cuts, 0 and 1, of simultaneous regular values with $D_\Omega>D_\Omega(0)$. There, for some fixed $\varepsilon>0$,
\[
 \boxed{\quad
 4\pi^2(\mathcal S_\Omega+\lambda\mathcal S_W)+\varepsilon I
 \ \le\ \lambda\left[
    \frac C{r^3}(2I-3nn^t)-\frac{\beta}{r^2}(2nn^t-I)
    -\frac{\Im F}{r^2}(n(n^\perp)^t+n^\perp n^t)\right].\quad}          \tag{2}
\]
The two densities on the left are evaluated over **all** the actual inverses in their respective regions. In particular, assigning weights $a_i=1$ for shell inverses and $a_i=\lambda$ in the exterior, one gets
\[
 k\sum_i a_i \rho_i^2\operatorname{sgn}J_i
     \ \ge\ \sum_i a_i \rho_i\,\frac{|X_i^t n|^2}{|J_i|}
            +\frac{\lambda(C/r^3+\beta/r^2)+\varepsilon}{4\pi^2}.    \tag{3}
\]
Inequality (1) gives a nontrivial interval of weights for each fixed choice of $C,\beta,L,\alpha_*$. It is a sufficient condition for this test, with no uniform lower bound on that interval inferred from the CB hypotheses.

## Proof

Locally outside the cuts, $\Phi$ equals
\[
 \Im(\bar\alpha F)\arg(\alpha/(\alpha-1))+\Im F\arg(\bar E(\alpha-1))
\]
up to an affine function with suitable determinations. The cofactor of the second angle's Hessian is $(n(n^\perp)^t+n^\perp n^t)/r^2$. The two cuts are $L_0=\{sE:s\ge0\}$ and $L_1=\{1-sE:s\ge0\}$. On either cut the jump in the derivative normal to the cut, from the negative to the positive side in direction $iE$, is $2\pi |F|$. Indeed the coefficient $\Im(\overline{\alpha-c}F)$ is $-|F|v$ in the normal coordinate $v=(iE)\cdot(\alpha-c)$, and the angles change by $-2\pi$ and $+2\pi$ respectively, with the second product subtracted. Formula (2) of NFA53-1 therefore gives off 0 and 1
\[
 \operatorname{cof}D^2(D_B+\Phi)=4\pi^2\mathcal S_W+
   \frac{\Im F}{r^2}(n(n^\perp)^t+n^\perp n^t)+
   2\pi|F|EE^t(\mathcal H^1|_{L_0}+\mathcal H^1|_{L_1}).             \tag{4}
\]
This computation uses the actual spherical limit and the exact forward period, including the slit if $B$ misses the axis.

For compact targets away from 0 and 1, the signed density $w_*(KJ\,d\rho dz)$ of the exterior is locally bounded by the vertical winding proof of NFA53-4. For detail, use a square $[0,R]\times[-R,R]$ with $R$ so large that the nonaxial outer three edges and all more remote points map into a small disk centered at 1 disjoint from the compact targets. Complete each upward segment at fixed radius by connecting both endpoints to 1 inside this disk, and extend $w$ by zero in $B$. This closes the path with the same degree as the other three edges in the reversed rectangular orientation. A constant target value along a nontrivial vertical fluid interval would propagate by real analyticity to the finite wall endpoint or to infinity, hence would equal 0 or 1. The finite derivative-box argument of NFA53-4 now applies also to this compact preimage, with a uniform cost for the two closing segments. The signed square-radius density is bounded by the resulting winding integral (4) there. This argument only closes the paths of $w$, leaving all periods of the primitives intact.

Consequently $D_B+\Phi$ is locally semiconvex on the twice punctured plane. The positive energy measure and the two positive jumps in (4) can only increase the Hessian lower bound, since taking the cofactor preserves positivity in dimension two. The elementary identities
\[
    \operatorname{cof}D^2(r^{-1})=(2I-3nn^t)/r^3,\qquad
    \operatorname{cof}D^2\log r=(2nn^t-I)/r^2
\]
then prove the same local semiconvexity for $Q$. By NFA53-2 the logarithm excludes the point 1 even at the exact cubic threshold.

By (1) the function $D_\Omega+\lambda Q$ at $\alpha_*$ is strictly larger than its supremum where $D_\Omega\le D_\Omega(0)$ on $L$. This excludes 0 and the whole boundary. A positive sufficiently small quadratic tilt and a sufficiently small open ball of affine perturbations keep every maximum on a common compact set off 0 and 1 where $D_\Omega>D_\Omega(0)$. The supporting-plane argument in NFA53-4 gives a set of contacts of positive area. The two cuts, the two axis images and all critical values in the two regions have zero area. Choose a contact outside these sets. Compactness of both inverse lists away from the excluded values gives a neighborhood of smooth inverse sheets, possibly empty in a region. The Hessian of the unperturbed combination is strictly negative definite at the contact with a margin from the quadratic tilt. Taking cofactors in the sum of (4) and NFA53-1 (4), and shrinking the neighborhood, gives (2). Testing in direction $n$ gives (3).

If the contact in the unrestricted test has no shell inverse, $D_\Omega$ may be affine in an omitted bounded component. The following additional choice ensures a genuine shell inverse. Choose a point of NFA53-4 with negative definite shell Hessian, and restrict $L$ instead to a sufficiently small closed disk about that point. Subtract the tangent affine function of $D_\Omega$ at its center. The resulting function has a uniform quadratic drop on the boundary. Replace (1) by the corresponding strict gap condition for this disk and that affine subtraction. The same argument applies to this restricted test, and the shell inverses now persist throughout it. In the unrestricted test (1) no lower bound on either separate inverse count is asserted. In particular the main inequality is a necessary simultaneous stress test. By itself it does not rule out a real match, and it does not turn a small weight into a prescribed weight such as 1.