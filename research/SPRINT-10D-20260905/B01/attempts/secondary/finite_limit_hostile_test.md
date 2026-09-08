# example ex:finite-source-obstruction-does-not-pass-to-limits

## statement

The absence of a compact smooth zero surface for the target plane wave plus finite outgoing multipoles is not preserved by locally smooth convergence of the total fields. Thus approximating an arbitrary physical scattered field by finite sources does not turn the verified finite-source theorem into alternative A.

## proof

Take a physical sound-soft ball of radius $a>0$ centered at the origin and put $\mu=\widehat x\cdot d$. Separation into Legendre harmonics gives its outgoing field
\[
w(r,\mu)=-\sum_{\ell=0}^{\infty}i^\ell(2\ell+1)
\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}h_\ell^{(1)}(kr)P_\ell(\mu).
\tag{FL}
\]
Here $j_\ell,h_\ell^{(1)}$ are spherical Bessel and outgoing Hankel functions. This normalization follows by expanding the coefficient-one plane wave as $\sum i^\ell(2\ell+1)j_\ell(kr)P_\ell(\mu)$ and canceling each boundary coefficient at $r=a$. The nonzero real-argument Hankel denominator follows from the radial Wronskian. These are the same separated functions used in the existing single-center and concentric-ball arguments.

Let $w_N$ be the finite partial sum in (FL). Each $p_d+w_N$ is the target plane wave plus finitely many outgoing multipoles at the origin, so the already actually verified finite-multipole obstruction excludes a compact smooth zero surface for it.

For fixed positive $r$, the large-order spherical Bessel series gives
\[
j_\ell(ka)=\frac{(ka)^\ell}{(2\ell+1)!!}(1+O(\ell^{-1})),\qquad
\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(ka)}
=(a/r)^{\ell+1}(1+O(\ell^{-1})),
\]
uniformly on a fixed positive radial compact interval. Consequently the series in (FL) and every spatial derivative converge uniformly on a small closed annular neighborhood of $r=a$: differentiation only contributes a polynomial factor in $\ell$ and fixed powers of the positive lower radius, while $(2\ell+1)!!$ dominates every fixed exponential. Thus $p_d+w_N\to p_d+w$ in $C^\infty$ near the sphere. The exact sum vanishes on that sphere by the boundary coefficient identity. In particular it has the compact zero surface that every finite partial sum lacks.

The usual outgoing separated ball solution (FL) is also a physical example with the stated incident wave; only its one boundary is needed for this hostile test. No second equal-data obstacle has been constructed. The conclusion refutes the limiting inference about zero surfaces, not the finite-source obstruction itself.
