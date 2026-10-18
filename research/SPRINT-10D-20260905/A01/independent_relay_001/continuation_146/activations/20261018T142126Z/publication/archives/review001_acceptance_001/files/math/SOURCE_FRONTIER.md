# Actual zero-wall source identities and frontier investigation

AUTHOR_RESEARCH. This file is outside frozen review_001. No new independent verdict is inherited. The statements below retain the fixed original two phases and all physical source densities.

## 1. The exact zero-D input and its first limitation

Write L=Delta+kappa^2, Phi_sigma(z)=exp(sigma i kappa sqrt(z))/(4 pi sqrt(z)), and S_J^sigma q for the original real-wall single layer, with nu_J pointing from material J into fluid. Here J is D or K and q_J^sigma=partial_nu U_J^sigma. The incoming sigma=- field is the original full sharp, not a second illumination. The physical Green formula and its original plane charge give

\[
 S_J^\sigma q_J^\sigma=p_\sigma-U_J^\sigma\quad\hbox{in the real exterior of }J,
 \qquad S_J^\sigma q_J^\sigma=p_\sigma\quad\hbox{in the real interior of }J.       \tag{S1}
\]

The second identity follows by applying the complete exterior Green formula to an interior target: there is no delta source in that integration region, the outer sphere contributes the original plane term, the radiating scattered contribution tends to zero, and the inner wall has zero Dirichlet trace. Equivalently, repeat the already paid original-plane derivation with the target outside its exterior integration region. The same reasoning applies to the full sharp. Neither an interior spectral assumption nor a physical field in solid is introduced.

Under the hypothetical equal far fields, let e_sigma denote their common field in the full shell Omega=K\closure(D). Rellich and exterior continuation identify their real K exterior. Then the COMPLETE real-space difference is

\[
 S_K^\sigma q_K^\sigma-S_D^\sigma q_D^\sigma
 =\begin{cases}0,&D,\\ e_\sigma,&\Omega,\\0,&\mathbb R^3\setminus\overline K.\end{cases}             \tag{S2}
\]

All boundary traces vanish in this table. Their normal derivatives do not vanish. The single-layer jump is (partial_nu S)_ext-(partial_nu S)_int=-q, so distributionally

\[
 L(e_\sigma\mathbf1_\Omega)
 =q_D^\sigma\,\delta_{\Gamma_D}-q_K^\sigma\,\delta_{\Gamma_K}.                 \tag{S3}
\]

There is no omitted double-layer distribution because the field traces at both walls are zero. Integrating (S3) against any entire Helmholtz test recovers exactly the original complete two-wall moments. Thus (S1)-(S3) are standard physical input and an exact accounting check; they do not produce a new two-wall constraint.

Near the real K wall, the interior K-layer germ is p_sigma, whereas the exterior K-layer germ equals the exterior D-layer germ. The difference of the former and the D-layer is U_D, whose Q trace vanishes but whose normal trace is q_K. Gluing these two different ambient germs just from the zero Q trace would discard that normal jump. This is the first false implication in a proposed side ring obtained by joining the two rows of (S2).

## 2. An explicit far-germ calibration, not a bound for the desired correction

The interior layer germ in (S1) continues as the entire function p_sigma. It cannot be an analytic continuation of the exterior layer germ along any path of full holomorphic germs: equality with the globally defined p_sigma on the last open germ propagates backwards along every overlapping link, and would give S_D q_D=p_sigma in an exterior open set. Real analytic continuation would then give U_D=0 in the real exterior, contradicting its coefficient-one incident plane and its radiation condition.

At any independent far principal target where |S_D^sigma q_D^sigma|<=C_sigma/L, compare that entire interior germ with the principal exterior-source evaluation by the explicit quantity

\[
 B_\sigma=p_\sigma-S_D^\sigma q_D^\sigma.
\]

This B is not the R of an unconstructed Q arrival. It is an explicitly known difference of two independently specified germs. Since p_+p_-=1,

\[
 1\le (C_+/L+|B_+|)(C_-/L+|B_-|).                    \tag{S4}
\]

Consequently the interior identity supplies neither a zero label for an exterior continuation nor a universal small budget for differences of continued source germs. The nonzero -C_E q_D calibration of review003 remains separately mandatory; (S4) does not replace it.

## 3. Current new input

Coordinator input002 proposes testing a constrained-minimum frontier of the actual A0 domain, using a real analytic Q surface bent strictly inside its smooth side and the complete elliptic real-form estimate of C145011/012. This proposal is not a premise. The next calculations must check the null target conormal, nonstationary source variables, all active minima and other-source gaps, the actual analytic half-box inclusion, and the same-zero-component label. A local lemma must then be applied beyond ALL old domains at a middle-useful point before being counted as a new crossing.

## 4. Test of the inward analytic surface at a regular ACTUAL A0 contact

This is one local author calculation, not a new middle arrival. Its hypotheses are local conditions to be checked at a proposed contact, not additional assumptions on the allowed obstacle D.

Let Y_c=X+iI be nonreal. Suppose the following actual properties hold in a neighborhood: the original principal A0 side is {m>0}; its sole contact is A in Gamma_D with q_A(Y_c)=0; a real source variable eta has partial_eta Im q nonzero; eliminating Im q=0 leaves a unique interior nondegenerate minimum in the other source variable; the patch edge is strictly positive and every complementary source has a uniform cut gap; and the real center remains in exterior fluid. These are exactly the geometric facts already proved at the old endpoint, but are NOT asserted at a new contact. Suppose also the actual same-zero component of Q meets this local A0 side.

At the constrained minimum write the real multiplier so that

\[
 d_v(\Re q-\ell\Im q)|_{T_A\Gamma_D}=0.
\]

Differentiating the critical value, including the moving constraint, gives

\[
 dm=\Re[(1+i\ell)d_Yq_A].                              \tag{F1}
\]

The complex conormal in (F1) is nonzero and null, since d_Y q_A=2(Y_c-A) dot dY and (Y_c-A)^2=0. Put B=|I|=|X-A|>0, n=(X-A)/B, t=I/B, and choose a real unit l perpendicular to n,t. In the null coordinates a=z_n-i z_t, b=z_n+i z_t, s=z_l about A, Y_c=(2B,0,0), d_Yq_A=2B db. Replace b by (1+i ell)b and a by a/(1+i ell); the bilinear metric remains (da db+db da)/2+ds^2. In these normalized coordinates

\[
 dm=c\,d\Re b,\qquad c=2B>0.                        \tag{F2}
\]

Let p_a=P_a(Y_c), p_b=P_b(Y_c), p_s=P_s(Y_c), and assume p_a!=0 and chi=4p_a p_b+p_s^2!=0. These two tests are independent. Set lambda_0=sqrt(chi)/(2p_a) and mu=lambda_0^2. The three explicit vectors are

\[
 V_0=(p_b/p_a,1,p_s/(2p_a)),\quad
 V_1=(-ip_b/p_a-ip_s^2/(2p_a^2),i,ip_s/(2p_a)),\quad
 V_2=(-p_s\lambda_0/p_a,0,\lambda_0).
\]

Their bilinear products are mu delta_jk. V_1,V_2 are tangent to Q, V_0 is its scaled normal, and dm(V_0)=c, dm(V_1)=dm(V_2)=0. Write Q as a=phi(b,s). For real h,u,v define

\[
 F(h,u,v)=(\phi(h+iu,ip_su/(2p_a)+\lambda_0v),
 h+iu,ip_su/(2p_a)+\lambda_0v).
\]

The actual smooth function f=m composed with F satisfies f(0)=0 and df(0)=c dh. Choose an actual finite C2 Taylor bound

\[
 |f(h,u,v)-ch|\le M(h^2+u^2+v^2)
\]

on a sufficiently small real neighborhood. With C=(2M+1)/c and h=C(u^2+v^2), shrink so C^2(u^2+v^2)<=1 and the graph is in that neighborhood. Then the REAL ANALYTIC surface Sigma(u,v)=F(C(u^2+v^2),u,v) is on Q and

\[
 m(\Sigma(u,v))\ge u^2+v^2.                         \tag{F3}
\]

Thus every noncentral point of this surface lies strictly inside the ACTUAL A0 side. No analytic defining function for D or for m was used. The earlier idea of requiring Sigma to equal a smooth frontier would have lacked analyticity; (F3) is the precise replacement.

Choose the local complex unit normal N/sqrt(chi) on Q and use the analytic Gaussian map

\[
 \Psi(r,u,v)=\Sigma(u,v)+r\lambda_0\,N(\Sigma(u,v))/\sqrt{\chi(\Sigma(u,v))}.
\]

At the center its derivative has columns V_0,V_1,V_2. By shrinking one real half-box, partial_r(m composed with Psi)>=c/2 throughout it. Consequently

\[
 m(\Psi(r,u,v))\ge u^2+v^2+cr/2\quad(r\ge0).        \tag{F4}
\]

This verifies the full half-box inclusion, including r>0 directly above the central contact. It is stronger than checking only its normal line. All source gaps and the exterior-real-center condition are retained by the same shrink.

The actual principal-root source integral is smooth on the closed half-box. On the contact patch, |Phi_sigma(q)|<=C|q|^{-1/2}<=C|Im q|^{-1/2}, and the uniformly nonzero eta derivative gives uniform integrability with O(sqrt(epsilon)) mass where |Im q|<epsilon. Outside this patch there is a uniform root-cut gap. Repeated integration by parts

\[
 \partial_{Y_j}\int A\Phi(q)
 =\int[\partial_{Y_j}A-\partial_\eta(A\,\partial_{Y_j}q/\partial_\eta q)]\Phi(q)
\]

has no source boundary term for the compact patch cutoffs and gives continuous limits of every fixed derivative. This is the full moving-zero argument of C145011/012 applied on the ACTUAL side (F4). The original unit plane and the complete sharp are unchanged. The local Q side is a connected epigraph because (F2) restricts to c dRe b on Q. Hence its assumed old zero label applies to the whole side and to Sigma, by continuity at the center.

The pulled-back Helmholtz operator, multiplied by mu, has constant normal principal coefficient 1, no second-order normal/tangential cross terms, and tangential principal matrix equal to the identity at the center. This follows from N.N/chi=1, normal orthogonality to Q and to derivatives of its unit normal, and the displayed products of V_j. On a small real half-box its real principal part is positive definite. All coefficients are analytic on an actual complex neighborhood supplied by P and Psi. Thus the precise analytic Dirichlet estimate proved in C145011 section4 and sharpened in012 section2 applies: analytic coefficient bounds C0 A^n n!, strong ellipticity, a smooth solution on the closed half-box, and zero flat-face trace imply bounds C_U B^n n! on a smaller closed half-box. No other boundary regularity theorem is being imported.

These bounds supply a convergent holomorphic Taylor extension, for example on any complex coordinate ball with sum |z_j|<1/(2B) inside the coefficient chart. The actual radius is the minimum of that radius and the injective Gaussian-chart radius; both come from the displayed local geometry and the coefficient bounds, not from an asserted remote germ. Agreement on the maximally real open half-box identifies the original field germ on the connected A0 overlap. Q zero follows by holomorphic identity. This calculation establishes the proposed LOCAL implication under all its listed hypotheses. It remains author research and supplies no point beyond all old domains by itself.

## 5. Actual test on the selected middle curve: stable incidences immediately inside

Use the actual old endpoint Y_* and fixed-t curve of C145017,

\[
 Y(B)=(x(B),\alpha+iBt_2,\beta+iBt_3),\qquad P(Y(B))=0.
\]

Write h=B-B_*, a=x-r+B, b=x-r-B, s=0. The independently checked endpoint derivative is Re b'(B_*)=-c_1<0, with c_1=H'(B_*)/P_x(Y_*)>0. The reviewed actual A0 defining function therefore gives

\[
 m(Y(B_*+h))=-a_0c_1h+O(h^2)<0\qquad(0<h\ll1).     \tag{F5}
\]

This is a strict statement about the ACTUAL source minimum, not just the old sufficient tube. Let xi_c(Y) be its minimizer and d_0=1+a_0 h_22/2>0. The one-dimensional Morse expansion of the eliminated real part is

\[
 F(Y,\xi)=m(Y)+(d_0+o(1))(\xi-\xi_c(Y))^2.
\]

For each small fixed h>0 it has two simple zeros

\[
 \xi_\pm=\xi_c\pm\sqrt{-m(Y)/d_0}+O(h),\qquad
 \partial_\xi F(Y,\xi_\pm)=\pm2\sqrt{d_0(-m(Y))}+O(h)\ne0.  \tag{F6}
\]

The eliminated eta is O(h) at these points; partial_eta Im q=-a_0+O(sqrt(h)) remains nonzero. Hence the real 2 by 2 source Jacobian of (Im q,Re q) is nonzero at both source roots. The real implicit theorem now gives, for EVERY nearby complex target Y, a nearby REAL source on Gamma_D with q_v(Y)=0. Thus each fixed Y(B_*+h) has a whole ambient neighborhood contained in the original-source incidence cloud, and a relative open neighborhood in Q with that property.

This strengthens a mere kernel-cut warning: the beginning of the selected continued middle segment has stable actual incidences. It is nevertheless inside the old full endpoint germ. Thus it is also an explicit instance where original kernel incidence is NOT a field singularity.

The first attempted iteration of the new frontier calculation fails precisely at its one-sided-source premise: (F5) is m<0, so these targets are not frontier points of A0, and there is no incident-free one-sided half-box supplied by the original fixed-source integral at them. The original-kernel-free lift in coordinator003 cannot pass through this relative open cloud. It permits another path avoiding the cloud only AFTER that path has been supplied; no such bypass to the specified far component has been constructed. This failure is local to the selected application and does not refute another path or T_QN.

## 6. Kernel-free input and its exact use boundary

Coordinator003's elementary derivative test can be checked directly: if d_vq annihilates every real wall tangent, then Y-v is a complex multiple of the real normal; its nullity implies Y=v. Thus a nonreal null incidence always has some nonzero real source derivative. This does not remove the rank-two incidences in (F6), produce a root lift through them, or supply their one-sided integral. On an actually supplied compact path avoiding ALL q_v=0, compactness and the initial root labels do give continued full integrals and fixed-order derivative bounds. Their Q zero label requires the path itself to remain on Q. No merely cut-defined obstruction is treated as a field singularity, and no uncontrolled branch limit is used.

## Dependencies, first gap and reproducibility

Sections 1-2 use only the actual physical source/plane/sharp derivation and exterior uniqueness in the already read C143 packet002 and C048 Appendix F section2, plus the exact normal jump of the original single layer. Section4 uses the full proved analytic estimate in C145011/012 with its exact hypotheses restated above; section5 uses only the now reviewed actual A0 jet and the independently checked endpoint derivative, followed by the displayed source-Jacobian computation. Inputs002/003 are fully read proposals, not accepted premises. No unread-paper theorem is used. Reproduce (S2) by substituting (S1) on all three regions, (S3) by integration by parts with both outward normals, and (F5)-(F6) from the reviewed m jet and its positive xi Hessian. The first open arrow is an actual matched same-Q continuation beyond all old zero domains, with its original source contributions retained. No new such point or correction budget has been supplied here.
