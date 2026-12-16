# NPJ57-8. All algebraic orders of the cost gap miss the common smooth correction

This note separates two different signals of NPJ57-4 and NPJ57-5. In NPJ57-7 the identification of real-transfer channels is based on the earlier NOB-4 two-kernel mechanism. The extra information there concerns the sign and scaling of the full regularized cost, not a new qualitative identification of the adjoint defect.

For each wall take the pressure representers of a common angular functional
\[
             \mathcal L(z)=a z(d)+b z(-d)+\langle r,z\rangle ,
          \qquad r\in C^\infty(\mathbb S^2).
\]
Here a representer at $D$ means the unique Dirichlet trace dual reproducing $\mathcal L(P_Dh)$ on all $h$. In the matched case these include the actual wall pressures by NPJ57-1 and NPJ57-5. Let $\mathcal L_0$ denote the pole terms alone and let $G_D^\lambda(\mathcal L)$ refer to those representers. At every fixed $N$ one has
\[
   G_D^\lambda(\mathcal L)-G_D^\lambda(\mathcal L_0)
             =2\Re\mathcal L_0(r)+\|r\|^2+O_N(n^{-N}).              \tag{1}
\]
Consequently the gap $G_B^\lambda-G_A^\lambda$ changes by $O_N(n^{-N})$ under any common smooth correction. This also holds as a matrix by polarization of any fixed finite list of functionals. In particular even a full inverse-power asymptotic of this sharp positive gap cannot by itself establish the absence of additional illumination.

Indeed the optimal field $Z_D^\lambda[\mathcal L]$ depends additively on the representers. By the Euler identity and duality the two cross terms of the squared norm are $2\Re\langle r,Z_D^\lambda[\mathcal L_0]\rangle$. Against any fixed smooth test $r$, the Euler estimates of NPJ57-3 give
\[
                \langle Z_D^\lambda[\mathcal L_0],r\rangle
                         =\mathcal L_0(r)+O_N(n^{-N}).
\]
Center as there, truncate $r$ through $j_-$, and use the exponential error on this block. The smooth test has tail bounded by arbitrarily high inverse powers in the supremum and $L^2$ norms, absorbing $\|Z_D^\lambda[\mathcal L_0]\|=O(n)$. The same calculation with the bounded angular functional $\langle r,\cdot\rangle$ gives $\langle r,Z_D^\lambda[r]\rangle=\|r\|^2+O_N(n^{-N})$. This proves (1).

When $r=P_D h$ with an actual fixed outgoing datum on each wall, the error terms in (1) can also be bounded by $O(\sqrt\lambda\, n/\sqrt{\log n})$ for a fixed pole pair on the two nested bodies. For the cross term apply the Euler identity to the datum $h$ and use $\sqrt\lambda\|H_D^\lambda[\mathcal L_0]\|=O(n/\sqrt{\log n})$ from NPJ57-4, valid because the common pole functional is available at either wall regardless of matching. For the smooth term the error is at most $\lambda\|h\|^2$ by the spectral formula in NPJ57-7. In the actual pure experiment $r=2ik f$ is of this form since $f=P_D(-p|_{\Gamma_D})$. For its single positive pole $4\pi z(d)$ the constant $2\Re(4\pi r(d))+\|r\|^2$ is zero by $\Im(4\pi f(d))=k\|f\|^2$.

Thus the strict two-wall growth in NPJ57-4 is entirely compatible with a smooth mixed matching mechanism such as R998. In contrast the off-pole cross pairing of NPJ57-5 reads that smooth correction directly. Neither result supplies an argument that the matching eigenspace cannot contain the required pair.