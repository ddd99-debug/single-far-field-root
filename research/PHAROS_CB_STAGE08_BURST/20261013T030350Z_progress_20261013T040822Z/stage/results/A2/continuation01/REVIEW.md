# A2 continuation01 author self-audit

This is the author's review of its own derivation, not independent review
or a native verifier verdict. All claims remain candidates.

1. Scope: original fixed k,d and coefficient-one p; strict nested smooth
   CB pair with equal full FF4. No source is freely chosen in the physical
   inequalities. The one compact test in C1.1 only refutes a universal
   operator statement; it proves nothing against an actual-source-only
   sign estimate.
2. Extension signs: in X the outer jump gives
   -Delta b_0=2k partial_d a_0+beta delta_Gamma+ and
   -Delta a_0=-2k partial_d b_0+alpha delta_Gamma+.
   Gamma_- is an actual boundary of X. Its full conormals are explicitly
   retained in C1.3a; absence of an interior delta is not vanishing flux.
3. Positive inverse: the auxiliary sphere is a boundary only for test
   potentials and compact zero extensions. No new condition is imposed
   on U outside the shell. The inverse is at zero frequency, not an
   inverse through the resonant Helmholtz eigenspace.
4. Energies: gradient a/b norms both equal k^2 N; their cross energy is
   zero. This follows from the bilinear gauge equation and the full
   eigenfunction identity (u,partial_d u)=0. The volume pairing (a,b)
   need not vanish and is retained in C1.11/C1.11a.
5. Projection sign: grad Z_a=-2k P(a_0 d). Both sides acquire the same
   minus sign, so the squared cost is +4k^2||P(a_0d)||^2. From
   Z_a=b_0-Y_beta and zero wall trace, its energy is k^2N+Q_0(beta).
   This checks C1.6, including which quadrature controls which source.
6. Capacity: eta has trace one on all Gamma_+, zero on Gamma_- and S_R.
   The exact pair with Y_sigma is integral sigma, giving the squared
   source moment divided by Cap. Optical/source normalization is
   integral conjugate(p)r=-F(d), with no additional 4pi.
7. Strict matrix: the complement Gram S is positive definite. A zero
   combination would make compact z d a global gradient and hence make
   z constant on transverse planes, forcing zero; C1.5 excludes that
   for a nonzero coefficient vector. The determinant in C1.11b uses
   ell=(Im F,-Re F), and expands to N|F|^2+2Re(Z conjugate(F)^2).
8. Spectral consequence: the bilinear form is symmetric, so its diagonal
   bound gives the full operator bound by polarization and rescaling.
   Finite dimensionality converts pointwise strictness to a fixed-shell
   margin. No geometry-uniform margin or physical fixed-point claim is
   made. The conormal costs and complete correction remain.
9. Kernel transfer: H_k/H_0 are smooth corrections near Gamma_+ squared,
   since their boundary conditions lie on Gamma_- and the distant sphere.
   The free singular difference is O(|x-z|). Reciprocity supplies the
   symmetric Schur estimate; all of the sine/normal-phase contribution
   is still encoded by beta in the full K_k. Lambda_R is finite but has
   no proved smallness.
10. Cubic estimate: both polynomial factorizations, the tangent bound
    for Fwd/M0>=1/2, and the original derivative-flux sign were checked
    by hand. The sharp scalar moment relaxation is not a physical
    normal-density construction. The conditional local sign cannot be
    transferred to the whole off-diagonal Green form.
11. Late main note: its finite denominator-clearing/continuation and
    Gram step are consistent conditional on the stated E2 entrance.
    That entrance was not read here, so this is explicitly not a full
    validation. The different Hilbert-space matrices cannot be merged
    by identifying their source moments. PROOF section 8 records the
    precise m=1 distinction and no claimed opposite inequality.

No general N/CB/SC exclusion follows. The remaining sign problem is the
independent upper control in C1.16, or a sharper signed correlation of
the original volume work with the full kernel error. One coherent new
candidate proof, with that limitation stated, has been completed.
