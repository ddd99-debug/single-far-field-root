# Exact comparison with the older Kelvin normalization

AUTHOR_ONLY consistency check, outside req1. The current proof is independently normalized and does not import phase014 EX as a premise. This calculation explains the matching four old coefficients without replaying its certificate or extrapolating it.

In phase014 EX write X=sqrt(3)s, Y=t. The inverted coordinates are y=(X+sqrt(3),Y,Z), and the physical coordinates are x=y/|y|^2. The two planes Y=+/-(y1-sqrt(3))/sqrt(3) invert to equal spheres of radius R=1/sqrt(3) with centers (1/(2sqrt(3)),+/-1/2,0). Their separation is1=sqrt(3)R. Their circle midpoint is o=(1/(2sqrt(3)),0,0), radius r0=1/(2sqrt(3)), and axis is the physical second coordinate.

On the transformed edge X=Y=0 the physical circle is parameterized by

  x1=sqrt(3)/(3+Z^2), x2=0, x3=Z/(3+Z^2).

Thus its angle satisfies phi=2 arctan(Z/sqrt(3)), with phi'(0)=2/sqrt(3), phi''(0)=0. The differential of inversion has meridian radial derivative -1/(3+Z^2) in X and axial derivative +1/(3+Z^2) in Y. For the phase035 Mobius coordinate, whose differential is (delta rho+i delta axial)/(2r0), the leading term is therefore

  w=sqrt(3)(-X+iY)/(3+Z^2)+higher transverse terms.

The Kelvin transform multiplies the physical field by (3+Z^2)^(-1/2) on this edge, while the phase035 cylindrical gauge multiplies it by sqrt(r0). Hence the degree-n leading amplitude in the older coordinates is, up to a nonzero constant independent of Z,

  A_old(Z)=(3+Z^2)^(-n-1/2) A_new(phi(Z)).

The orientation reversal in -X+iY changes only a fixed leading harmonic scalar/parity normalization. After division by the constant weight at0, differentiation gives

  A_old''(0)= (4/3) A_new''(0) -(2n+1)/3 A_new(0).

Here K_new=(kR)^2=k^2/3, whereas the old EX parameter was K_old=k^2. Substituting phase035's local amplitude relation

  A_new''+[K_new/3-2n^2-12n-55/4]A_new=0

into the displayed change of amplitude yields precisely

  A_old''-[c_n-4K_old/27]A_old=0,
  c_n=(8n^2+46n+54)/3.

At n=3,6,9,12 this gives c_n=88,206,372,586, respectively, exactly the four old retained coefficients. This verifies the parameter, gauge, tangent derivative and sign comparison. It is not the proof of the arbitrary-n formula: that proof is the new symbolic recurrence in the actual cylindrical/Mobius equation included in req1. No claim that the four old values alone determine the formula is made.
