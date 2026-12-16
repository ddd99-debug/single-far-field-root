# N110. A sharp distinction between wall densities and spatial dipoles on a characteristic release

This calculation uses 71-NU1 for the change of variables, with the two real frequency signs, and is motivated by 76-RL1, 76-SD1, 76-SD2 and 76-TR4 (original records in release76.txt). It addresses a potential way of constructing a separating test. No new illumination or new physical freedom at either obstacle is tacitly permitted.

Use any genuine smooth strict shell $\Omega=B\setminus\bar A$, and a scalar Dirichlet eigenfunction $\phi$ at $k^2>0$. There is no simplicity or reality assumption. Take $z=d\cdot x$, transverse coordinates $x_1,x_2$, and define
\[
 D=-i\nabla,\quad R=D_z,\quad D_\pm=D_1\pm iD_2,\quad Q=D^2=-\Delta,\qquad
 w=e^{-ikz}{\bf1}_\Omega\phi,\qquad h=(Q+2kR)w .
\]
Thus $w\in H^1$ is compactly supported and $h$ is the full demodulated conormal measure on the two walls with signs B minus A in material conventions. Use the positive Pauli projector $P_\theta=(I+\sigma\cdot\theta)/2$ and $e_2=(0,1)^t$. With unnormalized Fourier transform and $\xi=\lambda(\theta-d)$ for **real signed** $\lambda$, consider
\[
 {\cal I}(b)=\frac{2}{(2\pi)^3}\int_{\mathbb R\times S^2}
   \lambda^2\left|P_\theta
   \left(e_2\,\frac{\widehat h(\xi)}{\lambda-k}
                  +\sum_{j=0}^N\lambda^j\widehat b_j(\xi)\right)\right|^2
                      \,d\theta\,d\lambda .                         \tag{1}
\]
Here the $b_j$ are two-component wall distributions. The quotient is removable. Equivalently the numerator at frequency $\lambda$ is changed by $(\lambda-k)\sum\lambda^j b_j$ before the Fourier transform on the same characteristic graph. In physical spatial variables the retiming factor $e^{i\lambda z}$ is included through $\xi$. These auxiliary controls leave the numerator at $k$ fixed. They are not additional incident waves on the CB bodies.

**Claims.**

* With only the original lower polarization $b_j=e_2 a_j$, $a_j$ smooth scalar wall densities, every nonzero correction has infinite cost. The same result holds in the distinct class $b_j=(\sigma\cdot\nu_D)e_2 a_j$ on each wall, the normal spinor line. Thus in either class the only finite cost is
\[
     {\cal I}(0)=4\|Rw\|_2^2
       =4\bigl(\|\partial_z\phi\|_{L^2(\Omega)}^2+k^2\|\phi\|_{L^2(\Omega)}^2\bigr).
                                                                        \tag{2}
\]
* If both spinor components are free, **smooth densities alone** suffice to make the infimum over all finite degrees zero on every coaxial shell and every axial mode. The construction stays in orders $(-1,0)$ and has full three-dimensional axis regularity. At a genuine physical match for the prescribed illumination, or even for a unit plane with an added smooth axial Herglotz wave, the infimum at each bounded degree is strictly positive. No finite-degree cancellation exists there. Even arbitrary extra spatial derivatives of the wall densities do not remove this last obstruction.

## Unitary reduction

Outside sets of measure zero the map to $\xi$ is one-to-one with inverse $\lambda=-|\xi|^2/(2\xi_z)$, $\theta=d+\xi/\lambda$. Its volume Jacobian in absolute value is $\lambda^2(1-\theta_z)$. For a spinor $(u,v)^t$, the squared projected norm is
\[
       \tfrac12(1-\theta_z)\left|v-\frac{\xi_1+i\xi_2}{\xi_z}u\right|^2 .
\]
This follows from the lower row, or from the rank-one projector. Since $\widehat h=-2\xi_z(\lambda-k)\widehat w$ on this graph, a finite cost is exactly
\[
 {\cal I}(b)=\|-2Rw+f\|_2^2,\qquad
 \widehat f=\sum_{j=0}^N\left(\frac{-|\xi|^2}{2\xi_z}\right)^j
                    \frac{\widehat{B_j}(\xi)}{\xi_z},\qquad
             B_j=R b_{j,2}-D_+ b_{j,1}.                              \tag{3}
\]
The Fourier formula for $f$ is used off $\xi_z=0$ and requires an $L^2$ representative. The formula for the uncorrected norm in (2) uses $\int_\Omega\Im(\bar\phi\,\partial_z\phi)=0$, obtained by testing $\operatorname{div}\Im(\bar\phi\nabla\phi)=0$ with $z$ and using the zero trace. This holds on the full complex eigenspace.

## Fixed polarizations and the obstruction at bounded degree

Clearing the denominator in (3) gives
\[
             R^{N+1}f=\sum_{j=0}^N(-1/2)^j R^{N-j}Q^j B_j.              \tag{4}
\]
Indeed the Fourier sides after clearing are locally integrable functions and agree almost everywhere. For lower polarization alone one may cancel one $R$ and replace $B_j$ by $a_j$. At the highest nonvanishing degree $N$, the right then has a term of normal order $2N$ locally on some smooth wall patch. All lower terms have normal order at most $N+j<2N$. But the left is in $H^{-N}$. In the normal spinor class the principal normal coefficient of $B_j$ is the factor
\[
     -\nu_z^2-(\nu_1+i\nu_2)(\nu_1-i\nu_2)=-1
\]
times $a_j$, using the $D$ convention. Thus the leading normal order is $2N+1$ in (4), not permitted in $H^{-N-1}$, and all lower terms have order at most $2N$. These arguments include $N=0$. The local Sobolev obstruction used here follows by flattening a patch and using a compact cutoff. The normal Fourier variable enters polynomially, with top coefficient nonzero on some bounded open set of tangential frequencies. Order $r$ cannot belong to $H^{-m}$ when $r\ge m$. Lower terms cannot repair this on that set.

For unrestricted entries, (4) forces $R^{N+1}f=0$ on $\Omega$, a closed condition even for limits in $L^2$. If the infimum at bounded degree were zero then $R^{N+2}w=0$ in the shell. In a genuine match this identity continues to the whole inner exterior by analyticity of the actual solution. On each free vertical ray going to $+\infty$, $e^{-ikz}U_A$ is a polynomial in $z$ and tends to one. Indeed both an outgoing scattered field and a smooth extra Herglotz term are $O(1/z)$ along each such ray. The polynomial is identically one. Open-set uniqueness would give $U_A=p$ throughout the connected inner exterior, contrary to the true wall condition. This argument uses continuation only in the original exterior of A. It makes no assertion of continuation for arbitrary shell modes.

## The two-component range contains every polynomial in the meridian variables

Let $C_0$ be any polynomial in $\rho^2,z$, with complex coefficients allowed. There are axial polynomials $C_1,\ldots,C_N$ such that, with $C_{N+1}=0$,
\[
                   R C_j+\tfrac12 Q C_{j+1}=0,\qquad 0\le j\le N.
\]
For each step $Q$ has a polynomial right inverse preserving the upper bound on degree in $z$. First invert the negative transverse Laplacian using $\Delta_\perp\rho^{2m+2}=4(m+1)^2\rho^{2m}$. Correct the remaining terms of lower $z$ degree the same way until none remain. Each $R$ drops that degree, so $N$ may be the degree in $z$ of $C_0$.

Put $F_j={\bf1}_\Omega C_j$ and prescribe
\[
                 B_j=R F_j+\tfrac12 Q F_{j+1}.
\]
These distributions are supported on the two walls. On a component with shell-outward normal $n$ their form is
\[
       B_j=\gamma\,dS+\operatorname{div}(\beta n\,dS),\qquad
       \gamma=i n_z C_j+\tfrac12\partial_n C_{j+1},
       \qquad \beta=\tfrac12 C_{j+1}.
\]
Crucially $\int\gamma\,dS=0$ on **each** wall. Apply the divergence theorem in the corresponding material to the globally defined polynomial vector $i d C_j+\tfrac12\nabla C_{j+1}$, which has zero divergence, reversing the sign on the inner wall. Find a smooth tangential meridian vector $T$ with $\operatorname{div}_\Gamma T=\gamma$, for example by taking the surface gradient of the mean-zero Laplace solution on the connected closed surface. Invariance by rotations and meridian reflections follows by uniqueness. This construction is also valid on a torus.

Write $V=T+\beta n$ and use genuine wall densities
\[
              b_{j,2}=iV_z\,dS,\qquad
              b_{j,1}=-i(V_1-iV_2)\,dS .
\]
Then $R b_{j,2}-D_+ b_{j,1}=\operatorname{div}(V\,dS)=B_j$. The extra curl component $\partial_2(V_1dS)-\partial_1(V_2dS)$ vanishes by the radial transverse direction and rotational invariance. One may verify this by testing in cylindrical coordinates and integrating the azimuthal derivative. The fields used are smooth Cartesian components on the whole surface, including on a free axis. Substitution into (3) telescopes because $\lambda\xi_z=-|\xi|^2/2$, and yields precisely
\[
                              f={\bf1}_\Omega C_0 .
\]
Polynomials in $\rho^2,z$ are dense in the axial $L^2$ space on this bounded shell by compact polynomial approximation and density of continuous functions for the projected volume measure. In particular $f$ approximates $2Rw$ in $L^2$. This proves the infimum claim.

The cancellation producing this density is important. With both spin components, the highest $B_N$ may have order zero. Its $Q^N$ term then has order $2N$, exactly reachable by $RQ^{N-1}B_{N-1}$. Treating the highest order as necessarily isolated would give the wrong answer even with ordinary smooth wall densities.

## Physical scope

The compact shell source is kept exactly. The free controls in (1) are mathematical tests, and the arbitrary two-component sources do not occur as additional physical data. The strict lower bound at each fixed degree uses only the end limit and therefore also holds in R998. The limit of increasing degree supplies no vanishing analytic correction, no outgoing pure solution and no new obstacle pair. The original question requires exclusion or realization of the true fixed column, not minimization over these controls.