# Uniform cross-wall domain: new followthrough, not a radius gain

AUTHOR_RESEARCH, created after author packet_001. Not included in that frozen theorem unless separately re-frozen. No acceptance is inherited.

The simple separation estimate used in packet_001 Part D is sufficient but need not shrink the analytic strip with 1-rho. This is an actual further test on the SAME two homothetic walls, not a change of scatterer or density.

For each fixed rotation axis and real center t, define on all of R3 the positively homogeneous real map H_t(u theta)=u R_t(theta)theta, u>=0, H_t(0)=0. Its real inverse is y/R_t(yhat). Set r=25/28, h0=39/50. Since R_t>=r_*>h0 and ||grad R_t||<=2r^3/3, its inverse is Lipschitz with

  L_inv <= 50/39 + (2r^3/3)(50/39)^2.

This follows from its differential away from zero; integrating straight segments is legitimate through the isolated origin by continuity. The same argument applied to H_z-H_t gives global Lipschitz constant <=D1 from the existing full radial/gradient estimate, rather than adding unrelated pointwise displacements.

Hence for any x=u theta,y=v phi, u,v>=0, including u=1,v=rho or any separated inner observation radius,

  |(H_z(x)-H_z(y))-(H_t(x)-H_t(y))|
       <= D1 L_inv |H_t(x)-H_t(y)|.

The existing exact D1 bound gives D1 L_inv<41/100<sqrt(2)-1. Thus every distinct pair has

  Re[(H_z(x)-H_z(y))^2] >= (119/10000)|H_t(x)-H_t(y)|^2>0

through the SAME |Im z|<=1/20 strip. Physical maps L_z H_z preserve the bilinear chord square. All quantities here refer to the actual homothetic charts and the same kernel.

The important limit: this pays a common analytic kernel DOMAIN, not uniform cross-wall operator/inverse NORMS as rho tends to1. The real distance on the right can still tend to zero. The exact same-field outer relation is analytic on this domain but does not by itself improve the already proved moment exponent rho b0. This is not a new physical exclusion and not W for the remaining range. It only removes one crude domain-size loss in the joint-operator attempt. The missing signed plane contribution estimate remains.
