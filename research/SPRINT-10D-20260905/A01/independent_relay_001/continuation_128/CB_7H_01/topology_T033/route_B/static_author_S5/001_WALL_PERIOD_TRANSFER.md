# 001. Actual wall data and the first failed source-to-period substitution

## Statement and hypotheses

Use exactly the hypothetical nested physical pair of OBJECT_AND_SOURCE.md. Let gamma be any piecewise smooth closed curve on partial B on which the actual q_B^p is nonzero. No claim that q_B^p is nonzero on the entire torus is made.

For sufficiently small epsilon>0 the inward and outward normal translates gamma_- and gamma_+ lie in the own fluid of A, avoid the zero set of U_A, and satisfy

    wind(U_A composed with gamma_-)=wind(q_B^p composed with gamma)
                                 =wind(U_B composed with gamma_+).

All winding numbers use the same parametrization of gamma. The inward minus sign in the leading Taylor coefficient does not change winding.

## Proof

Because partial B is strictly outside closure(A), U_A is a smooth Helmholtz solution across the entire partial B. Its value is zero there. Equality in G_B and smooth up-to-wall regularity give its full normal derivative q_B^p. In a tubular neighborhood with x=y+t n_B(y),

    U_A(y+t n_B(y))=t q_B^p(y)+O(t^2),

uniformly along gamma. The minimum of |q_B^p| along the compact curve is positive. Divide by t: the remainder tends uniformly to zero, so the straight-line homotopy from U_A(gamma_t)/t to q_B^p(gamma) never meets zero for small |t|. Winding is invariant under this homotopy. For t>0, U_A=U_B. For t<0 the field is evaluated only in Omega. This proves the formula.

Equivalently, with beta=Im(conjugate(U)dU)/|U|^2 wherever U is nonzero, the two collar periods are 2 pi times the same integer. This is an exact identity with the actual original-p load. It supplies no value for that integer.

## First nonautomatic substitution

The attempted next step was: replace the exterior collar loop by a loop in the far-field region, where U_B/p is uniformly close to one. This requires a homotopy through G_B\{U_B=0}. Neither own-exterior connectedness nor the T^2 times interval shell gives this homotopy. A meridian is already nontrivial in the torus complement before removing vortices. A preferred longitude is null-homologous in that complement, but its filling surface can meet zeros of U_B. Knottedness may further affect homotopy, and is not removed.

At infinity, |s_B/p|<1 for sufficiently large |x|. Thus p exp(log(1+s_B/p)) gives a real phase lift there. This proves zero winding for loops lying in that exterior region; it does not extend that lift across the interior zero set or the solid torus.

Consequently the source-to-period substitution is unsupported under the original assumptions. This is a gap, not a counterexample and not an impossibility theorem.

## Normal zeros and shell zeros

If q_B^p vanishes on gamma, the uniform Taylor homotopy does not apply; no division by q is permitted. Even if q_B^p is everywhere nonzero, this only gives a zero-free collar. It does not imply that u is zero-free in the whole shell or U_B in its whole exterior. The M8 period is on a component Y of {u!=0}; without extra work it need not be a period of either generator of H_1(Omega). It may encircle an interior vortex.

## Dependencies, scope, reproducibility

Dependencies: actual field equality from Rellich/UCP; original smooth wall regularity; the elementary Taylor and winding homotopy arguments just proved. No spectral truncation, freely selected coefficients, or mathematical field inside material is used. Read OBJECT_AND_SOURCE.md, then check the Taylor estimate and the stated domain of each loop. This is a preliminary bridge identity and failed arrow, not a claimed new physical restriction or terminal advance.
