# NWK44-5. Exact finite jets of the two-phase compact model with one prescribed plane, pure outgoing remainder and the lossless optical identity

This is a **countertest to finite verification** on the compact return. It is not a sound-soft obstacle construction. It imposes the physical differential equation and both radiation signs off one fixed interior source point, the exact unit plane and the scalar optical theorem. There are no two actual walls in the construction.

Fix the real compact return and $k$ in NWK44-2 §3. Denote by $U_*$ the entire pair written as the single complex field $B_3+iB_6$. Take a compact interval $I$ containing the full real characteristic range of this return in its interior. Fix any finite list of derivative evaluations, to arbitrary finite orders, at both poles and at any chosen points on the closed return, including its characteristic turns. One may include evaluations anywhere on the real Wick region $z\pm H\in I$, and the corresponding near-axis real-radius jets. Then there is a sequence
\[
       U_N=e^{ikz}+s_N,\qquad
       s_N=e^{ik|x|}a_N(\widehat x)/|x|+O(|x|^{-2})
\]
of genuine axial Helmholtz solutions away from one common axial point with all of the following properties.

* All listed jets of $U_N$ agree exactly with those of $U_*$. Their conjugate data agree as well, with the opposite radiation sign. On the full compact Wick region $U_N\to U_*$ with all fixed derivative orders.
* The only incident wave is the prescribed one. The analytic far coefficients are nonzero and satisfy the exact scalar lossless identity in this normalization
\[
             \Im a_N(d)=\frac{k}{4\pi}\int_{S^2}|a_N|^2\,d\widehat x.
                                                                        \tag{1}
\]
They tend to zero even in every fixed $C^m$ norm. The functions also meet NWK44-1 and NWK44-4 on every chosen subinterval of the upper real access. In NWK44-1 the wall was used only to exclude the identically zero scattered field, already excluded here.
* The full return (3) of NWK44-2 is not a common zero arc of any of them. Thus even the prescribed two-phase jets and the angular rate restriction are insufficient as finite tests.

## Multipoles with almost no far radiation

Choose $z_s<\min I$ and write $R_s=|x-z_s d|$, $w=(z-z_s)^{-1}$. The solutions
\[
        M_j=\frac{(-1)^{j-1}}{(j-1)!}
                (\partial_z-ik)^{j-1}\frac{e^{ik R_s}}{R_s},
                         \qquad j\ge1
\]
have upper axial traces $e^{ik(z-z_s)} w^j$. On the sphere their far coefficients are
\[
             A_j(\widehat x)=e^{-ik z_s\widehat x_z}
                   \frac{(ik(1-\widehat x_z))^{j-1}}{(j-1)!}.
\]
These follow by ordinary differentiation, including the factorial in the axial formula. Thus $A_j(d)=0$ for $j\ge2$, and every fixed derivative norm admits a bound $C_m(1+j)^m C^j/(j-1)!$.

We give an approximation on the axis that is uniform on a complex tube. Map $I$ to a positive real interval in $w$, and choose two concentric disks centered at its midpoint with radii $r<r'$ greater than its half-length and smaller than that midpoint. Both avoid zero. Any target trace $F(z)$ holomorphic on the corresponding larger closed disk after substitution can be approximated on the smaller by the trace of
\[
                   P_N[F]=\sum_{j=N}^{N+\lfloor C_1 N\rfloor} c_j M_j ,
                   \qquad |c_j|\le C_F e^{C_2 N},                    \tag{2}
\]
with exponentially small error $O_F(e^{-N})$. Indeed expand
$w^{-N}e^{-ik/w}F(z_s+1/w)$ at the midpoint up to degree $\lfloor C_1N\rfloor$, then multiply the polynomial by $w^N$. Its error after the multiplication is bounded by a constant times
\[
   \left(\frac{\max_{D_r}|w|}{\min_{D_{r'}}|w|}\right)^N
                     (r/r')^{\lfloor C_1N\rfloor}.
\]
Choose $C_1$ large. The same Taylor bound and the binomial expansion at the midpoint give the exponential bound on the monomial coefficients. By the factorial in $A_j$, these approximants have exact zero forward value for $N\ge2$ and all their fixed far derivative norms are bounded by $\exp(-N\log N+O_m(N))$ for a fixed target. The construction is linear in the target.

## Exact finite interpolation

Let $\Lambda$ send an axis trace on the smaller disk to the listed values by the actual N116 interval formula. The map is complex linear and continuous in the uniform norm on that disk, by its margin about $I$, Cauchy estimates and the integral kernel. Real-radius derivatives at the axis are the corresponding substitutions of the even Wick jet. It is enough to use traces coming from functions on the enlarged disk. Choose finitely many such traces $F_i$ whose images form a basis for the finite-dimensional range. The images of the approximants (2) to $F_i$ converge to that basis, hence remain a basis with uniformly bounded inversion for all large $N$. Add to $P_N[F]$ a linear combination of $P_N[F_i]$ cancelling its jet error exactly. This costs coefficients $O_F(e^{-N})$ in that finite combination and retains (2), the uniform trace convergence and the superexponential far bound. Denote the corrected approximant by $Q_N[F]$.

Choose $F=U_*(0,z)-e^{ikz}$ to obtain an outgoing field $s_N^0=Q_N[F]$. Its far coefficient $a_N^0$ is nonzero for all sufficiently large $N$ by the convergence to the nonzero trace difference and independence of the far polynomials $A_j$, yet $a_N^0(d)=0$. The trace convergence implies convergence on the full Wick region including derivatives, by the same buffered integral formula.

## Exact optical adjustment

Put $M=i e^{ikz_s}M_1$, whose far coefficient has value $i$ at $d$. Define
\[
       D_N=M-Q_N[M(0,\cdot)] .
\]
Its listed jets are zero and its near-axis and Wick values tend to zero with all fixed derivatives. Its far coefficient $b_N$ is bounded in each fixed derivative norm and $b_N(d)=i$. With $s_N=s_N^0+\tau D_N$ for a real $\tau$, equation (1) is
\[
                  \tau=\frac{k}{4\pi}\|a_N^0+\tau b_N\|_2^2 .
\]
At zero the right side is strictly positive. At $\tau=2(k/(4\pi))\|a_N^0\|_2^2$ it is strictly smaller than the left side for all large $N$ because $\|b_N\|_2$ stays bounded and $\|a_N^0\|_2\to0$. A positive root in between gives all assertions. With the FF4 convention the far field is $4\pi a_N$. No operator-level scattering unitarity has been imposed.

Each field has the genuine nonzero compact-source radiation on the selected end, so the spectral proof in NWK44-1 and the horizontal test in NWK44-2 apply verbatim. This forbids the full ellipse. The model does not establish any analytic zero wall, shell resonance or exact identical far fields for obstacles. It specifically tests attempts that retain only finitely many jets of the two links and the scalar optical sign.
