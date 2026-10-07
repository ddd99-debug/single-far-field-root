# Primary-source and dependency audit

This candidate is a quantified existence construction. It has no numerical-root premise. The two-window transmission estimate and the smooth-thickening argument are proved in PROOF.md rather than imported from a narrow-neck asymptotic theorem.

## Spherical functions and the exact interface spectrum

The [NIST DLMF definitions, Section 10.47](https://dlmf.nist.gov/10.47), equations 10.47.1 and 10.47.3–10.47.5, fix the spherical ODE and its regular and outgoing solutions. [Section 10.51](https://dlmf.nist.gov/10.51) supplies the derivative/order recurrences used to express b_l-(2l+1)/R through adjacent-order ratios. [Section 10.19(i)](https://dlmf.nist.gov/10.19) gives the fixed-argument, large-order Bessel/Hankel behavior; translating the half-integer order yields the ratios O(1/l). These pages were opened in this subtask. No large-k uniform approximation is inferred from them.

The Wronskian sign and the closed-sphere derivative can also be checked directly from j_l y_l'-j_l' y_l=1/z^2. This yields j_l' h_l-j_l h_l'=-i/z^2, hence the minus-i sign in equation (4.1). The ball Poisson kernel, its spherical addition formula, and the Kelvin transform produce the exact Laplace quadratic form in section 1. The surface measure is dS on S_R, explaining the 1/(4pi R^2) factor in the interior Helmholtz Poisson kernel.

The isolated l=1 pole is justified by the radial variational problem and the explicit j_0,j_1 formulas in the proof. No source asserting generic multiplicity or accidental spectral simplicity is used.

## Sobolev spaces, energy and regularity

[Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10 and Corollary 2.11, printed pp.24–25, provide harmonic analyticity and continuation. The lift H(x,t)=e^(kt)U(x) converts our constant-coefficient Helmholtz equation into a harmonic equation in four dimensions. The same author-hosted notes' Chapter 3 provides trace/compactness facts, and Theorems 4.30–4.31 provide the smooth-boundary and interior elliptic regularity used after the variational limits. No rough-domain regularity theorem is applied to the window edges.

The Garding inequality in (7.2) has an exact proof from the positive finite polynomial for |h_l^(1)|^2; its coefficient recurrence is derived from the radial ODE in the proof. The compact embedding H1(B_L) into L2(B_L), complex Lax--Milgram, and the compact-perturbation Fredholm alternative are the classical bounded-domain versions. Their domains and closed subspaces are stated explicitly.

The relevant edge density is not presumed from general screen terminology. For the flat disk it is proved by contraction and mollification. For the curved screen it is proved using a logarithmic cutoff around its finite edge circles, bounded H1 truncation, and a localized one-dimensional Hardy inequality. Thus the critical trace index 1/2 and the codimension-two edge both have explicit arguments. Formula (6.1) supplies a global C-infinity defining function for the solid obstacles and an explicit radial-path proof of exterior connectedness.

## Screen literature checked without substituting a different problem

[Chandler-Wilde and Hewett, arXiv:1407.6863](https://arxiv.org/pdf/1407.6863) was opened as a primary account of finite-energy Dirichlet screen formulations and Sobolev layer-potential spaces. Its setting and estimates are not used as a shortcut to the curved two-window transmission limit or to three-dimensional smooth-obstacle thickening; those are established directly here.

The [author-hosted Gadyl'shin publication list](https://gadylshin.narod.ru/publications.html) and the [Duyckaerts–Martinez resonator manuscript](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf) identified rigorous resonator literature during route selection. Their resonance-width statements do not directly furnish the two independent complex driving coefficients required here. No theorem from those references is imported as an accepted missing bridge. The proof instead keeps R nonresonant during each window limit.

## Scattering and topological conventions

Every exact finite-parameter field has incident e^(ik x dot d) with coefficient one. The auxiliary normalization j_1(kR)epsilon^(-3) multiplies an already defined field only to compare it with the limiting profile; it is removed when identifying the physical field and has no effect on zeros or the phase one-form.

The outer DtN formulation imposes the ordinary outgoing solution for the difference from this plane. Homogeneous uniqueness follows from the imaginary boundary-flux identity and Rellich on the exterior sphere, followed by continuation through the connected complement. The [Stefanov–Uhlmann author manuscript, proof of Proposition 1, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) is one direct primary instance of precisely that Rellich/continuation implication for the fixed-plane sound-soft problem. Its local-volume uniqueness theorem is not used.

On the transverse disk, nonzero boundary winding forces an interior zero because a zero-free field on a disk has a real phase lift. The rank-two Jacobian gives a local smooth zero curve by the real implicit function theorem. This is a local vortex; no assertion about a globally closed vortex curve or an additional two-dimensional zero boundary is made.

## Unresolved original step

Even a verified physical one-obstacle vortex does not furnish the second obstacle required for an exact equal-data counterexample. The bounded discrepancy domain in the pair-level theorem has zero field on its entire boundary. The perforated cavity here does not: its windows transmit the field. Confusing these two statements would falsely complete the original goal. The present result only defeats an unrestricted physical no-vortex assertion.
