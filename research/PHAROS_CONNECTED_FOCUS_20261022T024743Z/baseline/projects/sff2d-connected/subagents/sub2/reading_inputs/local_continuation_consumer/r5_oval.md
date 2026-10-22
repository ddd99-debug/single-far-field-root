# R005 C008: fixed-oval degree and an actual original-plane source period

Status: AUTHOR_RESEARCH, resumed nonleading author challenge of M. C001--C007 and the earlier RESULT/STATE/checksum bytes are preserved. No new C-review report is read. This calculation concerns the same actual S and q; it is not a nonauthor acceptance or a new physical illumination.

## 1. Exact objects and the question tested

Let O_+ be the lifted physical outer wall Gamma_+ in the R002 M004 normalization S. On it w=conj(z), the lift is the physical R=log|z-a0|^2, and z maps O_+ once around Gamma_+. Its local complexified wall germ has nonzero z derivative. The antiholomorphic involution of S fixes this oval and exchanges the two local sides.

A003 gives local finite mixed correspondences and local boundedness of the actual sheet at every finite mixed base. A004 gives nontriviality of the full source-product fiber T=LM-1 using all genuine deck translates. Neither result asserts that O_+ bounds a compact side of S, that z is globally proper, or that a continued boundary cycle is homologous to O_+ in S. The distinction is essential in the calculation below.

The exact claim tested is whether adding the physical fixed oval to a compact cyclic mixed continuation creates a degree or period contradiction. It gives a useful degree restriction under a precise compact-side hypothesis, and an actual source period. Neither produces a contradiction by itself.

## 2. Conditional degree-one conclusion: proof by the argument principle

Assume for this section that a compact bordered subsurface Sigma of the SAME S has exactly two boundary curves: O_+ and a z-source mixed cycle B. Assume its interior lies in S, its maps have C1 traces on B, z(B) lies on the complete Gamma_-, and the restriction to B is a finite covering of that source circle. Choose the local side at O_+ for which z maps the interior of Sigma toward the physical annulus D_+ minus cl(D_-). Thus the positive boundary orientation maps O_+ counterclockwise onto Gamma_+.

These are additional conditional geometric hypotheses. They are not inferred from local finite correspondence, smoothness of Gamma_-, or the involution.

Since z-a0 is nowhere zero in Sigma, the argument principle gives

    0=(1/(2pi i)) integral_(partial Sigma) dz/(z-a0)
      =1+degree(z|B),

where B has its positive boundary orientation. Therefore degree(z|B)=-1: traversing B in the orientation for which z traverses Gamma_- counterclockwise gives degree +1.

More generally, for a point c away from Gamma_+ and Gamma_-, the argument principle on the compact bordered Riemann surface gives the number of zeros of z-c in Sigma, counted with multiplicity, as

    wind(Gamma_+,c)-wind(Gamma_-,c).

There are no poles because z is a holomorphic finite coordinate on the compact closure. The count is one for c in the annulus A=D_+ minus cl(D_-), and zero for c in either the inner material or the exterior of cl(D_+). By the open mapping theorem no interior point of Sigma can map to either boundary curve: otherwise a neighborhood of its image would include points in one of the zero-count regions. Thus z maps the interior exactly onto A, each value has one simple preimage, and z is a conformal bijection. In particular Sigma is an annulus; no genus-zero assumption was smuggled into the argument.

Writing w=phi(z), phi is holomorphic on A, C1 up to the two boundaries under the present hypotheses, and

    phi(z)=conj(z) on Gamma_+,
    phi(Gamma_-) is a compact curve in G*.

The canonical R gives

    wind(phi(Gamma_-)-conj(a0))=-1

when Gamma_- is traversed counterclockwise. Thus the compact mixed cycle is degree one and has the required negative second-coordinate winding. This is compatible with the actual logarithmic lift; the winding is not a contradiction.

If a compact side had finitely many z-source boundary coverings and no other boundary/end, the same argument, with their positive covering degrees, would force their total degree to be one. The conclusion would again be a single degree-one boundary. The hypotheses that there are no w-source exits, no additional finite/infinite ends and no other oval preimages are exactly what have not been proved for the actual maximal continuation.

## 3. What the fixed oval does and does not imply about the other side

Near O_+, the involution sends the graph point (z,phi(z)) to (conj(phi(z)),conj(z)). Consequently it identifies this annular side with the opposite local side through the anti-holomorphic reflection map

    sigma(z)=conj(phi(z)).

This is a statement about the same normalized complex curve. It does not assert that U composed with sigma solves the original Helmholtz equation. Under a non-affine conformal coordinate change the PDE acquires the factor |sigma'|^2; therefore a curved Schwarz reflection cannot be substituted into the affine physical-line reflection argument of R004.

Nor does the fixed oval imply that every point with z in Gamma_+ lies on O_+. The fixed fiber may have other actual roots w. Those off-diagonal roots allow an initially inner-side continuation to pass to different z regions without crossing the fixed oval. Local finite fibers do not forbid this. This is the first unpaid geometric line in promoting the conditional compact-side calculation to a theorem about all compact cyclic mixed alternatives.

Even in the favorable annular case, the degree calculation alone gives no sign law for the original source. The next section therefore computes a period that genuinely retains p and q.

## 4. A nonzero Wronskian period using the original reciprocal phase

Keep p=exp(lambda z+eta w), lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha). Its reciprocal p^{-1} solves the same Helmholtz equation and is the already present conjugate incident phase. It is used as an algebraic test field, not as a new obstacle illumination.

For Helmholtz solutions f,g define the original closed form

    alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw).

Its exterior derivative is -2(g f_zw-f g_zw) dz wedge dw=0. The form alpha(U,p^{-1}) is well-defined on the original logarithmic cover X. Its period over the physical generator can be evaluated on a fluid parallel of Gamma_- and passed to the C1 physical trace. On that trace U=0 and partial_nu U=q, with Gamma_- counterclockwise, tau=gamma' and nu=-i tau. Hence

    U_z=(i/2)q conj(tau), U_w=-(i/2)q tau,
    alpha(U,p^{-1})=i q p^{-1} ds.

For the original far-field transform F(theta)=-integral_Gamma q(a)exp(-ik theta dot a)ds, this gives

    integral_(physical generator) alpha(U,p^{-1})=-i F(d).      (1)

This number is nonzero for the actual source. The complete physical layer identity gives

    integral [conj(q)p-q p^{-1}]ds
      =(i/2) integral integral conj(q(t))q(s)J_0(t,s)dsdt
      =i ||F||_2^2/(4pi).

Indeed physical kernel reciprocity cancels its K part, K^c=K-iJ/2, and the actual angular J representation gives integral integral conj(q(t))q(s)J_0=||F||_2^2/(2pi). As integral q p^{-1}=-F(d), the displayed identity yields

    Im F(d)=||F||_2^2/(8pi)>0.                         (2)

Thus Re(-iF(d))>0. This is the existing physical optical pairing expressed as a period in the ORIGINAL direction d. It is not claimed as a newly discovered positive source norm.

On any actual zero graph w=phi(z), including the conditional annulus above,

    U_z+phi' U_w=0,
    alpha(U,p^{-1})|S=2 p^{-1}U_z dz.

A C1 closed mixed cycle with its actual finite lift, obtained as a boundary limit of closed fluid lifts, and whose actual logarithmic-cover winding is (d0,-d0), therefore satisfies

    integral_B 2 exp[-lambda z-eta phi(z)]U_z(z,phi(z))dz
      =-i d0 F(d),                                   (3)

because pi_1(X) is generated by the physical (1,-1) loop. For the annular degree-one cycle, oriented so z runs counterclockwise around Gamma_-, d0=1. No homology in S beyond the stated cycle is needed to evaluate the ambient X period; no hidden-fluid equality is used.

The full mixed Cauchy formula retained from A001 is

    U_z=lambda p+C_q/(4pi)+R_q,
    C_q(z)=integral_Gamma q(a)/(z-a)ds,

with its actual exterior trace and with the full E/J/log/deck remainder R_q. Since the integral of 2lambda dz on a closed cycle is zero, (3) becomes

    integral_Gamma exp[-lambda z-eta phi(z)]
       [C_q(z)/(2pi)+2R_q(z,phi(z))]dz = -iF(d).       (4)

Equation (4) is a genuine original-source restriction on a hypothetical compact mixed cycle. The factor multiplying C_q is an exterior-annulus holomorphic trace; it has not been continued through the source material. In particular it cannot be evaluated by an interior Cauchy formula without paying that extension. R_q retains all source terms and can contribute to the real part of the period.

## 5. Why the tempting period cancellation is false

The form alpha(U,U#) vanishes on S and has the exact global primitive used in the action calculation. The DIFFERENT form alpha(U,p^{-1}) does not vanish there. Its nonzero source period is precisely (1). It would be false to transfer exactness of the former to the latter, or to discard the normal derivative because U itself vanishes on the graph.

Likewise p^{-1} is not U#. Replacing the original reciprocal incident factor in (3) by the zero total companion would erase the very forcing retained by the original plane. This pinpoints a possible but invalid shortcut from the fixed oval to a zero cycle period.

The full period (4) does not currently have an upper bound or sign opposite to (2). The Cauchy term alone cannot be collapsed using Sq=p at the mixed endpoint. Its remainder is not lower order in a global integral merely because it has a milder local singularity.

## 6. Executable continuation and exact first debt

The immediate executable test is to insert A's full mixed jump formula into BOTH C_q and R_q in (4), keeping the exterior-annulus weight exp[-lambda z-eta phi(z)], and evaluate whether its interior/exterior Hardy split forces an additional boundary correlation. The target is a real-part estimate contradicting Re(-iF(d))>0, not the already false assertion that the period vanishes by exactness. This can be carried out first on a compact degree-one cycle where all Fubini exchanges are legal.

That calculation would still need a separate argument covering noncompact/corner exits and the failure of the compact-side hypothesis. The first unpaid arrow in the oval-only approach is the claimed global separation/proper projection of the actual side of O_+. Finite local mixed correspondences and the involution do not establish it. The source-period calculation is valid independently of that promotion for every actual closed cycle and supplies a precise actual-q test for the remaining compact-cycle alternative.

## Reading and reproducibility

Full texts read: main M_GLOBAL_ACTION_REGULARIZATION_SCREEN_005, A/MIXED_FINITE_FIBERS_003, A/FULL_SOURCE_PRODUCT_AND_CYCLE_004; R003 B/SOURCE_ACTION_002 and M_ACTION_DECK_COCYCLE_002; R004 B/MIXED_ACTION_FULL_SOURCE_001. The actual paths/hashes/full-file ranges are in the C ledger. Earlier full reads cover M004, source formulas and A001. No new review report was read and no earlier accepted scope was expanded.

Reproduce the zero-count degree argument, distinguish the real involution from a Helmholtz isometry, compute the original-source generator period with nu=-i tau, use the physical full-kernel optical identity, and retain R_q in (4). SEARCH_005 is the saved native grounding attempt. No external theorem from that return is imported into this calculation.
