# UN.6 · Varying the exterior phase and the capacity cost

Author calculation. NFE32-01 treats $(\nabla-ikd)s$ with a Lipschitz phase. Here we use $s$ itself. The test targets traces which pass the radial tests but cannot supply the required flux along exterior paths.

Keep a center $o$ and the notation of (C). For a candidate $r$ write
\[
 f=k d\cdot n-\Im(\bar p r),\qquad
 d\pi(\omega)=\frac{k}{16\pi^2}|F_r(\omega)|^2\,d\omega .
\]
For a match $f=J_s\cdot n$ and $\int f=\pi(S^2)$, but $f$ need not be nonnegative. Put
\[
 B_o(r)=2\Re L_o-H_o-2k^2\int_\Omega(1-d\cdot X/R).
\]
Take real $\psi$ which are 1-Lipschitz in the intrinsic length distance on the closed exterior and have
$\psi(o+t\omega)=t+b(\omega)+o(1)$ uniformly for a continuous $b$. The choice $\psi=R$ is allowed. Put
\[
 W_o(r)=\sup_{\psi}\left\{\int_{\partial\Omega}(R-\psi)f+\int_{S^2}b\,d\pi\right\}.
\]
This uses only the geometry and the test trace. For a match the same $r$ must satisfy
\[
 B_o(r)>\operatorname{cap}(\bar\Omega)+2k W_o(r).                     \tag{T}
\]
Capacity here is the infimum of $\int_E|\nabla v|^2$ over $L^6$ functions with square-integrable gradient and trace one. The strict excess is uniform in $\psi$ for a fixed matched field. No uniformity over geometries is asserted.

**Proof.** At a match $B_o=\int_E|\nabla(e^{-ikR}s)|^2$ by (C). Set
\[
 {\cal E}_\psi=|\nabla s|^2+k^2|s|^2-2k\nabla\psi\cdot J_s
 =|\nabla(e^{-ik\psi}s)|^2+k^2(1-|\nabla\psi|^2)|s|^2
 \ge|\nabla|s||^2.
\]
Use differentiation of the modulus almost everywhere, including the zero-gradient property on its zero set. Intrinsic Lipschitz continuity gives local Euclidean Lipschitz continuity in the fluid and bounded Sobolev derivatives. Boundary charts give continuous traces by local path length control. Apply the divergence theorem to $(\psi-R)J_s$ on large truncations. The wall normal is $-n$ and the sphere contribution tends to $\int b\,d\pi$ by radiation. Thus by monotone convergence of the nonnegative energies,
\[
 B_o=\int_E {\cal E}_\psi+
       2k\left(\int_{\partial\Omega}(R-\psi)f+\int b\,d\pi\right).
\]
No smoothness across a cut locus is required. Since $|s|$ has trace one and belongs to the stated energy class, it gives the capacity bound. Its energy is strictly greater, as we prove next. This proves (T) after taking the supremum.

Equality with capacity would make $|s|$ harmonic by interior variations. It is nonnegative and not identically zero. Its leading term is $a/R$, $a>0$, independent of direction. Indeed Kelvin inversion gives a bounded nonnegative harmonic function through the origin by removability, strictly positive there by the strong minimum principle. Hence $|F_r|$ is constant and positive.

Here is a direct obstruction to such a far field. Its restriction to any real great circle with parameter $\zeta=e^{it}$ extends to a holomorphic $g$ on $\mathbb C^*$ bounded by $C\exp(C(|\zeta|+|\zeta|^{-1}))$ by the surface integral. The holomorphic product $g(\zeta)\overline{g(1/\bar\zeta)}$ is a positive constant on the unit circle and therefore everywhere. Thus $g$ has no zeros and $1/g$ satisfies the same type of bound. The winding is zero since the real circle contracts in $S^2$ where the field never vanishes. A holomorphic logarithm exists with real part bounded in absolute value by $C'(1+|\zeta|+|\zeta|^{-1})$. If $a_j$ are its Laurent coefficients, the $j$-th Fourier coefficient of its real part on the circle of radius $t$ is $(a_jt^j+\bar a_{-j}t^{-j})/2$. Sending $t$ to infinity and zero shows $a_j=0$ for $|j|\ge2$. The global continuous real phase on $S^2$ restricts to a constant plus a linear function on each great circle, since lifts differ by a constant multiple of $2\pi$. Its antipodally even part is constant since any two directions share a great circle. Its odd part extends by degree-one homogeneity to a linear function on $\mathbb R^3$ since it is linear on every two-plane. Thus $F_r$ is a nonzero constant times $e^{-ik\omega\cdot y}$ for some real $y$.

Rellich identifies $s$ with the corresponding outgoing monopole throughout $E\setminus\{y\}$, connected by path perturbation. A pole in the fluid or on its boundary violates local boundedness. Otherwise modulus one on the wall and phase $-p$ are inconsistent on a spherical patch as in (C). This proves strictness.

**Boundary computation.** For a 1-Lipschitz trace $a$ in the intrinsic distance let
\[
 b_a(\omega)=\inf_{\xi\in\partial\Omega}
 \left(a(\xi)+\lim_{t\to\infty}[\operatorname{dist}_{\bar E}(\xi,o+t\omega)-t]\right).
\]
The maximal extension is $\psi_a(x)=\inf_\xi(a(\xi)+\operatorname{dist}_{\bar E}(\xi,x))$, with trace $a$ by the triangle inequality. To justify the asymptote fix an enclosing sphere of radius $R_1$ centered at $o$. A shortest path to $o+t\omega$, $t>R_1$, has a last exit on this sphere at $o+R_1 u$ with $u\cdot\omega\ge R_1/t$ and a straight terminal segment. A minimizing path exists by restricting to a sufficiently large compact ball and using arclength compactness. It is locally straight in the open unobstructed exterior of the sphere. Conversely any such straight tail is available. Thus the distance is the minimum over those $u$ of the distance to $o+R_1u$ plus $|t\omega-R_1u|$. After subtraction of $t$ the last term converges uniformly to $-R_1u\cdot\omega$. The caps converge uniformly in Hausdorff distance to the closed hemispheres, and the distance to the intermediate sphere varies by at most the length of a spherical arc between two choices of $u$. This proves the asserted uniform limit, including in the wall point, and continuity. Compact Lipschitz boundary charts give finite intrinsic diameter of the boundary in the connected closed exterior. When total flux balances, $W_o$ is therefore a finite maximum over traces with one additive constant fixed. Indeed $b_a$ is maximal for fixed $a$ and $\pi$ is positive. Use Arzelà–Ascoli and continuity of $b_a$ in the uniform norm. No sign of $f$ was used. Off balance the arbitrary additive constant already gives infinite cost.

**Where the buried comparison stops.** In N the scattered fields agree on $E$ and the smaller body's field is $e_A-p$ on the shell. A single allowed phase on the entire smaller-body fluid is also allowed when restricted to $E$ because paths in $E$ are fewer. The smaller-body identity then adds to the exterior one just the shell integral of $\mathcal E_\psi(e_A-p)$, with opposite boundary fluxes on the outer wall canceled. The shell integral is nonnegative and the same calculation applies to trial modes with the two prescribed traces. It does not force the independently optimized phase costs to agree or yield the reverse sign. In X perform the comparison separately with each $Q_j$. The needed strict contradiction to (T) does not follow from that addition.

For $U-p$ containing a nonzero smooth incoming amplitude, the radial demodulated energy in (C) diverges. Neither the finite value nor the pure outgoing limiting flux may then be used. On a disconnected common component the wall contributes both to $f$ and to the far field and cannot be removed.

## One explicit support-function consequence

On the envelope prescribe $a=d\cdot X$. This is 1-Lipschitz in the intrinsic metric. For its maximal extension the Euclidean distance bound gives $b_a(\omega)\ge -h_{\bar\Omega-o}(\omega-d)$, where $h_K(v)=\max_{x\in K}v\cdot x$. In the phase identity the terms containing $f$ cancel both the $ik\chi$ part of $2\Re L_o$ and the volume integral, by $\int_{\partial\Omega}\chi\,d\cdot n=\int_\Omega(d\cdot Y-1)$. Hence a match forces
\[
 2\Re M-H_o+2k\int h_{\bar\Omega-o}(\omega-d)\,d\pi(\omega)
   >\operatorname{cap}(\bar\Omega).                                    \tag{S}
\]
The left side is center independent once (F) holds. In particular a translation of the center cannot be used to drive this upper expression below capacity for a calibrated trace. The cost bound by support alone discards obstructed paths. It has no known universal reverse inequality here.
