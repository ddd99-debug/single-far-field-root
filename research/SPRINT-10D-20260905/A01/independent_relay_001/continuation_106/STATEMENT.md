# Three complete fixed-plane tests for specified connected materials

Fix k>0 and d in S^2, and the original incident p_d(x)=exp(ik d dot x) with coefficient one. Choose O in SO(3) with Oe3=d and use only x=Oy/k for normalization. For each material, its total field is p_d plus its own outgoing scattered field, with zero Dirichlet trace on its entire material boundary. The far-field convention is s(r theta)=exp(ikr)f(theta)/(4pi r)+O(r^(-2)). All far fields below are the complete complex functions on S^2.

## A. Aligned radial web family

Fix finite b,H,h>0 and c in (0,1). For every delta>0 define in y coordinates

    R_1,delta(omega)=b+H exp(-((omega_3-c)/delta)^2),
    R_2,delta(omega)=b+h+H exp(-((omega_3-c)/delta)^2),
    D_j,delta={r omega:0<=r<R_j,delta(omega)}.

Let f_j,delta^phys be the actual far field of k^(-1)O D_j,delta for the fixed p_d. There exist delta_*>0 and epsilon_*>0, depending on these fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_L2(S^2) >= epsilon_*
    for every 0<delta<delta_*.

At every finite positive delta the two materials are distinct smooth ball-like SC materials and also CB materials: each whole material, whole boundary and whole exterior is connected. Their closures are strictly nested and their boundaries disjoint. All bulge and transition walls belong to the physical problem. No detached component or omitted cap is present. Positive Euclidean separation is asserted for each fixed delta, not uniformly in the limit delta->0.

The proof uses, for each beta in {b,b+h}, strong H^1 convergence of the actual total fields extended by zero into their own materials on one fixed enclosing ball. The limiting energy space is the H^1 closure of the increasing finite-material spaces. It retains the interior traces on the conical sheet attached to the beta-ball and the complete outgoing outer-sphere DtN with the original plane forcing. The limit objects are not admissible endpoint obstacles. The positive finite-width far-field gap follows from the nonzero difference of their complete limiting responses.

## B. Native solid torus comparison

In y coordinates, rho=sqrt(y_1^2+y_2^2), fix the complete solid tori

    D_R,1={(rho-R)^2+y_3^2<1},
    D_R,2={(rho-R)^2+y_3^2<4},  R>2.

There exists a finite R_*>2 such that for every finite R>=R_* the actual far fields of k^(-1)O D_R,1 and k^(-1)O D_R,2 for the same p_d are different. These are strictly nested disjoint-boundary CB materials; each is a solid torus with fundamental group Z and is not SC. The central hole is part of each connected physical exterior.

More precisely, let U_R,1 be the actual normalized total field for exp(i y_3), and let

    V_R(theta)=U_R,1((R+2cos theta),0,2sin theta).

This is its trace on the whole outer torus, pulled back to a meridian; exact rotational invariance makes it independent of azimuth. Let V_disk(theta) be the complete two-dimensional sound-soft unit-disk total field for exp(iv), evaluated at (u,v)=(2cos theta,2sin theta). There are finite K and R0 such that

    ||V_R-V_disk||_C(S^1) <= K R^(-1/2), R>=R0.

Writing L3(F)=(2pi)^(-1) integral_0^(2pi) F(theta)exp(-3i theta)dtheta and using the cylindrical Hankel function H_3^(1), one has

    |L3(V_disk)| >= delta0=2log(2)/(pi |H_3^(1)(1)|)>0,
    |L3(V_R)| >= delta0/2 for R>=R_*

after increasing R_* if necessary. The complete physical source area, normal and combined-field response are retained in this comparison; no finite-mode scattering approximation is made.

## C. Coincident outer-rim radial web family

Fix finite b,h>0, H>h and c in (0,1). For 0<delta<1 put e_delta(omega)=exp(-((omega_3-c)/delta)^2) and define the COMPLETE radial materials by

    R_1,delta=b+H e_delta,
    R_2,delta=b+h+(H-h+delta)e_delta,
    D_j,delta={r omega:0<=r<R_j,delta(omega)}.

For the same original coefficient-one plane and the physical materials k^(-1)O D_j,delta, there exist delta_*>0 and epsilon_*>0, depending on these fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_L2(S^2)>=epsilon_*
    for every 0<delta<min(1,delta_*).

Each finite member is analytic and ball-like, hence SC and CB, with connected whole material, whole boundary and whole exterior. The two materials are strictly nested, distinct and have a positive Euclidean wall separation for each fixed delta. All transition and bulge walls remain sound-soft. The gap need not remain positive in the limit.

The actual zero-extended fields converge strongly in H1 on a fixed enclosing ball and their complete far fields converge. Their energy-limit supports are the b and b+h balls with conical sheets ending at the SAME radius b+H. The proof retains all screen traces and derives the mismatch using the complete Dirichlet angular spectrum on a cone cap and the physical plane at infinity; no exposed screen tail beyond the smaller support is assumed. The screen limits are not proposed admissible endpoint materials.

## Scope

These are strict exclusions for the three named fixed-plane families. All physical dimensions in the conclusions are finite and positive. The thresholds are existential in proved constants; no numerical threshold, simultaneous-parameter uniformity, moderate-width or moderate-R conclusion is claimed. Part B does not assert an R-uniform positive far-field norm gap. None of these parts constructs a same-data pair, proves general CB/SC uniqueness, supplies a topology-compatible return inverse, or enlarges C105's auxiliary local branch. No old degree or acceptance is a premise.
