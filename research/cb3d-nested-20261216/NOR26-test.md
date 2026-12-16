# NOR26-F2. The terminal angular data admit every finite bipartite incidence graph in an abstract model

This tests only the terminal order and analytic phase constraints in NOR26-1, NOR26-2, even with disk-valued holomorphic coordinates, fixed physical-scale starts and radial square roots. It is **not** a construction of real wall ovals, a fixed pair of physical profiles or a solution of the Helmholtz problem.

Given a finite bipartite graph choose an odd integer $N_0$ sufficiently large. Label its red vertices by distinct integers $k_j=0\bmod4$ and its blue vertices by distinct integers $k_j=3\bmod4$, all in $[0,2N_0)$, with every blue label greater than every red label. Put $\theta_j=k_j\pi/N_0$ and for $n\to\infty$ set
\[
 \ell_n=1/\log(n+3),\qquad \Phi_n(z)=\ell_n/z,\qquad
 N_n=(4n+1)N_0,\qquad f_{+,n}(z)=f_{-,n}(z)=z^{(N_n-1)/2}.
\]
The two analytic functions are coefficient-reflected, have norm one, and on every $|z|\le C\ell_n$ are bounded by $e^{-n/2}$ for sufficiently large $n$. Let $\xi$ be planar Brownian motion in the unit disk started at $\ell_n/x_*$ for fixed $x_*\ne0$. Follow
\[
 z_j=e^{i\theta_j}\xi,\qquad x_j=\Phi_n(z_j).
\]
In physical scale this is the single holomorphic germ with $x_j=e^{-i\theta_j}X$ based at $X=x_*$ independently of $n$. The radial marks $r_{ij}=e^{-i(\theta_i+\theta_j)/2}X$ satisfy $r_{ij}^2=x_i x_j$. The exceptional point $\xi=0$ is polar. Both the given synchronized motion and each projected motion are conformal Brownian motions up to time change. Every coordinate reaches its circle at the same instant; at the endpoints $|x_i-x_j|\ge c\ell_n$ for distinct vertices. All low-degree holomorphic moment relations from the martingales hold.

For every edge directed from red to blue the positive angular increment is $\Delta=(k_j-k_i)\pi/N_0$, and
\[
   f_{\sigma,n}(z_j)/f_{\sigma,n}(z_i)
     =\exp(i(N_n-1)\Delta/2)
     =-i\exp(-i\Delta/2)
\]
at the terminal circle. The reverse increment gives the same rule since $2N_0-(k_j-k_i)=3\bmod4$. These phases have modulus one on the entire boundary. All the orientation, cyclic parity, narrow depth, phase concentration, anti-independence and radial-mark consistency tests of NOR26-1 and NOR26-2 are therefore simultaneously met in this model. No independent-angle assumption can replace actual control of the terminal coupling.

The model omits essential physical requirements. In particular the incidence germs $x_j=e^{-i\theta_j}X$ give real-slice rays in the coordinates, not compact real ovals. The functions $f_{\sigma,n}$ vary with $n$ and are not supplied by a common fixed physical continuation and its normalizing factors. The first-height projection would not have the required escaping growth. The example refutes a contradiction from these angular conditions by themselves. It makes no claim that the same angular alignment can hold for the real meridians.
