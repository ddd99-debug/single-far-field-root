# A compulsory positive corner term for every smooth two-form correction of contact volume

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix the experiment \(k,d\). There is a **fixed auxiliary solid** \(H\) of this geometry, a finite nonreal target \(Z_*\in\mathbb C^3\), and a family of original physical solids \(D\) with the following properties. The actual \(U_D\) continue as Helmholtz fields to \(G_H\), smoothly up to its boundary. No Dirichlet condition on the auxiliary solid is stipulated. Use the actual common zero sheets of the two fields \(U_D,\bar U_D\), continued from real wall patches of \(D\) in \(G_H\) by paths whose real characteristic circles miss \(\bar H\), and their one-sided limits. Here the circle at \(Z\) is \(\{p\in\mathbb R^3:(Z-p)^2=0\}\), with bilinear square.

At \(Z_*\) the circle touches the auxiliary wall at exactly two points with strict quadratic clearance. In a neighborhood there are two smooth signed local minimum heights \(s_1,s_2\) of the exterior signed distance from the circle to \(H\); staying free means \(s_i>0\) there. With the ambient complex structure \(J\), write
\[
 \alpha_i=d^c s_i=-ds_i\circ J,\quad f=s_2-s_1,\quad
 T=\{f=0\},\quad C=\{s_1=s_2=0\}.
\]
These loci are smooth with independent \(ds_1,ds_2\). For any smooth real weights \(h_i\) equal to one at \(C\), set \(Q_i=h_i\alpha_i\wedge d\alpha_i\). This includes the transport of ordinary contact volume to the source frame, as explained below. Consider corrections by a single arbitrary smooth real two-form \(B\) on \(T\) up to \(C\),
\[
          \mathcal Q={\bf1}_{f>0}Q_1+{\bf1}_{f<0}Q_2+
                                       \delta_0(f)\,df\wedge B .
\]
All choices are held fixed across the physical family, and may vary with position. Assume on every indicated transverse complex sheet test the switching part of \(d\mathcal Q\) is nonnegative in \(s_1=s_2>0\), that is
\[
                  df\wedge(Q_1-Q_2-d_T B)\ \ge\ 0                    \tag{1}
\]
on the complex surface tangent with its complex orientation at the switch. Then there is no neighborhood of \(Z_*\) in which all the physical corner tests satisfy
\[
                         df\wedge ds_1\wedge B\ \le\ 0
                              \quad\text{at }C .                      \tag{2}
\]
Thus local nonnegative transport at the switch is incompatible with removing the corner contribution at no positive cost, even with unrestricted smooth two-forms on the switch. In (2) the sign is the boundary flux sign of \(-ds_1\wedge\mathcal Q\); in (1) the extra terms of the derivative off the switch play no role. The factors \(df\wedge B\) and \(df\wedge d_T B\) use any ambient extensions at the switch. For both tests one may restrict to complex tangent planes on which \(ds_1+i\alpha_1,ds_2+i\alpha_2\) are complex independent. The physical tests may additionally require both gradients nonisotropic with projective ratio off the unit circle, and nonzero tangent Hessian of the first field on both tangent null lines.

This is an obstruction to a proposed geometric estimate; no pair with the same far field is asserted. It does not exclude compensation depending on the individual solution or on the auxiliary wall itself being another actual Dirichlet zero wall.

## Proof

### 1. The two-tip geometry and its forms

In scaled orthonormal coordinates choose \(Z_*=i e_3\) and two points
\[
           p_1=(c,-l,0),\quad p_2=(c,l,0),\qquad c,l>0,\ c^2+l^2=1 .
\]
Take two disjoint small closed balls externally tangent to the unit ball there, with **different** radii \(R_i>0\), attached on their back sides to the rest of \(H\) as below. All remaining points stay strictly outside the closed unit ball. At the two contacts \(n_i=-p_i\) is the exterior normal and \(Z_*=p_i+(n_i+i e_3)\). The restricted signed distance has second derivative \(L_i=1+1/R_i>0\) in circle arclength (circle acceleration toward the center and tip curvature add). Hence both signed heights are smooth by minimization, with all other arcs separated.

For a nearby target let \(p\) denote the minimizing point on one branch, \(y\) its nearest wall point, \(s\) its signed height, and \(n\) the outward normal. Then \(p=y+s n\) and \(Z=p+\lambda(n+i v)\) for a real unit tangent \(v\), by the orthogonality of the minimizing normal to the circle tangent. These quantities vary smoothly, with \(\lambda=n\cdot(Z-p)\ne0\). Differentiating the null square gives
\[
       a=(n+i v)\cdot dZ=ds+i\alpha,\qquad \alpha=v\cdot dp
\]
since \(ds=n\cdot dp\) and the left side is complex linear. In particular \(a_i=ds_i+i\alpha_i\) are complex independent at the two-tip target and nearby. For \(D_0=I+s\,d\nu_y\) on the tangent space one has \(dp=n\,ds+D_0\,dy\). Thus the frame map \((y,D_0v/|D_0 v|)\) pulls the tautological one-form of the unit tangent bundle back to \(\alpha/|D_0v|\), and the induced contact volume to \(Q=|D_0v|^{-2}\alpha\wedge d\alpha\).

On the common complex line \(L=\ker a_1\cap\ker a_2\) at \(Z_*\), the two forms \(d\alpha_i\) are different. In fact for \(e=e_3\times p_i\), differentiating \(Z=p+\lambda(n+i v)\) gives at that point on \(L\)
\[
          e\cdot dZ=L_i\,e\cdot dp+i\, e\cdot dv.
\]
Here \(dn=R_i^{-1}dp\) on this kernel where \(ds=0\), and \(\lambda=1\). Since \(dp\) is along \(e\) on the kernel, it follows that
\[
            d\alpha_i|_L=-L_i^{-1}\Re(e\cdot dZ)\wedge\Im(e\cdot dZ)|_L .
\]
At \(Z_*\), \(L\) is given by \(dZ_2=0,\ i\,dZ_3=c\,dZ_1\), hence \(e\cdot dZ=\pm l\,dZ_1\) there. The two area forms before multiplication by \(-L_i^{-1}\) agree and are nonzero. This proves the distinction.

Our tests near any target in a neighborhood can use all complex tangent planes sufficiently close to \(\ker(a_2-a_1)\) for which the two \(a_i\) restrict independently. We justify physical availability in Section 3. First assume this property.

### 2. Linear algebra on the switch and the boundary

Put \(R=(Q_1-Q_2)|_T-d_T B\) and \(\mathcal H=\ker(a_2-a_1)\), the complex two-plane of complex tangencies of \(T\). Condition (1) forces
\[
                             R|_{\mathcal H}=0                         \tag{3}
\]
at each nearby interior switch and, by continuity, at the corner. Indeed the inequality extends to all nearby complex planes by density: the failure of independence is a proper determinant equation. For a complex line spanned over the reals by \(W,JW\) in \(\mathcal H\), take \(V\in\mathcal H\) independent of that line and \(\nu\) with \((a_2-a_1)(\nu)=1\). Test on the complex basis \(V+\epsilon\nu,W\) for both signs of real \(\epsilon\). In the corresponding oriented real basis,
\[
   (df\wedge R)(V+\epsilon\nu,J(V+\epsilon\nu),W,JW)
                     =\epsilon R(JV,W,JW)+O(\epsilon^2).
\]
Thus \(R\) vanishes on every such triple. Every real three-plane in \(\mathcal H\) contains a complex line by intersecting it with its rotation by \(J\), proving (3).

Suppose now (2) holds for all the corner tests in a neighborhood. On the real four-space \(TC\) choose \(q_1,q_2\) with \(\alpha_i(q_j)=\delta_{ij}\). The common kernel in \(TC\) is \(L\), a complex line. For every fixed \(P\in L\) and nonzero \(V\in L\) use the vectors
\[
                       q_1-tV+P,\qquad q_2+tV
\]
as a complex basis of a test plane, with real \(t\) of large absolute value. They are independent since their \(a_i\) values give the matrix \(iI\). As \(|t|\to\infty\) the plane tends to \(\mathcal H\): the limiting complex span is that of \(V,q_1+q_2+P\). On any plane of independent restrictions,
\(df\wedge ds_1\wedge\alpha_1\wedge\alpha_2
 =ds_1\wedge\alpha_1\wedge ds_2\wedge\alpha_2\)
is positive. Hence (2) says
\[
             B(q_1,q_2)+B(P,q_2)
               +t\big[B(q_1,V)+B(q_2,V)+B(P,V)\big]\le0 .
\]
The coefficient of \(t\) vanishes for every \(P,V\); this kills the restriction to \(L\) and gives \(B(q_1+q_2,V)=0\). The constant is nonpositive for every \(P\), killing also \(B(P,q_2)\). Therefore on \(C\) near the target
\[
                         B|_{TC}=g\,\alpha_1\wedge\alpha_2|_{TC}
                                 \quad\text{with }g\le0 .
\]
The coefficient is smooth by using smooth local choices. Restrict (3) to \(TC\cap\mathcal H\), where the two contact forms agree, say with value \(\alpha\). Differentiate the preceding identity intrinsically on \(C\) before restriction. Since \(h_i=1\) there, this gives
\[
              (1-g)\alpha\wedge(d\alpha_1-d\alpha_2)=0 .
\]
Evaluate at \(Z_*\) on \(q_1+q_2\) and a real basis of \(L\). Section 1 forces \(g=1\), a contradiction.

### 3. Physical availability in a neighborhood

We supply the local realization argument to ensure that the tests used above are valid for the one prescribed physical experiment. We need only local complex extensions across a wall patch and a single auxiliary solid. We emphasize that it is the auxiliary solid that has the two protruding tips.
 
 Start with a smooth ball-like body with a flat open patch, formed for example by flattening a small cap in a graph chart by a smooth cutoff. On an open subpatch the real exterior conormal \(q\) of its actual total is nonzero by Cauchy uniqueness. The phase ratio \(\bar q/q\) cannot be constant on any such open patch. Otherwise a nonzero constant real combination of the quadratures would have zero Cauchy data there and hence be identically zero in the connected exterior. Its nonzero sinusoidal incident part precludes decay to zero on all rays. Choose a point and a real unit tangential direction of nonzero ratio derivative there. Use the point as origin, that direction as third coordinate, and the outward normal as second. This is only a choice of local coordinates for the given plane.

Consider deformations to the graph \(x_2=G(x_1,x_3)\) on a smaller patch, with \(G\) any real polynomial of degree at most seven and \(a\) its vector of coefficients, smoothly cut off inside the original flat patch. For all sufficiently small real parameter vectors \(a\) these are legal solids. We justify that both true fields extend to one common complex neighborhood of the origin and vary continuously there with their jets as \(a\to0\).

Here are details of the analytic parameter argument, with a fixed-domain perturbation. Locally reparametrize the original flat patch by \(u\mapsto u+\eta(u)t\) for \(u=(x_1,x_3)\), with \(\eta=1\) near zero and supported strictly where the graph cutoff is one. Extend by a smooth cutoff in \(x_2\) equal to one near the patch. Then deform vertically to the graph by adding the cutoff graph function, with another fixed vertical cutoff. The resulting ambient diffeomorphisms are the identity away from a compact set and depend analytically in every fixed finite smooth norm on the small real parameters \(t,a\). Indeed the variable translations only touch the region of polynomial graph dependence, where the graph cutoff is constant. The image solid depends on \(a\) alone. The pulled-back Helmholtz operator differs from \(\Delta+k^2\) by an order-two operator \(P\) with compactly supported coefficients, analytic in those parameters and small in each required finite norm, by the change of variables and matrix inversion.

On the fixed exterior take the outgoing zero-Dirichlet solution operator \(R\) for \(\Delta+k^2\) with sources in that compact region. It maps \(H^4\) sources to \(H^6\) on a fixed bounded region containing the support with margin relative to the closed exterior. For the bound one may extend the source by smooth-boundary Sobolev extension with compact support, use the free outgoing volume potential and correct the boundary trace by the fixed exterior Dirichlet solution. Local \(L^2\) for the volume potential follows by integrability of the kernel, and interior elliptic estimates give the local \(H^6\) bound. The correction has bounded local \(L^2\) by the combined layer inverse on smooth traces and the integrable layer bounds up to the real surface by the usual combined single and double layer formulation for exterior Dirichlet data. The Dirichlet elliptic estimate gives \(H^6\) up to the boundary. The same construction works with the incoming sign. Since the diffeomorphisms fix infinity, the difference of each pullback and its undeformed total \(U_0\) has zero trace and the corresponding radiation sign. The pullback on the fixed region is \((I+RP)^{-1}U_0\) with \(P\) defined by adding it to the old operator. The Neumann series proves analytic parameter dependence in \(H^6\). Evaluation of its first derivatives at the origin and inversion of the real coordinate derivative now give analytic dependence of the true field gradients at \((t_1,G(t),t_2)\). This gives the two analytic Cauchy data on the local graph jointly with \(a\).

In coordinates \(u,x_2-G(u)\) the analytic Helmholtz equation has leading normal coefficient \(1+|\nabla G|^2\), nonzero near the origin. The analytic Cauchy theorem applied with the parameters \(a\) as additional passive variables gives a joint analytic solution near \((x,a)=(0,0)\) for each phase. Its real solution agrees with the actual field on the fluid side by local Cauchy uniqueness, which also follows by extending their difference by zero across the graph. This proves the uniform complex extension assertion. In particular on the original plane the analytic ratio of the two second-coordinate derivatives at \((0,0,z)\) has modulus one for real \(z\) near zero and nonzero first derivative at zero. Its logarithmic derivative at zero is purely imaginary and nonzero. It follows that its modulus at \(z=i r\) differs from one for all sufficiently small \(r>0\).


Choose a small real scale \(r>0\) so that a large fixed multiple, say 40, of the real and complex balls of radius \(r\) is inside this uniform analytic neighborhood, with the associated real disk inside the flat chart where the polynomial cutoff is one. Require also the above modulus condition at \(ir\). From now on use scaled coordinates
\((X,Y,S)=(x_1,x_2,x_3)/r\). This merely describes a small part of physical space. Both first derivatives in the \(Y\) direction are nonzero near \((0,0,i)\) with ratio off the unit circle, by shrinking the allowed physical parameters at this fixed \(r\).

In these coordinates the graph \(Y=G^*(X,S)=r^{-1}G(rX,rS)\) may be any real polynomial of degree at most seven with sufficiently small coefficients. Both actual fields vanish on its complex graph in the small neighborhood under consideration by analytic identity from the real wall. At every point \(Z=(X_0,Y_0,S_0)\) sufficiently close to \(Z_*=i e_3\) we can impose \(G^*(X_0,S_0)=Y_0\), and both first partial derivatives can be assigned arbitrary sufficiently small complex values. The second partial derivatives may be assigned independently with the same freedom. To see this use
\[
                G^*(X,S)=A(S)+X B_0(S)+X^2 C_0(S).
\]
Prescribe values and the first two derivatives for each polynomial at \(S_0\) and conjugate data at \(\bar S_0\). Complex Hermite interpolation through order two at two distinct points gives real coefficients in degree at most five by uniqueness, uniformly bounded linearly in the data on a smaller neighborhood. The resulting jet conditions are solvable: specify the Taylor polynomial in \(X-X_0,S-S_0\) of total degree two and expand it in \(1,X,X^2\) before applying the interpolation. This proves the claim.

As \(\ker(a_2-a_1)\) at the original target is \(dY=0\), after shrinking this realizes all complex planes in an open neighborhood of the required plane through every such target. The normals are nonisotropic. The Hessian of the graph may in addition be chosen nonzero on each tangent null line, since each gives one proper complex linear condition on the second jet, the projection to \((X,S)\) being an isomorphism on the tangent. Differentiating the zero trace twice on the graph gives exactly the asserted Hessian tests of the actual field.

Construct \(H\) once for this family. In the original flat patch replace the base locally by a smooth depression of height \(-8r\) for \(|(x_1,x_3)|\le8r\) with smooth transition to zero by \(10r\). Add a smooth nonnegative height outside the disk of radius \(4r\), less than \(r/4\) in amplitude, dominating all the physical graph perturbations from radius \(6r\) through the physical cutoff support, except for the depression itself. For example take a small constant times a cutoff equal to one on this indicated set and zero off the original flat patch and on the disk of radius \(4r\), and restrict the polynomial family further after choosing \(r\). Thus any part of any physical solid outside the resulting base lies in the common analytic neighborhood. The base is disjoint from the closed ball of radius \(2r\) about the origin. Add the two tips of Section 1, in physical units scaled by \(r\), with disjoint thin tubes joining their back sides to disjoint disks of the depressed base. The tubes stay strictly outside the closed ball of radius \(r\). Indeed take the two small balls with radial outward segments on their back sides, then disjoint arcs in the space above the depressed base around the unit ball in scaled coordinates, ending transversely on the base. They can be chosen disjoint by perturbation in three dimensions. Compactness away from the attaching ends gives positive clearance for thin tubes; smooth the joining collars within the clearances. The resulting smooth connected solid is ball-like, since each tube joins a new ball to the old ball along disks. Its full wall and own exterior are connected. The physical fields extend to \(G_H\) and smoothly to its wall by the common local extension where needed and their original exterior definitions elsewhere. These extensions agree in the local real exterior by Cauchy uniqueness and continuation on the graph side.

Finally each tested target on the interior switch or at the corner is attained by the physical graph from the correct side. Use the path
\[
       (\tau X_0,\ G^*(\tau X_0,\tau S_0),\ \tau S_0),
                    \qquad 0\le\tau\le1 .
\]
Its starting point is on a real wall patch of the physical obstacle outside \(\bar H\). In the limiting flat situation with \(Z_*=i e_3\) the circles have radii \(\tau\) and center zero, and are disjoint from the closed auxiliary solid until the endpoint. Near \(\tau=1\) the two local signed minima have derivatives \(-1\) at the limiting endpoint by Section 1. The path is uniformly close in \(C^1\) to the limiting one. Since both final signed heights are nonnegative, the minima are strictly positive for \(\tau<1\) close to one and elsewhere clearance follows from compactness. All points are within the common analytic neighborhood. The real germ and its two continuations along this path therefore coincide with the genuine complex graphs and fields used in the test. At a corner with independent \(a_i\) on the complex tangent the graph has a full incoming quadrant. This verifies the test hypotheses throughout a neighborhood and proves the statement.
