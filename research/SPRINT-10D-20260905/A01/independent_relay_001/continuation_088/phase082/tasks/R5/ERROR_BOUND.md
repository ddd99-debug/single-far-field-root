# Complete-boundary residual to actual far-field error

Author derivation awaiting independent sign review. This is classical exterior multiplier theory specialized to the chosen finite geometry, not a new inverse theorem.

Let k=1, D be bounded C-infinity and strictly star shaped about 0, Gamma its complete boundary, nu the material-to-fluid normal, a=x dot nu>=a0>0, |x|<=R. Let w be the actual outgoing Helmholtz solution with complete Dirichlet trace f, and q=partial_nu w. Normalize w(r theta)=exp(ir)F(theta)/r+O(r^-2). All fields and boundary derivatives below are the true exterior traces.

Define r=|x| and

P=2 Re[(x dot grad(conj(w))+conj(w)+i r conj(w)) grad(w)]
  -x (|grad(w)|^2-|w|^2).

Product differentiation, using Delta w=-w and div Im(conj(w)grad(w))=0, gives

div P=|partial_r w-i w|^2+|grad_tan_to_sphere w|^2>=0.

The outgoing expansion gives integral_(|x|=T) P dot xhat ->0. The divergence theorem on B_T minus closure(D) consequently gives integral_Gamma P dot nu<=0. Write x_T=x-a nu and B=x_T dot grad_Gamma(conj(f))+conj(f)+i r conj(f). The complete boundary expression is

integral_Gamma [a|q|^2+2 Re(B q)-a|grad_Gamma f|^2+a|f|^2]<=0.

Dropping the last nonnegative term and applying 2|B q|<=(a/2)|q|^2+2|B|^2/a proves

||q||_2^2 <= (2 R/a0)||grad_Gamma f||_2^2+(4/a0^2)||B||_2^2
 <= [2R/a0+8R^2/a0^2]||grad_Gamma f||_2^2
    +[8(1+R)^2/a0^2]||f||_2^2.

The complete Green far-field formula, with either consistent sign convention, implies

||F||_(L2(S2)) <= sqrt(|Gamma|/(4 pi)) (||f||_2+||q||_2).

For a radial graph X(n)=r(n)n with rmin<=r<=R and |grad_S r|<=L, one has

a0 >= rmin^2/(R+L), |Gamma|<=4 pi R(R+L),
||f||_2<=sqrt(4 pi R(R+L)) sup|f(X(n))|,
||grad_Gamma f||_2<=sqrt(4 pi R(R+L))/rmin sup|grad_S(f o X)|.

These give explicit stable constants for the exact finite shapes in GEOMETRY.md. For a chosen outgoing MFS field v=sum c_j exp(i|x-z_j|)/(4 pi|x-z_j|) whose sources are strictly in D, the error w=u_D^s-v has trace f=-p-v on ALL Gamma. Thus the estimate bounds the difference between the exact physical far field and the complete finite-source far field. It is not a claim that this approximation is exact.

If delta=rmin-max|z_j|>0 and C=sum|c_j|, direct differentiation yields

sup|f| <= 1+C/(4 pi delta),
sup|grad_S(f o X)| <= (R+L)[1+C/(4 pi)(delta^-1+delta^-2)].

The pure-stdlib diagnostic uses still coarser rational upper bounds (4pi>12, pi<22/7, |c|<=|Re c|+|Im c|), treating every stored source coordinate and coefficient as an exact dyadic rational. The resulting large upper bound is an actual analytic error bound after this derivation is reviewed; collocation and holdout residuals remain uncertified floats. No small numerical residual alone enters the physical conclusion.

Scaling back to the prescribed original k,d uses y=k O^T x with O e3=d, radii/source positions divided by k, incident coefficient unchanged. The dimensionless physical far amplitude F rescales to F(O^T theta)/k; all equality and non-equality questions are invariant under this exact normalization.
