# Complete coupled physical system — working derivation

New test geometry: K_±={(rho-R)^2+(z∓h)^2<a^2}, R>3a,h=a/2. Choose c=(b,0,c_z) with b>R+2a and c_z nonzero; L>0; I(x)=c+L^2(x-c)/|x-c|^2. D_±=I(K_±) are entire finite smooth obstacles. Off-plane c avoids inheriting the horizontal Euclidean reflection of the pair. The full contact circles and their two local sides are mapped, not finitely approximated.

For the ACTUAL original-unit-plane U_D define V(x)=L/|x-c| U_D(I(x)) on G_K minus {c}. Exact chain rule:
 Delta V=(L/|x-c|)^5 (Delta U_D)(I(x));
 (Delta+k^2 L^4/|x-c|^4)V=0.
In old cylindrical coordinates W=L^4/[rho^2+b^2+(z-c_z)^2-2b rho cos(theta)]^2. W has every integer Fourier coefficient nonzero when rho>0 away from c; the entire angular equation is D_m V_m+k^2 sum_j W_(m-j)V_j=0. This is a genuine infinite convolution on complete fluid circles. All K walls retain exactly zero trace and the normal transform is derived in the proof, not discarded. No old constant-k character theorem is applied.

Prescribed-plane input at the fluid point c is rigid: V(c+r omega)=L/r exp(ik c dot d+ikL^2 omega dot d/r)+O(1). The full outgoing far field is the next oscillatory coefficient, not a new freely chosen source. This gives an actual angular-tail lower bound along circles rho=b,z=c_z+delta: total L2 squared is comparable to 1/delta; any N-mode projection has squared norm at most C(2N+1)log^2(1/delta). Hence N delta log^2(1/delta)->0 leaves asymptotically all the relative energy unresolved. This concerns TOTAL V, not V1-V2 whose prescribed terms cancel.

Complete-transfer repair test: if Z=L/r U_K(I(x)) is a transported actual constant-k physical response, (Delta+k^2)Z=k^2(1-L^4/r^4)Z is nonzero on every nonempty open fluid set not confined to r=L. It cannot be made a constant-k solution by adding a homogeneous outgoing correction. For the actual U_D the difference E=U_D-Z satisfies the full volume equation and zero trace on ALL D walls. At c it necessarily has divergent local gradient cost:
 lim_(eps->0) eps^3 integral_(eps<r<r0)|grad E|^2=4pi k^2 L^6/3.
This is a cost of this singular transfer, not an impossibility theorem for direct actual two-wall correction.

Remaining physical arrow: two independently re-solved variable-potential exterior problems with the same fixed singular incident datum must have equal full outgoing coefficient and both zero walls. The current derivation neither supplies equality nor an inverse for its actual difference. Finite angular closure and a homogeneous Kelvin repair are tested false; the complete variable-coefficient solve is not declared impossible.
