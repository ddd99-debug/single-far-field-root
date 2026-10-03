# Complete fixed-sphere multiplier background

Lead-authored standard preparation for the Gaussian-web proof. This supplies the actual all-order estimate instead of using a historical verdict or importing an unrelated old theorem. It is not a new C106 main claim and no computation program or certificate was used.

Fix L>0, k=1. The radial equation is

    f''+2 f'/r+[1-l(l+1)/r^2]f=0.

For integer l>=1, its regular and singular real solutions have the convergent Frobenius series

    j_l(r)=r^l/(2l+1)!! J_l(r),
    J_l(r)=sum_(n>=0) b_n r^(2n), b_0=1,
    b_n=-b_(n-1)/[2n(2l+2n+1)],

    y_l(r)=-(2l-1)!! r^(-l-1) Y_l(r),
    Y_l(r)=sum_(n>=0) a_n r^(2n), a_0=1,
    a_n=a_(n-1)/[2n(2l+1-2n)].

Substitution into the radial equation gives these recurrences. All denominators in the singular series are nonzero because 2l+1 is odd. Both series have infinite radius after their displayed powers are extracted, by the ratio test. The regular solution has parity (-1)^l and the singular one parity (-1)^(l+1); hence no regular addition is hidden in the chosen singular series. Their normalizations agree with j_0=sin(r)/r and y_0=-cos(r)/r and the recurrence f_(l+1)=(2l+1)f_l/r-f_(l-1), checked by substitution/leading terms. The recurrence also gives h_l=j_l+i y_l=(-i)^(l+1)e^(ir)/r times a finite polynomial in 1/r with constant term 1. Thus it is the outgoing solution and has the stated leading far-radius coefficient.

For every n>=1 and l>=1,

    2n |2l+1-2n| >= 2l.

Indeed for 1<=n<=l the concave quadratic n(2l+1-2n) has its minimum on this integer interval at an endpoint: the endpoint values are 2l-1 and l, both at least l. For n>=l+1 the expression n(2n-2l-1) is increasing and starts at l+1. The regular recurrence has a denominator at least 2l as well. Consequently |a_n|,|b_n| <= (2l)^(-n).

With q=L^2/(2l)<1 this gives the explicit full-series estimates

    |Y_l(L)-1|, |J_l(L)-1| <= q/(1-q),
    |L Y_l'(L)|, |L J_l'(L)| <= 2q/(1-q)^2.

For l sufficiently large, both J_l(L) and Y_l(L) are bounded away from zero and their logarithmic derivatives are O(1/l). Put

    eta_l=L^(2l+1)/[(2l+1)!!(2l-1)!!].

The exact ratio eta_(l+1)/eta_l=L^2/[(2l+3)(2l+1)] proves superalgebraic decay at this fixed L. In particular eta_l=O(l^(-N)) for every fixed N. From j_l/y_l=-eta_l J_l/Y_l we obtain

    |j_l(L)/y_l(L)| <= C eta_l,
    |L (j_l/y_l)'(L)| <= C(l+1) eta_l.

Since h_l=i y_l(1-i j_l/y_l), logarithmic differentiation gives

    h_l'(L)/h_l(L)=-(l+1)/L+O(1/l), l->infinity.

The constants depend on the single fixed L; this is not a geometry-uniform estimate when L varies without bound. The finitely many remaining degrees, including l=0, are treated exactly by their real Wronskian. Abel's identity and the leading terms above give

    j_l y_l'-j_l' y_l=1/r^2.

Therefore h_l has no positive real zero and

    Im(h_l'(L)/h_l(L))=1/[L^2 |h_l(L)|^2]>0.

Use coefficients in the orthonormal Y_lm basis on the unit sphere, with every m. The physical L^2 surface pairing at radius L includes L^2. The complete outgoing DtN T is the multiplier t_l=h_l'(L)/h_l(L), and the decaying exterior Laplace map T0 has multiplier -(l+1)/L. The derived growth shows T:H^(1/2)(Sigma)->H^(-1/2)(Sigma) bounded. The operator norm of the degree>N part of T-T0 is bounded by a fixed constant times

    sup_(l>N) |t_l+(l+1)/L|/[1+l(l+1)]^(1/2),

which tends to zero. Thus T-T0 is compact in precisely those trace spaces. No mode is removed from the physical problem; finite rank truncation is used only to prove compactness of this difference.

For g in H^(1/2)(Sigma), its outgoing continuation has full far-field coefficients

    f_lm=4pi(-i)^(l+1) g_lm/h_l(L).

Finite harmonic sums give the identity

    ||f||_L2(S2)^2=16pi^2 Im <Tg,g>.

Boundedness of T extends this map and identity to the complete trace space by density. The positive summands show that zero imaginary flux implies every g_lm=0. This controls all angular modes at once and excludes no interior eigenvalue. The total field must use the inhomogeneous condition (partial_r-T)U=(partial_r-T)p; only U-p receives the outgoing continuation.
