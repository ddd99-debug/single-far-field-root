# Exact finite residual set for the original fixed direction

AUTHOR_RESEARCH. Algebraic/geometric reduction only. This does not extend a field, assign a new zero label, or delete a support point.

## Statement

For the original fixed real unit tangential t and nu=e1, the original quartic Q has only finitely many points satisfying P_a=P_s=0 in the corresponding null frame. Consequently, for the original fixed support plane and fixed t, only finitely many real support feet can have any aligned physical endpoint. Every such foot remains in the whole M and must still be handled if required by K_M.

## Exact elimination proof

At Pa=Ps=0, write lambda=P_n. In a real orthonormal frame, Pa=(P_n+iP_t)/2, so P_t=iP_n. Therefore

grad P=lambda v, v=nu+i t.

In original signed-permutation Cartesian coordinates this means

4z_j^3+2z_j=lambda v_j, j=1,2,3,

together with P(z)=0. The vector v is fixed and nonzero, with v1=1. Consider the free rank-27 algebra over C[lambda]

A=C[lambda,z1,z2,z3]/(z_j^3+z_j/2-lambda v_j/4, j=1,2,3).

A has basis z1^i z2^j z3^k with 0<=i,j,k<=2, because each relation is monic in its own variable. Let N(lambda) be the determinant of multiplication by P on this basis. Its matrix entries are polynomials in lambda, so N is a polynomial. At every parameter where the cubic roots are distinct, diagonal evaluation identifies this determinant with the product of P over all 27 root triples. The identity extends to every lambda by polynomial continuity. Equivalently the product formula follows from successive one-variable resultants and retains all multiplicities.

At lambda=0, each coordinate is 0 or +/-i/sqrt(2). Its f value is respectively 0 or -1/4. Thus none of the 27 P values is zero and exactly

N(0)=-(5/4)^6 (3/2)^12 (7/4)^8 !=0.

Therefore N is not the zero polynomial. Every aligned Q point has N(lambda)=0, hence one of finitely many lambda values. For each lambda there are at most 27 cubic root triples. This proves finiteness without a genericity assumption, a sampled direction or a projective Gauss-map theorem.

An explicit conservative bound follows as well. The cubic equations imply |z_j|<=C(1+|lambda|)^(1/3), with C depending only on fixed v. Hence each P value is O((1+|lambda|)^(4/3)) and |N(lambda)|=O((1+|lambda|)^36). A polynomial with this growth has degree at most 36, so at most 972 distinct aligned Q points occur. The bound is deliberately coarse and is not used to replace the exact set by sampled points.

## Physical endpoint and full-support consequence

For an aligned point Y and fixed real plane {z_n=r}, a representation Y=S+h(nu+i t) with S real on that plane determines h uniquely from h=Y_n-r and then S=Y-h(nu+i t). Either this S is real and belongs to M, or the aligned point is irrelevant to that original physical leaf. Thus the set B_align of possible aligned support feet is finite. Its definition uses all aligned points, not merely roots already known to be physical.

For S in M minus B_align, every endpoint supplied by accepted R is nonaligned: it has Pa!=0 or Ps!=0, and in the latter Pa=0 case chi=Ps^2!=0. Accepted G and candidate review_002 H therefore cover every such S if H is independently accepted. For every compact E contained in M minus B_align, their finite K_E conclusion applies with the original wall parameters. No uniform radius as E approaches B_align is inferred.

This is an exact reduction to finitely many possible residual original leaves. It is not M_seed=M: some residual feet may still require an aligned physical seed, and the coordinator's calibration proves such aligned root geometry can occur. It is also not a source-cycle deformation around those leaves; all roots, all source faces and the nonzero Xi charge remain.

## Reproduction and first unpaid arrow

Reproduce N symbolically as the determinant of the stated 27 by 27 multiplication matrix, or verify the product and its exact nonzero value at zero. No execution or expansion of this determinant is needed for the displayed finiteness proof. The first unpaid field implication remains actual ambient extension at each required aligned residual leaf. A finite exceptional set alone does not satisfy a Hartogs circle/core condition.
