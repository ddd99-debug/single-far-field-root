# A002 — two-wall real correction pays macroscopic size

This complements lead M's inner-sphere P0--P3 diagnostic. It is an exact first-order calculation for the SAME original-p J037 object, not a nonlinear construction or an exclusion of other controls.

Use A=kF/(4pi), dimensionless wall displacement f=k h. Let a=n pi, b=a+pi, t(x)=x/(x+i), Q(x)=x^2+3ix-3. Inner speed is u P0+v P1; outer speed is U P0+V P1, with all four coefficients real. Put

    s(x)=-t(x)(1+2x^2/Q(x)).

The complete physical shape derivative gives

    delta H0=-u+t(a)v+U-t(b)V,
    delta H1=3t(a)^2 u+s(a)v-3t(b)^2 U-s(b)V.

All m!=0 vanish by the actual rotational invariance, not a projected incident wave. The original uncorrected residual is h0=0, h1=3(b-a)/((a+i)(b+i)).

Solving the TWO real equations delta H0=0 exactly yields

    V=r v, U=u+c v,
    r=a(b^2+1)/(b(a^2+1)), c=a(b-a)/(a^2+1).

Then delta H1=C u+D v where

    C/h1=-i(t(a)+t(b))=:C0,
    D/h1=E,
    E=a(2ib-1)/((a-i)(b+i))
      +a(b+i)[6(ab-1)+8i(a+b)]/((a-i)Q(a)Q(b)).

To check the second identity without a forward truncation, use
t(a)-r t(b)=-c and
a/Q(a)-r b/Q(b)=c[4(a+b)+3i(1-ab)]/(Q(a)Q(b)),
together with s(x)=-3t(x)+6ix/Q(x).

Thus cancelling the exact first-order residual requires the REAL equation

    C0 u+E v=-1.

For fixed h=b-a=pi as a tends through n pi to infinity, direct rational expansion gives

    C0=-2i-2/a+O(a^-2),
    E=2i+5/a+O(a^-2),
    det [[Re C0,Re E],[Im C0,Im E]]=6/a+O(a^-2).

Consequently the exact linear solution, when the determinant is nonzero, obeys

    u=-a/3+O(1), v=-a/3+O(1),
    U=-a/3+O(1), V=-a/3+O(1).

These statements are asymptotic rational identities, not numerical root findings. Since the determinant is asymptotically positive, it is nonzero for every sufficiently large n; no explicit threshold n is asserted. Both walls retain their complete actual forward solutions throughout the definition of the derivative.

For this control family, the residual is O(a^-2) while the cancelling direction has size Omega(a). Hence its smallest inverse scale in the troublesome output direction is Omega(a^3). It cannot provide a perturbative correction tending to zero by taking large n. The physical displacement is order a/k; n tending to infinity also sends the base support radius b/k to infinity, violating any single compact protected family with fixed support. A fixed finite n is permitted, but it needs its own actual nonlinear estimate.

This does NOT prove that nonlinear low-output matching is impossible, that P2/higher controls cannot help, or that no protected family works. It identifies the unpaid first arrow of the proposed small-residual argument. The tiny asymptotic calculation is not a paid inverse theorem, and the macroscopic linear solution is not used as a valid nonlinear state.
