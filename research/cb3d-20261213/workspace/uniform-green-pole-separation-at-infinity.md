# A uniform algebraic separation of distant point-source responses even along retuned directions and frequencies

## Statement

Let \(A,B\) be any fixed distinct bounded original smooth sound-soft CB materials in three-space, at arbitrary locations and of any topology. Let \(E\) be the unbounded common fluid and choose any nonempty connected component \(Q\) of \(G_j\setminus\bar E\), where \(G_j\) is the own fluid of one of the two materials. Such a choice on at least one side exists. Fix a compact frequency interval \(I=[a,b]\subset(0,\infty)\). Use unit incident planes at each real direction \(d\) and frequency \(k\).

Let \(Z\) be the pairs \((k,d)\in I\times S^2\) for which the complete complex scattered far fields for that one plane agree. It is a finite set. At any frequency of a point of \(Z\), let \(n_Q(k)=\dim_{\mathbb C}\ker(-\Delta_{D,Q}-k^2)\). Set
\[
 s=\max_{(k,d)\in Z}\lfloor n_Q(k)/2\rfloor,
\]
taking \(s=0\) for \(Z=\varnothing\). For an auxiliary real pole \(y\) exterior to both bodies let \(C_j(k,y)\in L^2(S^2)\) denote the complete far field of the outgoing Dirichlet Green function with incident fundamental solution \(e^{ik|x-y|}/(4\pi|x-y|)\). Its free part cancels on subtraction. There are \(R_0,c>0\) such that for **every** \(R\ge R_0,\ k\in I,\ d\in S^2\),
\[
                 \|C_A(k,-Rd)-C_B(k,-Rd)\|_2\ge c\,R^{-1-s}.        \tag{1}
\]
The same lower bound, with its own constants, holds for the \(L^2\) norm of the full Green difference on any prescribed open ball compactly contained in \(E\). The direction and frequency may vary arbitrarily with \(R\). Choosing several available chambers gives the same conclusions with \(s\) computed by first minimizing \(n_Q(k)\) over the choices separately at every matched frequency.

Thus even a hypothetical exact original pair must fail finite-distance Green lifting at a controlled algebraic order along every route from infinity, including directions and frequencies optimized as the source recedes. The auxiliary point-source signals are not supplied by the original datum. This distinguishes a potential proof mechanism from the still open unconditional CB question.

## Proof

Write \(U_j(k,d)\) for each true total plane field. An exact matched column gives equality on \(E\) by Rellich and continuation. For each such incident field, its true value on the chosen side restricts to a Dirichlet eigenfunction on \(Q\). In detail \(\partial Q\) is contained in \(\partial G_j\cup\partial E\). In \(G_j\), a boundary point of \(E\) belongs to the other wall, and continuity from \(E\) gives zero there. On \(\partial G_j\) use the actual Dirichlet condition. \(Q\) is bounded. A smooth-up-to-own-wall solution there, continuous and zero on the entire boundary of \(Q\), belongs to \(H^1_0(Q)\). Apply compactly supported level truncations to its real and imaginary parts, then mollify inside \(Q\). The same argument applies to each of the smooth coefficient fields below once equality on \(E\) has been established. For distinct regular-open materials one material has an open portion outside the other's closure, on some side, which lies in \(G_j\setminus\bar E\). This establishes existence of a chamber with no common-fluid connectivity assumption.

The Dirichlet operator on a bounded open set has compact resolvent by zero extension and Rellich compactness. At any matched \(k\), \(k^2\) is one of its finitely many eigenvalues in the interval of interest. Distinct matched directions at fixed \(k\) give independent eigenfunctions: an identically zero linear combination on \(Q\) continues over the connected \(G_j\), while at infinity a finite sum of distinct plane waves cannot decay to zero unless all coefficients vanish. For example restrict to a generic ray and average the squared modulus. Hence \(Z\) is finite. Even one original matched plane gives two independent chamber modes by adjoining its real-space conjugate, with the opposite nonzero plane frequency and decaying scattered term.

For \(t=1/R\) normalize the Green wave by \(4\pi e^{-ik/t}/t\). On any fixed bounded \(x\)-set its normalized incident field is
\[
 H(t,k,d;x)=
 \frac{\exp\{ik(\sqrt{1+2t\,d\cdot x+t^2|x|^2}-1)/t\}}
      {\sqrt{1+2t\,d\cdot x+t^2|x|^2}} .                            \tag{2}
\]
The analytic root equals 1 at \(t=0\), the quotient in the exponent is removable and \(H(0,k,d;x)=e^{ikd\cdot x}\). In boundary smooth norms on either fixed wall this is jointly real analytic in a neighborhood of \(\{0\}\times I\times S^2\). Solve for the normalized outgoing corrections on the two fixed bodies, with boundary values \(-H\), by a uniquely invertible combined-layer equation near each real \(k\in I\). Holomorphic inversion near any such \(k\) and the compact wall kernel give real analytic dependence in the far-field Hilbert norm and in the norm on a fixed compact observation ball in \(E\). Coefficient fields are smooth up to each fixed own wall by the same direct problem and regularity. The normalized total fields on arbitrary fixed compact subsets of \(G_j\) are similarly analytic (the remote source is then outside that compact). The free contributions cancel when taking either difference. Let \(D(t,k,d)\) be the difference after normalization for the chosen observation norm. Its squared norm is a real analytic scalar function of these real parameters. At \(t=0\), \(D=0\) precisely on \(Z\), using Rellich for far fields, or analytic continuation from an open observation ball for the other norm.

Suppose there is a sequence \(t\downarrow0\) for which \(\|D(t,k,d)\|/t^s\to0\). A subsequence limits to \((0,k_0,d_0)\) with \((k_0,d_0)\in Z\). Apply real analytic curve selection to the bounded local semianalytic graph
\[
     t>0,\qquad t^{2s}v=\|D(t,k,d)\|^2,\qquad v\ge0,\quad k\in I
\]
in a real angular chart at \(d_0\), at its closure point \(t=v=0\). This gives a real analytic arc parametrized by \(u\) from that point with \(t(u)=c_0 u^l+O(u^{l+1})\), \(l\ge1,\ c_0>0\), and \(\|D\|=o(u^{ls})\) as \(u\downarrow0\). Thus each Hilbert-valued Taylor coefficient of \(D\) through order \(ls\) vanishes. This conclusion also covers an identically zero observation arc. If \(Z=\varnothing\), compactness and continuity already give the result with \(s=0\).

Denote the normalized total coefficients on each own fluid by \(T_{j,h}\), with coefficient index \(h\) and \(T_{j,0}=U_j(k_0,d_0)\). Through order \(ls\) the corresponding coefficients agree on \(E\). For the ball norm the vanishing is first on the prescribed ball. In the far-field case, on any fixed enclosing sphere and for each spherical harmonic the outgoing difference coefficient before Taylor expansion is a fixed analytic nonzero normalization times \(h_n^{(1)}(k(u)|x|)\) times its far-field coefficient. This is the exact radial outgoing expansion for the scattered difference. For sufficiently small \(u\) the pole is remote and its free field cancels. Every Taylor coefficient through \(ls\) of each of these angular projections vanishes on all larger fixed radii; hence the total differences vanish to that order on the exterior open region. In both observation cases the coefficient difference at order \(h\) satisfies \((\Delta+k_0^2)w_h=-\sum_{j=1}^h [u^j]k(u)^2\,w_{h-j}\). Induction and unique continuation give \(w_h=0\) throughout \(E\). Consequently \(T_{j,h}\) on the chosen side vanishes on \(\partial Q\) for these orders.

Frequency cannot vary at any order through \(ls\). If \(b_0u^h,\ b_0\ne0\), is the first term of \(k(u)-k_0\) with \(h\le ls\), the normalized equation on \(Q\) gives
\[
  (\Delta+k_0^2)T_{j,h}=-2k_0 b_0 T_{j,0},\qquad T_{j,h}\in H^1_0(Q).
\]
Testing with the nonzero Dirichlet eigenfunction \(T_{j,0}\) contradicts self-adjointness. Thus all orders under consideration can be computed at fixed \(k_0\). In particular every \(T_{j,h}\), \(0\le h\le ls\), gives a genuine Dirichlet eigenfunction or zero in \(Q\). The own-fluid scattered correction to each incident Taylor coefficient is now an ordinary outgoing solution at \(k_0\); it is \(O(|x|^{-1})\) at real infinity. This follows also by taking the Taylor coefficients in the direct solution at fixed \(k_0\).

We show that among the incident coefficients of (2) up to this order there are \(s+1\) independent fields \(e^{ik_0d_0\cdot x}P_n(x)\), \(0\le n\le s\), where the nonzero polynomials have strictly increasing degrees. Let \(j=\operatorname{ord}_u(d(u)-d_0)\), with \(j=\infty\) if the direction is constant. If finite write \(d(u)=d_0+v_0 u^j+\cdots\) with real nonzero \(v_0\perp d_0\). After factoring out the fixed plane, the logarithm of (2) has the terms \(ik_0(d(u)-d_0)\cdot x\), the curvature term \(ik_0t(|x|^2-(d(u)\cdot x)^2)/2\), higher phase terms of order \(t^h\) with polynomial degree \(h+1\) for \(h\ge2\), and denominator logarithm terms of order \(t^h\) with degree \(h\) for \(h\ge1\). These are convergent local series for every bounded \(x\).

If \(2j<l\), each increase of one in spatial polynomial degree costs at least \(j\) in \(u\)-order. Only the first linear term \(ik_0(v_0\cdot x)u^j\) attains that cost. Indeed the quadratic term costs \(l>2j\), and the higher phase and denominator terms have still larger cost per degree. At order \(nj\) the top degree is precisely \(n\) from the \(n\)-th power of that first term, divided by \(n!\). All those orders are \(\le ls\).

If \(2j\ge l\) including constant direction, each degree costs at least \(l/2\). At order \(nl\), the maximum degree \(2n\) is obtained from the leading quadratic
\[
              ik_0c_0\big(|x|^2-(d_0\cdot x)^2\big)u^l/2 .
\]
The only other term able to tie this cost is the leading linear drift when \(2j=l\). It cannot cancel the entire homogeneous degree \(2n\): restrict \(x\) to a nonzero real direction perpendicular to both \(d_0\) and \(v_0\) in that case. The surviving top term is exactly the \(n\)-th power of the displayed nonzero quadratic coefficient divided by \(n!\). There is room for this direction in three-space. Thus in both regimes the asserted \(s+1\) distinct degrees occur.

Take on \(Q\) the \(s+1\) corresponding total coefficient fields and all their real-space conjugates. Each is a Dirichlet eigenfunction for the same \(k_0^2\). Any complex linear relation continues from \(Q\) through the entire connected own fluid. Each scattered term and its conjugate decay, so outside a ball
\[
             e^{ik_0d_0\cdot x}P(x)+e^{-ik_0d_0\cdot x}P'(x)
                                  =O(|x|^{-1}).
\]
Both polynomials must vanish: on generic real rays the two opposite frequencies are distinct; successively divide by the highest radial power and take the Cesàro mean square, using the decay to kill its leading coefficients. Varying the real ray and descending in degree kills the two polynomials identically. Distinct degrees within each signed family then kill every scalar in the relation. This produces \(2(s+1)>n_Q(k_0)\) independent chamber modes, impossible. Thus \(\|D\|\ge c' t^s\) uniformly near zero, and undoing the normalization proves (1). In the chamber-minimized version choose at the limiting matched \(k_0\) a chamber attaining the smallest multiplicity. Existence of a minimum uses positive integer multiplicities.

The archived comparison at Git blob 788fc35db838ad16a5 treats bounded transverse offsets and the angular jets needed in the attempted Green lift. The direction here can drift transversely by a distance growing with \(R\), at arbitrary rate, while \(k\) can be independently retuned. The eigenfunction test at the first frequency variation and the polynomial-degree argument on the selected real arc give the uniform finite exponent in (1).
