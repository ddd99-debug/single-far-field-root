# Proposition 337. A necessary balance for arbitrary two-form corrections at a double terminal

## statement

Let a nonreal target have exactly two strict exterior contacts with a smooth body, with distinct, complex-linearly independent \(m_i=n_i+i v_i\) in the notation of Proposition 302. Use the two smooth signed clearance functions \(s_i\), the tie \(T=\{s_2=s_1\}\), its coordinate \(s=s_i\), and the edge \(T_0=\{s_1=s_2=0\}\). Put \(f=s_2-s_1\). For each branch allow a smooth three-form \(Q_i\) with restriction at \(s_i=0\)
\[
               Q_i|_{\{s_i=0\}}=h_i\,\alpha_i\wedge d\alpha_i
                           \big|_{\{s_i=0\}} .
\]
There is no restriction here on its terms containing \(ds_i\), or on its interior extension. Consider an arbitrary smooth two-form \(\beta\) on \(T\) up to its edge in the correction
\[
      1_{\{f>0\}}Q_1+1_{\{f<0\}}Q_2+\delta_0(f)\,df\wedge\beta .
\]
Suppose this comparison has the following two properties for **all** transverse complex surface tests in a neighborhood, using the orientation of \(ds_1,\alpha_1,ds_2,\alpha_2\).

1. On \(T\) on the open side \(s>0\) the singular part of its exterior derivative has one fixed weak sign.
2. On \(T_0\) the correction in the boundary integral has one fixed weak sign, i.e. \(\beta\) on the testing two-plane of the edge has a fixed weak sign relative to \(\alpha_1\wedge\alpha_2\).

The two signs can be chosen independently. Then the edge restriction of \(\beta\) is \(g\,\alpha_1\wedge\alpha_2\) for a smooth scalar \(g\), and necessarily
\[
     \frac{h_1-g}{L_1}=\frac{h_2-g}{L_2}\quad\text{on }T_0,\qquad
     L_i=e_i\cdot d\nu_i[e_i]+\Re(1/\lambda_i),
     \qquad Z=y_i+\lambda_i m_i,                                    \tag{337.1}
\]
where \(e_i\) is a real unit tangent to the circle at the respective contact. Both conclusions on signs may be required only on a dense family of transverse tangent planes. This includes tests with nonisotropic normal and simplicity on both rulings.

## proof

At a point of the tie complete the complex-linear covectors \(a_i=m_i\cdot dZ=ds_i+i\alpha_i\) by a third complex-linear covector \(c\). These are pointwise coordinates for tangents. Test by all complex two-planes
\[
                       c=k_1a_1+k_2a_2 ,
\]
realized by affine surfaces, with \(k_1,k_2\) complex. Their complex orientation is the one in the statement. All restrictions and signs depend continuously on these coefficients. Nonisotropic normals and nonvanishing on both \(m_i\) exclude just proper algebraic conditions since \(m_1,m_2\) are independent null vectors with \(m_1\cdot m_2\ne0\). Indeed a two-dimensional totally isotropic subspace in this nondegenerate three-dimensional complex quadratic space is impossible by dimension of its orthogonal complement.

On \(T_0\) one has \(c=i k_1\alpha_1+i k_2\alpha_2\) on the test. Thus the two free real coordinates \(\Re c,\Im c\) are an arbitrary real linear function of the two coordinates \(\alpha_1,\alpha_2\). Evaluating \(\beta\) on the resulting graph gives a scalar constant plus a linear function of the four matrix entries plus a multiple of their determinant. For a fixed weak sign on all real matrices the determinant coefficient must vanish by testing large matrices of opposite determinant, and the linear part must vanish too. Consequently, as forms on the four-dimensional edge,
\[
                          \beta=g\alpha_1\wedge\alpha_2
\]
for a smooth scalar \(g\). This is a conclusion only upon restriction to the edge, and it holds throughout the edge neighborhood.

The singular derivative tests the three-form
\(K=Q_1-Q_2-d_T\beta\)
on \(T\), since the current in the derivative is \(\delta_0(f)df\wedge K\). Taking the limit on the edge retains its sign by smoothness, for each fixed test. In \(T\) let \(H=\ker(\alpha_2-\alpha_1)\). This is the complex two-plane \(\ker(a_2-a_1)\). On a testing three-plane in \(T\) its intersection is the complex line with \(a_2=a_1,\ c=(k_1+k_2)a_1\). Hold \(k_1+k_2\) fixed. Varying \(k_2\) changes the third real vector, with \(ds=\alpha_1=0,\ \alpha_2=1\), by an arbitrary vector of the complex line \(E=\ker a_1\cap\ker a_2\), with both signs. The orientation of the three test coordinates \(ds,\alpha_1,\alpha_2\) remains fixed. Hence \(K\) must vanish on the complex line in \(H\) paired with any third vector of \(E\). Adding any vector on the first line to that third vector has no effect, so the third vector may be any element of \(H\). The lines obtained by varying the sum are dense in the complex lines of \(H\). It follows that \(K|_H=0\): every real three-plane in a complex two-plane contains a complex line by intersection with its imaginary multiple.

Now restrict to \(H\cap TT_0\). On this real three-plane \(\alpha_1=\alpha_2=\alpha\), and
\[
   0=K|_{H\cap TT_0}
       =\alpha\wedge\big((h_1-g)d\alpha_1-(h_2-g)d\alpha_2\big)
                                               \big|_{H\cap TT_0}.
\]
In this expression \(d\alpha_i\) are **ambient** exterior derivatives restricted to the indicated plane, and need not coincide. In particular the \(g\) terms must be retained, since
\(d(\alpha_1\wedge\alpha_2)=\alpha_2\wedge d\alpha_1-\alpha_1\wedge d\alpha_2\). By Proposition 302 on \(E\),
\[
 d\alpha_i=-\frac{|\lambda_i|^{-2}}{L_i}
                 \Re(e_i\cdot dZ)\wedge\Im(e_i\cdot dZ).
\]
The two lengths \(|\lambda_i|\) equal the same circle radius. For a vector \(\zeta\) spanning \(E\) one has \(\zeta^2=(e_i\cdot\zeta)^2\ne0\), by decomposing in the null frame of each contact and using \(m_1\cdot m_2\ne0\). Thus the two area elements are identical. Using any third vector in \(H\cap TT_0\) having \(\alpha=1\) gives (337.1).

For the outward counting application of Proposition 302 the regular level density is \(-ds\wedge Q\). The singular correction to this density at the limiting edge is read with the sign of \(g\), since \(-ds\wedge df\wedge\alpha_1\wedge\alpha_2=ds_1\wedge\alpha_1\wedge ds_2\wedge\alpha_2\). Here one may use either \(ds_i\) since their difference wedges to zero with \(df\). In particular a correction whose additional boundary cost can be dropped in an upper bound must have \(g\le0\) if it is to work pointwise for all these tests. This distinction matters when the two \(L_i\)'s differ.

# Proposition 338. Four linked double contacts force a positive extra boundary cost for every positive frame weight

## statement

There is a bounded strictly convex real analytic solid in the original geometric class on which the following three requirements are incompatible.

* At the terminal face of each branch use any continuous strictly positive weight \(h(y,v)\) on the actual unit tangent frames, in the smooth three-forms of Proposition 337. Thus two occurrences of the same frame have the same weight.
* Correct transverse ties by any smooth ambient two-forms as in Proposition 337 with the required interior sign for all transverse complex surfaces.
* Require no positive additional terminal cost on any of those tests.

In fact if the last requirement is weakened to a fixed weak sign at each of four edge neighborhoods, the four scalars \(g\) of Proposition 337 at the selected contacts sum to the sum of four positive frame weights. The solid can be arbitrarily close in each fixed smooth norm to a ball. All four targets are accessible from the real exterior. The surfaces used as tests need not be zeros of actual physical fields.

## proof

In the horizontal plane put \(u_1=e_1,\ u_2=e_2,\ u_3=-e_1,\ u_4=-e_2\), taking indices cyclically. Set \(a=1/\sqrt2\) and take the circles
\[
               |x|=1,\qquad x\cdot u_j=a,
 \qquad Z_j=a(1+i(-1)^j)u_j .
\]
These are precisely the characteristic circles of the indicated targets. The \(j\)-th and next circles touch at \(y_j=a(u_j+u_{j+1})\), with tangent parallel to \(e_3\). Write \(t_j=a(u_j-u_{j+1})\). At \(y_j\) the two null directions \(Z_j-y_j\) and \(Z_{j+1}-y_j\) are complex proportional: after division by \(a\) they are \(-u_{j+1}+i(-1)^j u_j\) and \(-u_j-i(-1)^j u_{j+1}\). Thus for any unit wall normal in this horizontal plane they determine the very same normalized \(n+i v\), by dividing each by its nonzero component in direction \(n\).

Use the real defining function, with \(0<\tau<\epsilon\) sufficiently small,
\[
 \Phi(x)=|x|^2-1+\epsilon\big(x_3^2+(x_1^2-x_2^2)^2\big)
                         +\tau x_1x_2(x_1^2-x_2^2).
\]
Take the negative region in \(|x|<2\). The Hessian is positive definite throughout the closed radius-two ball for small parameters, the value at zero is negative with gradient zero, and all radii cross level zero once with positive derivative before radius two. The claimed geometry, smooth convergence and connectedness follow from strict convexity and the radial graph. On each circle \(x_1^2-x_2^2=\pm x_3^2\), so \(\Phi\ge(\epsilon-\tau/2)x_3^2\), giving exactly the two contacts \(y_{j-1},y_j\). Dilating the circle about zero by any factor greater than one gives strict clearance by radial monotonicity and the radius bound. For a large dilation its whole plane misses the body, so the circle can shrink inside that plane to a real point. The targets are therefore accessible by free paths up to the edge.

At \(y_j\), \(\nabla\Phi=2y_j+\tau t_j\). Put \(D=(1+\tau^2/4)^{1/2}\), so the exterior normal is \((y_j+\tau t_j/2)/D\). The normal curvature there in direction \(e_3\) is \((1+\epsilon)/D\), by the tangential Hessian of \(\Phi\) divided by its gradient length. At that point the circle accelerations in unit arclength are respectively \(-\sqrt2 u_{j+1}\) and \(-\sqrt2 u_j\). Taking their normal components and adding the wall curvature gives
\[
             L_+=(\epsilon+\tau/2)/D,\qquad
             L_-=(\epsilon-\tau/2)/D
\]
respectively. They are strictly positive, with \(L_+>L_-\). At the two distinct contacts of each circle the two complex null directions are independent, since their real parts before normalization are opposite and the imaginary parts agree, with real and imaginary directions perpendicular. Thus the hypotheses on the edge geometry hold, also on smaller edge neighborhoods by strictness and compactness off the contacts.

Let \(h_j\) be the weight of the shared frame at \(y_j\), and \(g_j\) the terminal scalar for \(Z_j\), ordering the contacts as \(y_j,y_{j-1}\). Its value is unchanged by interchanging the indices with the orientation convention of Proposition 337. Equation (337.1) gives
\[
 (h_j-g_j)/L_+=(h_{j-1}-g_j)/L_-,
 \qquad
             \sum_{j=1}^4 g_j=\sum_{j=1}^4 h_j>0 .
\]
Hence a positive correction cost is necessary on at least one edge neighborhood. The same conclusion holds if the four configurations are tested with both kernel markings and the weight is an intrinsic function only of the frame, as in ordinary contact volume transport.

The conclusion is about a universal differential form estimate. It supplies no common physical zero graph at any of these targets, and no obstruction to a correction exploiting differential constraints on the particular surface being counted.

# Proposition 339. The failure for arbitrary positive weights occurs on genuine single-plane sheets

## statement

For the prescribed physical experiment there are one fixed auxiliary smooth solid \(H\) of the original geometric class and a family of original physical obstacles \(D\), with their actual paired fields smoothly continued to the exterior of \(H\) and to its boundary from outside. On this fixed geometry the three requirements of Proposition 338 are incompatible even if both sign tests are required only on the actual common zero sheets continued from real regular patches of these \(D\)'s through free circles, up to the indicated edges. The sheets can be required to have nonisotropic gradients, projective phase ratio off the unit circle, simplicity on both rulings and nonvanishing tangent Hessian on both tangent null lines at the test point. The positive weights and two-form corrections are held fixed across the family.

There is no Dirichlet condition on \(H\), no claim of equality among the measured columns and no variation of the physical incident wave. This version does not assert convexity of \(H\).

## proof

We use the real flat-patch realization of Proposition 304 and reference 1846, Section 3. The new points are to impose a strict cycle of four curvature inequalities for the **same** frame weights and to maintain access at all the sites in the presence of the other tips. We give the details.

**Available real and complex graphs.** Use the small scale \(r>0\) and coordinates \((X,Y,S)=x/r\) of Proposition 304 at a point on a flat open patch, with \(Y\) outward and \(S\) in a direction of nonzero derivative of the ratio of the two conormals. Use the whole family of small real polynomial graphs \(Y=G(X,S)\) of degree at most seven on the local patch, with a fixed smooth cutoff farther out. The uniform analytic neighborhood argument there is unchanged: for the polynomial coefficient parameters and the two localized tangential translations in the polynomial region, the fixed-domain perturbation has coefficients analytic in all parameters in each fixed needed smooth norm. The same outgoing and incoming inverses and Neumann series give joint analyticity of the real wall Cauchy data, and the same analytic Cauchy theorem gives joint complex extension in a fixed small ball. Choose \(r\) after this extension in unscaled physical variables, with the ball of radius \(40r\) in the neighborhood, then allow sufficiently small scaled coefficients. Both true fields vanish on the complex graphs by identity from the real wall. Near \(Z_0=i e_3\) in scaled coordinates the two \(Y\)-derivatives are nonzero and their ratio has modulus different from one by the choice in Proposition 304, with the coefficient range shrunk at fixed \(r\).

At any target \(Z=(X_0,Y_0,S_0)\) close to \(Z_0\), the value \(G(X_0,S_0)=Y_0\) and arbitrary sufficiently small complex first and second partial derivatives can be prescribed. Expand the desired two-jet in powers of \(X\) through degree two, with coefficients polynomials in \(S-S_0\). For each coefficient interpolate the value and two derivatives at \(S_0\) and their conjugates at \(\bar S_0\) by a polynomial of degree at most five. Uniqueness follows by the double set of triple zeros of a difference and gives both existence by dimension and reality by reflection. The coefficients are bounded linearly in the data uniformly near \(Z_0\), including continuous dependence on those data. Thus one may realize every complex tangent plane near \(dY=0\). The tangent Hessian of either field is a nonzero multiple of the graph Hessian there, by twice differentiating its vanishing trace. One can avoid both null-line vanishing conditions by avoiding two proper complex linear conditions on the second jet.

**The four contacts.** All the following circle coordinates are scaled. Choose a small \(\theta>0\), and real horizontal unit vectors
\[
 w_1=(\sin\theta,\cos\theta,0),\quad w_2=-w_1,\quad
 w_3=(-\sin\theta,\cos\theta,0),\quad w_4=-w_3 .
\]
Read indices cyclically. For small \(\delta>0\) take
\[
 (R_1,R_2,R_3,R_4)=(1,1+\delta,1+2\delta,1+\delta),\qquad
 (c_1,c_2,c_3,c_4)=(0,\delta w_1,0,-\delta w_3).
\]
The targets \(Z_j=c_j+iR_j e_3\) have horizontal circles. Since \(c_{j+1}-c_j=(R_{j+1}-R_j)w_j\), adjacent circles are internally tangent at
\[
                   p_j=c_j-R_j w_j=c_{j+1}-R_{j+1}w_j.
\]
These four points are distinct and none belongs to an unassigned circle. Indeed circle 1 is inside disks 2 and 4, both of which are inside disk 3, with the respective unique tangencies. At \(p_j\) the two adjacent null vectors are positive multiples of \(w_j+i e_3\).

Choose two small positive angles, the first strictly smaller than the second, using the first for \(\varphi_1,\varphi_2\) and the second for \(\varphi_3,\varphi_4\). Put \(b_j=\cos\varphi_j\), and prescribe the normal and frame at \(p_j\) by
\[
 n_j=b_jw_j+\sin\varphi_j\, e_3,\qquad
 m_j=n_j+i v_j=e^{-i\varphi_j}(w_j+i e_3).
\]
This is the same normalized frame for both occurrences of the point. The two \(m\)'s at each fixed circle are independent and \(\ker((m_j-m_{j-1})\cdot dZ)\) is arbitrarily near \(dY=0\) as the parameters tend to zero. The curvature contributions of circle \(j\) at its two contacts are \(b_j/R_j\) and \(b_{j-1}/R_j\).

Choose spherical tips of curvature \(K_j\) at \(p_j\). We can arrange
\[
         K_j+b_j/R_j>K_{j-1}+b_{j-1}/R_j \qquad(1\le j\le4).        \tag{339.1}
\]
In fact the sum of the four desired differences is
\[
 \sum b_j(1/R_j-1/R_{j+1})=(b_1-b_3)(1/R_1-1/R_3)>0 .
\]
Set all differences to this sum divided by four. The cyclic successive-difference equations for \(K_j\) are consistent, and an arbitrary common large constant may be added. Use balls centered at \(p_j-K_j^{-1}n_j\) of radii \(K_j^{-1}\). Both incident circles at each tip lie in the outward closed support half-space with equality only at the tip. The other circles miss the balls when the common constant is large.

**Access for all four tests on one auxiliary body.** First at each \(Z_j\) use a graph through it with tangent equal to \(\ker((m_j-m_{j-1})\cdot dZ)\), taking the two-jet small as above. This plane itself need not be transverse. Fix \(\eta=1/4\). With \(X_j=(c_j)_1\) use the path on the graph
\[
  S(t)=\eta(1-t)+itR_j,\qquad
  \big(X_j,G(X_j,S(t)),S(t)\big),\qquad 0\le t\le1.
\]
For sufficiently small initial parameters its entire circle at \(t<1\) lies in the open upper half-space \(x_3>0\). Indeed for a complex center \(P+iV\) the lowest third coordinate is \(P_3-|V_{\rm horizontal}|\). Here the only horizontal imaginary part is \(\Im G\); it vanishes at the endpoint and has derivative bounded by a constant times the coefficient norm. Choose this bound below \(\eta/2\). Moreover at \(t=1\) each incident tip has strictly negative clearance derivative. The derivative tested by \(n_j+i v_j\), or by the other incident frame, has real part from the third coordinate \(-\eta\sin\varphi_j-b_j R_j\) with the appropriate frame index, and a uniformly small contribution from the graph derivative. Equivalently the minimum of the linear support height for either contact plane has this derivative since the linear minimum is strict at the circle contact. Thus just before the end the circles lie strictly on the free side of both tip support planes.

Fix the parameters and these four reference paths. Each swept set of circles is compact and meets the set of tip points only in its assigned endpoint pair. By the preceding support-plane estimate near the endpoint and compact separation elsewhere, the common added constant in the \(K_j\)'s can be taken so large that all four paths are free of the bodies of the balls except at the required endpoint contacts. This choice does not alter the chosen planes or paths.

Use the depressed base of reference 1846, Section 3, in the original flat wall. In scaled coordinates lower it by 8 for \(|(X,S)|\le8\), transitioning smoothly to zero depression by radius 10. Add a smooth upper margin supported in the flat patch, zero on radius 4, less than \(1/4\), and dominating the cut-off deformations from radius 6 through their support apart from the depression. Choose the family small enough for this margin in the original physical chart before fixing the circle parameters. The resulting base misses the radius-two ball, which contains all the reference circles. Every part of a physical body left outside the base lies in the common real analytic neighborhood, so continuation to the exterior of the base is given by the actual fields in the original fluid and the local analytic solution wherever needed. The two coincide on the local exterior by the Cauchy construction.

Join the backs of the four small balls to disjoint disks in the depressed base by thin tubes. The back points \(p_j-2K_j^{-1}n_j\) have strictly negative third coordinate. The initial short continuations into the lower half-space can be made disjoint by taking the balls sufficiently small relative to their fixed separations. From there use disjoint simple arcs in the open lower half-space above the depressed base, away from the balls, meeting the base transversely. For instance one can run down in third coordinate below all the balls and then toward the base in the negative \(Y\) direction, separating any coincident projections by small displacements. The arcs and the smoothed attachments away from the tips have positive clearance from all four swept sets by compactness and the half-space separation. Thin tubes and small smooth join collars preserve this clearance. Each attachment joins a separate ball to the base along disks, leaving a smooth ball-like solid \(H\) with the required connected material, wall and exterior.

For each target \(Z\) near \(Z_j\) and plane sufficiently near the complex tangent of the tie, use the continuously varying interpolants, replacing \(X_j\) in the path by \(X_0\) and \(itR_j\) by \(tS_0\). In making this perturbation we may take the second jets near a fixed small reference jet avoiding the two conditions. The new paths are close in \(C^1\). On a compact interval ending strictly before one, all circles still have positive clearance. In a sufficiently small interval at the end, only the same two smooth local minima are relevant by strictness, and their derivatives stay strictly negative. Consequently whenever both terminal clearances are nonnegative, all earlier circles are free. The starting point is real on the physical wall in the exterior of \(H\), and the entire path stays in the complex analytic neighborhood. The actual continuations from that point therefore give precisely the tested graphs, including on the incoming side at the double terminal. Free access from the real end to the starting point in the connected exterior of \(H\) uses the real continuation already constructed.

**Using only the available tangent planes.** We spell out the weaker plane test from reference 1846, Section 2. At each target only planes near \(H_0=\ker(a_2-a_1)\) are needed for Proposition 337. Indeed on an interior tie the sign of \(df\wedge K\) extends by density to nearby complex planes. Take a complex basis \(V,W\) of \(H_0\) and \((a_2-a_1)(\nu)=1\). Test on \(V+t\nu,W\) for both signs of small real \(t\). The linear term in the oriented real basis is \(t K(iV,W,iW)\), so \(K|_{H_0}=0\) as before. For the edge write \(q_i\) for real vectors tangent to \(T_0\) with \(\alpha_j(q_i)=\delta_{ij}\), and \(E=\ker a_1\cap\ker a_2\). For \(P,V\in E,\ V\ne0\), use the complex planes spanned by \(q_1-tV+P,q_2+tV\). They are transverse and tend to \(H_0\) as \(|t|\to\infty\), since their sum and the second vector divided by \(t\) limit to a complex basis there. Evaluating \(\beta\) on these vectors, the coefficient of \(t\) is \(\beta(q_1+q_2,V)+\beta(P,V)\). A fixed weak sign forces this coefficient to vanish for every \(P,V\), killing both terms. The constant \(\beta(q_1,q_2)+\beta(P,q_2)\) then has the same fixed weak sign for every \(P\), so \(\beta(P,q_2)=0\) as well. This gives exactly the scalar edge restriction. The rest of Proposition 337 now applies. The transverse tests give simplicity along both null directions: if a restricted tangent contained \(m_i\), then on planes sufficiently near \(H_0\) this would contradict \(m_i\notin H_0\). All the remaining indicated jet tests were arranged by the graph interpolation.

Finally let \(h_j>0\) denote the shared weight at \(p_j\). With terminal correction of no positive cost, \(g_j\le0\). Formula (337.1) at \(Z_j\) gives
\[
     \frac{h_j-g_j}{K_j+b_j/R_j}
            =\frac{h_{j-1}-g_j}{K_{j-1}+b_{j-1}/R_j}>0 .
\]
By (339.1) this implies \(h_j>h_{j-1}\) at every step of a cycle, a contradiction. The physical scaling of the curvatures introduces a common positive factor and does not change the inequalities.
