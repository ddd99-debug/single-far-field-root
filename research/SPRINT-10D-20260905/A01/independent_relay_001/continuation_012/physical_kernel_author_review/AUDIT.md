# Independent bounded audit: actual atomic geometry

The full observed author PROOF.md and STATEMENT.md were read. The focus is the exact finite-wave construction, all boundary components and the shell eigenspace. No material mathematical defect was found in the observed version.

This is a local independent audit of a native author's candidate, not a new native verification. No native process was launched or rerun. The auditor previously worked on other scattering sublemmas and the M32 reuse check, but did not author this grid construction or the submitted proof. The original single-plane problem remains unresolved.

## 1. Exact observed input

Source directory:

    .runtime/generation/results/relay001/continuation_012/

Byte snapshots in this review directory:

- OBSERVED_PROOF.md: 16921 bytes, SHA256 292cc08462882b047f387e93ecea2bffdf8370a52579bc8e64779ff9149b1c7f.
- OBSERVED_STATEMENT.md: 3290 bytes, SHA256 f52194a13078eabea81554003b0fad382b9e2bdee9dbe973716504a712d806da.

The source was being written during this bounded review. These are observed full-file bytes, not a claim about any later native terminal snapshot. FREEZE_MANIFEST.json records their comparison with the live files when this review was frozen.

The exact mathematical definition uses N=10^8, indices 0<=j,l<N,

    z_j=-1+(2j+1)/N,     phi_l=2*pi*(l+1/2)/N,
    omega_jl=(sqrt(1-z_j^2)cos(phi_l),
              sqrt(1-z_j^2)sin(phi_l),z_j),
    g=(2*N^2)^(-1) sum (delta_omega_jl+delta_-omega_jl),
    W(x)=N^(-2) sum cos(k*x dot omega_jl).

These factors are consistent with the author's complex-linear distribution convention. The measure is positive, has total mass one, and is antipodally symmetric even if some listed atoms coincide. Such coincidences combine positive weights and do not invalidate any argument. N is finite; the large number of grid points is never numerically evaluated.

## 2. Equal-area quadrature, including the poles

Write omega(z,phi)=(sqrt(1-z^2)cos(phi),sqrt(1-z^2)sin(phi),z). Away from the poles, surface measure is exactly dz dphi. Therefore each of the N-by-N rectangles has area 4*pi/N^2; boundary overlaps and polar coordinate degeneracies have surface measure zero.

For a point in the cell represented by (z_j,phi_l), one has |z-z_j|<=1/N and |phi-phi_l|<=pi/N. The elementary square-root inequality gives

    |sqrt(1-z^2)-sqrt(1-z_j^2)| <= sqrt(2*|z-z_j|).

Separating the changes in the horizontal radius, vertical coordinate, and azimuth yields the author's bound

    |omega-omega_jl| <= sqrt(2/N)+(pi+1)/N
                    < 2/sqrt(N)+5/N < 1/4000.

It is valid right up to a polar cell boundary. No bounded derivative of sqrt(1-z^2) near a pole was assumed.

The initial root message called the latter expression a cell diameter. The author proof needs, and explicitly states, only the distance to the representative. Even the stronger full-diameter version is true here: for z>=z', the same-meridian squared chord is at most 2(z-z'). To see this, the required inequality reduces to

    (1-z)(1+z') <= sqrt((1-z)(1+z)(1-z')(1+z')),

which follows by squaring and using z>=z'. Endpoint cases follow directly. For two arbitrary points in one cell, the additional azimuthal term is

    2*sqrt(1-z^2)*sqrt(1-z'^2)*(1-cos(phi-phi'))
    <= (2*pi/N)^2.

Thus the full squared diameter is at most 4/N+4*pi^2/N^2. Using pi<4 and N=10^8 shows this is strictly smaller than (2/sqrt(N)+5/N)^2. There is no hidden polar exception in either reading.

## 3. Uniform whole-ball errors and all root-band constants

The uniform spherical average of cos(k*x dot omega) is J(k|x|), where J(t)=sin(t)/t and J(0)=1. This identity follows from rotation invariance and the integral of cos(k|x|z) over -1<=z<=1.

As a function of the real unit vector omega, cos(k*x dot omega) is k|x|-Lipschitz. Its spatial gradient is -k*omega*sin(k*x dot omega), whose Lipschitz constant is at most k*(1+k|x|): use the triangle inequality and |sin A-sin B|<=|A-B|. Positive quadrature weights sum to one, so the representative-to-cell-average errors sum without amplification.

For k|x|<=2*pi+1<9 this proves

    |W-J(k|x|)| < 9/4000 < 1/160,
    k^(-1)|grad W-grad J(k|x|)| < 10/4000 < 1/40.

This is a full vector-gradient estimate, stronger than the requested radial estimate. The radial function J(k|x|) is analytic at the origin through its even power series, so no origin regularity is missing.

For t=m*pi+s, |s|<=1/4, m=1,2,

    J'(t)=(-1)^m*(t*cos(s)-sin(s))/t^2.

Use 3<pi<4, cos(s)>=31/32 and |sin(s)|<=1/4. For m=1 the numerator is strictly greater than 309/128 and t^2<(17/4)^2, giving |J'|>309/2312>1/20. For m=2 the analogous numbers are 681/128 and (33/4)^2, giving |J'|>681/8712>1/20. Both derivatives have sign (-1)^m.

Integration from t=m*pi to either endpoint gives |J|>1/80 there. Since the W error is <1/160, both endpoint signs persist. The derivative of t -> W(t*theta/k) differs from J'(t) by <1/40, so it retains sign (-1)^m and magnitude >1/40 throughout each complete band, for every real theta on S^2.

The supplied Fraction script checks these exact rational margins, including the two fractions printed in the author proof. It neither samples theta nor truncates the wave sum.

## 4. The full surfaces and the entire connected shell

For every theta, the intermediate value theorem and strict band monotonicity give a unique root t_m(theta) with |t_m-m*pi|<1/4. The finite W is real analytic. The radial derivative is uniformly nonzero at the roots, so the real analytic implicit function theorem applies in each ordinary analytic chart of S^2, including charts around its poles. Root uniqueness identifies the local functions on overlaps. Thus t_m is globally real analytic on S^2.

The maps theta -> t_m(theta)*theta/k are embeddings: their radii are positive, and radial projection provides a smooth inverse with rank-two differential. The two closed bands are disjoint. The interiors O_m include the origin and contain a ball about it, so they are open bounded radial domains with precisely the displayed analytic boundary spheres. Their exteriors are connected by radial escape to a common large sphere. Compactness and the band gap imply closure(O_1) is contained in O_2.

The sign on the entire annulus requires more than the two implicit-function arguments. The author proof supplies the missing middle estimate:

    pi+1/4 <= t <= 2*pi-1/4
    => J(t)<0 and |J(t)|>=sin(1/4)/(2*pi)>1/40.

Indeed sin(1/4)>=1/4-(1/4)^3/6>1/5 and 2*pi<8. Subtracting a field error <1/160 preserves strict negativity in this interval. Within the first band, W is decreasing and hence negative after its first root. Within the second band, W is increasing and hence negative before its second root. These three intervals cover every radial segment between the two roots without a gap.

Consequently W<0 on the entire open shell E_*=O_2 minus closure(O_1). The map (theta,s) -> ((1-s)t_1(theta)+s*t_2(theta))*theta/k, for 0<s<1, is a diffeomorphism from S^2 times (0,1) onto E_*. This proves connectedness directly, rather than inferring it from the word annulus.

## 5. Simplicity and the first eigenvalue

Put w=-W. It is a positive smooth Helmholtz solution in E_*, vanishes on both full boundary components, and has nonzero gradient at every boundary point. The last fact follows from the already nonzero radial derivative; a vector with nonzero radial component cannot vanish.

The observed author proof correctly proves the complex k^2 eigenspace is one-dimensional. If phi is any weak Dirichlet eigenfunction, smooth boundary regularity gives phi smooth up to both boundaries. In a local chart using w as the transverse defining coordinate, division of a smooth function vanishing at w=0 by w is smooth, by the elementary integral formula for its first transverse derivative. Thus h=phi/w extends smoothly to the closure. In the interior,

    div(w^2 grad h)=0.

Pairing with conjugate h and integrating by parts gives integral w^2|grad h|^2=0. The boundary term vanishes because w=0 and h is smooth there. This works for complex phi, so connectedness gives phi=c*w with c in C. No possible second complex eigenvector survives this calculation.

The assignment also asks whether k^2 is the first Dirichlet eigenvalue. Although the observed theorem needs only simplicity, this stronger description follows: minimizing the Dirichlet Rayleigh quotient on the bounded connected smooth E_* gives a nonnegative first eigenfunction phi_1, strictly positive inside by the strong maximum principle. Green's identity for w and phi_1 gives

    (k^2-lambda_1) integral_E* w*phi_1=0.

The integral is strictly positive, so lambda_1=k^2. The preceding quotient argument proves its simplicity. This is an independent completion of the first-eigenvalue description, not a repair needed by the author's actual statement.

## 6. Physical interpretation and remaining full-proof interfaces

Because W is a finite sum of real-frequency plane waves, it is globally entire in C^3 and solves the Helmholtz equation exactly. Its full Dirichlet traces on both constructed boundaries vanish. For incidence v_g=W the identically zero scattered field solves both exterior problems; exterior uniqueness makes it the physical scattered field. Both far fields are therefore zero for this one atomic superposition.

The full observed proof's Lemmas 1--3 were also read. They give a distributional difference-kernel injection into H_0^1 of a bounded open difference domain. The zero-extension argument correctly uses vanishing traces and a bounded gradient of the original smooth-boundary field; it does not impose regularity on the new difference boundary. A segment that exits the domain is estimated using only its first exit and last entry, so infinitely many crossings cause no defect. The cutoff by |Psi| then proves H_0^1 rather than merely H^1. Compact embedding after zero extension proves finite eigenspace dimension. The injectivity argument uses the entire incident wave being outgoing only when a total field vanishes on an exterior open set, followed by Fourier uniqueness.

For this strictly nested pair the difference domain is exactly E_*. Thus the one-dimensional shell eigenspace bounds the distributional kernel dimension by one, and g already supplies a nonzero element. Hence the displayed kernel equals span_C{g}. This implication uses the explicitly stated classical exterior/PDE facts. This bounded audit has not independently reopened every external source cited for those facts and is not presented as a fresh full verification of the general theorem.

A nonzero finite atomic measure is not an L^2 density: smooth cutoffs around an atom with shrinking support have L^2 norm tending to zero but give a nonzero limiting pairing with the measure. Thus the L^2 kernel is trivial. Every delta_d fails to be a multiple of the positive antipodally symmetric g, whose support has at least two distinct points. Accordingly every coefficient-one single plane wave distinguishes these particular two obstacles. The proof does not silently replace that original datum by W.

## 7. Outcome and evidence limits

No correction is requested for the observed statement or its construction. All requested constants, polar-cell estimates, full root graphs, complete-shell sign and complex eigenspace simplicity pass the independent calculations above. The first-eigenvalue assertion also follows with the explicit positive pairing supplied in Section 5.

The only additional calculation was a small exact Fraction check of elementary bounds. No grid terms, PDE solutions, outgoing scattering series or native verifier were evaluated. The finite atomic construction is a countertest to a proposed regularity property of physical difference kernels. It is not a counterexample to the original single-plane inverse obstacle problem.
