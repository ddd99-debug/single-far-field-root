# Two common derivatives towards a pure plane and the splitting of the second real shell mode

## Statement

Fix the original \(k>0,d\in S^2,p=e^{ikd\cdot x}\). There are strictly nested analytic sound-soft solids of revolution \(A\Subset B\), with connected full walls, material and own exterior, an auxiliary incidence \(I_0\), and smooth real normal velocities and accelerations of their two walls with these properties.

* The two complete FF4 columns at \(I_0\) agree. The true shell has exactly two real axially invariant Dirichlet eigenfunctions counting dimension at \(k^2\). Their two independent continuations have cosine and sine nondecaying parts in the prescribed direction, up to a common phase rotation and nonzero scaling. Consider the affine path \(I(t)=(1-t)I_0+tp\). Under the specified wall velocities and accelerations the **first and second derivatives of the entire complex far-field patterns agree**, on the entire sphere.
* Among axially invariant velocities, first-derivative equality determines both velocities uniquely. After these velocities are fixed, allow arbitrary, possibly nonaxisymmetric, accelerations giving second-derivative equality and arbitrary third wall derivatives. A single bounded real linear measurement on angular \(C^0\), the same for all those choices, gives a fixed **nonzero** value on the difference of the third complete derivatives. The measurement uses two antipodal evaluations and an integral against a smooth density. The assertion persists if an arbitrary common finite angular measure is added as third incident derivative while retaining the affine first two incident derivatives.
* On every axially invariant smooth path with the specified first velocities, one of the two axial shell eigenvalues splits from \(k^2\) at a nonzero linear rate. Consequently for all sufficiently small \(t\ne0\) the nearby pair cannot match for **any** input with just the two axial atoms of \(I(t)\) and an arbitrary smooth density. No bound on that density is needed. The two actual columns for the pure endpoint at the fixed base shapes are distinct as well.

This uses the already constructed central C095 double wall for a unit atom **plus a finite angular correction**. Its small nonzero atom is kept throughout the base construction. The new calculation tests the path from its standing real quadrature directly toward the prescribed uncorrected plane. The cubic functional distinguishes this doublet from the simple shells on which the full second derivatives already fail while every finite continuous set of angular readings can be made to agree to second order.

## The double wall and two outgoing completions

Normalize \(k=1,d=e_3\) and use axial spherical coordinates \((r,\mu)\). We use exactly the finite-incidence result in the corrected source C095 Module I.C,N,R,J,K (Git blob aad2488611d5e0b451474284eecbd49bc3db2687, central module reproduced in the review packet). It gives, for every sufficiently small \(\epsilon>0\), two actual analytic near-spherical walls at which one common physical field vanishes for the incidence
\[
        \epsilon p+(1-\epsilon)q_0,\qquad
 q_0=e^{i\chi}\{-iH_0(a)j_0-i\zeta H_3(a)j_3 P_3(\mu)\}.
\]
Here \(H_l=j_l+i y_l\), \(\zeta=u+i/10,\ .08\le u\le .09\), and \(\chi,u\) may depend on \(\epsilon\). The true surfaces tend in the needed fixed smooth norms to radii \(a,b=a+2\pi\), and the common totals converge up to the varying walls with their needed normal derivatives to
\[
             e^{i\chi}\{\phi_0+\zeta\phi_3 P_3\},\qquad
           \phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).
\]
Uniform convergence here means errors tending to zero relative to the displayed seed with the parameters at that index. This follows from the small analytic graph bounds of the central section and smooth exterior Dirichlet dependence for the known incident data on the inner wall. The exact constants obey
\[
 \phi_0'(a)=\phi_3'(a)=-1/a^2,\quad
 \phi_0'(b)=-1/(ab),\quad 8<\beta=\phi_3'(b)<9,\quad .7<a<.71 .
 \tag{1}
\]
The seed zonal shell eigenspace at 1 is exactly the span of \(\phi_0,\phi_3P_3\). Indeed, on the interval of length \(2\pi\), multiplication by \(r\) gives the Sturm operator \(-\partial_r^2+l(l+1)/r^2\). Its second radial level is 1 for degree zero and strictly exceeds 1 for every higher degree; the first levels are strictly increasing with degree. The certified common zero for \(l=3\) supplies its first level. Only the zonal member of each degree occurs in this invariant subspace. Smooth rotational graph convergence therefore retains an isolated zonal cluster of rank two.

Rotate the actual field and incidence by the unit scalar \(\gamma=e^{-i\chi}i\bar\zeta/|\zeta|\). Write \(W=w+iv\) for this genuine common total, with incidence \(P+H\eta\), \(P=\epsilon\gamma p\); \(H\eta\) is now the rotated finite harmonic correction of degrees 0 and 3. Write \(q=\partial_n w,l=\partial_n v\) material-out on both walls. The seed limits are
\[
           w_*=c\,\phi_0,\qquad v_*=e\,\phi_0+D\,\phi_3P_3,\qquad
           c=(1/10)/|\zeta|,\quad e=u/|\zeta|,\quad D=|\zeta|.
\]
Thus \(q\) is separated from zero on both whole walls. The real shell restrictions of \(w,v\) are independent modulo real decaying continuations: at infinity their leading terms are \(\Re P,\Im P\), and continuation from the open shell is unique in the connected exterior of \(A\). Together they exhaust the actual rank-two axial space. In particular its only member admitting a decaying real extension there is zero.

Construct two fields \(Q,Y\) in the full exterior of \(A\), both with prescribed incidence \(P\) and outgoing corrections, with \(\Re Q=w,\ \Im Y=v\). To check existence, use \(J\eta(\omega)=\bar\eta(-\omega)\), \(b_k=k/(16\pi^2)\), and split \(\eta_R=(\eta+J\eta)/2,\ \eta_I=(\eta-J\eta)/(2i)\). These are Hermitian finite harmonic densities. Each is the exact far field of a real smooth compact source in a ball about the origin interior to all the smaller obstacles: realize each of its finitely many real spherical harmonics by a real radial bump times that harmonic where \(j_l(kr)\) is nonzero, using the Fourier–Bessel formula and the phase \((-i)^l\). The radial scalar integral can be chosen nonzero; Hermitian symmetry gives the real multipliers. For its real source \(f\), the outgoing \(S_f=\Phi_k^+*f\) has \(\Im S_f=b_k Hh_f\), where \(h_f\) is its FF4. Write \(W=P+H\eta+s\). With source patterns \(\eta_R,\eta_I\) define \(Q=P+s-iS_R/b_k,\ Y=P+s+S_I/b_k\). They have the asserted quadratures. These corrections depend continuously on the finite coefficients with the same small housing. The two fields are uniquely determined: an outgoing difference having zero real part or zero imaginary part in an exterior open region vanishes by continuation and the real versus radiating flux at infinity.

Write
\[
            Q=w+i(v+g),\qquad Y=(w+L)+iv,\qquad
              T=-i(Q-Y)=g+iL .
 \tag{2}
\]
In particular \(g,L\) are real Helmholtz fields in the actual exterior of \(A\), and \(T\) is outgoing. Both \(g,L=O(1/r)\) since the regular Herglotz densities are smooth; the notation means that each has this bound. A standing real field such as \(w\) or \(v\) has a unique entire finite-measure incidence plus outgoing decomposition here. For instance extend the true scattered wave \(s\) smoothly across the inner wall with compact Helmholtz source \(a_1+i a_2\); its exterior outgoing decomposition is \(S_{a_1}+iS_{a_2}\). Then \(w=I_w+S_{a_1},\ v=I_v+S_{a_2}\), with
\[
 I_w=\Re(P+H\eta)-\Im S_{a_2}-i\Im S_{a_1},\qquad
 I_v=\Im(P+H\eta)+\Im S_{a_1}-i\Im S_{a_2}.
\]
The smooth compact extension exists by smooth boundary extension and a cutoff in the bounded material. All the imaginary-source terms here are entire Herglotz waves with smooth densities. The densities \(\alpha_w,\alpha_v\) of the respective incidences are understood as measures, each with antipodal atoms and smooth remainder. Since the real totals vanish on both walls, they are the two respective true exterior Dirichlet experiments at those inputs.

## First and second variations

For now work on the unnormalized path \(\mathcal I(t)=(1-t)iI_w+tP\), with common base total \(iw\); divide every field and incidence at the end by \(\epsilon\gamma\). Use true normal graphs over the two fixed walls, with \(h\) their first and \(a_2\) their second normal displacement derivatives. Set on each of them
\[
         h=-g/q,\qquad V_1=Q-iw,\qquad V_2=2T .
\]
Then \(V_1\) has incidence \(P-iI_w\), and on either wall its trace is \(ig=-ihq\). Outgoing uniqueness identifies it with both true Eulerian first derivatives. The required trace of a common second derivative is
\[
               -2h\partial_n V_1-h^2i\partial_{nn}w-i a_2 q .
 \tag{3}
\]
Its real part is \(-2hq=2g=\Re V_2\). Choose the unique real acceleration pointwise that makes its imaginary part \(2L\):
\[
              a_2q=-2L-2h(l+\partial_n g-q)-h^2\partial_{nn}w .
 \tag{4}
\]
Thus the true common second derivative is \(2T\), having zero incident part. Smooth normal graph paths with these prescribed jets exist, preserving the strict gap, topology and regularity for all sufficiently small real \(t\). Shape differentiation can be obtained by differentiating the invertible outgoing exterior problem after a collar pullback. Equivalently the chain rule for \(U(t,y+\delta(t,y)n)=0\) gives (3) and the first derivative, and the Eulerian derivatives satisfy the homogeneous Helmholtz equation with the indicated incident derivatives. These identities hold for the smooth exterior jets up to the base wall and for the far field in all smooth angular seminorms.

For axially invariant velocities giving common first derivatives, subtract the choice \(V_1\). The real difference is a decaying real axial field with zero trace on both original walls. Rellich identifies the difference fields in the outer exterior and their inner solution supplies both wall traces. The rank-two result makes its real part zero everywhere, hence the outgoing difference zero. Since \(q\ne0\) the velocities are unique. With these fixed first velocities, if arbitrary accelerations give common second derivatives, average that common Eulerian field around the axis and subtract \(2T\). Its real part is again a decaying axial field zero on both walls by (3), so the averaged outgoing difference vanishes. In particular the angular averages about the axis of the possibly nonaxial accelerations then equal (4). No assertion of full nonaxial multiplicity two was used.

## The third derivative seen by a single continuous reading

Denote by \(\mathcal J(f)=\int_{\partial B}f\,dS-\int_{\partial A}f\,dS\) the signed wall integral using material-out normals on both bodies. For axisymmetric choices, the real part of the third Eulerian trace on each wall, before any further choice of its third normal displacement, is
\[
 \begin{aligned}
    -3h\partial_n\Re V_2-3a_2\partial_n\Re V_1-3h^2\partial_{nn}\Re V_1
        &=-6h\partial_n g-3a_2q-3h^2\partial_{nn}w\\
        &=6(L+g)-6g\,l/q .
 \end{aligned} \tag{5}
\]
All terms multiplying any derivative of the base \(iw\) are purely imaginary. For arbitrary second accelerations giving common second derivatives the same formula holds **after axial averaging** by the preceding paragraph, since \(h,q,w,v,g\) are axial. Third normal derivatives still do not contribute to the real trace.

Use the fixed bounded real linear reading \(M(H)=\Re\int_{S^2}H(-\omega)\,d\alpha_v(\omega)\). For any fixed wall \(D=A,B\) and outgoing solution with boundary value \(f\), Dirichlet mixed reciprocity gives \(\int B_D f(-\omega)\,d\alpha_v(\omega)=\int_{\partial D}f\,l\,dS\), since \(v\) is the true common Dirichlet total for this measure. This follows directly from the exterior Green formula for the opposite incident plane and integration over the measure. A common arbitrary incident third derivative contributes the difference of true \(A,B\) responses to that measure. Its pairing against \(\alpha_v\) is zero by ordinary bilinear far-field reciprocity and equality of the two full responses to \(\alpha_v\); explicitly \(F_D(-\omega;e')=F_D(-e';\omega)\) and either-order integration gives the assertion. Thus the same test applies to the total boundary traces in (5). Green's identity on the true shell gives \(\mathcal J((L+g)l)=0\) because \(v=0\) there on both walls. In the unnormalized experiment we obtain
\[
               M(F_B'''-F_A''')=-6J,\qquad
               J=\mathcal J(g\,l^2/q).
 \tag{6}
\]

It remains essential to show \(J\ne0\) for an **actual matched seed**. As \(\epsilon\to0\), take any converging subsequence of the compact \((u,\chi)\) parameters. Exterior totals, traces and the finite-source corrections above converge in the requisite smooth norms on the moving walls. The limiting \(Q_*\) has zero incident atom, is outgoing, and has real part \(c\phi_0\) on the entire exterior. Therefore
\[
                     Q_*=c\{y_0(a)+i j_0(a)\}H_0(r).
\]
Indeed this outgoing monopole has exactly that real part; uniqueness of an outgoing field given that part proves the formula. Since \(v_*=0\) on both spheres, \(g_*(a)=\Im Q_*(a)=c/a^2\) and \(g_*(b)=(a/b)g_*(a)\), from \(b-a=2\pi\). On either limiting wall
\[
 \frac{l_*^2}{q_*}
   =\frac{e^2}{c}\phi_0'+\frac{2eD}{c}\phi_3'P_3
                +\frac{D^2}{c}\frac{(\phi_3')^2}{\phi_0'}P_3^2 .
\]
The first term cancels in the signed integral by (1) and the two displayed values of \(g_*\); the second integrates to zero by its angular mean. With \(\int P_3^2\,d\omega=4\pi/7\), the last gives
\[
                  J_*=\frac{4\pi}{7}\frac{D^2}{c}\,g_*(a)
                                \{1-a^2b^2\beta^2\}<0 .                 \tag{7}
\]
It is uniformly separated from zero over the parameter interval by (1), since \(D\ge1/10\). Compactness thus makes \(J\ne0\) at every sufficiently small nonzero \(\epsilon\) and every central winding zero selected above. Fix such a true finite \(\epsilon\). Formula (6) gives a strictly positive lower bound on the global angular \(C^0\) norm of the third discrepancy, independent of all third normal derivatives and of any common third incident derivative. For each smooth path as stated the scalar difference starts with \(-Jt^3+o(t^3)\) before normalization.

## Splitting of the actual axial level

For an axially invariant moving shell, the Hadamard first-variation form on its true axial doublet has entries \(-\mathcal J(h\,\partial_n\varphi\,\partial_n\psi)\), using both moving surfaces. It follows by pulling back the Dirichlet energy and mass forms, differentiating on the isolated eigenspace and integrating the stress divergence; the inner shell-outward normal and the corresponding normal speed both reverse relative to the material normal. In the actual basis \(w,v\), the entries at \(ww,wv\) vanish by \(\mathcal J(gq)=\mathcal J(gl)=0\), again the ordinary real Green identities on the shell. The \(vv\) entry is \(J\). The two first derivatives of the cluster (as an unordered pair of slopes, on either side) are the eigenvalues of this form relative to the \(L^2\) Gram. This follows, for instance, by transporting the rank-two spectral projection to the initial eigenspace and taking the linear part of its symmetric two-by-two matrix. One slope is zero and the other is \(J/\|v-(v,w)w/\|w\|^2\|_{L^2}^2\ne0\). Only one zonal level can therefore be exactly \(k^2\) near \(t=0,\ t\ne0\).

In the normalized affine path \(I(t)=\mathcal I(t)/(\epsilon\gamma)\) the two atom magnitudes are those of \(t+(1-t)i/2\) and \((1-t)i/2\); their squared magnitudes differ by \(t^2\). Any matching incident carrying those same atoms can be axially averaged to discard the nonaxial part of a smooth density while keeping both atoms. The real and imaginary parts of the resulting true axial total would give two independent real Dirichlet eigenfunctions in the shell. Otherwise the field would be real up to constant phase by continuation on the inner exterior, which requires equal atom magnitudes by its behavior at real infinity; all smooth Herglotz and outgoing terms decay there. This proves the nonlinear exclusion on these paths. Normalization leaves the shape jets untouched and replaces the cubic test by \(H\mapsto M(\epsilon\gamma H)\). The positive frequency and direction are arbitrary by a spatial rotation and dilation, with a common nonzero far-field scaling. Finally the two fixed concentric seed balls have different pure-plane columns since their shell modes continue as decaying spherical waves only. Continuity retains that difference at the actual central bodies. The statement concerns how the common columns cease to agree towards a pure plane, and provides no unequal pair at the pure endpoint.
