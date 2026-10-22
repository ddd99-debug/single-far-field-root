# Main14 — exact fixed-direction shell/source cross term

AUTHOR_UNVERIFIED Stage11 personal derivation for the current N04 probe. This is a full identity and its unpaid estimate, not a new positive-source producer. The fixed original k,d, whole shell E, q/r and single layers are unchanged. No mathematical computation or physical deformation.

For e in the ENTIRE Dirichlet shell eigenspace let q=partial_nu- e, r=partial_nu+ e, v=S_-^+q, psi=S_+^+r. Write ell(x)=d.x, D=grad-i k d, and extend e by zero into D_- (only as an H1 function, retaining its surface source). Whole-shell Green gives psi=e+v on Omega and psi=v on D_-.

## 1. The shell's mean momentum really vanishes

For every coordinate l, e and x_l e have zero traces on BOTH complete shell walls. Their Green pairing gives

    0=integral_Omega conjugate(e)(Delta+k^2)(x_l e)
      =2 integral_Omega conjugate(e)partial_l e.

This is valid for a complex combination of any number of modes at the same eigenvalue; it is not a pointwise current claim. Dirichlet integration also gives ||grad e||²=k²||e||². Hence

    ||D e||²=2k²||e||².                                  (14.1)

The extension into D_- contributes no gradient delta because the trace is zero. It does not solve homogeneous Helmholtz there across the wall.

## 2. The complete cross term, including a weighted two-wall trace

Let

    I(e)=integral_Omega D e dot conjugate(D v),
    B_ell(e)=integral_Gamma+ ell r conjugate(v)
                    -integral_Gamma- ell q conjugate(v).

Since v solves Helmholtz on the whole shell and e=0 on both walls, integration by parts gives

    I(e)=2k² integral_Omega e conjugate(v)
             +2ik integral_Omega (d.grad e)conjugate(v).

Green's second identity with ell e and conjugate(v) has volume term2(d.grad e)conjugate(v) and boundary term B_ell(e), so

    I(e)=2k² integral_Omega e conjugate(v)+ik B_ell(e).     (14.2)

Consequently the whole D_+ source energy is EXACTLY

    ||D psi||²_L2(D_+)
      =2k²||e||²_L2(Omega)+||D v||²_L2(D_+)
         +4k² Re integral_Omega e conjugate(v)
         -2k Im B_ell(e).                                (14.3)

All inner material energy remains in ||D v||_D+. The weighted inner trace has its shell-minus sign; it is not dropped because v need not vanish there. Formula(14.3) has no source positivity assertion.

## 3. The remaining weighted term is a real transfer commutator

For the actual outgoing P and h=v|Gamma_- =Lambda_-q, one has v|Gamma_+=Ph. The whole shell identity q=P^dagger r then yields

    B_ell(e)=<r, ell_+ P h-P(ell_-h)>_+ .                 (14.4)

Here the pairing is linear in r and conjugate linear in the complete trace. Both ell multipliers are real, so the signs and adjoints match the displayed boundary integrals. This is a commutator of multiplication by the ORIGINAL linear coordinate with the actual separated-wall transfer, not the earlier angular commutator [F_-,F_+]. It is not zero in general, and P(ell_-h) is a genuinely different outgoing response.

An estimate on(14.4) must retain this new response and the volume overlap in(14.3). A bound only on a local patch, a replacement harmonic transfer, or an assumed contraction of the phase-conjugated transfer does not control the complete expression.

## 4. Exact saturation under the hypothetical original source

If the original matching source satisfies psi=p throughout D_+, then D psi=0 and v=p-e on Omega, while v=p on D_-. Thus

    ||D v||²_D+=||D e||²_Omega=2k²||e||²,
    I(e)=-2k²||e||².                                    (14.5)

Equation(14.3) then balances exactly. Neither (14.1), Cauchy--Schwarz nor the definition of ||D psi|| excludes this saturation. The next hard arrow must use the actual whole source to prove that the particular overlap and transfer commutator in(14.2)--(14.4) cannot attain(14.5), or supply another conflicting constraint. No such bound is proved here. This explicitly distinguishes a new computable test from a new uniqueness theorem.
