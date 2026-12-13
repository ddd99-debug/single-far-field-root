# Energy in every angular sector of a toroidal housing

## Statement

Fix \(k>0\), \(d\in S^2\), and an orthonormal frame with \(e_3=d\). Use the single incident plane \(p(x)=e^{ikd\cdot x}\) and the full complex far field with outgoing leading term \(e^{ikr}F(\theta)/(4\pi r)\). Throughout, a CB material is a bounded nonempty path-connected open set with one-sided compact connected embedded \(C^\infty\) entire boundary and connected own exterior. Put
\[
 R_0=32/k,\qquad a=8/k,\qquad
 s(x)=\sqrt{(\sqrt{x_1^2+x_2^2}-R_0)^2+x_3^2},
 \qquad B=\{s<a\}.
\]
Let \(W\) be the actual total field of \(B\), continued analytically through its boundary to a collar of positive width. Choose \(0<\delta\le 1/(2k)\) small enough that this continuation extends past the entire surface \(s=b\), where \(b=a-\delta\). Set \(C=\{s<b\}\). Put \(x_0=R_0 e_1\), \(K=B_R(x_0)\), with \(0<R<5/k\), and \(A=C\setminus\overline K\). The material \(A\) appears only in a volume limit.

Use the usual toroidal coordinates
\[
 x=((R_0+s\cos u)\cos v,\ (R_0+s\cos u)\sin v,\ s\sin u).
\]
Choose \(0<\gamma<\min\{\delta/8,(b-R)/4,(R_0-a)/4\}\). For a nonempty open set \(V\) of the angular two-torus let
\[
 O_V=\{b-\gamma<s<a+\gamma,\ (u,v)\in V\}.
\]
Suppose \(D_n\subset C\) are legal CB materials, \(|D_n\triangle A|\to0\) in volume, and their actual total fields converge to \(W\) uniformly on a fixed whole real collar of \(\partial B\). On every such sector,
\[
 \|\widetilde U_{D_n}\|_{L^2(O_V)}\longrightarrow\infty,             \tag{1}
\]
where the tilde extends the physical total field by zero into its own material. The sectors can have arbitrarily small fixed angular width. Their closures stay a positive distance from the ball \(K\).

There is a second conclusion under the following explicit construction input. For each requested \(\epsilon>0\), suppose a finite design supplies CB bodies \(D_h\subset C\) at all sufficiently small \(h>0\). Assume that for this design

1. The actual field \(U_{D_h}-W\) has supremum at most \(\epsilon\) on a fixed complex neighborhood of the entire \(\partial B\). The neighborhood is common to all precisions.
2. As \(h\downarrow0\) at fixed design, \(|D_h\triangle A|\to0\). Except on a closed subset \(M_h\subset\partial C\) of area tending to zero, \(\partial D_h\) coincides locally with \(\partial C\), with the same material side.
3. We use the exposed-patch rigidity theorem for the original data: if two CB bodies with equal full far fields share an open same-sided boundary patch exposed to their unbounded common fluid, they are equal.

Then one can select \(D_n\) satisfying (1) with all the following properties. Write \(T\) for rotation by \(\pi\) about the \(d\)-axis through the origin. The materials \(D_n\) and \(TD_n\) are both legal, are not nested, have equal genera at each \(n\), and satisfy
\[
 |D_n\triangle TD_n|\ \longrightarrow\ 2|K|>0 .
\]
Their complex far fields are different at every \(n\), and both converge to \(F_B\). For all \(n\), the stabilizer of \(F_{D_n}\) among rotations about that axis is trivial. The fixed torus and each inner body have Hausdorff distance between material closures at least \(\delta\).

The convergence holds in every real \(C^m(S^2)\) and, more precisely, on the complex unit quadric \(Q=\{\zeta\in\mathbb C^3:\sum_j\zeta_j^2=1\}\) in the norm
\[
 \|H\|_*=\sup_{\zeta\in Q}
       (1+|\zeta|)^{-1}e^{-k(R_0+a)|\operatorname{Im}\zeta|}
       |H(\zeta)|.                                                   \tag{2}
\]
Here \(H\) is the continuation of the full outgoing FF4 coefficient. This is a statement about limits of actual legal pairs under the original unit plane. The construction input is the scoped finite toroidal physical approximation reported as Pharos fact be009316fe50f7a8. The proof below specifies exactly how its geometry supplies hypothesis 2. Verification of these implications takes the physical approximation and exposed-patch rigidity as premises.

## Proof

The restriction \(g=W|_{\partial C}\) is real analytic on the connected analytic torus. It cannot vanish identically. Otherwise \(W\) would belong to \(H^1_0(B\setminus\overline C)\), since it already vanishes on \(\partial B\) and is smooth throughout the shell. In the displayed coordinates the volume weight is \(m=s(R_0+s\cos u)\). The squared gradient dominates \(|\partial_s W|^2\), because the radial coordinate vector is a unit vector. The ordinary one-dimensional Dirichlet Poincaré inequality on \((b,a)\), applied to each angular ray, gives for every shell Dirichlet field \(w\)
\[
 \int |\nabla w|^2
 \ \ge\ \frac{b(R_0-a)}{a(R_0+a)}\frac{\pi^2}{\delta^2}\int|w|^2
 \ \ge\ \frac{9\pi^2}{16\delta^2}\int|w|^2
 \ >\ k^2\int|w|^2
\]
in the strict inequality for nonzero \(w\). Indeed \(b\ge(15/2)/k\). The calculation holds first for smooth compactly supported fields and then by density. Testing the Helmholtz equation against \(\overline W\) would give equality of the Dirichlet energy and \(k^2\int|W|^2\), so \(W\) would vanish in the shell. Continuation across \(\partial B\) into the connected exterior would give a zero actual total field, contrary to \(p+O(1/r)\). Real analyticity now implies \(g\) cannot vanish identically on any nonempty open patch of \(\partial C\).

To prove (1), if necessary restrict \(V\) to a smaller coordinate rectangle; boundedness of the norm on \(O_V\) would imply boundedness there. Suppose a subsequence has a uniform \(L^2(O_V)\) bound. Fix a still smaller nonempty angular rectangle \(V'\Subset V\), and consider \(O'=\{b-\gamma/2<s<a+\gamma/2,(u,v)\in V'\}\). Choose a cutoff \(\chi\) compactly supported in \(O_V\) equal to one near \(\overline{O'}\). For each individual smooth original obstacle the test \(\chi^2\overline{U_{D_n}}\) is allowable in the homogeneous exterior Dirichlet equation. Taking real parts and using \(2AB\le A^2/2+2B^2\) gives
\[
 \int\chi^2|\nabla\widetilde U_{D_n}|^2
 \le 2k^2\int\chi^2|\widetilde U_{D_n}|^2+
          4\int|\nabla\chi|^2|\widetilde U_{D_n}|^2.
\]
The zero extension is locally \(H^1\) by the physical Dirichlet trace. The constants use only \(k\) and the fixed cutoff. Compactness on the fixed Lipschitz box \(O'\) gives, on a further subsequence, one \(H^1(O')\) weak limit \(U\) and strong \(L^2(O')\) convergence.

The portion \(b-\gamma/2<s<b\) of \(O'\) lies in \(A\), since \(s\le R\) on \(\overline K\). There \(U=0\) almost everywhere. Indeed \(\widetilde U_{D_n}=0\) on \(D_n\), the squared integral of \(U\) over \(O'\cap A\cap D_n\) tends to zero by strong convergence, and the integral over \(O'\cap(A\setminus D_n)\) tends to zero by absolute continuity of the integral of the fixed \(|U|^2\). The outer portion \(O'\cap\{s>b\}\) is connected and lies in every own fluid. On it \(U\) solves Helmholtz by testing on compactly supported functions. The given collar convergence identifies \(U=W\) on a nonempty open part near \(s=a\). Interior unique continuation gives \(U=W\) on this whole outer portion. Since \(U\) is a single \(H^1(O')\) function, its two traces on the internal smooth surface \(s=b\) agree. Thus \(g=0\) on the open patch parametrized by \(V'\), contradicting the preceding paragraph. This rules out every bounded subsequence of the sector norm. Finally \(s(x)\) is distance to the core circle and \(x_0\) belongs to that circle, so \(s(x)\le|x-x_0|\). Every sector in the assertion stays at distance at least \(b-\gamma-R>0\) from \(K\).

For a fixed finite design let \(S_\alpha\) be rotation through \(\alpha\) about the axis. For all sufficiently small \(h\), the area of \(M_h\) is less than half the area of \(\partial C\). For every \(\alpha\), the complement of \(M_h\cup S_\alpha M_h\) in \(\partial C\) contains a nonempty relatively open patch. Both bodies agree there with the same oriented housing wall. Its exterior collar lies in the unbounded common exterior since the connected \(G_C\) lies in both fluids. The incident plane is fixed by all these rotations. Rotational covariance gives \(F_{S_\alpha D_h}(\theta)=F_{D_h}(S_\alpha^{-1}\theta)\); exposed-patch rigidity then proves that the data and material have exactly the same stabilizer in this rotation group.

For \(2\pi/3\le\alpha\le4\pi/3\), the centers of \(K,S_\alpha K\) are separated by at least \(\sqrt3 R_0>2R\); both balls lie in \(C\). Hence \(|A\triangle S_\alpha A|=2|K|\). Invariance of volume gives, uniformly on that arc,
\[
 \big|\,|D_h\triangle S_\alpha D_h|-2|K|\,\big|\le2|D_h\triangle A|.
\]
Every nontrivial subgroup of the circle contains an element of that arc. In detail, replace a nonidentity rotation by its inverse if necessary to have angle \(0<\beta\le\pi\). If \(\beta<2\pi/3\), take its power \(\lceil2\pi/(3\beta)\rceil\), otherwise take the rotation itself. For all sufficiently small \(h\) at fixed design the preceding volume inequality excludes invariance on the whole arc. Thus the stabilizer is trivial. As \(F_B\) is invariant under every such rotation, \(F_{D_h}\ne F_B\), and \(F_{D_h}\ne F_{TD_h}\).

Take \(\epsilon_n=1/n\). At each precision choose its supplied finite design and then a positive \(h_n\) sufficiently small for hypotheses 1–2, the area inequality, and \(|D_{h_n}\triangle A|<\min\{|K|/2,1/n\}\). This use of two successive choices imposes no uniform dependence on the design. Put \(D_n=D_{h_n}\). Half-turn symmetry of volume and the last inequality give the claimed limit; each of the two differences of materials has the same strictly positive volume since the volumes of the bodies coincide. They are non-nested, and rotation preserves the entire smooth boundary, topology and own-exterior connectedness. The Hausdorff bound follows because the two parallel tori \(s=b,a\) have separation \(\delta\) (the distance function \(s\) is 1-Lipschitz), with \(\overline D_n\subset\overline C\).

The field difference on the exterior of \(B\) is outgoing. By Cauchy's estimate on the fixed complex neighborhood of \(\partial B\), its complete value and normal derivative on that real surface have supremum at most \(C\epsilon_n\), with \(C\) independent of \(n\). Denote that field difference by \(w_n\). The outgoing Green representation in FF4 gives for real \(\theta\) the transform
\[
 \int_{\partial B}\left[
       w_n(y)\partial_{\nu_y}e^{-ik\theta\cdot y}
             - e^{-ik\theta\cdot y}\partial_{\nu_y}w_n(y)\right]dS_y .
\]
The same formula with \(\zeta\) in place of \(\theta\) analytically continues the far-field difference. It bounds its absolute value by \(C'(1+|\zeta|)e^{k(R_0+a)|\operatorname{Im}\zeta|}\epsilon_n\). Angular derivatives of any fixed order on the real sphere are bounded by \(C_m\epsilon_n\) by differentiating the same integral on the fixed compact surface. Rotation preserves (2) and all real smooth convergence and leaves \(F_B\) invariant. This proves both convergence assertions for the pair, with strict inequality of data for every \(n\).

For the archived construction, each fixed finite design starts with \(A\), drills finitely many tubes of radii \(O(h)\) along fixed smooth curves with normal outer endpoints, rounds on scale \(O(h^2)\), and moves a separated cavity patch by a \(C^1\) deformation \(O(h^3)\). The common neighborhood of \(\partial B\) and the approximation in hypothesis 1 are parts of its physical estimate. At points separated from the original surfaces and finite centerlines all material indicators eventually equal \(\mathbf1_A\), by the defining-function formula (3.5) and convergence of the deformation to the identity. The exceptional surfaces and curves have zero volume; boundedness and dominated convergence give hypothesis 2 in volume at fixed design. Away from any fixed neighborhoods of the finitely many outer endpoints the whole boundary agrees locally with the outer housing for all sufficiently small \(h\): the other constraints are inactive there, and the cavity deformation is supported away from \(\partial C\). Closed endpoint neighborhoods with area tending to zero can therefore cover the affected portions. These arguments use the actual positive radii before taking any limit. The volume-limit material has an isolated fluid cavity. In particular, none of these limiting operations constructs an exact CB counterexample.

