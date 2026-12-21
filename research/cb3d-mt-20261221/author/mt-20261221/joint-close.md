# Putting the common positive weights on one physical wall

## 1. Measurement set and total cost

We use precisely the nodes of cost6-joint (J1)–(J2) including both endpoints. The common $M$ is chosen large before $r$ and the final physical $r>0$ small afterwards. These are parameters of the proof; the actual physical schedule is the one stated, with $P,D,e_m$ unchanged. For the selected set of indices $\mathcal J_m$, the weight is
$$
 W_m=\sum_{j\in\mathcal J_m} j^{-\alpha_m/3}.
$$
It has a useful precise asymptotic in addition to (J4):
$$
                 \lim_{m\to\infty} W_m=2^{-1/3}\pi r^2 .          \tag{J11}
$$
Indeed as $m\to\infty$, uniformly on that entire selected direction,
$$
 j_i^{-\alpha_m/3}
        =(1+o(1)) 2^{\alpha_m/3}(r\gamma_m)^{\alpha_m} n^{-\alpha_m/2}.
$$
This follows directly from rounding and $n\ge\exp(m^{5/4})$. The exponent satisfies $\alpha_m=\pi/\arccos(\gamma_m^2)=2+(4/\pi)\gamma_m^2+O(\gamma_m^4)$. Write $b_m=\alpha_m/2-1$, and $N_m=\lceil\exp(\max(M^2,m^{5/4}))\rceil$. The integral bound on the sum from $N_m$ to infinity is $N_m^{-b_m}/b_m+O(N_m^{-1-b_m})$. Here $b_m\log N_m\to0$, $\gamma_m^2/b_m\to\pi/2$ and $(r\gamma_m)^{2b_m}\to1$. This proves (J11). Even if one takes only $N_m\le n\le\exp(m^3)$ for all sufficiently large $m$, the same limit holds, since $b_m m^3\to\infty$.

For fixed $m$, as $H_1\to\infty$,
$$
          \#(\mathcal J_m\cap[1,H_1])
                    \sim 2^{2/3}(r\gamma_m)^2 H_1^{2/3}.          \tag{J12}
$$
This is the same rounding estimate at fixed $m$ with $n\to\infty$, counting the successive integers starting at $N_m$. Thus even the sum of **squared** physical radii on each ray diverges, whereas none of the separate critical sums diverges. In fact (J3) gives $\#\{i:j_i\le H_1\}\le C(1+r^2 H_1^{2/3})$ over all directions together.

## 2. Simultaneous physical correction and a freely postponed second-phase failure

We specify the changes to square.md. Use its §2 polynomial test space and weight, replacing its §§1–2.2 group selection and inversion by (J1)–(J10). The harmonic dual formula itself is valid as proved there with (J7)–(J8). The exception removal in §2.3 uses exactly the two Gaussian functions retained in cost6-joint. By (J5) the entire bound (S3) holds independently of sufficiently small $r$. By (J3) the sums over groups ordered by increasing $\rho_i$ have $\rho_i\ge c\sqrt i$ in that order. Thus square §§3–6, including the common smoothed transform (S7), the cutoff at $\epsilon S$ in (S10) and the inverse (S15), apply to these groups. To check possible dependencies: the derivatives for a difference of the two terms of a group are on its one direction, and $\rho$ throughout the difference lies between its two endpoints and is comparable to the first by (J2). The exponential damping of (S6) is uniform for that entire interval since $c_m\ge\cos(\pi/12)$ and $s_m=\gamma_m$ is real. Neither that estimate nor the quadrant test uses spacing of the $s^2$ values of different groups. Grouping is used **before** each estimate on the coefficients. The radial dilation and the nonlinear estimates of square §6 are for the whole test norm, so the number of groups per integer $n$ causes no further loss.

For the finite start, replace the special central reading of square by the nonzero arc in arbitrary §1; that proof uses only the finite prefix, pressure coordinates, independent reflected test and finite receiver construction. The square proof uses no exact central target in its infinite correction. Retain the same auxiliary finite-dimensional spectral matrix, the same three real low pressure levels of the Kelvin correction and the full finite prefix of complex minus readings. The wording "three levels" here means degrees $0,1,2$ of the pressure, not three real numbers.

Here is additional freedom in this finite step. Let $l\ge1$ be any fixed integer. In the $Y$ chart let $q_A$ be the physical pressure into the fluid. We can impose exactly, after the final correction,
$$
     T_{2l}(\Im q_A-\Re q_A)=\sigma_l u^{2l},\qquad
              \sigma_l=\sin(l\pi/2)-\cos(l\pi/2)\in\{1,-1\}.    \tag{J13}
$$
Here $T_{2l}$ includes degree $2l$. Use all coefficients on the left as auxiliary coordinates, in place of the original imaginary constant and first derivatives. At the finite regular start, first take the real pressure prescription of §4 of kelvin.md with the square modification through degree two and finite order $d_0>2l$. This is compatible with the leading $au$ jet. Indeed the regular radial solution with this leading harmonic has the required parity and its pressure has no term of degree two. Then prescribe the imaginary coefficients to be the chosen real ones plus the target polynomial, allowing small independent changes in the auxiliary coordinates. The finite pressure response and plate spanning proof works with all these complex pressure coordinates, by including the independent monomials through $d_0$ and projecting to the required real and imaginary entries. Passing to the differences is a fixed invertible triangular change before projection. The arc correction and the finite spectral shifts do not reduce this rank. This leaves (J13) as a final constraint on the **actual difference**, allowing the higher compatible real entries to change in the infinite correction.

Choose the fixed regularity order for the geometric estimates first, large enough also for the physical pressure in $C^{2l}$, using the fixed-order elliptic and pullback bounds of edge-exact. Choose the wall height power $m_{\rm wall}$ larger than this differentiation loss plus ten. Then choose $d_0\ge3m_{\rm wall}+20$ also above $2l$. The exponent called $m$ in the Kelvin wall correction is $m_{\rm wall}$ here, never the ray index. Initial finite calibration and the analytic approximation off the pole use these fixed orders. By (S15) and the differentiated Kelvin height formulas, the infinite displacement in each required initial fixed norm of order $j$ is $O(r^{m_{\rm wall}-j})$ on the control ball. Thus the errors of the actual auxiliary coordinates, including the **difference** in (J13), are small uniformly there. Their dependence at the contracted solution is continuous by the same fixed-order convergence and the continuous parameter argument of the Kelvin proof. The true low real graph and error estimates of square §6 only use the initial real rows. The final finite Brouwer step therefore resets exactly the new auxiliary variables together with the spectrum and prefix. The arc margin and independent reflected test persist.

This gives one legal material satisfying all the indicated equalities, for one sufficiently small positive $r$. The entire schedule and both endpoints are used in the infinite contraction at once. No constant from a choice of a new material as $m$ increases enters (J11). The shape has its complete smooth wall and connected own exterior, and a single exposed orthogonal crossing curve, so its mirror has positive symmetric difference from it. All the other real receiver properties follow on precisely this body by the supplied finite and infinite physical arguments.

To read the independent phase, the pressure in the flat chart has the same Taylor series as $\partial_a U_A$ there. The field $\Im U_A-\Re U_A$ is zero formally on $a=0$. By (J13) its first nonzero homogeneous term is
$$
             \sigma_l\,\frac{\Im(u+i a)^{2l+1}}{2l+1}.
$$
The expression is harmonic and has the specified Cauchy polynomial, and the Helmholtz recursion determines all lower orders. On the mirror $a=u=t/\sqrt2$, applying $\partial_x=(\partial_u-\partial_a)/\sqrt2$ gives $t^{2l}/\sqrt2$, since $\sigma_l^2=1$. Using the complete formal real zero, we obtain
$$
       \partial_x\Im U_A(0,t,s)
           =t^{2l}/\sqrt2+O((|t|+|s|)^{2l+1}).                    \tag{J14}
$$
Here $t$ and $s$ are physical displacements from $P$. In particular the other phase is strictly positive with a uniform multiple of the radius to power $2l$ throughout all sufficiently small real samples in the aperture $0\le\lambda\le\pi/12$. The size of this small neighborhood may depend on the fixed finite prefix and $l$. The complex mirror-normal derivative jet vanishes through order $2l-1$, and fails at order $2l$. The construction uses this choice to stress-test the real rows. No additional incident wave, or point-dependent phase rotation, has been made.
