# Nonlinear continuation test after the analytic symbol reduction

Author research OUTSIDE actual req1 and actual req3. No theorem in this file is claimed to have a fresh verdict. The full actual W remains axisymmetric whenever the zonal spaces are used. This file records the next attempted implication, rather than treating a Fredholm index as physical continuation.

## 1. What the finite reduction actually supplies

At an ACTUAL whole-wall point satisfying the admitted propagation and nonzero determinant criterion, the real-wall derivative has finite kernel and cokernel. The nonlinear flux projection of B2 removes exactly one coordinate by an identity of the ACTUAL inner-zero field, even when its normal has critical zeros. One may border the remaining linear operator by finitely many target vectors and finitely many coordinate functionals separating its kernel to get a bounded isomorphism.

The target vectors can be chosen as finite Legendre coefficient vectors, because finite polynomials are dense in the target analytic Hilbert space and the cokernel is finite-dimensional. These would be AUXILIARY coordinates for the actual outer residual, not new physical incident fields. Setting all such coordinates to zero is still necessary to obtain an actual pair. Choosing arbitrary residual coordinates does not prove they can be canceled by entire incidence controls or that their nonlinear zero set continues.

The tentative nonlinear map is the ACTUAL inner-obstacle residual, with finite incidence parameters such as t,u,chi, plus a finite coordinate representation of its remaining outer mismatch. All PDE fields in this proposal are still the true outgoing solutions. An implicit-function argument for this augmented map would describe the actual solution relation only at zeros of those coordinates. It would not itself prove roots near t=1.

## 2. The fixed-width implicit-function argument fails its domain check

P3's outgoing Fredholm proof uses a certified outer width H strictly larger than T=sigma+log(1/Q). Its boundary compact gain is beta=1-T/H. The actual real-wall inverse gives h_a at sigma and h_b at T.

The complete conformal realization of such velocities has, in the standard annular chart, Fourier coefficients
dQ=Q(A0-B0),
f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
Xi=w Phi'(w)f.
Here A_n,B_n are the normalized real normal data h_a/(Q sqrt(J_Q)) and h_b/sqrt(J_1). The exact formula and proof were inspected in phase020 J section2: its real parts supply the two normal components, while the missing imaginary parts are tangential reparametrizations. This carrying geometry identity is not a new discovery.

These coefficients yield Xi holomorphic on smaller annuli than T, with polynomial losses in the width difference; they do NOT guarantee extension to the larger fixed H. Therefore the current bounded inverse does not map arbitrary small residuals into a fixed neighborhood of maps holomorphic on H. Applying an ordinary Banach implicit-function theorem at that point would use the wrong nonlinear domain.

For a shrinking-scale iteration, H-T would tend to0 unless a better terminal-width estimate is obtained. The proved compact gain beta then tends to0. The compact-tail bound is of the form C n^(-beta), so a tail start chosen to make it less than a prescribed epsilon can grow as exp(C'/beta). Worse, no uniform finite-core inverse bound has been derived as this width gap shrinks. This is a failure of the attempted estimate/IFT application, not a lower bound on the actual inverse and not physical nonexistence.

## 3. Executed repair test using the ACTUAL complex collar

The real collar argument behind P section2 suggests a stronger same-width estimate. Suppose, for this test, that the complex-rotated collar coefficients have a UNIFORM strongly elliptic principal matrix, bounded C^m norms and the actual zero-Dirichlet outgoing inverse on an entire closed angular width H. Use the actual collar geometry, not a spherical replacement. For a zonal polynomial g and its complex rotation g_z, rotation covariance continues the source identity
F_z=2chi'(-A)e^(-sA)g_z+chi''e^(-sA)g_z+V_z chi e^(-sA)g_z,
A=N+1/2.
The exact identity holds for real rotations and then by coefficientwise holomorphy. The PDE need only be used on these rotated zonal fields; an arbitrary nonaxisymmetric field is not substituted into the axisymmetric potential equation.

Under the stated UNIFORM complex elliptic estimates, the source is bounded L2 by ||g_z||L2 and H1 by ||g_z||H1, exactly as in the real collar. Its true zero-Dirichlet correction would give
(B+A)g_z in H^(1/2) with L2 input,
(B+A)g_z in H^(3/2) with H1 input.
The exact rotation norm then corresponds to
B+A:A_H^(-1/4)->A_H^(1/4),
B+A:A_H^(3/4)->A_H^(5/4).
Interpolation would give B-B0:A_H^(1/4)->A_H^(3/4), a positive gain at the terminal width. This is the conditional calculation being tested. P's H1 complex inverse alone is not silently promoted to the required uniform higher regularity and collar hypotheses.

A real conformal exterior collar of thickness c samples Phi at moduli as large as e^(H+c), so its uniform complex estimate requires geometry beyond the retained H. Choosing c comparable to a disappearing margin produces growing cutoff and elliptic constants. Thus that direct collar argument alone does not close the nonlinear scale domain.

## 4. Finite-jet collar proposal and the exact unproved estimate

I tested a possible repair of the previous domain issue using the actual outer boundary jets. Form a collar from the first four radial jets of X_r at r=1 rather than evaluating Phi beyond the retained annulus. For real parameters it is a local physical diffeomorphism for small collar thickness by transversality. In a complex rotation its coefficients use only finitely many derivatives on the retained angular ellipse. If its pulled-back/gauged operator agrees through first radial order with the conformal principal equation, its Poisson trial defect would have, besides the bounded potential and distant cutoff terms, terms of the form
s^2 Q_2(s,theta,partial_s,partial_theta)e^(-sA)g_z.
The full radial estimates for such a remainder are favorable:
integral_0^c s^4 ||A^2 e^(-sA)g_z||L2^2 ds <= C||g_z||L2^2,
and differentiating once gives bounds controlled by ||g_z||H1^2.
These follow degreewise from integral_0^infinity s^m e^(-2s lambda)ds=m!/(2lambda)^(m+1), lambda=l+1/2. No high-frequency cutoff is used.

What has NOT been completed is the actual tensor/gauge comparison for this finite-jet complex collar, uniformly through both axes, together with its true exterior variational H2/H3 bounds and parameter derivatives on the retained finite-derivative geometry neighborhood. The full nonaxisymmetric pullback contains extra angular terms; they may be removed only on the properly rotated zonal subspace by a proved identity. A formal Taylor jet or the scalar radial integral alone does not supply that comparison. The proposed estimate therefore remains unaccepted and is not a premise of the symbol theorem or a nonlinear existence claim.

Even completing this estimate would still require a scale-uniform bordered real inverse and a solved finite-dimensional physical relation (or a global degree/compactness argument). The actual roots and geometry as t approaches1 are not supplied by the collar calculation. The exact prescribed plane, complete source fields, real walls and all residual coordinates remain required.

This is a new concrete nonlinear-domain test following the complete analytic derivative criterion. It is not an unchanged replay of Sobolev nonclosedness, an assertion that the selected physical residual is outside its analytic space, or a replacement by arbitrary loads.
