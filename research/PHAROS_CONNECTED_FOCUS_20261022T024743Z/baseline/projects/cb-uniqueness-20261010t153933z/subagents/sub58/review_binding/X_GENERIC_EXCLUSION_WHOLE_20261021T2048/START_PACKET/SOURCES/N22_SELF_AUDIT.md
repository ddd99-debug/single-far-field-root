# Author self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is not a substitute for
the project's verifier. No native gate was authorized or called.

| Interface | Explicit check | Location |
|---|---|---|
| Original geometry and illumination | Fixed original CB, arbitrary fixed k>0,d, coefficient-one p; ambient diffeomorphisms preserve the complete embedded topology | S; P §1 |
| Material scalar, not density | Normal transport and gradient pullback differentiated; area factor is discussed separately | P (1.3) and following |
| Fixed p | Fixed outer-sphere load (1.1); outgoing Eulerian derivative has trace -hq, no incident derivative | P §1 |
| Strong trace differentiability | Fixed H1 inverse first, then difference equations and fixed-chart estimates for each finite smooth seminorm | P §§0–1 |
| Sign of principal singularity | Exterior normal is into fluid; flat Poisson derivative gives +1/(2pi) r^-3 for the off-diagonal kernel of -abs(D) | P §4 |
| Resonances | S is used only through ES=I+R; its nullspace is not inverted or omitted; full outer DtN retains every harmonic | P (0.2), (4.5)–(4.8) |
| Curvature and full correction | C is order -1, EC order zero; R Lambda is smooth by transpose; their row kernels are O(r^-2) | P §4 |
| Physical area | Coordinate kernel is K(y0,kappa(z)) times J_Gamma(z), with J=1+O(r^2) | P (4.12) |
| Uniform directional error | Dyadic estimate (4.11) summed in both frequency ranges; constants do not depend on z/abs(z) | P §4 |
| Transpose versus adjoint | Bilinear outgoing Green gives transpose symmetry. Conjugated Green gives Lambda-Lambda*. Both steps are required | P §§2–3 |
| Delta-data passage | No direct energy calculation for delta data. Smooth-data pairing identifies the entire imaginary distribution kernel with a smooth Gram kernel | P (3.1)–(3.2) |
| Strict positive diagonal | Each P_y nonzero by finite normal-source recursion and cutoff convergence, then nonzero far field by Rellich | P §3 |
| Critical original q | The Poisson nonvanishing proof does not assume the original q(y) is nonzero | P §3 |
| Full diagonal distribution | Full rank obstruction stated distributionally. Punctured controls avoid the diagonal; no claim that q(y0)=0 cancels delta derivatives | P §5 |
| One common annihilator phase | Non-surjectivity in a two-dimensional real target gives one beta annihilating the whole punctured test space | P §5 |
| Finite Taylor inference | Actual finite nonzero jet is supplied by accepted 2c982; b=O(r^(m+3)) kills all lower jets, proved by a ray argument | P §6 |
| Zeros of leading amplitude | Only A is divided by; no division by q or a_m; equality tested in all directions | P §6 |
| Possible b_(m+3)=0 | Explicitly allowed; equation (6.4) already contradicts nonzero a_m in that case | P §6 |
| Antipodal parity | Compare theta and -theta after taking the same r>0 limit; degrees differ by three | P §6 |
| Actual two velocities | Noncollinear point products approximated by real area-normalized bumps; their supports have positive distance from y0 | P §7 |

The low-frequency compact cutoff in the principal Fourier multiplier only
adds a bounded smooth kernel. Any possible order-zero delta contribution
is irrelevant off the diagonal. A direction-uniform O(r^-2) error times
b=O(r^(m+3)) is O(r^(m+1)); it cannot alter the limiting degree-m identity.
Smooth variation of the imaginary kernel and the Jacobian also affects
only higher orders.

The construction of the fixed inverse in §0 is a reuse of the complete
historical C054 foundation, not a new geometry-uniform resolvent theorem.
Taylor's bounded harmonic DtN positivity is not imported into the
outgoing Helmholtz setting. Its local smooth-layer machinery is applied
only after the kernel, fundamental-solution sign, and Helmholtz lower
terms are expanded. PROOF §4 supplies the additional pointwise estimate
that a principal-symbol citation alone would not establish.

The following tempting but invalid inferences were expressly excluded:

- Fixed-phase nonflatness of q alone does not control qK.
- Nonnegativity of the imaginary part of an operator does not imply
  strict positivity at every point of its kernel diagonal.
- A principal symbol alone is not the claimed uniform kernel asymptotic.
- Failure of an off-diagonal annihilator is sufficient for the punctured
  rank result; its success would not automatically determine diagonal
  distribution terms in the full velocity space.
- The present rank need not make the existing conormal's spatial
  derivative transverse, and does not preserve an equality of far fields.
- The theorem is compatible with C093–C095/R019: neither connectedness
  nor a missing remote source is used to claim a universal source
  impossibility. All complete exterior corrections remain in K.
- C125's compactly supported two-wall difference hypothesis is absent:
  v_h is outgoing and generally noncompact, with no second-wall constraint.

No numerical or symbolic computation was used. All estimates and finite
Taylor comparisons are written in PROOF.md. This self-audit found no
essential author-level gap; it does not grant accepted status.
