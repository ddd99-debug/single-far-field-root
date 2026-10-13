# Whole-wall phase-current lower cost and its missing comparison

Main derivation, 2026-10-13T03:29UTC. UNVERIFIED. This develops the
exposed G2 source-matched derivative calculation, not a claim of novelty
or native acceptance. Fixed original unit plane p=exp(ik d.x), original
smooth complete wall Gamma, material-outward nu, q=partial_nu U,
j=Im(conjugate(q) grad_Gamma q). No global choice of arg(q) is made.

## 1. Reconstruct the carrying matrix

For a real constant vector e set v_e=ik(d.e)U-e.grad U. Its incident
part cancels exactly. Its traces are f_e=-(e.nu)q and
g_e=ik(d.e)q-e_T.grad_Gamma q+H(e.nu)q. Its FF4 amplitude is
A_e(omega)=ik e.(d-omega) F(omega). The complete outgoing Green identity,
with beta=k/(8pi^2), gives

  2 int_Gamma [(e.nu)(e.j)-k(d.e)(e.nu)|q|^2]
     = beta k^2 int_S2 [e.(d-omega)]^2 |F|^2.                 (M2.1)

Indeed 2 Im(conjugate(f_e)g_e) is exactly the left integrand;
the real curvature contribution cancels. Polarization in real e yields
the real symmetric matrix M of G2 equations15--18. The source-removing
derivative is a mathematical test, not an additional physical incidence.

## 2. A quantitative actual-source phase cost without phase charts

Let P=I-d tensor d and let (e1,e2) be an orthonormal basis of d-perp.
Sum (M2.1) for these two vectors. Then

  2 int_Gamma (P nu).j = B,
  B=beta k^2 int_S2 |P omega|^2 |F(omega)|^2 > 0.             (M2.2)

Strictness uses nonzero actual F: zero far field would imply s=0 and
then U=p could not vanish on the nonempty wall. A continuous nonzero F
is nonzero on an open sphere patch, whereas |P omega| vanishes only at
two points. No density-positivity or geometry-convexity assumption enters.

Define

  A=int_Gamma |P nu|^2 |q|^2,
  J=int_{Gamma\{q=0}} |j|^2/|q|^2,

with zero integrand on q=0. This is measurable and finite, since
|j|<=|q||grad_Gamma q| pointwise. The zero set therefore causes no
division, deleted circulation or phase-chart assumption. Weighted
Cauchy--Schwarz applied to (M2.2) proves A>0 and

                    J >= B^2/(4 A) > 0.                    (M2.3)

All quantities are on the entire original wall and its actual source.
The constants are particular to that wall and field; they are not
uniform over CB. This global lower cost complements B2's candidate
finite-jet rank condition; neither one is inferred from the other.

## 3. Exact pair comparison and the unpaid arrow

Equal data give the SAME B for both complete original walls. Consequently

              A_1 J_1 >= B^2/4,  A_2 J_2 >= B^2/4.          (M2.4)

These are two positive costs, not inconsistent signs. Their subtraction
does not bound either cost above. The lower current cost does not pay
C1's source-selected upper budget: that budget contains the full signed
compact correction K_j, whereas (M2.3) involves an additional tangential
derivative of q. C2's complete Green form retains the original-plane
linear term, so replacing that form by J would require a proved estimate.

An executable missing comparison is a bound for the actual complete
source/collar form by the measured B and the complete wall weights A_j,
with the exact favorable sign and all hidden-fluid terms. Neither an
arbitrary-density bound nor equality of B_1 and B_2 supplies it. General
N/X/CB/SC remain OPEN. The direct Green and Cauchy computations above
remain main advice until a complete useful worker object passes native
review; no separate small submission is requested.
