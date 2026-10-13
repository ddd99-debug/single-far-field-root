# M002 — signed plane-normalized current in a genuine nested shell
AUTHOR_RESEARCH, direct screening. Same J-U001 and strict nesting only. This is not a scalar-collar model.

Let v=U1 on Omega=D2\cl(D1), zero on its entire boundary. The original actual field extends to its own full exterior, but no extension through D1 is made. Set j=Im(conj(v)grad v), rho=|v|², and W=exp(-ik d.x)v. Because v is Dirichlet and smooth, j vanishes on both walls, div j=0 in Omega. Thus for each constant e, divergence of (e.x)j gives
 integral_Omega e.j = integral_boundaryOmega (e.x)j.nu =0.       (2.1)
This uses both complete walls and no simple spectrum. It is valid componentwise if Omega is disconnected.

Consequently the plane-normalized current satisfies
 integral_Omega Im(conj(W)grad W) = -k d integral_Omega rho.    (2.2)
The exact physical unit-plane coefficient supplies the particular gauge k d. However(2.2) is not new incompatibility: any bounded Dirichlet Helmholtz field has this identity after that mathematical gauge.

The full covariant gradient payment is
 integral |grad W|²
 = integral(|grad v|²+k²rho-2k d.j)
 =2k² integral rho,                                           (2.3)
where complete shell Green gives integral|grad v|²=k²integral rho. Thus the tempting claim that a plane-normalized compact discrepancy has 'zero mean phase-gradient and hence no oscillation energy' is false: its WEIGHTED mean current is exactly nonzero in(2.2), and its positive gauge energy equals(2.3), not0. A single-valued argument for W is not granted. At zeros no division by v is used.

## Tested next bridge
A proposed global continuation of the far-exterior W≈1 phase into the shell would need to prove the actual period/cut contributions vanish. The boundary-zero shell itself permits those contributions; (2.2) does not require a topological material handle. In particular π1(D1)=0 would not imply Omega\{v=0} simply connected. The old M8 lift obstruction already identifies this gap; (2.2) cannot replace it with a sign contradiction.

This calculation is a minimal implication countercheck, not a physical pair construction, and not a new theorem for review. It preserves the actual original field, source and all modes, but supplies no independent upper bound on the quantity in(2.3).

Next nonautomatic arrow remains: relate these actual complete shell currents to source-constrained normal data in a manner stronger than the shell Green identities. A1's source-conditioned spectral work and D1's wall/interior period accounting must either produce that relation or explicitly leave it open. N/X/CB/SC OPEN.

