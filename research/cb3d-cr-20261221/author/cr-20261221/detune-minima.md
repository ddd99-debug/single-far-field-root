## DT6. Interpretation and proof concerning the minima

All path estimates and the positive minima statements above hold for the four-power impedance in the specified geometry. Whether its three minimizers coincide is not used. The phrase "need not coincide" concerns **existence** of choices in the larger allowed class of fixed impedances. Here is that additional proof, using the obstruction for the relevant family.

Start with the four-power impedance and a sufficiently late fixed anchor. Let $P_2$ denote the minimizer of $X_2$. Its computation does not involve any impedance. At $P_2$ the full loss for the Robin experiment is positive by the housing exclusion in Z (or by BF on the indicated controlled U members). In the notation $V_{ij}=\int g_i\gamma v^{(j)}$ for the two actual Robin inputs, this implies $V\ne0$. It is complex symmetric by bilinear testing in the two solutions and transpose symmetry of $C$. For $D=\mathrm{Id}$ the non-normalized identity direction, put $A=\partial_D V$ at $P_2$. By (DT.8), replacing the tests $N_k$ by $g_k$ at cost $O(d_j)$, and DT3's derivative bounds between zero and $P_2$, we have
$$
                       A=-\mathrm{Id}+O(a+d_j).
$$
Indeed $|P_2|=O(d_j)$ by DT4. Hence $AV+VA\ne0$, as the error from $-2V$ in operator norm is at most $2\|A+\mathrm{Id}\|\|V\|$. Choose a real unit vector $x$ with $x^t(AV+VA)x\ne0$ by complex symmetry and polarization.

Consider the analytic comparison of fixed prescriptions $C_\epsilon=C+\epsilon\zeta(h\otimes h)$, $h=\sum x_i g_i$, with $\zeta=1$ or $i$ and small real $\epsilon$. This notation is local to DT6 and does not alter the four-power coefficient. The real and imaginary parts are symmetric with uniform operator bounds, and imaginary coercivity persists for small parameters by the uniform data bounds. The variation at zero is $\partial_\epsilon V=-\zeta Vx x^t V$ by differentiating the weak equation, or directly by expressing the new load as the old one plus a scalar times $h$. The actual inverse is smooth in the matrix controls and this parameter, so
$$
        \partial_\epsilon\partial_D\Phi=\Im\big(\zeta x^t(AV+VA)x\big)
$$
at zero and $P_2$. One of the two choices gives a nonzero number. Thus one can choose the fixed impedance arbitrarily close to the original one with $\partial_D\Phi(P_2)\ne0$. Its minimum differs from the physical trace minimum. The uniform estimates persist with a common possibly smaller ball and large-index threshold, since in DT2–DT5 bounds for this prescription use only the common operator and coercivity bounds. The prescription is chosen **before** the starting body and remains unchanged on its whole path. This proof uses no decrease caused by changing an impedance along the path.
