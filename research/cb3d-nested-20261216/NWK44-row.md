# NWK44-4. Uniform transfer of the full record rate to moving real rows

Under NWK44-1,2 let $0<A<B<\infty$ and $J\Subset(-1,1)\setminus\{0\}$. For any fixed $M_0>0$,
\[
 \sup_{\mu\in J}
   \#\{n:Am\le n\le Bm,\ |S_n(\mu)|\le M_0/m^2\}\le C_{A,B,J,c,M_0}.
                                                                        \tag{1}
\]
In particular for every real row in $J$, even if the row is changed as the frequency window moves, **all but a bounded number** of the record modes survive with at worst a polynomial extra cost.

Here are details of the small-value estimate. Put $\theta=\arccos\mu$, $N=n+1/2$, $a(\theta)=(c^2\sin(2\theta)+\cot\theta)/8$. This last factor is bounded away from zero on the chosen compact set. The initial normalization in NWK44-2 (2) and the $L^2$ normalization differ by factors bounded above and below by positive constants, by (3) of NWK44-1 at $\pi/2$ and parity. All errors in (2) of NWK44-2 are uniform on the present fixed compact angular range. Therefore every selected small value gives an integer $l_n$ with
\[
                 N\theta-3\pi/4-l_n\pi
                            = a(\theta)/N+O(m^{-2}).                \tag{2}
\]
If no two selected indices have a gap $q\le\varepsilon m$, their count is bounded for any fixed choice of $\varepsilon>0$. Otherwise subtract these two formulas. With $p$ the corresponding difference of integers, this gives
\[
                |\theta-\theta_0|\le C/m^2,\qquad \theta_0=\pi p/q.
\]
The constant is independent of $\varepsilon$ since the difference of the main reciprocals is $O(q/m^2)$. At every selected $n$ the number $N\theta_0-3\pi/4-l_n\pi$ is thus $O(1/m)$ and a multiple of $\pi/(4q)$. Choose $\varepsilon$ small enough to force exact zero for all of them. By (2),
\[
                   N^2(\theta-\theta_0)=a(\theta)+O(1/m).
\]
Hence $|\theta-\theta_0|\gtrsim m^{-2}$ for $m$ large. Subtraction at any two selected indices now shows their difference is $O(1)$. This proves (1).

For the physical kernel, denote
\[
    k_n(\mu)=\int_{-1}^1 K(\mu,\nu)S_n(\nu)\,d\nu
                  = b_n S_n(\mu)/S_n(1).
\]
Then at every fixed $\mu\in(-1,1)\setminus\{0\}$,
\[
              \limsup_{n\to\infty}\omega_n^{-1}\log|k_n(\mu)|=-R,
\]
with the *same* $R$ as at the physical axis. More precisely, on any of the relative windows of NWK44-1 (2) and any row $\mu_m\in J$ the inequality
$|k_n(\mu_m)|\ge C' m^{-5/2}|b_n|$ holds outside a uniformly bounded number of indices. This uses $|S_n(1)|\asymp\sqrt{\omega_n}$. To see equality of rates, the proof of NWK44-1 §3 permits any fixed exponential decrement, however small, with its own positive fraction. Let the decrement decrease to zero. The upper bound follows from the uniform interior mode bounds. At the central row $\mu=0$ there is an exact parity loss, but
\[
             |k_n(\mu)|+\omega_n^{-1}|k_n'(\mu)|
                    \ \ge\ C_J |b_n|/\sqrt{\omega_n}
\]
on any compact $J\Subset(-1,1)$, including zero, directly by (3) of NWK44-1 and the bounded nonsingular angular change.

For a compact return one may choose its enclosing interval with center outside its range of $z$ by extending the interval sufficiently far on the unbounded side. Then neither square coordinate can approach zero on that return, since $\mu\nu=(z-z_0)/L$. Away from coordinate endpoints the same estimate holds along the moving row. The unbounded end is not needed for the arithmetic estimate (1) but is essential to the physical rate conclusion. The real-variable test reads an entire row, not a single evaluation on that row. Thus no implication from the value $K(\mu,\nu(\mu))=0$ to vanishing of these coefficients is supplied. The proof is also not an estimate for complex row displacements.
