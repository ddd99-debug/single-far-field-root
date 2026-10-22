# Round14 phase-variation author audit

AUTHOR / UNVERIFIED. Applies only to PHASE_ENERGY_FIRST_VARIATION.md,
not to the now accepted N13 statement/proof. No second native call.

## Exact checks

1. The phase circle test is a globally defined periodic function, not
an assumed global real argument. Its |U| cutoff extends smoothly by
zero from one possibly irregular component and vanishes near BOTH
complete physical walls. The original annulus estimate uses only the
integrable |gradU|² bound. MAIN28 credit is retained.

2. The differentiated family U+t v_h is only an algebraic Helmholtz
sum. For each fixed epsilon the condition |t|||v_h||_infinity<epsilon/2
keeps the test supported away from the OLD component boundary and both
physical walls. This supplies a rigorous fixed-domain differentiation
without claiming topology preservation or a double-Dirichlet path.
The allowed t interval depends on epsilon.

3. The actual raw traces are W.nu_Omega=0 on Gamma_- and -Ah on Gamma_+.
The uncut family has a t² Im(barv partial_nu v) wall term. Thus no
second-order matching condition is inferred from Ah=0.

4. Every term is present in the exact differentiated identity (4.2):
chi ell, dotchi f'e, V.gradchi, fJ.grad dotchi, both spatial-cutoff
terms and both physical fluxes. Formula (4.3) retains chi'' and gradD.
Integration by parts (4.4) cancels the two dotchi terms before limits.
The remaining formula (4.5) is exactly div V=ell tested with cutoffs.

5. All full-source kernels in (5.1) keep q inside Re/Im. The signs
are fixed by v_h=-integral hqP. At a conditional actual interior zero
wall with inward derivative a, W_n=-Im(v_h bar a)=+integral h Im(qP bar a).
The cutoff rises from0 to1 into the side, so its flux is +W_n f;
the corresponding side-domain outward flux is its negative. No
interior phase compatibility has been inserted.

6. The regular interior-interface calculation is CONDITIONAL on an
actual interface. It does not construct one, prove its flux nonzero,
or classify all nodal strata. Opposite sides of a nonseparating
interface have different phase limits and must both be retained.

7. The simple critical root is constructed internally from the
actual Taylor PDE. Its real shift, units and signed imaginary
displacement are retained. After this derivation was drafted,
N13 was accepted as e1a550f65eb9c368; the acceptance is available
at its precise prior scope and does not include the new probe.

8. Critical current bounds retain the complete metric and actual
normal source: |J|<=C n²(Q_c+n²), |J_n|<=C n³(|T|+n²+Q_c),
|W_n|<=CM n², |W|<=CM n(|T|+n).
The W_n first derivative vanishes by div W and the full zero vector
trace, not by setting z_h=0. The source expansion (7.3) shows exactly
where its real and imaginary normal parts enter.

9. All integrals in the bound (7.10) are on a fixed finite interval.
The terms integrate to O(Mn), including n^5/Q_c^(3/2) whose integral
is O(n), and n^4/Q_c whose integral is O(n²). This proves a uniform
L1 bound for the differentiated cutoff density, with the real
remainder c0 retained, and a physical flux O(M delta²).
It does NOT justify differentiating the limiting unregularized
measure. The final v2 explicitly states that distinction.

10. The explanatory frozen transverse term retains g_0^{tt}.
It is (C0/n) times a T derivative, whose whole-line integral is
zero; any spatial localization leaves its side derivative.
It is not used in place of the complete estimates (7.5)-(7.11).
The v1-to-v2 diff records restoration of that displayed metric
coefficient, the no-interchange clarification, and actual receipt
of N13 acceptance. Original v1 is preserved.

## Restricted claim/rigid-control test

Only existing accepted translations and axial rotations were tested.
They have c0=0 on the outer divisor, may have nonzero REAL normal
source, and have Im(v bar a)=0 on any actual regular interior zero
interface. They pass the flux tests. They do not span Hcal or Hcal_0.

Status: source annihilation NOT REFUTED. No actual nonzero c0, new
physical pair, density, mode, donor, root or incident datum was
constructed or searched for. The negative conclusion concerns the
unpaid inference, not the truth of general lifting.

## Result and route assessment

The complete differentiated identity is established at AUTHOR status.
The FIRST unpaid global operation is the zero-cutoff flux through
unclassified component boundaries, with the concrete conditional
regular-interface kernel given in (6.3)-(6.4). The actual simple
critical physical patch has no first-order defect even when c0 is
retained. Hence this probe produces no new real-divisor annihilator.

Route worth continuing: uncertain overall; no for simply declaring
the differentiated uniform measure constant, or repeating the same
leading signed identity. A new actual-source estimate or an original
pair argument must pay the explicit interior flux / divisor moment.
General N/X/CB/SC remain OPEN.

