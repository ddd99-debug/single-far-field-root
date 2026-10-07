# Executed new reasoning, before verification

## 1. Actual planar derivative

For the already supplied COMPLETE shell doublet, horizontal reflection acts as +I. At a hypothetical T=0, the actual u belongs to that eigenspace on Omega, so partial_d u=0 on the entire open equatorial shell section. Interior constant-coefficient ellipticity makes partial_d u real analytic in its TRUE three-dimensional fluid neighborhood. Its restriction is therefore a real analytic function on the true planar fluid, although it need not solve a two-dimensional Helmholtz equation. The identity theorem applies on its connected planar component.

If that component is unbounded, compact obstacles make it contain the entire sufficiently distant planar exterior. Green representation on one fixed exterior sphere, with BOTH value and normal terms, gives partial_d u=ik+O(1/r) there, contradicting the continued zero. Finite pairwise separated balls cut out separated closed disks or points; elementary finite detours give planar connectedness. Thus the full finite-ball implementation is excluded, not just its small-interaction regime. This says nothing by itself about an infinite packing limit or positive trace infima.

## 2. Exact graded parameter coefficients

On the reference annulus 1<r<2, choose the analytic D4-standard spectral frame by the full rank-three Riesz projector followed by the fixed standard-isotypic group projection. This selects rank2 even at epsilon=0, without dividing by the splitting eigenvalue gap. The resulting shifted-resolvent eigenvalue is scalar by irreducibility, hence the actual lambda_xy is holomorphic in a complex disk. The material frame is analytic in H1; fixed-inner-collar elliptic regularity gives holomorphic L2 normal data g_i(epsilon). On a smaller closed disk radius rho, Cauchy gives ||g_i,n||<=C rho^-n.

Finite Eulerian shape jets e_i,n on the CLOSED base annulus are defined from the material derivatives and the formal inverse of the radial diffeomorphism. Each finite order uses only smooth chain rules, not a convergent spatial extension through the outer wall. They obey

 (-Delta-lambda_*)e_n=sum_(j=1..n)lambda_j e_(n-j),
 e_n(1)=0,
 e_n(2)=-sum_[j<n,a+2b=n-j] P2^a H4^b/(a! b!) partial_r^(a+b)e_j(2).

If earlier coefficients have degree<=2j+1, every displayed outer term has degree<=2n+1. High modes l>2n+1 have zero source and both zero traces at the nonresonant unperturbed radial operator; they vanish. The resonant ambiguity is only l=1. Hence g_i,n has EXACT degree<=2n+1. This is a statement about every Taylor coefficient, not a finite truncation of g_i(epsilon).

## 3. Full radial IVP and support

For lambda in the compact parameter image, let f_l solve the actual radial IVP f_l(1)=0,f_l'(1)=1. With t=log r and f_l=e^(-t/2)v_l, Duhamel gives

 |f_l(r,lambda)| <= r^l/(2l+1) exp(|lambda|(R^2-1)/(4(l+1/2))), 1<=r<=R.

Fixed derivatives cost polynomial powers of l and constants depending on fixed R, never an extra exponential in l. The exact degree bound then gives

 sum_l (1+l)^s R^l ||g_i(epsilon)_l|| <= C_s R sum_n (1+n)^(s+1) (|epsilon|R^2/rho)^n.

Therefore the FULL radial series and all fixed derivatives converge for |epsilon|R^2<rho. It matches the true inner Cauchy data and hence the actual eigenfield in a collar, then throughout their common shell. Choose R_epsilon=sqrt(rho/(2epsilon)), shrinking epsilon so R_epsilon>3. No stable noisy-data inverse is asserted; constants may be enormous as R grows.

If every common component is strictly inside L R_epsilon, choose an enclosing radius below that limit. The true truncated exterior is connected: every fluid point has a path to infinity, and the segment up to its first entry into the obstacle-free enclosing collar stays inside; that collar connects all such paths. Thus the constructed eigenfield continuation equals the actual u throughout that truncated fluid. Splicing on the complete collar yields a homogeneous ORIGINAL-unit-plane field on the entire exterior of A, genuinely filling C with the continuation, not zero. Its full Cauchy data match and no layer is silently erased. Exterior uniqueness gives U_A. That field is D4-invariant, whereas the complete shell E has no invariant vector, contradiction.

## 4. Finite off-plane escape to be tested

With R=10L,w=L and eta=1/100, take b(n)=(3/4-n3)/2+eta n1+eta n1 n2 and C={((r-R)/w)^2<b(n)}. Its aperture lies strictly north of the equatorial plane; b on the equator is positive. The physical planar component is bounded, while the three-dimensional exterior passes through the north aperture. Its degree-one horizontal part fixes the only possible vertical reflection plane, and the n1 n2 term breaks it. Thus neither planar access nor vertical reflection alone excludes it.

At the equatorial wall curves partial_(n3)b=-1/2, so the wall normal has nonzero d-component. The rim is NOT orthogonal to the plane. A bounded lower-halfspace component does exist here by the positive lower-hemisphere radial fibers, but it does not satisfy the old orthogonal-rim theorem; additionally that old theorem assumes nu dot d=0, not nu=d. No old mouth verdict is imported. If the new support theorem is valid, this actual finite escape is nevertheless excluded for all sufficiently small epsilon because its whole support is less than11L<R_epsilon L. This is a whole-support obstruction, not another tuned contact-angle lemma.

## 5. Hostile test of the crucial hypothesis

Ordinary parameter analyticity alone cannot give a growing extension radius. Start from the simple positive radial shell field sin(k0(r-a))/r on a<r<a+pi/k0. Add alpha Re G_A(k0;x,p) with a fixed point p outside the outer sphere. The real analytic implicit function theorem supplies an analytic outer zero graph for small alpha. The eigenfield still has a singularity at p for every nonzero alpha. Its first shape coefficient has infinitely many angular degrees: otherwise separation and the complete radial nonresonance for l>0 would make the Green perturbation finite-angular in a collar, hence globally so away from A and p, contradicting its pole. This is an auxiliary real shell example, not an original physical counterpair. It identifies exactly why the polynomial degree grading is indispensable.
