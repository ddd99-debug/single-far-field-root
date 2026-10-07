# Complete new proof: actual parity through and beyond finite orbit blocking

The exact complete spectral design proof, outgoing foundation and finite-boundary-order proof are appended. They are arguments, not verdict premises. The current proof supplies every additional geometry and actual-field arrow. The unchanged original unit plane is exp(ikz), where z is the coordinate along fixed d.

## 1. What the COMPLETE spectral doublet forces

The whole shell is invariant under the horizontal reflection sigma, since P2(n3) and H4(n) are even in n3. Its pulled-back spectral projector commutes with sigma. At epsilon=0 the xy pair a(r)n1,a(r)n2 is sigma-even. Its rank2 continuation under the complete isolated spectral projector remains in the even subspace, and spans the complete double eigenspace for all sufficiently small positive epsilon. Thus sigma acts as identity on E, not merely on a selected eigenfunction. Scaling/rotation back to the original fixed k,d preserves this statement.

For any admissible common C, T=0 implies that the ACTUAL u restricted to Omega belongs to E, by its homogeneous equation and whole A/B traces. Therefore

                 u(x)=u(sigma x), x in Omega.                (1.1)

The reflected field u(sigma x) is the actual A∪sigma C response for incidence exp(-ikz), by exterior uniqueness and covariance; only its scattered part is outgoing. Equation(1.1) is deduced from the actual required endpoint, not from auxiliary incident data, an independently chosen cavity field or equal far fields in a buried pocket.

On any connected component of R³\(cl A union cl C union sigma cl C) meeting Omega, the two fields are actually defined and homogeneous. Analytic unique continuation propagates(1.1) there. If this component reaches infinity, subtracting their outgoing asymptotics would make exp(ikz)-exp(-ikz)=O(1/r) on all distant points. On z=r with kr=pi/2 modulo2pi this has modulus2, contradiction. No equality across any solid is used.

## 2. The full equatorial interval remains admissible

Let b_eta=(3/4-n1)/2+eta n2n3. Its ambient gradient is (-1/2,eta n3,eta n2). A critical point on S² satisfies

 -1/2=lambda n1, eta n3=lambda n2, eta n2=lambda n3.

If (n2,n3)!=(0,0), these equations force lambda=±eta (also covering one of n2,n3 zero when eta!=0), whence |n1|=1/(2|eta|)>1 for |eta|<1/2. For eta=0 the critical points are directly ±e1. Therefore only ±e1 are critical, with values -1/8 and7/8. In particular0 is a regular value throughout the interval. The compact family on each closed parameter subinterval has a smooth isotopy of its regular level0, from the original cap boundary at eta=0. The negative region remains a disk and the positive base its connected complement. The same can also be seen from the absence of any other critical level.

The spatial boundary F_eta(r,n)=((r-R)/w0)²-b_eta(n)=0 is regular: away from r=R its radial derivative is nonzero, and at r=R its angular gradient is nonzero. Its radial fibers lie in a fixed annulus, since b_eta<=7/8+1/4=9/8 and hence r>=R-w0 sqrt(9/8)>8L. The outer shell B remains inside3L after decreasing the initially chosen epsilon_* if necessary. All C_eta walls are therefore separated from B. Smooth ambient isotopy, identity near A/B and infinity on compact parameter ranges, preserves connectedness of C_eta and all individual exteriors; the base eta=0 has the explicit radial aperture paths given in req1's proof. Equivalently each inner fluid region reaches the outer one through its open angular disk, while every other fluid point connects radially to one of those regions.

b_eta(n)+b_eta(R_pi n)=3/4, so the finite D4 orbit blocks the middle sphere. Yet b_eta(e1)=-1/8 for every eta. Consequently the ray e1 is fluid for both C_eta and sigma C_eta at all radii. It joins Omega, outside the inner A ball, to infinity. Apply section1: T(C_eta)!=0 throughout |eta|<1/2.

For eta!=0, the degree1 part of b_eta is -n1/2, so a vertical reflection preserving C_eta would have to be the first/third plane; it reverses the nonzero n2n3 term. To justify using the whole polynomial, equality of the obstacles implies equality of their positive radial fibers on an open angular set, hence equality of the real-analytic b functions everywhere. Thus the field conclusion is not an unnoticed geometric vertical symmetry.

Finally, actual exterior responses vary continuously on any compact subinterval. Pull back the full exterior form to the fixed domain locally in parameter, identity near B and the outer radiation sphere. The coefficient difference is small in H1-form norm; the actual outgoing inverse at that parameter is bounded and has no kernel by the appended foundation. Its local inverse is continuous by a Neumann perturbation. Cover the compact parameter interval by finitely many such neighborhoods. The complete B traces are therefore continuous in L². A continuous strictly positive trace norm attains a positive minimum on the compact interval. No uniform lower bound at the possibly degenerating endpoints eta=±1/2 is asserted.

## 3. Execute the finite tilted escape with both access routes blocked

Now a=(sqrt(3)/2,0,1/2), t=99/100, b_eta=(t-a·n)/2+eta n2n3, |eta|<=1/20. If b_eta(n)<=0 then

 a·n>=t-|eta|>=47/50,
 |n-a|<=sqrt(3)/5.

It follows that n1>=3sqrt(3)/10>0 and n3>=1/2-sqrt(3)/5>0. Thus the entire closed aperture lies strictly in the positive first and third hemispheres. In particular it is disjoint both from its horizontal reflection and from its half-turn about d. On every direction at least one of b_eta(n),b_eta(sigma n) is strictly positive, and likewise for R_pi. Hence each corresponding union contains the OPEN whole middle sphere |x|=R. This is a finite barrier, not a zero-aperture limit.

The angular level0 is regular uniformly on this compact parameter interval. Here is a quantitative check without an assumed cap shape. Every zero lies in the geodesically convex cap a·n>=47/50. On that cap the spherical Hessian of -a·n/2 is (a·n)/2 times the tangent metric, at least47/100. The spherical Hessian norm of n2n3 is at most2: its Euclidean Hessian has norm1 and subtracting (2n2n3) times the tangent metric contributes at most1. Hence Hess_S b_eta>=37/100 on that cap. If a zero were a critical point, integrating this positive Hessian on the cap geodesic to a would imply b_eta(a)>=0. But b_eta(a)=(t-1)/2=-1/200. Contradiction. The negative set is nonempty and geodesically convex inside the cap; regularity and the compact isotopy from eta=0 identify one disk aperture.

As before, the complete spatial boundary F_eta=0 is regular, including its radial-face joining rim. The bound b_eta<= (t+1)/2+1/40<21/20 keeps all fibers in R±w0 sqrt(21/20), separated from B. Connectedness and all individual exterior paths follow from the single aperture and radial fibers, or its smooth ambient isotopy. For eta!=0 there is no vertical reflection: its degree1 part is -a·n/2. A plane through the third axis fixing that part must contain a and is the first/third plane, which reverses n2n3. Thus this is a genuine finite asymmetric escape from the earlier access/reflection assumptions.

The two-field common INNER pocket is explicit even though the union is not a smooth obstacle. Define

 b_*(n)=max(b_eta(n),b_eta(sigma n))>0,
 H={r n:L<r<R-w0 sqrt(b_*(n))}.

It is connected, contains Omega, and is entirely outside both Ctilde_eta and sigma Ctilde_eta as well as A. The whole middle sphere separates it from infinity. We need no C1 assertion for its boundary: it has transverse edges. If T=0, section1 gives u=u∘sigma on H by ordinary interior unique continuation. This is an actual bounded-domain equality forced from Omega, not an inferred equality in an inaccessible cavity from far fields.

## 4. The actual inner-face angle is variable

b_eta(n)-b_eta(sigma n)=n3(-a3+2eta n2). Since a3=1/2 and 2|eta|<=1/10, the second factor never vanishes. Thus the inner faces intersect exactly on n3=0, where

 n=(cos phi,sin phi,0), b=(t-a1 cos phi)/2>0,
 r=R-w0 sqrt(b).

This is a complete smooth connected equatorial curve, well outside B. The common inner pocket H approaches every one of its points from a genuine fluid wedge. Normals of the two level surfaces, up to the same harmless orientation convention, are

 N_+=H0+V e3, N_-=H0-V e3,
 H0= -2sqrt(b)/w0 n + a1/(2r)(e1-n1 n),
 V=(a3/2-eta sin phi)/r.

Here H0 is horizontal, nonzero because its radial term is nonzero, and V>0. The two planes are therefore transverse everywhere. At phi=0 and phi=pi the tangential horizontal term vanishes and eta sin phi=0, giving

 |V|/|H0|=a3 w0/(4 r sqrt(b)).                       (4.1)

The b values at these two points are distinct, with b(0)<b(pi)<1. The function r sqrt(b)=R sqrt(b)-w0 b is strictly increasing on this range, since R=10w0. The angle theta=2 arctan(|V|/|H0|) between N_+ and N_- consequently has different endpoint values at0 and pi. It is continuous along the whole closed transverse curve, and is nonconstant. Choosing the opposite normal on both inner solid faces does not change their dot product; replacing by the supplementary plane angle would likewise preserve nonconstancy.

## 5. Why the forced physical equality cannot meet this edge

Suppose T=0. On H the two ACTUAL fields u and u∘sigma agree. Each is smooth up to its own complete Ctilde or sigma Ctilde wall and zero there. At every edge point choose smooth local extensions through each of those walls only to represent their boundary jets; such an extension is NOT claimed to solve Helmholtz on the solid side. Equality in the common fluid wedge implies equality of all their boundary derivatives by approach from that wedge.

The real part of u is nonzero on every interior open subset of its connected physical exterior. Otherwise unique continuation would make it zero everywhere, contradicted by Re u((2pi n/k)d)=1+O(1/n). The complete finite-boundary-order lemma appended from phase033 therefore provides a finite least nonzero jet at every point of its zero C wall. Its proof, including the signed boundary frequency term and the harmonic lift, is reproduced in full; no analytic boundary extension is assumed or needed.

Let P_m be that nonzero leading homogeneous real Taylor polynomial at one edge point. True-side Helmholtz and boundary limits give Delta P_m=0. The two whole zero wall traces and the equality of jets make P_m vanish on both tangent planes. Let their intersection be the z'-axis and write P_m=sum_(j=0)^m z'^j p_j(x',y'). For the largest j with p_j nonzero, harmonicity gives Delta_(x',y')p_j=0, since the next coefficient is absent. Each tangent plane is a line times the z'-axis, so p_j vanishes on both lines. Its degree must be positive. A real homogeneous harmonic polynomial of degree n in two dimensions is rho^n(A cos nphi+B sin nphi). Two distinct zero lines therefore have angle an integer multiple of pi/n. Thus the normal angle theta at every point of the edge lies in pi Q intersect(0,pi).

The continuous image of the connected edge in a countable subset of R must be a point. This forces constant angle, contradicting section4. This is precisely the old finite-order/contact mechanism, now applied to the NEW actual relation forced by the complete spectral parity and the explicitly constructed bounded pocket. It does not require same incident direction for the reflected comparison, far-field equality, analyticity through solids, or access from this pocket to infinity.

Therefore T!=0 for every |eta|<=1/20 in the tilted family. The fixed positive-aperture compact smooth family has continuous actual B traces by the same full-form inverse argument used in section2; its positive minimum follows. M remains positive, and the old exact matching equivalence rules out J=0 in these families too. No rate for J or additional mass preservation is inferred.

## 6. Limits, repairs and the genuinely new input

The first proposed repair was to block D4-orbit access at finite geometry. That is possible and remains possible. The next actual test found a forced horizontal parity relation even though the physical geometry can be vertically asymmetric. The equatorial escape retains a two-field channel and fails. Tilting the aperture makes that channel disappear at finite geometry, so a global continuation argument there would be false. We preserved this failed arrow and instead used the bounded actual pocket and variable transverse angle, with its complete old finite-order proof. This excludes the stated tilted family, not all bounded corner pockets or all asymmetric apertures.

The relevant new physical input is the COMPLETE doublet's parity and the actual reflected-response relation under the required T=0. The spectral matrix, original-plane phase obstruction, finite-boundary-order lemma and rational-angle algebra are antecedents, not newly claimed discoveries. No source is erased, no arbitrary auxiliary eigenfield is realized and no unchanged old theorem is resubmitted as the new claim.

An arbitrary finite common geometry could block every needed comparison domain and arrange different or nontransverse contacts. Nothing here reduces the full original class to these examples. A complete original physical root is still absent. First unproved arrow: full matching at a finite admissible common geometry avoiding the proved access/parity/contact obstructions, with actual response control. Original UNRESOLVED.
