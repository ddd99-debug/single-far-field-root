# Common physical setup and scope reconstruction

This is author reasoning on the original physical domains, not an independent audit of R008 C. The unchanged input problem has SHA256 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876.

## Original fields, complete sources and compact difference

Fix the original k>0,d and p=exp(ikd.x), with coefficient exactly one. Each legal D_j has its own connected exterior G_j, actual U_j=p+s_j, complete zero wall Gamma_j and q_j=partial_(nu_j)U_j. Let E be the unbounded component of the common fluid.

Under equal far fields, U_1=U_2 on E. One can see the only propagation used here directly: outside a circle containing both materials, Fourier coefficients of the outgoing difference are c_n H_n^(1)(kr). Its zero far-field coefficients give every c_n=0. Interior analyticity of the constant-coefficient Helmholtz equation propagates that equality through the connected E. It does not propagate it into a different bounded common-fluid component.

Let W_j be U_j in G_j and zero in D_j. Smoothness of the original wall and the zero trace make W_j locally H^1 and locally Lipschitz. For a compact test function phi, the fluid-domain Green formula uses the fluid's outward normal -nu_j on Gamma_j and gives

    <(Delta+k²)W_j,phi>=integral_Gamma_j q_j phi.

Thus h=W_1-W_2 is compactly supported H^1 and

    sigma=(Delta+k²)h=q_1 delta_Gamma1-q_2 delta_Gamma2.

Equivalently W_j=p-S_jq_j with the COMPLETE original outgoing Hankel kernel. This representation preserves its logarithmic and regular content. The physical-plane calculations below do not expand, truncate or reset E/Ec/J/log data, cuts, layers or endpoint histories. They never regard p h as a homogeneous Helmholtz solution.

If D_1 differs from D_2, at least one difference D_l minus closure(D_j) contains an open ball, because smooth Jordan interiors are the interiors of their closures. On that ball h equals plus or minus the other actual U. If h were zero, unique continuation in that field's connected true exterior would make U identically zero, contradicting its coefficient-one plane plus decaying scatter. Hence a distinct original equal-data pair would have h nonzero. This is the quantity the direct N2/X2 mechanisms must exclude.

## Comparison-domain weak space, retaining hidden fluid

Set Omega_j=G_j minus closure(E), and let v_j equal U_j on Omega_j and zero elsewhere. These sets are bounded. Their boundaries lie on the two original smooth walls: a common-fluid ball meeting E belongs to E, and a material-interior point cannot be a limit of E. At a point of partial E on the other wall, actual E-side equality and continuity give the zero trace of U_j. On its own wall it is already zero. Hence W_j is zero on partial Omega_j.

Choose a compact enclosing region and a Lipschitz constant L for W_j there. Its restriction to Omega_j, extended by zero, satisfies |v_j(x)|<=L dist(x,Omega_j^c). The straight segment to the first exit point proves this estimate and the Lipschitz zero extension. Take a distance cutoff which is zero for distance<=epsilon and one for distance>=2epsilon. The cutoff error tends to zero in H^1: its gradient error is bounded on the shrinking interior strip, and |v_j|/epsilon<=2L there. Mollification inside Omega_j then gives compact smooth approximants. Thus v_j belongs to H_0^1(Omega_j), even for arbitrary wall contacts or infinitely many intersections.

Because the actual U_j is homogeneous in its own true fluid, testing by these approximants yields

    integral |grad v_j|²=k² integral |v_j|².

Almost everywhere h=v_1-v_2. The intersection Omega_1 intersect Omega_2 is exactly the union H of bounded common-fluid components, up to boundaries of measure zero. On H the two retained fields are v_1=U_1 and v_2=U_2; equality is not asserted. Products of their gradients and values are integrable by Cauchy-Schwarz, whether or not H has finitely many components. This justifies the full C_H term in POSITIVE_SOURCE_ENERGY_001.

For strict nesting Omega_- is the actual annulus and Omega_+ is empty. The genuine inner field is used throughout the annulus; the outer source's zero branch inside its material is never substituted for it.

## Historical authority and exact inherited scope

Newly read R008 DIRECT_N2X2_001 and its SCOPE_ADDENDUM are AUTHOR_RESEARCH. Their earlier jet FIRST_REPORT checks a different MAIN005 jet object and does not audit these physical-domain calculations. MAIN005 and its final ledger explicitly retain that separation. Reconstructing the weak-space argument above does not turn this author into an independent reviewer of it.

R005 C is inherited only at its original scoped AUDIT_FINDING_ONLY boundary: under hypothetical original strict N2, same actual q, same normalized S and original disk angular mu force positive Mixed mass. Its root adjudication was read for scope; its nineteen antecedents are not newly audited here. No corner-nullity conclusion is inferred.

R008 finite-base R boundedness does not mean proper coordinate projection, finite global branches or ordinary mu-nullity. Whole-open P_hist=0 remains a whole-open hypothesis. An existing nondegenerate actual mixed collar has the prior positive original-mu lower bound. None of the physical-plane calculations changes S or mu, proves such a collar absent, or turns continuation into zero mass.

There is no new A/B candidate in this role's input packet at this checkpoint. No audit of an unseen later A/B relation is claimed. The checks offered to the outer coordinator are the explicit original-source uses, the retained hidden cross term, and the actual-disk falsification of a proposed source-growth inference.
