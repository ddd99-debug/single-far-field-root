# Final author scope and exact radial supplement

AUTHOR_RESEARCH. This additive note preserves MIRROR_WALL_RECONSTRUCTION.md exactly as the lead read it. It makes two explicit changes for the final AUTHOR candidate: the parameter interval is v in [1/20,3/20], and the mirror proof can replace its old finite radial-certificate premise by the elementary polynomial proof below. The fixed-v=.1 case remains included. The old-local continuum still has its own original certificate dependencies, unaffected by this note.

## Final restricted statement

For the exact seed a,b, source q_z and original coefficient-one plane defined in MIRROR_WALL_RECONSTRUCTION.md, there exists delta_*>0, uniform for

    u in [2/25,9/100], v in [1/20,3/20], chi in R/(2pi Z),

such that NO pair of smooth axisymmetric reflection-symmetric nested radial graphs with

    ||rho_A||_(C2(S2))+||rho_B||_(C2(S2))+|z|<delta_*

is an actual complete zero-control state for ANY 0<t<=1. Both controls vanish exactly, the material barycenter is exactly zero, z is a small independent real source center, and the outgoing field and both entire walls retain all angular degrees. No numerical value for delta_* is certified. This is a restricted physical exclusion, not a proof of the original CB/SC alternatives or an unrestricted attained crossing.

Sections 3--6 of the preserved reconstruction prove the statement with V=3/20. In particular the actual density, source, area and normal estimates (R5)--(R8) are uniform for this compact interval; the inverse used there is solely the physical forward Dirichlet inverse near a sphere. The phase determinant yields

    beta^2=(2/25)^2/[1+(9/100)^2+(3/20)^2]=32/5153.

Thus (R11), together with the proved spectral/forward/geometry neighborhoods, gives a positive admissible delta_*. No part of the old fixed-v SECTION or real-wall inverse is extended.

## Exact all-degree radial enumeration without interval data

This is a replacement proof of a KNOWN seed-spectrum fact, not a new seed or new spectral discovery. The elementary route and reduced polynomials were suggested in the lead's user message. Author C then independently implemented the recurrence, exact division and reduction in exact_checks.mjs, without reading the lead's code or root's code. After that successful run, the newly staged root proof, Fraction script and literal output were read for comparison only. Root's stronger T>49/10 and Bernstein sign argument are not needed here.

First 3<pi<22/7 can be obtained directly from the integral pi/4=integral_0^1 1/(1+x^2) dx. The eight-term alternating polynomial is a strict lower bound, since its omitted term is x^16/(1+x^2)>0 for x>0. Its integral is

    sum_(j=0)^7 (-1)^j/(2j+1)=33976/45045
       =3/4+769/180180 >3/4.

For the upper bound, exact polynomial division gives

    x^4(1-x)^4/(1+x^2)
      =4-4x^2+5x^4-4x^5+x^6-4/(1+x^2).

Its integral is 22/7-pi>0. These are exact identities and strict real integral inequalities.

Write P=ab=T=(-15+sqrt(160pi^2-375))/4. From pi>3 we have T>0. From pi^2<(22/7)^2<10 we have sqrt(160pi^2-375)<35 and hence T<5. Also

    b=pi+sqrt(pi^2+T)<22/7+27/7=7,

because pi^2+T<(22/7)^2+5=(27/7)^2. The last bound uses the sharper rational pi upper bound, not the insufficient estimate pi^2+T<15 alone.

Define integer polynomials C_l,D_l by

    C0=C1=1, D0=0, D1=-x,
    C_(l+1)=(2l+1)C_l-x^2 C_(l-1),
    D_(l+1)=(2l+1)D_l-x^2 D_(l-1).

Then direct induction in the spherical radial recurrence gives

    j_l(x)=[C_l(x)sin x+D_l(x)cos x]/x^(l+1),
    y_l(x)=[-C_l(x)cos x+D_l(x)sin x]/x^(l+1).

Since b-a=2pi, their complete Dirichlet determinant is

    (ab)^(l+1)phi_l(b)=C_l(b)D_l(a)-D_l(b)C_l(a).

Its polynomial numerator is antisymmetric, so it is divisible by b-a; the quotient Q_l is symmetric. Write h=a^2+b^2. The explicit recurrences through l=6 and the unreduced Q_l(P,h) are fully recorded in exact_checks.json. For hand checking, symmetry reduction uses a^(2m)+b^(2m)=h[a^(2m-2)+b^(2m-2)]-P^2[a^(2m-4)+b^(2m-4)], with initial terms 2,h. The seed relation is

    h=2P+4pi^2=(2P^2+25P+75)/5.

It yields exactly

    Q1=1,
    Q2=9+3P,
    Q3=0,
    Q4=-4725-3150P-600P^2-32P^3,
    Q5=-382725-255150P-48195P^2-2457P^3-(9/5)P^4,
    Q6=-39293100-23856525P-3206385P^2
                       +163863P^3+(189126/5)P^4+(5901/5)P^5.

For 0<P<5 the positive part of Q6 is strictly bounded by

    [163863*5+(189126/5)*25+(5901/5)*125]P^2
      =1912470P^2 <3206385P^2.

Hence Q6<0, as are Q4,Q5; Q1,Q2 are positive. Since (b-a)/(ab)^(l+1)>0, these signs exclude precisely degrees 1,2,4,5,6. Degree zero is the exact sine zero, degree three is Q3=0, and the radial Wronskian excludes an identically zero radial function. For EVERY l>=7 the positive energy identity in reconstruction section 2 excludes a two-wall eigenfunction because l(l+1)>=56>b^2. No angular tail is untested.

ODE uniqueness makes the radial space one-dimensional in each resonant degree. Thus the full 3D eigenspace at 1 has dimension 1+7=8. After imposing axial invariance its even and odd spaces each have real dimension one, exactly as required by (R1). This completes the mirror theorem's seed-spectrum dependency without old interval/certificate arithmetic.

## Prior finite-group statements, read only for scope comparison

At the lead's direction, author C read the literal statements:

* results/c018_topology/T002/authors/B/STATEMENT.md: finite cyclic-sector exclusion for a true plane with direction NOT parallel to the common rotation axis, under floor(N/2)>k R_L. Its statement expressly leaves axial incidence uncovered. The present axis is parallel to the plane direction, so that statement cannot supply the present exclusion.
* inputs/continuation_077/phase071/SUBMITTED_STATEMENT.md: a C3 character exclusion from specified exposed circular contact jets, then a global access condition, with a separate specified common-aperture geometry. The current strictly separated pair has no such contact collar, and our shell-parity argument is different in both domain and incident interpolation.

These are STATEMENT-ONLY exposure. Their proofs are not imported, no old verdict is inherited, and no worldwide novelty claim is made. The old high-multiplicity C088 seed warning and full C095 forward proofs were already read directly.

## Actual execution and failures

The attempted command `python results/c018_topology/T008/authors/C/exact_checks.py` returned exit 1 with empty output. A subsequent command inventory showed only WindowsApps python/python3 stubs and no py launcher. No installation or search outside the workspace followed. The Python source is retained as an unexecuted attempt.

The replacement command `node results/c018_topology/T008/authors/C/exact_checks.mjs` returned exit 0. Its literal JSON output is saved in exact_checks.json and the complete tool return in EXACT_RUN_RECEIPT.json. All rational identities, the signs' sufficient coefficient bound and both phase-margin fractions passed. This was one small fixed six-degree algebra computation; it was not a floating solve, spectral scan, old certificate replay, model test, or verification-service submission.

The original reconstruction's references to exact_checks.py as a successful recorder are superseded by this execution record: exact_checks.mjs is the executable that actually succeeded. No other original proof bytes were changed.

## Remaining boundary

The original objective's first open arrow is establishing a uniform complete tail/core and legal-geometry budget on an attained unrestricted zero-control set beyond the old section. The new mirror exclusion supplies a definite failure of one concrete symmetric competitor, not the impossibility of that unrestricted passage. The general source-specific outer-enclosure estimate in PHYSICAL_ESCAPE_TEST.md remains independently scoped to its explicit inner forward budgets.

Lead alone may freeze a carrying packet or schedule reviews. This author stops at the requested bounded mechanism boundary with no new discovery variants and no pending requests.
