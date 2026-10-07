# All-azimuthal homogeneous first-variation kernel and QTAIL invariance

AUTHOR CANDIDATE. This is not a fresh verifier verdict. The exact finite lemmas are proved through the supplied complete code, integer reports and interval interpretation; the proof extends them to unsampled degrees and all azimuthal orders. Those finite lemmas are part of the full candidate review scope, not external hypotheses. Failure of the selected actual QTAIL is the sole unproved condition of the final corollary, not a theorem asserted by this package.

Use k=1 after dimensionless scaling, a<b the first two positive j1 zeros, A_r=j1'(r), rho=sqrt(1-t^2), chi=rho exp(i phi), U0=j1(r)chi, h_l=j_l+i y_l and R_l^(m)=rho^m P_l^(m), with no Condon sign. A trace coefficient sequence is rapid if its absolute values, multiplied by every polynomial in l, are summable. The physical fixed k,d and original full obstacle class are not changed by these auxiliary definitions.

The finite conditions F0--F2 of PROOF Section1 are: exact root isolation and d0,...,d131 nonzero; the five complete principal heads m=0,...,4 with inverse coefficient l1 norm at most10^6; and all m5 four-term row norms for n=7,...,129 below151/250. The final accompanying certificate gives the stronger head bound13. None of its finite values alone is an infinite theorem.

**1. All paired homogeneous operators.** For EVERY integer m>=0, the only pair of outgoing fields

    z_(m+2)=sum_(l>=m+2)e_l h_l R_l^(m+2),
    z_(-m)=sum_(l>=m)c_l h_l R_l^(m)

with rapid inner traces and z_(m+2)=conjugate(z_(-m)) at BOTH a and b is the zero pair. The proof covers all m>=5 by a common Neumann bound and all m<=4 by finite-head/infinite-tail joining. It does not assert new surjectivity for arbitrary forcing.

**2. Complete smooth homogeneous first-variation kernel.** Let G solve Helmholtz for r>a, smoothly up to r=a, be outgoing, and satisfy G=-A_r chi H_r at r=a,b with real C-infinity heights H_r. Then

    G=i eta h1(r)chi for one real constant eta.

Every such eta is allowed by the first-order wall equations, including at the poles. This classification treats arbitrary complex outgoing multipole coefficients and all Fourier orders. No uniform smoothness bound in the azimuthal index is added.

**3. Exact high-source invariance.** Let F_*=u+v exp(2i phi) be the selected forced 0,2 field with incident part exp(irt), rapid traces and v=conjugate(u) at both walls. Let g_r=2 Im(u v_r+v u_r)/(A_r rho) be its scalar second-wall source, interpreted smoothly at the poles. Adding the full homogeneous freedom to F_* changes that source exactly to

    g_(eta,r)=g_r-2 eta^2 y1(r)rho, r=a,b.

The source coefficients of every degree l>=2 and hence the outgoing scalar coefficients r_l+i s_l are unchanged. The entire literal condition

    for every N>=0, sum_(l>=2)(1+l)^N |s_l h_l(a)|<infinity

is unchanged. The l=1 compatibility is preserved and its finite real outgoing coefficient changes by -2eta^2. No discarded-head argument is used.

**4. Conditional all-first-derivative branch obstruction.** Suppose the selected F_* violates that literal QTAIL. There is no branch with incidence I_epsilon=(1-epsilon)U0+epsilon exp(irt), through the two initial seed spheres and with total-field initial value U_(epsilon=0)=U0, having both real smooth zero walls and the following differentiability: the wall graphs are C2 in epsilon with values in C-infinity(S2); after radial pullback of their inner exterior, C-infinity in space and C2 in epsilon, equal to the identity outside a fixed large sphere, the Helmholtz total fields are C2 in epsilon in C-infinity on compact subsets up to the boundary. Their scattered fields are outgoing for each epsilon. The proof derives the whole outgoing property of the first and second derivatives, rather than differentiating a pointwise Sommerfeld limit. The field need not extend inside the inner moving wall.

This conditional statement includes every first derivative satisfying these hypotheses. It excludes no different incidence path, different seed, merely pointwise parameter differentiability or unexamined nonsmooth family. It neither settles the original fixed-plane far-field injectivity problem nor constructs a same-data obstacle pair. QTAIL4 and the separate fixed-I3 route are outside scope.
