# Explicit full-source defect on the exact symmetric family

2026-10-21, original R016 activation. COORDINATOR AUTHOR_RESEARCH; this supporting corollary has not had an independent review. It sharpens MAIN003's particular-family obstruction, not a general N2 theorem, a physical-response lower bound, or a new inverse theorem. It is not a reason to continue optimization in this excluded family.

Use exactly C002's outer wall R_t(theta)=b-t cos(4 theta), 0<=t<=1.61, and its exact inner radius A(t). Normalize the original k,d by scaling/rotation as in C002, so p=exp(ix). Let Pi_2 be MAIN003's orthogonal rotation-character-2 projector, K the COMPLETE real annular kernel, and N its complete complexified outer-normal space. The new MAIN003 author proof gives Pi_2 N=0 even at every retained NN-even crossing. No complete-rank-two assumption is used below.

The actual original source satisfies Vq=p on the complete outer wall, with Phi=i H0^(1)/4. This single-layer identity remains true at every interior resonance; its inverse is neither asserted nor needed. Symmetry gives V Pi_2 q=Pi_2 p. Write g=Pi_2 p=(cos x-cos y)/2 restricted to the wall.

At theta_*=pi/8 the outer radius is exactly b, independently of t. The inherited b,pi brackets and elementary half-angle identities give

    0<b cos(pi/8)-2pi<.2,
    0<pi-b sin(pi/8)<.47,
    g(theta_*)>[1-.2^2/2+1-.47^2/2]/2=.934775.

The exact entire real gradient of g has norm at most one. On the whole family, |gamma'|<10.77 and R>5.4. Consequently on the fixed parameter arc |theta-pi/8|<=.01,

    g>.934775-.1077>.8,
    ||g||_L2(ds)^2>.8^2*.02*5.4=.06912>.26^2.       (1)

This is the restriction of the ORIGINAL incident field; no auxiliary scattering problem is solved.

The chord estimate |gamma(theta)-gamma(s)|>3.44 delta, with delta the shorter angular separation, and sqrt(length)<8.23 hold on this whole interval. Using exactly the special-function premises and small-z estimates stated in coordinator010, the full single-layer kernel obeys

    |Phi(x,y)|<=.325+.1625 max(0,-log|x-y|),
    integral max(0,-log|x-y|)^2 ds_y<4*10.77/3.44<3.54^2.

Therefore every row has L2 norm strictly below .325*8.23+.1625*3.54=3.25. Symmetry of the kernel gives the same column estimate. Cauchy--Schwarz and the Schur test yield

    ||V||_(L2(ds)->L2(ds))<3.25*8.23<27.            (2)

Combining V Pi_2 q=g with (1)--(2), and retaining all normal modes, gives the explicit source estimate

    inf_(n in N) ||q-n||_L2(ds)
       >=||Pi_2 q||_L2(ds)>.26/27>.009.             (3)

For the original fixed k, the rightmost bound is .009 sqrt(k), with the physical arclength and normal source scaling included. A normalized L2 pullback may be used only with its stated Jacobian.

All scalar comparisons are checked by exact rational arithmetic in the companion script. The script does not independently prove the MAIN003 missing-character result, the layer representation, or the cited Hankel amplitude facts. Those carrying scopes remain explicit. The strict row estimate is 3.25 because the strict geometric inequalities enter its factors; no rounded value is used to claim a smaller coefficient.

The estimate does NOT imply a numerical lower bound for ||F_D-F_Omega||: the surface-response map has no lower bound on arbitrary source directions. It also does not apply unchanged to asymmetric eta=.05 walls, whose layer operator and conormal space need not commute with Pi_2. A pointwise zero of q is compatible with the nonzero complete projection (3). This is a paid source-defect floor on the excluded family only; full asymmetric geometry, all-source matching, U/B and general branches remain open.
