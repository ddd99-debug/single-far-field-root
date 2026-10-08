# Actual Fresnel local-field and original-source accounting

AUTHOR_RESEARCH follow-through on S2_002, not a new acceptance. Same fixed original k,d,p and complete actual old exterior solver. This derivation tests what happens to the OLD physical source under the new full response, rather than treating the far-field multiplier alone as an endpoint.

For a fixed compact K in the true exterior of D_j (or a fixed smooth own-boundary collar interpreted from its true side), and fixed derivative order m, the complete Dirichlet Green kernel has the SOURCE-variable expansion

 G_j(x,x_z)=e^(ik r_z)/(4pi r_z) U_j(x;-omega_z)+O_(C^m(K))(R^-2),
 r_z=|x_z|, omega_z=x_z/r_z, x_z=-Rd+z.

Proof: expand Phi(x-x_z) and its complete trace on the fixed old wall in every needed finite Sobolev norm; the remainder is O(R^-2). Apply the same fixed full outgoing Dirichlet map and local smooth-boundary estimates. This gives the actual total response to incident exp(-ik omega_z.x), not a free illumination. The direction derivative of that fixed response is bounded on K by its own forward constant. Hence U_j(x;-omega_z)=U_j(x;d)+O_(C^m(K))(|z|/R).

The actual solved SHEET field is

 U_j^s(x)=U_j(x)-4pi sigma integral G_j(x,x_z)a_j(z)dz.

Use ||a_j||_1<=C L², L=A sqrt(R), to obtain

 ||U_j^s-(1-t_j,R)U_j||_(C^m(K))
   <=C_(j,K,m) [L³/R²+L²/R²],
 t_j,R=sigma integral e^(ik r_z) a_j(z)/r_z dz.

S2's full inverse and actual-source estimate, separately for j=1,2, gives

 |t_j,R-t_infty|<=C(E_L+R^-1),
 t_infty=i gamma/(1+i gamma)(1-e^(i phi)).

Therefore, with the SAME alpha from the full paired far field,

 ||U_j^s-alpha U_j||_(C^m(K))
   <=C_(j,K,m)(E_L+R^-1/2+R^-1).

No angular output truncation or substitution of a source norm by ||F1-F2|| is used. The constants depend on the actual fixed response and K,m. At a fixed old wall the same expansion in true-side boundary charts gives q_j^s -> alpha q_j in every fixed smooth norm. For alpha=0, BOTH complete old fields and old normal sources are suppressed locally.

This conclusion survives finite positive-sphere realization in the proper order. At each fixed R, the complete density error v-vhat tends to zero in the full l2 H^-1/2 space by S2_002(7.4). The layer evaluation to C^m(K) is bounded because K has positive clearance from that finite remote disk; its bound may depend on R. The cell-to-sphere and Galerkin errors likewise vanish on K by their smooth source kernels. Thus h(R)>0 can additionally be selected to control any finite specified collection of these local norms as well as the full far field. A diagonal exhaustion supplies the statement for every fixed K,m. It does not assert a uniform growing-K analytic width or bounded strong geometry.

For a later positive-tree attachment, at each fixed R,h the old fixed-family H1 convergence can be made smaller than any chosen tolerance by a strictly positive neck. On fixed collars disjoint from the attachment roots, complete local elliptic regularity upgrades this to the stated smooth convergence; it does NOT provide such convergence across the new root or within new solid. All new walls remain in their actual complete solve.

Physical consequence and limitation: alpha=0 is an actual shielding of the original backgrounds, not construction of a nontrivial two-zero-wall original-plane field near them. For each finite member the incidence at infinity remains coefficient-one p. The local limit and the infinity limit do not commute because the added material escapes to infinity. The vanishing old q_j is not removal of the total actual source: all remote-ball and new-tree sources remain, with growing support and no uniform source/geometry budget. This is analogous in purpose to the old phase037 field-collapse test, although its geometry and full source multiplier differ.

The calculation reinforces the same first terminal gap: a legal nondegenerate complete-field correction or limit preserving the original endpoint conditions and distinct material, with controlled cumulative support/reach/strong regularity. Neither the local suppression nor the finite all-angle contraction pays that gap. No new layout or radius variant is proposed.

