# Coordinator038: a concrete whole-quartic entire-period test

AUTHOR_RESEARCH, not accepted. Same C143 clock. Do not replace the current full-Green test or assume that every transported period is entire. This is a potential new static constraint for a precisely stated period class.

Conjectured lemma: if w is entire on C^3, solves (Delta+kappa^2)w=0, obeys the real-frequency Paley-Wiener bound |w(z)|<=C(1+|z|)^N exp(kappa |Im z|), is O(1/|x|) on real infinity, and vanishes on the complete real quartic Gamma_K, then w=0. In particular this would cover a smooth real-sphere Herglotz wave which vanishes on Gamma_K, at every kappa, retaining all interior resonances.

Proposed full proof, to be checked:
1. P=sum(x_i^4+x_i^2)-1 has smooth projective homogenization: at z0=0 its Fermat leading form has nonzero gradient; in affine coordinates P_i=2x_i(1+2x_i^2)=0 would give P=-1-j/4, never zero. Reducible projective hypersurface components in CP^3 intersect, forcing a singular point, so P is irreducible. Thus the real smooth Gamma patch is a uniqueness set for the connected complex hypersurface P=0. Entire w vanishes on that hypersurface, and f=w/P is entire (all complex zeros of P are simple hypersurface zeros).
2. Division preserves the same Paley-Wiener radius. Regard P as a monic quartic in z1 with z2,z3 fixed. For each z select a radius r in [1,2] avoiding the distances to its four roots by a fixed eta>0 (four excluded radial intervals). On that circle |P|>=eta^4. Cauchy applied to the ENTIRE quotient f yields |f(z)|<=C'(1+|z|)^N exp(kappa|Im z|). No inverse estimate on the unknown field is being assumed.
3. On the REAL domain at large radius P~r^4 and w=O(1/r), so f=O(r^-5). Hence x^alpha f is L2 for |alpha|<=3. Paley-Wiener gives T=Fourier(f) supported in closed B_kappa and T in H^3(R^3). Fourier(w) is supported on the frequency sphere by Helmholtz. With Fourier convention y_i -> i partial_xi_i,
L T=(sum_i partial_xi_i^4-Delta_xi-1)T=Fourier(w), supported on |xi|=kappa.
Thus LT=0 inside the ball and T in H^3_0(B_kappa); in particular all traces through order2 vanish.
4. Set A4=sum||T_ii||^2, A2=||grad T||^2, M=||T||^2. Testing LT against compactly supported interior approximations of T gives A4+A2-M=0.
For T_s(xi)=T(xi/s), 0<s<1, support lies strictly inside B_kappa, so q(T,T_s)=0, where q is the L quadratic form. Because T in H^3 and compact support, s -> T_s is differentiable in H^2. Differentiating at 1 from below gives Re q(T, xi.grad T)=0. Equivalently differentiating q(T_s,T_s)=s^-1 A4+s A2-s^3 M at 1 gives -A4+A2-3M=0. Combine with the energy identity to get 4A4+2A2=0, hence T=f=w=0.
This is a paid dilation argument, not a positivity claim for the original Helmholtz energy. It uses the same original quartic and no extra illumination.

Scope tests:
- The O(1/r) hypothesis is essential to the above H^3 proof. For 2p-H_gamma, f=O(r^-4) only gives H^s for s<5/2; do NOT automatically apply the lemma to coordinator037's odd-return entire field.
- A compact source period might have a Paley-Wiener bound only for a different/complex spectral support or might fail to be entire. Both hypotheses must actually be proved before applying this.
- Any regular compact two-sheet jump built from Phi+ - Phi- and actual smooth density is a smooth real-sphere Herglotz wave, hence a plausible exact application. Packet004's scalar H_gamma obstruction already follows from flux; the potential gain is arbitrary smooth Herglotz periods, not that old scalar case.
- This is not T_Q1, no automatic source-cycle transport, no new competitor class until a whole cycle is bound to this period class. Please audit the algebraic division, Paley-Wiener support, H^3 and dilation steps before counting it as a new carrying lemma.

