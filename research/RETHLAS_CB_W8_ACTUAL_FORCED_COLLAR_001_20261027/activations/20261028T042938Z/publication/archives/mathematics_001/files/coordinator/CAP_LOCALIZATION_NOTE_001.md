# W8 coordinator source calculation — author research, not accepted

This is a diagnostic formula to check against the authors' actual field estimates. It supplies no S/48 bound and is not a new carrying theorem.

Keep the fixed reference complete fluid, the actual pulled form B_lambda, its real symmetric C_lambda and positive j_lambda, and s_lambda=u_lambda-V_lambda^H. Partition only along smooth artificial interfaces and the fixed pulled housing cap. In each open piece define

v_lambda = div(C'_lambda grad s_lambda)+k^2 j'_lambda s_lambda.

For tests vanishing on all actual material walls, integration by parts piece by piece gives

hcal_lambda(t)=sum_cells integral v_lambda t
 + integral_A0 [dot(qH composed Xi times J_S)-sum_sides n_side.C'_lambda grad s_lambda] t
 - sum_other_cuts integral [sum_sides n_side.C'_lambda grad s_lambda] t.

The cut formula is weak duality H^(-1/2),H^(1/2) where necessary. It assumes enough piecewise regularity to define the indicated normal trace; alternatively the expression is defined by the original variational functional, not by asserting an unjustified pointwise derivative. At an artificial cut through a smooth coefficient/field region, the two outward conormals cancel. At the virtual housing cap the full field s has its genuine jump in conormal, so this cancellation cannot be asserted. A localization multiplies tests by its actual cutoff and retains the product-gradient term as well. The derivative density includes the surface Jacobian and actual housing conormal material derivative.

Proof: on each piece, write minus integral C' grad s.grad t as integral div(C' grad s)t minus its outward flux; add the k^2 j' term and the exact aperture derivative. Summing the pieces gives the formula with outward normals, and therefore no arbitrary orientation choice or independent source.

This calculation isolates exactly the inputs a cell extension of a unit E trace must test. Under x=x_p+rho_p t, field amplitude A_p, each normalized functional is divided by A_p rho_p. The same A_p and physical trace area must be restored at output. It remains unproved that the resulting actual dual functionals, cut data and common exterior response have a usable integrated paired norm at the original frozen parameters. A finite upper bound in terms of the full unknown field energy does not close that estimate.
