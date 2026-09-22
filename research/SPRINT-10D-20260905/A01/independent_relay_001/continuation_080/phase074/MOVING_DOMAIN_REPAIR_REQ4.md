# Moving-domain repair: actual first and second derivatives at the spherical base

This section supplies the dependency missing from rejected req3. It is a local differentiability argument for the two specified real radial paths, with the full fields and every angular mode. Frequency analyticity for a fixed obstacle is not used as shape analyticity. The fixed-domain inverse and outgoing foundations it uses are proved in Appendix F below.

## R1. Actual far-field analytic dependence on the real shape parameter

Treat either center c=+2e3 or -2e3 separately. Put a=6 and choose a smooth real ambient field V(x)=chi(|x-c|)h((x-c)/|x-c|)(x-c)/|x-c|, with chi=1 near a and chi=0 near the center and for |x-c|>=8. This is smooth on all of R3, compactly supported inside B10, and equals h omega on the whole original wall. For sufficiently small |t|, T_t=Id+tV is a smooth global diffeomorphism: its Lipschitz perturbation of the identity has norm<1/2, hence it is injective and its inverse follows by the contraction mapping applied to x=y-tV(x); its derivative is invertible. It maps the base solid exactly to D(t), since it maps its entire boundary to c+(6+th)omega and preserves the bounded side. It is identity in a collar of Sigma=partial B12.

Let X=B12 minus the closed base ball and let H be the complex H1(X) functions with zero trace on the whole inner boundary. For the PULLED TOTAL field v_t=U_t composed with T_t, define
 J_t=det DT_t, A_t=J_t DT_t^-1 DT_t^-T,
 B_t(v,w)=integral_X[A_t grad v dot grad conjugate(w)-J_t v conjugate(w)]-<Lambda_out gamma v,gamma w>.
The exact right side is
 L(w)=<partial_r p-Lambda_out p,gamma w>, p=exp(ix3).
It is unchanged because T_t is the identity near Sigma. In particular the total field is not assigned a homogeneous outgoing condition. All original boundary conditions are retained by the zero inner trace in H.

The matrices A_t,J_t are analytic in t in every fixed smooth-coefficient norm near0, and therefore B_t is analytic as a bounded operator H->H*. At t=0 this is exactly the invertible fixed-domain operator proved in Appendix F. Factor B_t=B_0[I+B_0^-1(B_t-B_0)] and use the norm-convergent inverse series for sufficiently small |t|. This proves v_t=B_t^-1 L analytic into H1. For real t, change of variables gives the actual physical solution, by that same exterior uniqueness. Complex t is used only for a fixed-domain coefficient perturbation, not as a physical complex obstacle.

The outer trace gamma v_t is analytic in H^(1/2)(Sigma). Since T_t is identity there, it is the actual trace of U_t. The exterior scattered field has trace gamma v_t-p and is obtained by the fixed full outgoing spherical expansion at radius12. Its far-field map H^(1/2)(Sigma)->L2(S2) is bounded and linear (its coefficients contain the factorially decaying reciprocal h_l(12), as proved in Appendix F). Thus the ACTUAL far field is analytic in t near0. This step needs no moving-boundary high-regularity assertion and no truncation of the actual incident field.

## R2. Full annular fields identifying the derivatives

Use the complete spherical total field U0 and g=partial_r U0 from Appendix S, including the translation factor exp(plus or minus2i). Let W be the full outgoing solution at the base sphere with trace -h g, and set
 Z|_(r=6)=-2h partial_r W+(2/6)h^2 g.
Let Z be the full outgoing spherical solution with this trace. Both are uniquely specified genuine outgoing fields on the base exterior. We next justify the annular estimates needed to use their explicit formulas as trials for D(t), without assuming a physical continuation through a solid.

In an orthonormal spherical-harmonic basis, the degree-l coefficient norms of g are bounded by C(l+1)^s 6^(l+1)/(2l-1)!! for fixed C,s, by the complete formula for g and the positive Hankel amplitude identity in Appendix S. Here and below finitely many low modes are absorbed in C. Multiplication by our fixed h is multiplication by a spherical polynomial of degree at most5. It couples degree j only to degrees l with |l-j|<=5. Indeed the product has degree at most j+5; conversely its pairing with degree l is zero for j>l+5, since h times a degree-l harmonic is a spherical polynomial of degree at most l+5. Orthogonal projection has L2 norm at most one and multiplication has norm at most ||h||infinity. Thus the degree-l norms of -hg obey the same factorial bound with a larger fixed polynomial power of l: shifting the factorial index a bounded number of places changes that bound only by a fixed polynomial factor.

The complete DtN bound |Lambda_l|<=1+(l+1)/6 from Appendix S shows that partial_r W at6 has the same type of factorial decay, again with a larger polynomial power. Multiplication by h or h^2 has bounded degree shifts. Hence Z's boundary coefficients also have this type of bound. These are full infinite sequences, not the order6 finite trial coefficients used later.

For any compact radial annulus 0<r0<=r<=r1, the exact finite Hankel formula gives
 |h_l(r)/h_l(6)| <= exp(2r1)(6/r0)^(l+1).
To see the numerator bound, the ratio of its inverse-power term indexed l-q to the top term is
 (2r)^q l!(2l-q)!/[(l-q)!q!(2l)!] <=(2r)^q/q!.
Summing gives exp(2r1); the denominator is at least(2l-1)!!/6^(l+1) by the positive amplitude identity. A fixed number of radial derivatives changes this bound only by a constant and a fixed power of l+1, using the same finite formula. A fixed number of angular derivatives of a normalized harmonic has at most polynomial growth in l, from the addition identity and its derivatives (equivalently repeated rotation vector fields, whose degree-l norms are bounded by powers of l+1).

It follows that the full W and Z series converge with every fixed number of derivatives on that annulus: their majorants are a fixed polynomial in l times C0^l/(2l-1)!!, which is summable for every fixed C0. The same holds for the complete base scattered series because |j_l(6)|<=3*6^l/(2l+1)!!; the regular incident plane is entire. Consequently the explicit formulas for U0,W,Z define smooth Helmholtz trial functions on every such punctured annulus, with outgoing scattered parts and singularities only at c. This is a construction from the full explicit series. It does not assign the unknown physical U_t values inside either obstacle. The center is strictly inside D(t) for all parameters being used, so these functions are legitimate trials on the WHOLE actual exterior of D(t).

## R3. Whole-wall residual and identification with the actual derivative

On the fixed spherical wall, U0=0, partial_r U0=g, and the radial Helmholtz equation gives partial_r^2 U0=-(2/6)g, since the whole trace and its surface Laplacian vanish. Consider the explicit total trial
 V_t=U0+tW+(t^2/2)Z.
On the actual wall r=6+th, Taylor expansion of these smooth annular formulas gives
 V_t|_(r=6+th)=U0|6+t[h g+W|6]
  +(t^2/2)[h^2 partial_r^2 U0+2h partial_r W+Z|6]+O(t^3)=O(t^3).
All equalities are whole functions on S2. The annular derivative convergence just proved, smooth h, and Taylor's integral remainder show this residual is O(t^3) in C1(S2), with a finite constant independent of sufficiently small real t of either sign. The incoming part of V_t is the original coefficient-one plane; W and Z are outgoing. The actual difference U_t-V_t is therefore outgoing and has whole boundary value minus that residual.

The uniform actual boundary-feedback estimate established in Section5 below applies to every |t|<=1/5. The radial metric and area bounds convert the C1(S2) residual into the needed whole physical L2 trace and tangential-gradient bounds, with constants uniform near0. It follows that
 ||f_t-f_0-tW^infinity-(t^2/2)Z^infinity||_L2=O(|t|^3).
Unlike the finite order6 certificate, this argument uses FULL U0,W,Z and has no t-independent tail allowance. Combining it with the actual analytic dependence from R1 identifies
 f'_0=W^infinity, f''_0=Z^infinity.
Apply the argument separately to both actual obstacles and subtract, retaining their phases. This proves A h=Delta'(0) used in E2 and the complete second shape variation used in Appendix H. It supplies only local differentiability at the spherical base; it is neither a uniform inverse for shapes nor an extension of a physical field across an unknown solid.

This repair is a classical moving-domain/annular-trial dependency. The new finite-response inequalities and the later uniform-path conclusion are the carrying stage content. The genuine req3 gap is retained as a rejection, not erased by this repair.

