# NSF50-1. Entire wall conductivity pencil, with real singular values retained

Fix the physical $k,d,p=e^{ikz}$ of the problem. All integrals and normals are three-dimensional. A meridian computation uses $2\pi\rho\,d\rho\,dz$ and $2\pi\rho\,ds$ with the regular axis condition. The following works on the full space and on the axial subspace in a putative match. It introduces auxiliary tests. No change to the real transmission problem at its actual parameter is intended.

Write $\Omega=B\setminus\bar A$, $V=\{v\in H^1(\Omega):v|_{\partial A}=0\}$ with $\langle v,w\rangle_V=\int_\Omega\nabla\bar v\cdot\nabla w$, $\gamma$ the trace on $\Gamma=\partial B$. Let $\Lambda f=p^{-1}\partial_{\nu_B}E(pf)$ for the exterior outgoing Dirichlet solution $E$ of $B$. Its far pattern in the $e^{ikr}/(4\pi r)$ convention is $Df$. Then
\[
    \Im\langle f,\Lambda f\rangle=c_0\|Df\|^2,\quad c_0=k/(16\pi^2),
    \qquad Df=0\ \Longrightarrow\ f=0.                              \tag{1}
\]
Use a conjugate-linear first argument. This is exterior Green flux with material normal and Rellich. Write $h=\bar p q_B=ik\nu_z-\Lambda1$ for the prescribed incident pressure in gauge, $\nu_z=d\cdot\nu_B$, and $f=\gamma^*h$. Set
\[
 \langle v,K w\rangle_V
 =-ik\int_\Omega(\bar v\,w_z-\bar v_z w)
        -\langle\gamma v,\Lambda\gamma w\rangle .
\]
The trace bound and Poincaré inequality give a bounded operator with
$\Im\langle w,K w\rangle_V=-c_0\|D\gamma w\|^2$. Define
\[
 W_\lambda=(\lambda I+K)^{-1}f,\qquad g_\lambda=\gamma W_\lambda,\qquad
 F_\lambda=F_B+Dg_\lambda,\qquad m(\lambda)=\langle f,W_\lambda\rangle_V.
 \tag{2}
\]
Here $F_B$ is the actual scattered pattern for $B$. The equation in the shell and outer condition are
\[
   -\lambda\Delta W_\lambda-2ik\partial_z W_\lambda=0,\qquad
   \lambda\partial_{\nu_B}W_\lambda+ik\nu_z g_\lambda=h+\Lambda g_\lambda .
   \tag{3}
\]
The interior trace on $A$ is zero throughout. At $\lambda=1$ the shell field is $U_A/p$ by gluing to the exterior total $U_B+E(p g_1)$, with full transmission of trace and conormal, followed by outgoing uniqueness. A match gives $g_1=0$ and $F_1=F_B$. The endpoint at large $\lambda$ has $W_\lambda\to0$, $F_\lambda\to F_B$ for every pair.

## Real line

The inverse exists in $\Im\lambda<0$ by the dissipative bound for both the operator and its adjoint, and
\[
 \Im m(\lambda)=|\Im\lambda|\|W_\lambda\|_V^2+
                                      c_0\|F_\lambda-F_B\|^2.          \tag{4}
\]
It exists in a neighborhood of each real $t\ne0,-1$. Indeed the gradient space decomposes orthogonally into zero traces on the two walls and harmonic lifts from $\Gamma$ with zero trace on $A$. In this decomposition $K$ is the orthogonal projection onto harmonic lifts plus a compact operator. The first-order volume term is compact by compact embedding of $H^1$ in $L^2$ on a bounded smooth shell and taking adjoints of the one-derivative forms. For the trace term use the harmonic lift energy $\langle g,N g\rangle$, $N$ the outer Laplace Dirichlet-to-Neumann map of this shell. $N+\Lambda$ has order at most zero. Indeed on a smooth wall the leading symbols of the inner and outer Dirichlet-to-Neumann maps with the same material normal are $|\xi|_\Gamma$ and $-|\xi|_\Gamma$, obtained from the decaying half-space harmonic solutions. The separated other wall, the exterior radiation prescription, the Helmholtz zero-order term and the smooth phase conjugation do not affect these principal symbols. Equivalently this is the local elliptic Dirichlet-to-Neumann calculus. Thus the error from $H^{1/2}$ to $H^{-1/2}$ is compact. This proves Fredholm index zero away from the two exceptional points.

For every real $t\ne0$, a kernel vector has zero outer trace by (1) and then both zero Cauchy data on $\Gamma$ by (3) with zero forcing. The shell equation is conjugate by $e^{ikz/t}$ to the scalar Helmholtz equation at wavenumber $|k/t|$. Hence this vector vanishes. At zero the same trace argument and the volume equation give $\partial_z W=0$, and the two zero traces allow extension by zero, so again $W=0$. These are injectivity statements at $0,-1$. They do not assert a bounded inverse there. Internal Dirichlet resonances at the other real parameters require no regularization of (2).

## Exact scalar measure and the slope at an actual match

The positive harmonic function $\Im m$ on the lower half-plane has the Poisson representation with finite measure of total mass $\|f\|_V^2$ in the Cauchy-transform convention. Indeed $m(\lambda)=\|f\|_V^2/\lambda+O(\lambda^{-2})$ at infinity, and the Herglotz formula first eliminates the linear coefficient and then gives the mass by monotone convergence. The boundary representation is absolutely continuous except possibly at $0,-1$ by analytic resolvent continuation. There is no atom there either. For $s$ either exceptional point, $y W_{s-iy}$ stays bounded in $V$. Every weak subsequential limit is killed by $sI+K$, hence is zero. This shows $y\,m(s-iy)\to0$. Consequently
\[
  m(\lambda)=\frac{c_0}{\pi}\int_{\mathbb R}
                  \frac{\|F_t-F_B\|^2}{\lambda-t}\,dt,\qquad
  \frac{c_0}{\pi}\int_{\mathbb R}\|F_t-F_B\|^2\,dt=\|f\|_V^2.            \tag{5}
\]
The decaying behavior at infinity removes the remaining real constant. Signs in (5) refer to the lower half-plane.

At a true match $W_1\ne0$, $(K-K^*)W_1=0$, and $m(1)=0$. Thus
\[
 m'(1)=-\|W_1\|_V^2,\quad
 \|W_1\|_V^2
     =\frac{c_0}{\pi}\int_{\mathbb R}\frac{\|F_t-F_B\|^2}{(t-1)^2}\,dt
     =2k^2\|U_A\|_{L^2(\Omega)}^2.                                    \tag{6}
\]
The derivative follows directly using $(I+K)^*W_1=f$, and the integral from (4),(5) at $1-iy$ by dividing by $y$ and using the simple analytic bound $F_{1-iy}-F_B=O(y)$. For the last equality integrate the ordinary Dirichlet energy and use zero integrated longitudinal momentum, by testing the conserved current of the Dirichlet eigenfunction against $z$. No truncated shell expansion appears. The signed integral with denominator $1-t$ in (5) vanishes at a match. Equations (5),(6) do not force a contradiction by themselves.
