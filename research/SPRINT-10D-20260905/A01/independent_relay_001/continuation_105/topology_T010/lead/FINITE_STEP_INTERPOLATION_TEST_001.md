# Finite-step interpolation test for the actual selected iteration

AUTHOR_RESEARCH; incomplete physical regularity proof. This is a lead derivation for C105, not an independent report or a G1 claim. The exact original objects are C095 `an:iteration`, `an:real-inverse`, `an:complex-Q`, and the corrected `an:leibniz`. No stronger differentiated-product signature is used.

Let x_n=(Phi_n,Q_n,c_n) be the actual selected augmented iterates for real lambda=(t,u,chi), with g=(1-t)q0(u,chi)+tp. Their current entire incidence is g+sum c_n,j Q_j(u,chi). The finite controls vary with the external parameters even though they are fixed within each individual iteration. Their real increments obey

 e_n <= A^-1 2^(-40n) eta^(2^n), eta<1/2,
 ||Phi_(n+1)-Phi_n||_(12,H_(n+1)) <= C delta_n^-15 e_n,
 |Q_(n+1)-Q_n|+|c_(n+1)-c_n| <= C e_n,
 delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n.

These are complete-function real bounds. They alone do not control any parameter derivative.

## An elementary interpolation step, with its assumptions explicit

For a Banach-valued function f on a real interval and its neighborhood, suppose ||f||<=E on the real interval and ||f''''||<=B there. The centered difference identity with integral Taylor remainder yields

 ||f''(x)|| <= 4 E/h^2 + B h^2/12

whenever [x-h,x+h] lies inside that interval. Taking h comparable to (E/B)^(1/4) gives ||f''|| <= C sqrt(E B). If that h exceeds the available fixed real margin h0, retain the additional C E/h0^2 term. First differences and a third/fourth derivative bound give analogous summable first-derivative estimates. In several real parameters, directional differences in unit coordinate and sum/difference directions control mixed second derivatives by polarization. The proof works in a real Banach space and its complexification using Bochner integrals, with no positivity assumption.

Suppose, for EACH finite increment f_n=x_(n+1)-x_n, a holomorphic extension exists in a complex parameter ball of radius r_n about every real point of a fixed slightly larger parameter box, with ||f_n||<=M_n there. Cauchy's fourth-derivative estimate gives B_n<=4! M_n r_n^-4. Thus

 ||D^2 f_n|| <= C sqrt(E_n M_n) r_n^-2 + C E_n,

on a fixed inner parameter box. If r_n>=exp(-C(n+1)^2), M_n<=exp(C(n+1)^2), and E_n<=C 2^(15n) e_n, the right side is summable. So are the first derivatives. Uniform summation would give C2 of x_infinity into any fixed norm below H_infinity. Ordinary holomorphic forward solution and fixed-margin radial conversion would then give the required C1 walls, physical outgoing field, true barycenter and synchronized source. This argument does NOT give analyticity of the limit and does not assume one common complex parameter disk.

## Concrete attempt to justify those finite-step radii

For the same real iterate, analyze its correction using a terminal angular width T_n=H_n-2delta_n, instead of the endpoint H_n. The complete augmented inverse's uniqueness should identify this real solution with the original selected correction: the larger-width solution belongs to the smaller weighted space, satisfies the same entire high and low equations and has the same real control coefficients. This identification needs the true finite control columns, not fixed P1/P2 columns after deformation.

Fix sigma_n=T_n-log(1/Q_n) at the real center of the neighborhood. For complex Q near Q_n, the exact normalized transfer acts on that fixed sigma_n space. Its physical output width is sigma_n+Re log(1/Q), which remains below H_n with a delta_n margin when |log Q-log Q_n|<c delta_n. The original complex-Q proof operates on the fixed weighted C([0,1],A_sigma) space; no datum is multiplied by an unbounded unnormalized Qbar/Q exponential. Normal and output multiplication require the same complete shifted normalization. The Laurent correction can spend additional width while still producing a map on H_n-8delta_n.

For real coefficient reflection, complexification means formal continuation of the real coefficient formulas. In particular zeta=u+iv and its reflected parameter is u-iv, NOT conjugation of a moving complex u. Real map coefficients and Q are complexified as independent coordinates of their real Banach space; the analytically continued reflected outgoing family has conjugated fixed coefficients (the incoming kernel counterpart on real geometries). This must be bounded together with the outgoing family. It is not a physical complex obstacle or an additional incident field.

The needed NEW estimate is a uniform local holomorphic step map from the real-centered complex state ball of radius c delta_n^P in the input twelve-derivative norm to the H_n-8delta_n output norm, with size and Lipschitz bound at most C delta_n^-P for one fixed finite P. Then composing n steps on successively smaller parameter balls gives at worst a product of C delta_j^-P, hence exp(C(n+1)^2), rather than exp(C2^n). The superexponential real error would dominate this loss.

This estimate must be derived for the FULL normalized reflected inverse, normal/area factors, variable Q, the actual control fields, and Laurent correction. Ordinary forward C2 regularity does not prove it. The complex-Q residual lemma by itself is not yet the complete correction-map estimate. No complex quadratic flux estimate is needed for this proposed interpolation route: its smallness input is the actual REAL iteration error; the complex extension is used only for crude finite derivative bounds. But merely replacing a complex supremum by that real error would be invalid.

## Current classification

The interpolation implication above is elementary preparation, not G1. The first unproved arrow is the stated full finite-step holomorphic neighborhood/polynomial-loss estimate. Even if it closes, the actual C_seed root or a different genuine root-selection argument remains necessary. C2 alone does not license analytic curve selection. No new state interval, nonlinear step, G2, t=1/2 or original-plane endpoint is asserted.

Root's `ROOT_PARAMETER_REGULARITY_ATTACK_001.md` is author input locating the same complex-Q/reflected-inverse issue. It is not used as a proved premise. C103's previously unsuccessful common/shrinking-disk tests are provenance; this finite-increment interpolation route must supply its own missing estimates.
