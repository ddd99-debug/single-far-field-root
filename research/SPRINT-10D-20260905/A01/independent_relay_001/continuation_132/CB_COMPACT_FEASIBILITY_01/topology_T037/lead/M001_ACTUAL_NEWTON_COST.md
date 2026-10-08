# M001 — complete low-output anchor and actual Newton cost

AUTHOR_RESEARCH. This is an exact small algebra diagnostic for J037/v1, not a new corrected state or a nonlinear inverse. The physical original plane and complete outgoing sphere problems are retained. All nonaxisymmetric outputs vanish only for the chosen actual axisymmetric geometry.

For a=n*pi,b=a+pi, H0=0 and H1=12*pi^2/[k(a+i)(b+i)]. The four INNER-wall real controls P0..P3 have normalized derivative rows (Re C0,Im C0,Re C1,Im C1), C0=-dF0/(4*pi), C1=dF1/(12*pi). With t=1/a and H_j(t)=sum_{s=0}^j (j+s)!/[s!(j-s)!]*(it/2)^s, the exact columns are C0_j=(-1)^j/H_j, C1_j=(-1)^j[(j+1)/H_{j+1}+j/H_{j-1}]/[(2j+1)H1]. These follow from the complete Wronskian response and exact Gaunt selection, not a truncated forward problem.

The exact determinant, calculated with stdlib rational polynomial algebra, is detM/prod E_j, E_j=|H_j|^2|H1|^2|H_{max(0,j-1)}|^2|H_{j+1}|^2. detM has leading term180t^8 and all its nonzero coefficients are positive (complete list in calculations/LOW_JACOBIAN_001.json). Hence rank4 for positive a. This is preparation only.

The ACTUAL normalized source residual is z=-pi/[k(a+i)(a+pi+i)], not an arbitrary worst-direction vector. Exact cofactor solution gives, with c=pi,

 h_j=(c*n0_j(t)+c^2*n1_j(t))/(k*[(1+ct-t^2)^2+(2t+ct^2)^2]*detM).

The complete numerator polynomials are preserved in calculations/ACTUAL_NEWTON_002.json. Their leading terms n0_j=t^6*(30,54,30,6)_j and n1_j=t^7*(30,54,30,6)_j imply

 (h0,h1,h2,h3)=(pi*a^2/k)*(1/6,3/10,1/6,1/30)+O(a/k).

Consequently THIS exact one-wall four-control Newton correction is macroscopic, despite H1=O(a^-2). Its polynomial speed at the forward pole is (2*pi*a^2/(3k))+O(a/k). There is no perturbative radius gain by a->infinity in this trial. This is NOT failure of arbitrary other controls, two-wall corrections, finite nonlinear matching, or CB.

Independent author A's two-wall P0/P1 trial instead has cancelling speed of order a/k, still not small. Author B's exact radial monopole Hessian has radius-independent curvature2. Those are author calculations and must retain their separate scope; they do not yield an all-direction lower cost.

First unpaid arrow: a source-specific real correction and its COMPLETE nonlinear remainder fitting a fixed protected geometry region. Rank, low residual and standard contraction syntax do not pay it. Continuing test: can additional real source-correlated controls improve the actual cost without losing one common compact family's strong derivative bounds?

Reproduction: scripts/low_jacobian001.py and scripts/actual_newton002.py; actual returns stored separately. No floating values, scan, external package or PDE truncation. Finite exact algebra outputs only.

