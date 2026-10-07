# C122 A1 — first independent object and calculation, version 001

Role: bounded AUTHOR A1, requested gpt-6-astra / max, backend UNKNOWN; no descendants. Problem c018_topology/T027. Same lead reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. RH_MODE=RETHLAS_ONLY. Initial derivation made before reading any peer output or historical proof. This is an ordinary append-only author record, not MCP memory or independent acceptance.

## Exact physical object

Use the allowed normalization k=1,d=e3, x'=kQx with Qd=e3; all expressions below retain k for easier restoration. In cylindrical coordinates (rho,phi,z), fix L>0, a=L/4 and b=L/3 and put

    D(a,b) = { (rho,phi,z): (rho-L)^2 + (z-b cos(3phi))^2 < a^2 }.

There is no axis singularity since rho>L-a>0. The map (phi,u,v) -> ((L+u)cos phi,(L+u)sin phi,b cos(3phi)+v), u^2+v^2<a^2, is a smooth embedded solid-torus parametrization. It extends to a global vertical shear, with a radial cutoff equal to one near [L-a,L+a] and zero near the axis. Thus D, its entire toroidal boundary, and its own complete exterior are connected. Its thickness is the positive fixed a. It is a handled CB object, not an SC assumption. The fixed original incident wave is p(x)=exp(ikz), coefficient one.

For signed real t let g_t x=Q_{alpha t}x+ht e3, with Q an axial rotation, h!=0. Set D_1=D(a,b), D_2(t)=g_tD(a,b). Both are genuine full materials. No connector or discarded wall is used. Choose one fixed outer sphere enclosing all |t|<=T under consideration. The rigid map near the object can be extended, for sufficiently bounded motions or by a compactly supported isotopy, to a real diffeomorphism equal to the identity near that sphere. The field formula below uses the actual rigid image geometry, not an evaluation in the opponent's solid.

## Actual correlated responses, including all angular modes

Let U=p+s be the actual whole-wall Dirichlet total field for D, with s outgoing only. Uniqueness of that forward problem gives

    U_t(x)=exp(ikht) U(g_t^{-1}x), x in G_{D_2(t)}.

Indeed its incident part is exactly p(x), and its full zero boundary and outgoing scattered part are transported. Under s=e^{ikr}f(hat x)/r+O(r^-2),

    f_t(mu,phi)=exp(ikht(1-mu)) f(mu,phi-alpha t), mu=hat x.e3.

This is a finite, nonlinear, exact physical correlation; it does not choose a new illumination or arbitrary boundary loading. Expand the ACTUAL far field in the complete azimuthal Fourier series

    f(mu,phi)=sum_{m in Z} f_m(mu) exp(im phi).

All polar degrees remain in each f_m. The torus' threefold symmetry implies f_m=0 unless m is divisible by 3; no nonzero m or polar degree is truncated. Exact matching is equivalent to

    [1-exp(it(kh(1-mu)-m alpha))] f_m(mu)=0, every m and every -1<mu<1.   (1)

The same condition is equivalent to R=Tr_Sigma(U-U_t)=0 by outgoing uniqueness outside Sigma. This uses equality equivalence, never a far-field inverse stability bound.

## First nonautomatic calculation and failure of this matching mechanism

For h!=0,t!=0, for each fixed m the bracket in (1) has only a discrete set of zeros in mu. Continuity forces f_m=0 on the whole interval, for every m. Thus f=0. An outgoing zero-far-field solution is zero outside, and by unique continuation on the object's connected complete exterior s=0 there. The boundary condition would require p=0 on the torus, impossible since |p|=1. Therefore NO nonzero-pitch screw image in this family exactly matches its original. This conclusion includes arbitrary angular tails and any overlap/hidden comparison cells; it makes no assertion equating the fields in hidden cells.

Full far-field discrepancy is exactly

    ||f-f_t||_{L2(S2)}^2
      = 2pi sum_m int_{-1}^1 4 sin^2(t[kh(1-mu)-m alpha]/2) |f_m(mu)|^2 dmu.   (2)

Equation (2) is a complete finite change, not one negative derivative. For alpha=0, shortening a sufficiently small nonzero translation contracts the far-field discrepancy, but the only exact limit is the diagonal. For alpha!=0 the phase is unbounded with |m| and an unproved uniform contraction may NOT be inferred from a few modes. Also (2) alone provides no contraction in fixed H^(1/2)(Sigma).

## Scope and next open arrow on the SAME object

This rejects a concrete correlated-motion construction, not CB existence. It does not settle pure rotations h=0, nor independently deforming D_1,D_2. It is not offered as a new global rigidity theorem; historical/source comparison is pending.

The next positive attempt retains this corrugated torus and allows signed NONRIGID changes of its meridian radius and corrugation b on the two sides. The first missing arrow is a physical response change capable of cancelling the complete screw phase mismatch while preserving a concrete non-diagonal geometry, with actual wall normal zeros and strong costs. Merely giving the forward inverse or deleting high m does not supply that arrow.

## Reproduction and dependencies

All calculations are symbolic substitution into the Helmholtz equation, rigid covariance, Fourier uniqueness and the stated standard outgoing uniqueness/UCP steps. No floating solve, optimization, scan, interval sweep or code certificate was used. Exact source proofs of any imported scattering facts must be supplied/read before promotion. This record is author reasoning, not a verified blueprint.
