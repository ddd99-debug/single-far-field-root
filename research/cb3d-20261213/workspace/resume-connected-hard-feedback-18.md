# Finite-amplitude local illumination and exact spherical coefficients from one connected sound-soft obstacle

## Statement

Fix \(k>0\), \(d\in S^2\), the unit plane \(p(x)=e^{ikd\cdot x}\), a central sphere \(S_b\), and \(L>b\). Use orthonormal complex spherical harmonics \(Y_{lm}\), with polar axis \(d\), and write regular local Helmholtz fields as

\[
  v(x)=\sum_{l,m} a_{lm}(v)\frac{(2l+1)!!}{k^l}
              j_l(k|x|)Y_{lm}(\widehat x),\qquad
  \|v\|_L=\sum_{l,m}|a_{lm}(v)|L^l.
\]

Let \(q\) be an arbitrary zonal regular field with \(\|q\|_L<\infty\), and let \(N\ge0\). For every \(h>L\) and \(\delta>0\) there is **one** bounded path-connected sound-soft open solid \(D\subset\mathbb R^3\setminus\overline {B_h}\), with a smooth compact connected complete wall and connected own exterior, such that its physical total field satisfies

\[
 \|U_D[p]-q\|_L<\delta,\qquad
 a_{lm}(U_D[p])=a_{lm}(q)\quad(0\le l\le N,\ -l\le m\le l).       \tag{1}
\]

For every axisymmetric outgoing Helmholtz field \(w\) exterior to \(S_b\), its outgoing scattering response \(S_D[w]\) from the same obstacle, with trace \(-w\) on its entire boundary, satisfies

\[
 \|S_D[w]\|_L\le\delta\big(\|w\|_{H^{1/2}(S_b)}+
                   \|\partial_r w\|_{H^{-1/2}(S_b)}\big).             \tag{2}
\]

Both norms on the left include all azimuthal orders. In particular (1) interpolates exactly the unwanted nonaxisymmetric coefficients through degree \(N\). The solid can depend on \(N,h,\delta,q,k,d,L,b\). The target can have fixed, arbitrarily large finite norm when the accuracy tends to zero. The carrying illumination input is the actual circular-torus synthesis of frozen C095, Module III, sections 1–8 (git blob `aad2488611d5e0b451474284eecbd49bc3db2687`). The construction below uses its original axisymmetric class. The finite-dimensional interpolation after joining the components is three-dimensional.

## Proof

Choose coordinates with axis \(d\). Choose \(s>\max(h,L,b)\) such that \(j_l(ks)\ne0\) for every \(l\), avoiding countably many radii. For fixed \(s,k\), the power series of \(j_l\) gives \((2l+1)!!j_l(ks)/k^l=s^l(1+O_s((l+1)^{-1}))\). Thus for every Helmholtz solution regular on a neighborhood of \(\overline B_s\), its trace \(v(s\cdot)\) bounds its full coefficient norm with a constant independent of \(v\).

\[
 \|v\|_L\le C_{s,L,k}\|v(s\cdot)\|_{L^2(S^2)}.                    \tag{3}
\]

Indeed one divides each harmonic trace by its radial factor and uses Cauchy–Schwarz with \(\sum_l(2l+1)(L/s)^{2l}<\infty\). This estimate also applies to Green kernels as functions of their central argument when their source is outside the calibration ball. All solids and all connecting arcs below lie outside a slightly larger ball than \(\overline B_s\).

**A finite-amplitude, disconnected reference.** Write \(P\) for the vector of coefficients through \(N\), regarded as real and imaginary parts, and \(P_0\) for its zonal coordinates. Choose a finite zonal sum \(q'\) keeping all coefficients of \(q\) through \(N\) and satisfying \(\|q'-q\|_L<\delta/8\). The target \(q'\), the plane, and the finite modes used below are entire. Let \(E\) return a zonal coordinate vector as its finite regular field, so \(P_0E=I\). Choose a positive radius \(r\) with \(\|E\|r<\delta/8\). For \(|z|\le r\) prescribe the local field \(q'+Ez\).

Here is the precise input from C095. If \(V_\mu(x)\) is the azimuthal average of \(e^{ik\omega\cdot x}\) with \(\omega\cdot d=\mu\), its addition formula gives
\(V_\mu(x)=\sum_l(2l+1)i^l j_l(k|x|)P_l(\widehat x\cdot d)P_l(\mu)\).
Integration against \(P_l(\mu)\) recovers each regular zonal mode up to a fixed nonzero factor. On a fixed complex ball, quadrature with finitely many interior latitudes approximates those integrals uniformly. Continuous dependence on a compact real parameter ball holds because the weights here are finite-dimensional and bounded. The plane at the endpoint latitude is approximated by an interior latitude tending to that endpoint. This gives a single finite list of beams with bounded continuous weights approximating \(q'+Ez-p\) on the required compact. Module III then realizes those weights to any positive error as the **actual** scattered wave under \(p\) of finitely many separated, coaxial, solid circular tori \(C_z\). Their fixed minor radii are positive, and their distances from the center become arbitrarily large uniformly in \(z\). The physical inverse includes their mutual interactions. Its last feedback estimate for fixed-sphere Cauchy data makes (2) hold for \(C_z\) with \(\delta/4\) on the right, uniformly in \(z\). Take the synthesis compact large enough to include a neighborhood of \(\overline B_s\), and use (3). These statements use only the real-space output of the stronger holomorphic estimates of that module.

Use approximation error in \(\|\cdot\|_L\) less than \(\delta/8\) and small enough that
\(\sup_{|z|\le r}|P_0 U_{C_z}[p]-P_0q'-z|<r/2\). The completed physical map is continuous by the torus inverse. Its distance to the identity after subtracting \(P_0q'\) gives degree one on the parameter ball. At a root \(z_*\), set \(C=C_{z_*}\). Axisymmetry supplies all the remaining coordinates of \(P\) automatically. Thus

\[
       P U_C[p]=Pq,\qquad \|U_C[p]-q\|_L<3\delta/8.                \tag{4}
\]

The fixed spheres, tori and parameters in this argument are finite. All subsequent operations take place after selecting this single physical reference.

**Three-dimensional controls by positive-radius balls.** For \(y\) away from \(\overline B_s\cup\overline C\), write \(G_C(x,y)\) for the outgoing Dirichlet Green function and set

\[
             V(y)=-4\pi U_C(y;p)P[G_C(\cdot,y)].                     \tag{5}
\]

The real convex hull of these vectors at finitely many points beyond any sufficiently large fixed sphere, with directions in any prescribed nonempty open aperture, contains zero in its interior. To see this, write any real covector on the full finite complex coefficient vector as \(\Re\Lambda\) for a unique complex-linear covector \(\Lambda\). The radiating field \(H(y)=\Lambda P[G_C(\cdot,y)]\), initially for \(y\) outside the calibration ball and the tori, has far field

\[
               F_H(v)=\Lambda P[U_C(\cdot;-v)].                       \tag{6}
\]

This is reciprocity of the symmetric Dirichlet Green function, in the \(e^{ikr}/(4\pi r)\) convention. It also follows directly by sending a point source to \(Rv\): on the central sphere and near the fixed torus boundaries the free kernel after multiplication by \(4\pi R e^{-ikR}\) tends to \(e^{-ikv\cdot x}\) with \(O(R^{-1})\) error in each fixed smooth norm; the bounded exterior Dirichlet solution operator passes this estimate to the scattered correction.

If (6) vanishes on an open aperture, analyticity and Rellich give \(H=0\) in the connected exterior of the tori and the calibration ball. For completeness, the free part \(H_0(y)=\Lambda P[\Phi(\cdot,y)]\) is outgoing off the calibration ball. Its scattered correction \(H_s(y)=\Lambda P[G_C(\cdot,y)-\Phi(\cdot,y)]\) is regular throughout a neighborhood of that ball. The central coefficient map can be applied on a fixed sphere in the first variable. The joint scattered Green kernel is smooth for both variables there, including their diagonal: solve the exterior Dirichlet problem in one variable with boundary data \(-\Phi\) on the distant tori, then use smooth dependence on the source variable and reciprocity. The same representation extends \(H_s\) to a neighborhood of the closed calibration ball. Glue \(H_0\) outside a sphere of radius a little larger than \(s\) to \(-H_s\) inside it. On a collar free of material they agree by \(H=0\). This gives an entire outgoing solution, necessarily zero. Thus \(H_0\) vanishes outside the central sphere. Its far field is \(\Lambda P[e^{-ikv\cdot x}]\). By the plane expansion and orthogonality, the entries \(a_{lm}(e^{-ikv\cdot x})\) are fixed nonzero multiples of \(\overline{Y_{lm}(v)}\). Hence \(\Lambda=0\).

For every nonzero real covector choose \(v\) in the aperture with (6) nonzero and \(v\ne-d\). Along \(y=Rv\),

\[
 U_C(Rv;p)H(Rv)=\frac{e^{ikR(1+d\cdot v)}}{4\pi R}F_H(v)
                        +O(R^{-2}).                                   \tag{7}
\]

The real part takes both strict signs arbitrarily far out. Finitely many \(y_j\) suffice by compactness of the real unit covector sphere. Finite-dimensional separation now gives the claimed interior convex hull. The real matrix \(V\) with columns \(V(y_j)\) is onto, and it has a kernel vector \(a\) with all entries positive. Indeed express the negative of every column as a nonnegative combination of the columns and add the null relations. Choose a real right inverse \(K\) of \(V\) and a positive radius \(r_1\) so that \(a+Kz>0\) coordinatewise on \(|z|\le r_1\).

Add the disjoint balls at the selected points with radii \(t(a+Kz)_j\). Denote the resulting disconnected solid by \(C_{t,z}\). Uniformly over the parameter ball,

\[
       P U_{C_{t,z}}[p]=P U_C[p]+t z+O(t^2),
       \qquad \|U_{C_{t,z}}[p]-U_C[p]\|_L=O(t).                       \tag{8}
\]

The rescaled single layer on each unit sphere with the background Green kernel has diagonal static unit-sphere operator at \(t=0\). The smooth diagonal background correction and every interaction with a different ball carry a factor of its radius after rescaling. Thus the system is invertible for small \(t\) by the Neumann estimate in \(H^{-1/2}\to H^{1/2}\). At zero order its density equals the constant \(-U_C(y_j;p)\). Undoing the scale gives the central field correction \(-4\pi\sum_j t(a+Kz)_j U_C(y_j;p)G_C(\cdot,y_j)+O(t^2)\), in the trace norm on the calibration sphere and hence by (3) in the full coefficient norm. All evaluations stay a fixed positive distance from the centers. For an axisymmetric outgoing \(w\) of unit Cauchy norm, its free continuation on compact sets around the tori and beads has bounded norms of every fixed order by its representation on \(S_b\). The initial total \(w+S_C[w]\) has uniform corresponding bounds around the beads by boundedness of the fixed torus scattering operator. The same estimates give

\[
 \sup_{|z|\le r_1,\ \|\operatorname{data} w\|\le1}
            \|S_{C_{t,z}}[w]-S_C[w]\|_L=O(t).                         \tag{9}
\]

Fix \(t>0\) sufficiently small that the second error of (8) and the bound (9) are each less than \(\delta/8\), and that the first error of (8) is smaller than \(tr_1/4\).

**Connect first, then solve the exact measurements.** At the center of this parameter ball join all the tori and new spheres by embedded smooth arcs in a tree, the arcs meeting the walls normally in distinct small disks and otherwise avoiding the bodies and the calibration ball. The exterior of finitely many disjoint solid tori, balls, and a separate calibration ball is path connected. One-dimensional arcs can be chosen disjoint in three dimensions. Join by thin positive tubes and smooth their end collars outside the former walls. The boundary is the connected sum of the original connected boundaries. The material is a bounded connected regular open solid, with one smooth connected compact one-sided wall. Its own unbounded fluid is connected by separation. Make the radii \(t(a+Kz)_j\) vary by local ambient radial diffeomorphisms near the beads. The interior bare arcs near beads can be chosen radial in those neighborhoods, and the radius range can be reduced by decreasing \(r_1\) before fixing \(t\). This gives, for each tube width \(\epsilon>0\) sufficiently small, a continuous family \(D_{\epsilon,z}\) at a uniform positive distance from the calibration ball.

We give the convergence needed for the full norms and the operator estimate. On an outer sphere enclosing this finite construction use the outgoing spherical Dirichlet-to-Neumann condition. For any \(z_n\to z_*\), \(\epsilon_n\downarrow0\), the zero-extended energy spaces converge in the sense of Mosco to those of \(C_{t,z_*}\). A weak limit vanishes on the interiors of the limiting solids, whose compact interior subsets are eventually included. For recovery, start with a smooth test zero in a neighborhood of the limiting smooth solids. Cut it off near the finite set of connecting arcs by a transverse logarithmic cutoff between radii \(a^2\) and \(a\), whose energy is \(O(1/|\log a|)\), with small balls at the ends. Equivalently use capacity cutoffs for the limiting arcs and transport by ambient diffeomorphisms converging in \(C^1\) as \(z_n\to z_*\). A diagonal choice and density give the strong recovery tests. The fixed outgoing form has a Gårding estimate, since the real spherical outgoing symbol is \(-(l+1)/R+O(1)\) at high \(l\). Normalizing any sequence of solutions with unbounded energy and bounded forcing, extracting a subsequence converging weakly in \(H^1\) and strongly in \(L^2\), and using those tests produces a homogeneous radiating solution on the limiting exterior. Dirichlet uniqueness gives zero, and the Gårding estimate then contradicts the normalization. With bounded energy the same argument identifies the unique limiting solution. Interior regularity upgrades convergence near the calibration sphere to smooth convergence. Estimate (3) gives convergence in the full coefficient norm.

For the outgoing loads \(w_n\) of unit Cauchy norm choose a fixed smooth cutoff \(\eta\) equal to one on neighborhoods of all the remote bodies, tubes and arcs, and zero near \(\overline B_b\) and the outer truncation boundary. One may also choose it zero on the calibration ball. On its compact support outside \(S_b\), the incident fields \(w_n\) have subsequences converging in every fixed \(C^j\) norm by the fixed-sphere representation. The unknown \(\eta w_n+S_{D_{\epsilon_n,z_n}}[w_n]\) has homogeneous inner trace, outgoing outer condition, and the fixed-space volume forcing \((\Delta+k^2)(\eta w_n)\). This forcing converges along that subsequence, so the same compactness proof applies. Apply it also with the disconnected \(C_{t,z_n}\). The two limits coincide, giving

\[
 \sup_{|z|\le r_1}\|U_{D_{\epsilon,z}}[p]-U_{C_{t,z}}[p]\|_L\longrightarrow0,
\qquad
 \sup_{|z|\le r_1,\ \|\operatorname{data}w\|\le1}
       \|S_{D_{\epsilon,z}}[w]-S_{C_{t,z}}[w]\|_L\longrightarrow0.   \tag{10}
\]

For sufficiently small fixed positive \(\epsilon\), (10) adds less than \(\delta/8\) to either estimate and less than \(tr_1/4\) to the finite coordinate error. The continuous map \(z\mapsto(PU_{D_{\epsilon,z}}[p]-Pq)/t\) is within \(r_1/2\) of the identity on the boundary. Degree one provides a zero. Its actual connected obstacle satisfies (1) by (4), (8), (10), and (2) by the reference feedback estimate, (9), (10). No disconnected or zero-width body is selected at the zero.

## Relation to the two-wall question

Apply (1) directly to the C095 compensating load \(q_\lambda=(1-t_0)q_0(\lambda)+t_0p\) at any fixed parameter. The physical illumination is the original unit plane everywhere outside the controller. Exact preassigned finite angular coordinates and arbitrarily small error in all remaining modes are achieved simultaneously with (2). There is a strict obstruction to taking (1) to exact equality for that prescribed entire load. If \(U_D[p]=q_\lambda\) in a central open ball, unique continuation gives equality throughout the connected own exterior. The entire field \(q_\lambda-p\) would be radiating and therefore zero. For \(t_0\ne1\) and \(q_0(\lambda)\ne p\) this is impossible.

The full-wall equation instead allows the local load and the two walls to vary. The connected controller alone has one known hard wall. Placing an additional central material inside the calibration sphere makes a disconnected material. A material path from that center to the controller must cross any complete comparison wall contained in the calibration sphere and surrounding the center. A strictly nested construction would therefore require a new outer wall surrounding the complete material path and the remote controller. No degree for that wall occurs in (1). Moreover the finite wires generally break axial symmetry; the C095 section for complete walls takes exactly axial local fields. The visible-flux reconnection theorem excludes vanishing-capacity repairs near a fixed common exposed satellite. The unrestricted single-plane problem remains open.

Equations (5)–(7) give the local observation duality needed for the distant-ball and tube procedure in [exact finite far-field interpolation by sound-soft enlargements](./physical-connected-finite-angular-interpolation.md). The relevant limiting common-wall obstruction is proved in [visible conormal flux and capacitary reconnection](./visible-flux-capacitary-reconnection.md).
