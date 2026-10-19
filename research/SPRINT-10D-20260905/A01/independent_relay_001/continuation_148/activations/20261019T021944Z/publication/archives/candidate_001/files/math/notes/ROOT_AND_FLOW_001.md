# Root and full derivative reconstruction

Let S0=1-alpha^4-alpha^2-beta^4-beta^2>r^4+r^2>0, A2=1+6(alpha^2 t2^2+beta^2 t3^2), c4=t2^4+t3^4, C=alpha t2^3+beta t3^3. Original endpoint algebra gives L=2b^2C. Then

S(B)=S0+A2 B^2-c4 B^4+4iBC(B^2-b^2).

For 0<=B<=b, Re S(B)>0 because it is concave in B^2, with S0>0 and S(b)=(r+b)^4+(r+b)^2>0. Hence x=sqrt_pr((sqrt_pr(1+4S)-1)/2) is the original root all the way from the real K wall to Y*. P1=2x(2x^2+1) never vanishes. This restores the missing initial fixed-t segment; the earlier 009 approach allowed t to vary and is a different path.

C!=0: Im S has a fixed nonzero sign on each of (0,b),(b,infinity). The same nested roots therefore continue on every B>=0 with P1!=0. C=0: the original root is positive only up to Bz=sqrt((A2+sqrt(A2^2+4c4 S0))/(2c4)); P1=0 at Bz. No old C!=0 target is assigned to C=0 by convention.

On [0,b], Re P1>0. Indeed write x=u+iv, U=u^2>V=v^2. Re S=U^2-6UV+V^2+U-V. If U<=3V-1/2, this expression decreases as U runs from V to 3V-1/2 and is <=-4V^2, impossible. Thus Re P1=2u(2U-6V+1)>0. Consequently Im theta is strictly increasing on this segment. Beyond b use the entire exact integral, not just its endpoint; Re(1/P1) may change sign.

For every source X in the COMPLETE real Gamma, ell is conserved. Lell=max_Gamma |ell| is attained at unique antipodal points by strict convexity; |ell(A)|<Lell since A in int K. The extrema have x=0 and Pt=0, hence V=0. W=psi V satisfies WP=Well=0, div W=0. At those extrema DW=0, so their unweighted fixed-point degeneracy is removed.

The full exact derivative is DW=psi DV+V tensor psi' dell, with

DV=[[0,-t2(12y2^2+2),-t3(12y3^2+2)], [t2(12y1^2+2),0,0], [t3(12y1^2+2),0,0]].

Along any actual complete flow branch M'=DW(F)M, M(0)=I. Equivalently M=DVflow_at_fixed_time+tau psi' V(F) tensor dell. Every real tangent direction must be tested through e^T M^T M e; every distinct pair through (F(X)-F(X'))^2/|X-X'|^2. No sampling substitutes for the continuous infimum.

For Z=(1+x)(P1 partial_ell-Pell partial1), ZP=0 but div Z=-Pell. For the composite its determinant factor is Jvol=exp(-integral_0^zeta Pell(FZ_z FW_tau X) dz). The nonunit factor multiplies the cofactor normal: N=Jvol grad P(FZ_zeta FW_tau X)/|grad P(X)|. The square root of N.N starts at +1; its nonvanishing is separate from all chord and tangent tests. Where 1+x at the W image is nonzero, Jvol=(1+x_final)/(1+x_W). Do not use that quotient on its zero set.
