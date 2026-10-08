# Solved-source radiation cost of the same Fresnel family

AUTHOR_RESEARCH follow-through; no new device or radius variant. This uses S2/002's complete solved source and flux identity, not a freely chosen sheet load. It is an additional cost consequence, not a new CB exclusion or an accepted theorem.

Fix the SAME sigma>0,A>0,k,d and fixed actual backgrounds. Let area_R=pi A^2 R, gamma=2pi sigma/k, T=(1+i gamma)^(-1), a_j=(A_j^s)^(-1)f_j. The already derived actual-source estimates say f_j=e^(-ikR)+O_(L2)(sqrt(area_R)/R) and a_j=e^(-ikR)T+o_(L2)(sqrt(area_R)). All norms and pairings retain the whole disk and whole response.

Use the convention <f,a>=integral f conjugate(a). The exact outgoing flux identity for the SAME full field is

 c_rad ||Q_j^s a_j||^2=4pi sigma Im<A_j^s a_j,a_j>
                         =4pi sigma Im<f_j,a_j>.

Thus, since Im(conjugate(T))=gamma/(1+gamma^2)>0,

 ||Q_j^s a_j||^2/area_R -> C_sigma,
 C_sigma=4pi sigma gamma/[c_rad(1+gamma^2)]>0,
 c_rad=k/(16pi^2).

The error is o(area_R) by Cauchy–Schwarz and the displayed actual solved-source estimates. There is no point evaluation of an L2 far field, no omitted grazing sector, and no assumed uniform norm for Q on arbitrary inputs.

The complete individual sheet far field is F_j-Q_j^s a_j. Since the old F_j is fixed, its cross term is O(sqrt(area_R)), so

 ||F_j-Q_j^s a_j||^2/area_R -> C_sigma.

For the exact contraction choice sigma=k/(2pi), A^2=pi/k, one has gamma=1, phi=pi/2, alpha=0 and C_sigma=16pi^2. Accordingly each individual full far-field norm squared is asymptotic to 16pi^3 R/k, even though the paired difference tends to zero. The large common radiation cancels only in the paired quantity.

This cost transfers to the ACTUAL positive-radius realization in the already proved order. At each fixed R choose h(R)>0 so the complete L2 error in S2/002(7.8) is <=R^(-1). Then choose the fixed-family positive tree widths so the full connected-response error is also <=R^(-1), if using the old connection tool. These errors are o(sqrt(area_R)); hence the same squared-norm/area limit holds. All own old/new walls and unit incident plane remain in the true solves. No uniform neck or strong-geometry budget has been obtained.

This answers a concrete terminal-link test: the paired residual contraction does NOT provide a bounded individual-radiation family. At alpha=0 the old local fields collapse while the complete individual outgoing norms diverge. Thus neither a fixed-domain field limit nor compactness of individual responses follows from paired L2 convergence. It does not prove that every possible paired construction must have this cost, or that all noncompact limits are unusable. For this specified family the first unpaid endpoint arrow remains a finite or legal nondegenerate source/geometry limit; its growing support, vanishing reach and common exposed cap are independently retained.

Prior relation: the computation is a new explicitly recorded consequence of S2's solved transverse source and the OLD flux identity. It is not a separate mechanism, not new uniqueness coverage, and not a claim of corpus/world firstness. No numerical calculation is required.
