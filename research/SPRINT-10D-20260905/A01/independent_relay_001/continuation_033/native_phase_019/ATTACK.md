# Downstream deformed-wall inverse test

AUTHOR RESEARCH, outside req1. Do not transfer a verdict on S/P to this file. The argument below uses the new source estimate as a candidate pending its actual verdict; the exact derivative identities themselves are derived here. It neither asserts a nonlinear pair nor disproves this family.

## Actual derivative and what the submitted estimate supplies

Let Gamma_a,Gamma_b be the actual nested real trial walls, U=q+s its actual inner-obstacle solution, and gamma_a,gamma_b its actual normal derivatives at the two walls. Normal velocities are real; all functions below are pulled back by their actual wall parametrizations. For variations h_a,h_b and a globally entire delta q, differentiation of the exact inner Dirichlet problem gives an outgoing delta s with complete boundary trace
delta s|Gamma_a=-delta q|Gamma_a-gamma_a h_a.
If E_Gamma denotes outgoing propagation from the actual inner wall to the actual outer wall, the exact derivative of the outer mismatch is
delta F=delta q_b-E_Gamma(delta q_a)-E_Gamma(gamma_a h_a)+gamma_b h_b.   (D)
This follows by differentiating both value traces, with the outgoing condition differentiated in the unchanged far exterior. It includes the entire field, not a quadratic approximation. A tangential parametrization change only adds the corresponding tangential derivative of the actual residual; it is not zero away from a solved outer wall and must be retained if coordinates rather than normal variations are used.

The candidate source proof applies to the ACTUAL F_t of the conformal trial family and puts it in the high-row domain of the frozen spherical inverse, with an O(t^2) correction. It does not show that the operator E_Gamma in (D), after the same exponential normalization, is a small bounded perturbation on one fixed space. The unweighted combined-field inverse is a one-wall forward solver. It is not the inverse of the complex real-wall equation (D).

For a variation whose pulled-back inner boundary datum is holomorphic in a fixed ellipse, the same complex-rotation argument applies with that analytic datum on the right of the exterior combined-field equation. Thus it gives a bounded derivative map with strict angular margins. The gain is at most eta+log(b/A), where eta is strictly below the available inner analytic width and A is strictly above the reference inner radius. The submitted proof cannot set eta equal to the boundary width or A=a at a fixed deformed wall. Repeating a frozen-base Neumann correction would spend this positive width margin repeatedly. This is the first unsupported line of that attempted Banach inverse, not a proof that the actual residual or actual family fails. No arbitrary-load counterexample is used to classify the physical source.

## Complex normal zeros have a concrete local algebraic repair

There is a useful improvement over dividing by a possibly vanishing complex normal derivative. Work with c=e^(-i chi)gamma_b in a fixed ellipse and zeta=u+i v from the base. At the base c=B=alpha+beta zeta P3, and
D0=zeta B^#-conjugate(zeta)B=alpha(zeta-conjugate(zeta))!=0.
If the actual c is close to B in that ellipse, then
D=zeta c^#-conjugate(zeta)c
stays uniformly nonzero there. In particular c and c^# have no common zero there, even though each separately may have complex zeros. For any holomorphic f satisfying the FULL compatibility identity c^# f=c f^#, the real velocity solving f+c h=0 is
h=-(zeta f^#-conjugate(zeta)f)/D.                                (B)
To verify this, multiply the numerator by c and use c f^#=c^# f; the product is D f. On the real interval both numerator and denominator are purely imaginary, so their ratio is real. Formula (B) is holomorphic and uniformly bounded on the whole fixed ellipse, including the separate zeros of c. It agrees with -f/c where c!=0 and extends it elsewhere. The same argument works for the inner normal factor near gamma(1+zeta P3), with its nonzero constant gamma in place of alpha.

The actual normals are close in any one prescribed fixed ellipse when the parameter is sufficiently small: apply the candidate source bound with a stricter source radius, differentiate its normally convergent series, and use the actual holomorphic wall parametrization. The permitted parameter still depends on that ellipse. Therefore complex phase zeros do not by themselves destroy this local algebraic elimination. Conversely, using Re(conjugate(gamma0)F)=0 alone and dividing by gamma0^# gamma0 would introduce unnecessary complex poles; (B) works only with the complete scalar compatibility equation, which has not yet been solved.

## Finite conditions versus the infinite continuation operator

The submitted exact resonance calculation and formal transpose argument show that SOME two finite regular entire incidences control the two base compatibility coordinates. This repairs the evidentiary gap in using a numerical degree-2/4 determinant as a premise. It does not assert that those same controls and a high-mode inverse remain surjective at every deformed wall. The signed flux identity supplies the remaining constant equation if the other actual trace equations hold and the normal remains close; no normal-derivative surface source is dropped.

A concrete next analytic target is therefore a factorization of the actual propagation in the common annular meridian coordinate, with the radius factor Q_t^n and a bounded invertible remainder on an explicitly specified weighted real trace space. The modulus Q_t must vary, and the three-dimensional axis weights and both conjugate normal factors must be included. The endpoint divisors of its exact ring kernel are unchanged by the common univalent Phi, as derived again in KERNEL.md. That observation suggests how an exact-width estimate could differ from the strict-margin rotation estimate. It does not establish such a factorization.

The executed test has closed actual residual membership at the frozen base, exposed the precise width loss in the attempted direct Neumann repair, and retained a bounded Bezout formula for the actual complex normal zeros. No selected-source singularity or physical nonexistence is inferred. Exactly one first open physical arrow remains: a nonzero-parameter real-wall/outgoing solution of the full coupled equation with complete first field and globally entire incidence. The prescribed plane endpoint remains downstream.
