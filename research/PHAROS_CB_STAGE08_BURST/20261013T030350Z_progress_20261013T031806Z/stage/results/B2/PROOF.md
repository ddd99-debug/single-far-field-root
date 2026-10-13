# B2: actual-fluid phase-current propagation

Status: exploratory candidate; no native submission or accepted-fact claim.
Absolute stop: 2026-10-13T03:33:50.871359Z.

## First saved formula (2026-10-13T03:12 UTC)

Let U solve (Delta+k^2)U=0 in its actual connected exterior, U=0 on
a smooth wall patch. Choose the wall normal nu into the fluid, signed
normal coordinate t>0, H=div(nu), and q=partial_nu U. Then

    U(y,t)=t q(y)-(H(y)/2)t^2 q(y)
      +(t^3/6)[(H^2+|A|^2-k^2)q-Delta_Gamma q](y)+O(t^4).

Writing J=Im(conj(U) grad U), the first phase-sensitive wall coefficients are

    J_parallel(y,t)=t^2 Im(conj(q) grad_Gamma q)+O(t^3),
    J_nu(y,t)=-(t^3/3) div_Gamma Im(conj(q) grad_Gamma q)+O(t^4).

These follow by differentiating the Fermi-coordinate Helmholtz equation;
the coefficients multiplying q are real and hence drop out of the current.
The expansion is one-sided in real fluid. It does not continue U into material.

First intended consumer: if the entire tangential source current
Im(conj(q) grad_Gamma q) vanished on a nonempty open wall patch where q is
nonzero, q would have constant complex phase there. Boundary Cauchy uniqueness
would force the corresponding real phase of U to vanish throughout the actual
connected exterior, contradicting the unit plane wave at infinity.

First unpaid arrow: the two-wall transverse jet conditions have not been shown
to force this source-current vanishing on an open two-dimensional wall patch.
Vanishing on the one-dimensional intersection curve is insufficient.
