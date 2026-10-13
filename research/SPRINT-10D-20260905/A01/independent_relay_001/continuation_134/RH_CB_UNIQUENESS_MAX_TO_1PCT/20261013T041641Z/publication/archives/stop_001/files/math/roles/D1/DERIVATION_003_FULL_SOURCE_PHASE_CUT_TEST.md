# D1: full-source phase-cut Green test on the same actual field

AUTHOR_RESEARCH; FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
This record follows the root's M002 current check. It does not use that conserved identity as a contradiction, and does not further develop the wall Taylor route.

## Object and exact scope

Let U be the actual U1 on a genuine bounded Dirichlet discrepancy domain Omega. Strict nesting gives the concrete smooth example Omega=D2\cl(D1), with complete wall data r=partial_n U equal to q2 on the outer wall and -q1 on the inner wall. Here n is outward from Omega. For other discrepancy domains, no smoothness of the complete newly formed boundary is assumed; the calculation below is used only on regular truncations where Green's formula applies.

Let Z={U=0}. Retain Z. Choose any finite regular truncation with cuts in Omega\Z on which a real phase phi of U exists. At a smooth portion of an original zero wall on which q!=0, phi extends from the chosen fluid side as a branch of arg(q), up to the constant pi dictated by the side. Where this is not available, excise the portion and retain its boundary integral. There is no assertion that finitely many regular cuts exhaust the original zero set.

Denote the regular zero-wall portions by Gamma_epsilon, all retained excision boundaries by B_epsilon, and the oriented phase cuts by Sigma_a,epsilon. Fix each cut normal n_a from its minus side to its plus side, and write phi_plus-phi_minus=2pi m_a, m_a an integer on each connected cut component. The same U and its derivatives occur on both faces. No field is transported through material or identified on a hidden common-fluid component.

## The source-retaining identity

Let v be any Helmholtz solution on this same regular domain. Away from Z set beta=grad(phi)=Im(grad U/U). The current equation gives

    Delta phi+2 grad(log|U|).beta=0.

Consequently

    (Delta+k^2)(phi U)=2i U |beta|^2.                  (10)

Green's formula, with all cut faces present, gives

    2i integral_{Omega_epsilon} v U |beta|^2
      = integral_{Gamma_epsilon} v phi r
        -2pi sum_a m_a integral_{Sigma_a,epsilon}
                     (v partial_na U-U partial_na v)
        + integral_{B_epsilon}
                     [v partial_n(phi U)-phi U partial_n v]. (11)

For an actual original-plane test v=conj(p), this is

    2i integral_{Omega_epsilon} conj(p) U |beta|^2
      = integral_{Gamma_epsilon} phi conj(p) r
        -2pi sum_a m_a integral_{Sigma_a,epsilon}
                   conj(p)[partial_na U+ik(d.na)U]
        + B_epsilon[conj(p)].                           (12)

Thus the complete actual wall source can be coupled to the phase periods. It is a complex linear Cauchy-flux identity, not a positive energy identity. In a strict shell the first term explicitly retains both phase-weighted sources, with opposite boundary orientations:

    integral_{Gamma2,epsilon} phi2 conj(p) q2
      - integral_{Gamma1,epsilon} phi1 conj(p) q1.

These are actual q1,q2, not free shell amplitudes. The finite-radius/truncation form (12) is exact without any limiting argument. Any claimed full-domain version must additionally control the displayed B_epsilon term and the convergence of the linear, rather than quadratic, phase-energy integral. Those controls are not assumed for arbitrary singular zeros or contacts.

## Proof and signs

Write U=A exp(i phi), A>0, inside the selected phase domain. Then grad U=U(grad log A+i beta) and div(A^2 beta)=0. Expanding the product operator in (10) cancels the real terms involving grad A, leaving 2iU|beta|^2. This proves (10) without differentiating across a zero.

On a zero wall, U=0, so the Green boundary term is v phi partial_n U. On a cut, the outward normal on the plus face is -n_a and on the minus face is n_a. The derivatives of phi agree across the two faces, while its values differ by 2pi m_a. Adding the two Green terms therefore gives exactly

    -2pi m_a(v partial_na U-U partial_na v).

All remaining boundaries give B_epsilon, with no discarded term. Finally partial_na conj(p)=-ik(d.na)conj(p), proving (12).

## Why the positive version loses the source

Take v=conj(U) instead. The wall contribution vanishes identically because its test trace is zero. The cut Wronskian is 2i J.na, where J=Im(conj(U)grad U). Dividing (11) by 2i gives

    integral |U|^2 |beta|^2
       =-2pi sum_a m_a integral_{Sigma_a,epsilon} J.na
         + B_epsilon[conj(U)]/(2i).                    (13)

This is the familiar positive phase-energy balance. It retains the current through every cut but annihilates the actual surface source. Replacing the plane test in (12) by conj(U) in order to obtain positivity changes the identity precisely at the information one wanted to use. One may not keep the source term from (12) and the positive bulk term from (13).

The same issue has a distributional form for the exact plane-normalized zero extension W from FIRST_DERIVATION_001.md:

    (Delta+2ik d.grad)W=b delta_Gamma,
    b=conj(p)q.

For any smooth compact test eta,

    integral W(Delta eta-2ik d.grad eta)=integral_Gamma b eta.

If eta has zero trace on Gamma, that source term is zero. Amplitude-cutoff phase tests supported away from U=0 have this property. This explains why the weighted phase and M002 shell-current identities do not themselves read a new constraint from the actual incident source. It does not claim that all possible nonlocal tests are exhausted.

## An exact source overshoot forced by a nonzero period

The fully read M8 proof supplies, for every nonzero component Y of a bounded discrepancy field, a loop gamma with nonzero period. Let H=S_Gamma q for that field's own complete source, and h=conj(p)H. On gamma the actual normalized field is

    W=conj(p)U=1-h.

Its winding is the same nonzero integer because the plane factor has zero closed-loop period. A nonzero-winding closed curve in C\{0} must meet the negative real axis: otherwise the usual argument with values in (-pi,pi) would be single-valued along it and its winding would be zero. Therefore at some actual point x of gamma,

    W(x)=-a for some a>0,
    conj(p(x))S_Gamma q(x)=1+a>1,
    conj(p(x))s(x)=-(1+a)<-1.                            (14)

In particular |s(x)|>1. More generally W/|W| takes every phase on that loop; if a phase were omitted it would admit an argument and the winding would vanish. This is an exact pointwise requirement on the complete actual source, and not a free vortex model. It is a diagnostic consequence of M8, not an independent physical contradiction or a claimed new uniqueness result.

A sufficient source-dependent next arrow would exclude (14) in the relevant discrepancy component, for example by proving

    Im(conj(p)S_Gamma q)=0  =>  Re(conj(p)S_Gamma q)<=1

there for the actual density satisfying both complete Cauchy relations. No such inequality has been proved. It must not be imported from a maximum principle: the complex plane-gauged Helmholtz operator is not a scalar real maximum-principle operator.

## The passivity calculation does not supply that next arrow

For the actual density define A_q(omega)=integral_Gamma exp(-ik omega.y)q(y) dS_y, so the FF4 far field is F=-A_q. Symmetry of the layer kernel and the elementary spherical integral give

    Im integral_Gamma conj(q) S_Gamma q
      = k/(16pi^2) integral_{S^2}|A_q(omega)|^2 d omega. (15)

Indeed sin(k|x-y|)/(4pi|x-y|)=k/(16pi^2) integral_{S^2} exp(ik omega.(x-y)) d omega; substitution and Fubini give the squared modulus. The kernel's real part contributes a real quadratic form. Because S_Gamma q=p on the actual wall, (15) becomes

    -Im integral_Gamma conj(p)q
      =Im F(d)=k/(16pi^2) integral_{S^2}|F|^2.           (16)

This keeps the exact coefficient-one incidence and FF4 normalization. It is one integrated radiation constraint, not a pointwise bound on h in (14).

Here is a minimal logical test of replacing the complete Cauchy system by positivity alone. On any selected wall chart prescribe a smooth nonzero density along a small loop with any desired winding, extend it smoothly to the wall, and call it q0. Choose a disjoint small open patch and a nonzero smooth nonnegative function chi on it. Set a( y)=exp(ik omega0.y)chi(y), so A_a(omega0)=integral chi>0. Then q_t=q0+t a preserves the entire density on the chosen loop. At most one real t can make A_qt(omega0)=0; otherwise its far-field norm is positive by continuity in omega. Every such q_t obeys the positive quadratic identity (15), regardless of the prescribed loop winding. This is only a countertest to positivity-implies-zero-winding. These densities are NOT asserted to satisfy S q_t=p or its interior normal equation and are never substituted for the actual density.

## First open arrow and next executable deduction

First open arrow: use the complete actual source/Cauchy system, with both walls and the exact incident p, to rule out or quantitatively constrain the overshoot (14) and the accompanying cut contributions in (12). Equations (15)-(16), positivity recovered by deleting the source, and the conserved identities in M002 do not achieve it.

The next source-dependent test is precise: apply the full boundary representation to the complex cut Wronskian in (12), keeping the term phi conj(p)r on every original wall and all B_epsilon terms, and check whether its real or imaginary part gives an independent inequality. A reduction back to the unweighted Green relation or (16) is to be recorded as a failed route, not a uniqueness proof. No inverse, stable continuation estimate, or near-root is presupposed.

## Dependencies, tail, and reproduction

The current actual-object source relations and M8 are bound in D1's read registry. M002_PLANE_NORMALIZED_CURRENT_TEST.md was read in full and used only as the root's already established warning about conserved shell identities. This derivation uses Green's formula and explicit product differentiation on regular truncations, with all limiting terms retained. The source potential contains every angular mode and both actual Cauchy data. Equation (15) integrates the full sphere. There is no tail truncation, changed incidence, physical construction, external retrieval, or new verifier/model call.

Reproduce (10)-(13) by product differentiation and the cut normal convention above; reproduce (15) by integrating exp(ik omega.r) in spherical polar coordinates. No computational claim is made.

N/X/CB/SC remain OPEN. Terminal verdict: CHECKPOINT
