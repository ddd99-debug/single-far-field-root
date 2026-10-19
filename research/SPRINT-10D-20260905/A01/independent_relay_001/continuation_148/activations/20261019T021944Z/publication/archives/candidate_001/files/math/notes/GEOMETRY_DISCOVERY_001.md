# Geometry discovery 001 — not independently verified

The fixed-axis case of the prescribed Z repair has a second source pair which must not be omitted. This is a new calculation, not the webpage's single central-pair check.

For beta=0 the ORIGINAL 009 choice is t=e3 (no coordinate rotation is introduced). Use coordinates (x,v,w)=(y1,y3,-y2), so ell=w, partial_ell=partial_w. Put a^2=(sqrt(5)-1)/2, c=2^(-1/4), p=4c^3+2c, d=4c^3-2c>0. Set psi0=a^2/(a^2-alpha^2), and h=sa/psi0, sa=integral_0^c du/(4xc(u)^3+2xc(u)).

At imaginary W time ih TWO real antipodal source pairs have null chords:

1. +/- (a,0,0) -> +/- (c,ic,0).
2. +/- (0,a,0) -> +/- (-ic,c,0).

The coordinate order is (x,v,w). On w=0, Z=(1+x)P1 partial_w. Direct differentiation of the two Z trajectories gives for each pair with first coordinate z and P1(z)=p_z:

q(Z_zeta Yplus,Z_zeta Yminus)=8 z^3 p_z zeta^2+O(zeta^4).

For pair 1 this is 8(sqrt(2)+1) zeta^2+O(zeta^4), while for pair 2 it is -8(sqrt(2)-1) zeta^2+O(zeta^4). Therefore a small real Z time opens the originally marked null chord but makes the other chord negative. The latter chord stays REAL for real zeta by conjugation in (x,w) and sign reversal of v. Its simple zero in imaginary W time moves EARLIER. This is a genuine failed repair of the source mechanism, not a physical counterexample.

An extension to arbitrary small complex zeta uses actual source relabeling. For pair 2 take real initial w=m in BOTH sources and +/- the positive v intercept of P=0. Both remain real sources. At h the chord has expansion

q=4 k0 m^2+16 c^2 m zeta-8(sqrt(2)-1)zeta^2+O((|m|+|zeta|)^3),

where k0=8[sa/a^2-sa'(1)]>0 and

sa(E)=1/2 integral_0^1 ((1-rho^2)^2+4E(1+rho^4))^(-1/2) d rho.

The positive k0 includes the cross-leaf W time shear: E=1-m^2-m^4 and effective time sa(1-m^2/a^2). It is NOT a frozen-leaf-only derivative.

Use a common small real W phase rho of both sources. At (h,rho,m,zeta)=(h,0,0,0), q_s=-32 psi0 and q_rho=32 i psi0. The real implicit theorem solves q=0 for (s,rho), for each small (m,zeta). For zeta=u+iv choose m=-2c^2 u/k0. Pair 1 and this adjusted pair 2 give source-collision times

s1=h+[K1(u^2-v^2)]/(32psi0)+O(|zeta|^3),
s2=h+[-K2(u^2-v^2)-8u^2/k0]/(32psi0)+O(|zeta|^3),

K1=8(sqrt(2)+1), K2=8(sqrt(2)-1). The minimum of their quadratic numerators is at most

-c0 |zeta|^2, c0=K1/(4sqrt(2)k0+1)>0.

Thus EVERY sufficiently small nonzero complex Z parameter has a genuine real-source pair collision strictly below h. The first full-wall event could be earlier still; this gives an explicit local upper barrier, not an unproved claim of globally earliest incidence. A path remaining in this small zeta neighborhood cannot cross the lower collision graph while preserving all source-pair roots. Large finite Z excursions remain unclassified.

Pending checks: exact symbolic jets, derivation of the real-IFT labels, uniform remainder bounds on a compact parameter polydisk, explicit calibration and whole-wall numerical diagnostic. No new field or zero label has been transported.
