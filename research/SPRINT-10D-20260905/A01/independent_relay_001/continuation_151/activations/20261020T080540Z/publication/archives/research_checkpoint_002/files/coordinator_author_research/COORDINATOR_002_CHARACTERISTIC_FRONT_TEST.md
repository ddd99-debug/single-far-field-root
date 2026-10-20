# Coordinator test 002 — the old tube front is characteristic

Status: COORDINATOR_RESEARCH, not independently accepted. This is a diagnostic for one proposed use of noncharacteristic holomorphic continuation, not a physical nonextension theorem.

Use the original complex orthonormal coordinates
`a=z_n-i z_t`, `b_s=z_n+i z_t`, `s=z_l`.
The physical Helmholtz operator is
`L=4 partial_a partial_b_s + partial_s^2 + k^2`;
its principal symbol is `ell(zeta)=4 zeta_a zeta_b_s+zeta_s^2`.

On the old support tube take
`rho=(Im s)^2-(Re a)(Re b_s)`.
Its relevant open region has `rho<0`, `Re a>0`, `Re b_s>0`.
The Wirtinger derivatives are
`partial_a rho=-(Re b_s)/2`,
`partial_b_s rho=-(Re a)/2`,
`partial_s rho=-i Im s`.
Consequently

`ell(partial rho)=(Re a)(Re b_s)-(Im s)^2=-rho`.

Every smooth point of the boundary `rho=0` is therefore characteristic for L.
The ordinary Zerner theorem for continuation across a C1 real NONCHARACTERISTIC hypersurface cannot directly cross this front.
The remaining inequalities and corner strata are not thereby analyzed.

This does not say that this is the actual maximal continuation front of either physical phase; C150 already extends actual germs across some points of this support boundary.
It does not prohibit using a different, rigorously established noncharacteristic front, a multi-sided propagation theorem, the original Q data, or cancellations in the actual density.
It only prevents replacing the new actual-domain argument by an unverified invocation of generic noncharacteristic continuation.

Targeted primary reference read: A. Martinez, “Prolongement des solutions holomorphes de problèmes aux limites”, Annales de l'Institut Fourier 35(1) (1985), 93–116, DOI 10.5802/aif.1000, section 2 (pp.95–100), including its proof of Zerner's theorem.
https://www.numdam.org/item/AIF_1985__35_1_93_0/
The algebra above is self-contained and does not depend on that theorem.

No new inner-disk slice, complete-Xi interval, or useful middle is claimed.
