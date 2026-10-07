# Hostile physical endpoint test: a common exterior background cannot complete two fixed concentric walls

This is a complete candidate proof for inclusion in an extended fresh request. Until that request returns and is accepted it is AUTHOR_CANDIDATE, not covered by req1.

Fix the same original k,d and coefficient-one p. Let A=B_a(o), O=B_b(o), 0<a<b. Let C be any bounded smooth one-sided common obstacle with closure(C) disjoint from closure(O), such that A union C and O union C are admissible with connected exteriors. Claim: their full far fields cannot agree. Equivalently the ACTUAL field U of A union C cannot have zero trace on the whole sphere r=b. There is no size, symmetry, number-of-components or small-scattering assumption on C. This is a special original-incidence exclusion, not full-class uniqueness.

Suppose U vanished on both spheres. The actual connected shell a<r=|x-o|<b contains no C. Smoothness and spherical harmonics give the complete expansion

  U(r,theta)=sum_(l>=0) sum_(m=-l)^l u_lm(r)Y_lm(theta),

where each radial coefficient solves

  -(r^2 u_lm')'+l(l+1)u_lm=k^2 r^2 u_lm,
  u_lm(a)=u_lm(b)=0.                                (E1)

Multiplying by conjugate(u_lm) and integrating shows

  integral_a^b r^2|u_lm'|^2 + l(l+1) integral_a^b |u_lm|^2
       =k^2 integral_a^b r^2 |u_lm|^2
       <=k^2 b^2 integral_a^b |u_lm|^2.

Therefore every degree with l(l+1)>k^2 b^2 is identically zero. Only finitely many angular degrees remain. This is an all-mode estimate, not a cutoff approximation. At each remaining l, the radial solution with zero value at a is one-dimensional, since the real second-order ODE with both initial value and derivative zero has only the zero solution. A convenient nonzero solution is

  phi_l(r)=j_l(kr)y_l(ka)-y_l(kr)j_l(ka),

where j_l,y_l are spherical Bessel/Neumann functions. Their Wronskian j_l(z)y_l'(z)-j_l'(z)y_l(z)=1/z^2, obtained from the radial ODE and the sine/cosine base solutions or their recurrence, makes phi_l'(a) nonzero. Thus the ACTUAL shell field equals a finite sum

  V(x)=sum_(finite l,m) c_lm phi_l(|x-o|)Y_lm((x-o)/|x-o|). (E2)

Every summand solves Helmholtz on R3 minus {o}, so V is defined and smooth throughout the exterior of A, including the exterior of A union C. On that connected physical exterior, U-V is a homogeneous Helmholtz solution, vanishes on the nonempty shell, and hence vanishes everywhere by interior unique continuation. This is not an assumed equality in an inaccessible cavity; the shell belongs to G_(A union C), and V has a genuine global continuation there. Nor have the C sources been deleted by a moment argument: the actual field equality follows directly from the exhibited continuation of its full shell restriction.

For each fixed l, j_l(kr) and y_l(kr) are O(1/r) at real infinity. This follows directly from j0=sin(kr)/(kr), y0=-cos(kr)/(kr) and the usual finite-order recurrence, or their finite sine/cosine-over-r formulas. All Y_lm are bounded on the unit sphere. The finite sum V is therefore O(1/r), uniformly in direction. But the actual physical total U=p+s has |p|=1 and s=O(1/r). It cannot be O(1/r). Contradiction.

If the full far fields of the two actual obstacles were equal, Rellich and connectedness of G_(O union C) would identify their fields there. The outer member's whole zero trace, together with smoothness of U across r=b, would imply the forbidden trace U|_(r=b)=0. Conversely that zero trace would give equality by outgoing uniqueness. Thus the proof excludes exactly the original physical endpoint stated.

In particular every finite sequence of actual remote-ball descents in S(C), when A,O are these fixed balls and C is kept outside O, has J>0 at every stage. The descent mechanism and the strict absence of an attained zero coexist on actual original-plane fields. This is the concrete reason that descent, without the needed geometric variation/attainment proof, is not a counterpair construction. The conclusion does not prohibit nonconcentric or nonround walls, coupled changes of A/O, or other original methods. The old auxiliary two-ball incidences have no coefficient-one incoming plane and do not contradict it.

Foundations are the outgoing/unique-continuation arguments supplied in full in P. The additional radial ODE and energy argument above are complete and independent of old certificate outputs or verifier verdicts. No new computation, external theorem, source truncation or old unchanged certificate replay is required.
