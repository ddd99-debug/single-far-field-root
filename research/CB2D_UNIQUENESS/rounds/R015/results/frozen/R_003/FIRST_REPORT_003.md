# R_003 first independent report: the retained radial band has no exact pair

Verdict: CHECKPOINT. The complete stated radial-band exclusion passes this targeted reconstruction. No proof repair or extra geometric hypothesis is needed. This is a restricted standard spectral-smallness result, not U or a complete general N2/X2/X0/M branch.

This report is frozen before any reviewer extension, author feedback or use of the original main's separate stronger estimate. The only new author object reviewed is input/inbox/RADIAL_BARRIER_004/COORDINATOR_RADIAL_LOBE_BARRIER_004.md, SHA256 09b8cd70001ff1770566e7d25511c7d080ebbafb7a9f1a32fafd6a73711e1f26. Its whole text was read. The supplied manifest matches. R001/R002 first reports and outputs are preserved; R001 author-only additions are not dependencies. RH_MODE=AUDIT_RH; original hard end remains 2026-10-21T01:14:23Z. No whole verifier, nested role or prohibited service/memory action is used.

## Accepted exact scope

In normalized coordinates, any two smooth positive radial Jordan materials about the same origin, both satisfying 49/20<=rho_j(theta)<=91/20, have distinct actual complete complex far fields for the original coefficient-one plane wave unless the materials coincide. This covers any finite- or infinite-mode smooth radial shapes satisfying these bounds, not merely the C reflection chart. It does not cover arbitrary original materials or radial shapes outside this band.

## Reconstruction and delicate points

1. The common fluid is exactly E={r>max(rho_1,rho_2)} and is connected to infinity by radial paths. Equal complete far fields give zero outgoing difference outside a large circle by Rellich; unique continuation occurs only in E. Since the incident field is the same, the total fields agree there. No bounded hidden common-fluid component exists in this radial class.

2. Distinct continuous radii give, after exchanging labels if needed, a nonempty open A={rho_1(theta)<r<rho_2(theta)}. Use u=U_D1 only on A, a subset of its actual exterior. Every point of boundary A lies on one of the two original walls. On the lower wall u=0 by the original boundary condition. On an upper wall point with rho_2>rho_1, approach radially from E and use actual-field equality and the zero boundary value of U_D2. At contacts, U_D1's own wall value is zero. This establishes every lobe boundary value, with no continuation through either material.

3. Smooth boundary regularity for the actual original forward solution gives a uniform bound M for |grad U_D1| on the compact part of its closed exterior containing A. This is a fixed-pair bound; no uniform bound over all geometries is assumed. If d_A(x)=dist(x,boundary A), the open segment to a closest boundary point lies in A. Integration along it gives |u(x)|<=M d_A(x).

4. Let chi be zero on [0,1], one on [2,infinity), with bounded derivative, and set u_epsilon=chi(d_A/epsilon)u. The distance function is 1-Lipschitz. On the cutoff layer, |u grad chi(d_A/epsilon)|<=2M||chi'||_infinity. The layer {x in A:d_A(x)<2epsilon} decreases to the empty set and has area tending to zero because A is bounded. Therefore u_epsilon->u in H1(A). Each u_epsilon has compact support in A; interior mollification gives C_c^infinity(A) approximation. Thus u belongs to H1_0(A) even with infinitely many components, tangential contacts, or a complicated contact set. This spells out the source's distance-cutoff argument; it does not assume a Lipschitz lobe boundary or finite intersection count.

5. Testing the weak Helmholtz equation with the complex conjugate through that approximation gives

    integral_A |grad u|^2 = integral_A |u|^2.

There is no corner/contact flux discarded. Both real phases are included in this equality. The field cannot be identically zero on nonempty A: vanishing on any open component would imply vanishing in connected G_D1 by unique continuation, contradicting U_D1=p+s_D1, |p|=1 and s_D1=O(r^(-1/2)) at infinity.

6. Zero extension of the compact approximants into Omega={a<r<b} proves the extended field lies in H1_0(Omega), with exactly the same mass and gradient integrals. The extension is NOT claimed to satisfy homogeneous Helmholtz across the lobe walls; its distributional second derivatives can retain wall sources. Only its Sobolev membership and quadratic integrals are used.

7. Apply one-dimensional Dirichlet Poincare on (a,b) first to compactly supported smooth annular approximants, integrate in theta and then pass in H1. For the complex field it applies to both components. Polar weights give

    integral_Omega |grad u|^2
       >= a integral |partial_r u|^2 dr dtheta
       >= [a pi^2/(b-a)^2] integral |u|^2 dr dtheta
       >= [(a/b) pi^2/(b-a)^2] integral_Omega |u|^2.

With a=49/20,b=91/20 the coefficient is exactly

    (a/b) pi^2/(b-a)^2 = 100 pi^2/819 > 100/91 > 1.

The first strict inequality uses only pi>3. This contradicts the nonzero actual field's energy equality. There is no nonresonance assumption: a hypothetical eigenfunction at energy 1 is contradicted by a proved lower bound.

8. Under y=k O^T x, with Oe1=d, the plane wave remains exp(i y1), amplitude one. The physical materials have radii in [a/k,b/k]. The spectral lower bound is k^2 times the normalized bound, whereas the physical energy identity is integral |grad u|^2=k^2 integral |u|^2. Thus the same strict contradiction holds at the original fixed k,d.

## Decision change and limits

C's budget sum |x_j|<=0.7, base 3.5 and fixed 0.35 sin(3theta) gives 2.45<=rho<=4.55. Its reflected partner has the same bounds and is distinct because the fixed third sine coefficient cannot be cancelled by the other permitted modes. Therefore the entire retained reflection chart has no exact same-data pair. Arbitrary smooth radial continuation retaining these same bounds is equally excluded; finite-fit descent cannot overcome this theorem.

R002's actual finite-displacement inequality remains valid and is not rewritten. Its earlier limited-continuation recommendation is now superseded for exact-root pursuit within this band by new mathematical input. The recommendation is NO-GO for that terminal construction route, including further endpoint certification undertaken merely to approach a root there. This does not condemn finite descent as a numerical observation or establish a residual lower bound for any enlarged class.

No compactness-positive-residual corollary or numerical residual floor is asserted in this first report. No constants are improved. The main's separate unfinished estimate and C002's interrupted calculation are not acceptance premises.

First remaining construction obligation: obtain a genuinely different admissible actual-response mechanism outside the excluded class and close its complete original complex compatibility to an exact non-diagonal pair; merely failing the thin-band test is not evidence of existence. General U, B, N2, X2, X0 and M remain open. This stage does not end R015.
