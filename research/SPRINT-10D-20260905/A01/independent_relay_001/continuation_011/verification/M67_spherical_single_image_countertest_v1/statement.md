# Exact countertests of the stated spherical single-image reflection lemma

This is a bounded author-side mathematical check of Lemmas 2.1--2.2 in
Hu--Liu, WIAS preprint 1952 (2014), in the exact downloaded version bound
by the manifest. It is not a fresh native verification, a full paper
review, or a result about the original fixed-plane inverse problem.

1. Let k,R>0, y in R^3 with Y=|y|>R, and y*=R^2 y/Y^2. There exists
   an outgoing exterior Dirichlet Green field u with

       (Delta+k^2)u=-delta_y in {|x|>R},   u=0 on {|x|=R}.

   No analytic continuation of this actual field across the sphere
   can satisfy, on the entire ball as a distribution,

       (Delta+k^2)u=C delta_(y*)

   for any complex constant C. Thus the complete conclusion (including
   Equation 2.2) of the source's Lemma 2.1 fails already in dimension 3.
   Correcting its image coefficient alone does not repair this conclusion.

2. For the negative Kelvin extension

       v_tilde(x)=-(R/|x|)^(N-2) v(R^2 x/|x|^2)

   of a harmonic field with Delta v=-delta_y, the image Dirac coefficient
   is (|y*|/R)^(N-2), not (R/|y*|)^(N+2). This follows from the full
   inversion Jacobian and supplies an independent exact normalization
   countertest of the source's Equation 2.6.

3. In dimension 3, let v be the actual harmonic exterior ball Green
   function. If a continuous kernel K is smooth near s=Y and satisfies
   the source's diagonal identity

       K(Y,Y)=-k^2(Y^2-R^2)/(4Y),

   then for some fixed r>Y near Y the Volterra expression

       v(r,theta)+integral_R^r K(r,s)v(s,theta) ds

   has the nonzero logarithmic angular singularity

       K(r,Y)/(2pi) log(1/angle(theta,y/Y))+O(1).

   Consequently point-source singularities cannot be transported by
   this Volterra formula while silently discarding the radial ray.

The full source proof and Remark 2.1 were read and the relevant original
pages visually checked. For finite y, the printed lemma excludes only
y*. Its annular construction also leaves the origin untreated when the
outer radius tends to infinity. The countertests do not identify the
minimal singular set of the actual Helmholtz Green continuation, do not
disprove every weaker reflection theorem, and do not assess the paper's
other uniqueness conclusions.
