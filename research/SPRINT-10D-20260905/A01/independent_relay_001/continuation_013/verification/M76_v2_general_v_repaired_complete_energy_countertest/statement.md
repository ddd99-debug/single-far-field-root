# Exact countertest of the imaginary-translation energy bridge

Device A; bounded follow-up. Required preset Astra / ultra, inherited orchestration, backend not independently attested here. No native verifier, Device B, recursive team, Goal, Git, publishing, or installation. The frozen M74 packet was not modified.

## Assigned strict-hemisphere question

Fix k>0. For a nonzero distribution g on S^2 with supp(g) contained in {omega dot v>=a>0}, write

    W(x)=g(exp(i k x dot omega)),
    W_t(x)=W(x+i t v),
    H(t)=integral_Omega |W_t(x)|^2 dx.

In this general assertion v is a real vector with no unit normalization, and partial_v means v dot grad. The support hypothesis forces v!=0. Constants in the estimates may depend on this fixed v.

If W is zero on the whole boundary of a nonempty bounded smooth Omega, then the exact implications below hold:

    H'(0)=0,
    H''(0)=4 integral_Omega |partial_v W|^2 dx >0,
    H(t)<=C(1+k t)^{2m} exp(-2 k a t),   t>=0,

where m is a finite distributional order. The exponential estimate retains the exact a, not a weakened smaller cap parameter. Thus H must have a later maximum. Whether the whole zero-boundary hypothesis yields an additional contradiction remains unresolved here.

## Actual spherical-spectrum Helmholtz field defeating the scalar-energy shortcut

Let e_1,e_2,e_3 be the coordinate unit vectors, and take

    g=6 delta_{e_1}-8 delta_{e_2}+3 delta_{e_3},
    W(x)=6 exp(i k x_1)-8 exp(i k x_2)+3 exp(i k x_3),
    v=(1,2,3)/sqrt(14), beta=k/sqrt(14), gamma=191/192.

This is a finite complex measure with supp(g) in {omega dot v>=1/sqrt(14)}. Let z_0 be the unique solution in (1/5,1/4) of

    3(sin z-z cos z)/z^3 = gamma,

and set Omega=B_{z_0/(k sqrt(2))}(0), V=|Omega|. This gives a nonempty bounded analytic domain at the original fixed k.

For its actual energy H, with y=exp(-beta t),

    H(t)/V = 36 y^2 -(191/2)y^3 +(1597/16)y^4 -(191/4)y^5 +9 y^6,
    H(0)=(25/16)V,
    H'(0)=0,
    integral_Omega |partial_v W|^2 dx=(47/16)beta^2 V,
    H''(0)=(47/4)beta^2 V=4 integral_Omega |partial_v W|^2 dx>0.

Moreover

    H'(t)=(beta V/4)y^2(1-y)Q(y),
    Q(y)=216y^3-739y^2+858y-288.

The polynomial Q is strictly increasing, with exactly one zero y_* in (1/2,3/5). Therefore H strictly increases on 0<t<t_* and strictly decreases on t>t_*, where t_*=beta^{-1} log(1/y_*)>0. At t_* its second derivative is strictly negative, so log H is not convex there. Finally H(t) tends exponentially to zero.

This field satisfies all displayed scalar-energy properties, including the exact second-derivative energy identity. It is not a counterexample to the whole-boundary strict-hemisphere question. In particular at x=R(1,1,1)/sqrt(3) on the sphere, W(x)=exp(i k R/sqrt(3)) is nonzero. More strongly, this field has no bounded complete zero boundary anywhere, since translation in direction (1,1,1) changes it only by a nonzero phase factor.

## Strengthening: the test domain can have a multiple Dirichlet eigenvalue k^2

Let r_1 be the unique root of sin r-r cos r=0 in (pi,3pi/2), set R=r_1/k, delta=z_0/r_1, and define

    b=sqrt(1-delta^2/3),
    h=delta b/(2 sqrt(delta^2+b^2)),
    omega_1=(delta/sqrt(3),0,b),
    omega_2=(-delta/(2sqrt(3)),delta/2,b),
    omega_3=(-delta/(2sqrt(3)),-delta/2,b),
    v=(-sqrt(3)h/delta,-h/delta,2h/b), beta=k h.

Here 0<delta<1/12, all omega_j and v are unit vectors, and omega_j dot v=jh>0. Use the same coefficients (6,-8,3) on these directions, and Omega=B_R(0). Every pairwise direction distance is delta, so its actual ball Gram coefficient remains gamma=191/192. All formulas for H/V, H', H''(0), derivative energy, and the unique positive-time maximum above hold verbatim with this beta and V.

The three entire functions partial_{x_j}[sin(k|x|)/(k|x|)] are independent Dirichlet eigenfunctions on this ball at k^2. Thus that eigenvalue has multiplicity at least three. Nevertheless the test field has W(R e_3)=exp(i k b R) nonzero. Translation along e_3 changes it by a phase, so again it has no bounded complete zero boundary. This strengthens the intermediate countertest without asserting that its own restriction belongs to the Dirichlet eigenspace.

## Precise outcome

The implication

    Helmholtz + strict hemisphere spectrum + initial H identities + decay
    => no later maximum (or log-convexity)

is false, even for three atoms and a smooth ball. Any successful strict-case proof must use additional information from the whole zero boundary; the finite initial identities do not retain that information. The exact all-t identity

    H''(t)=4 integral_Omega |partial_v W_t|^2 dx
            -2 Re integral_{partial Omega} (v dot n) conjugate(W_t) partial_v W_t dS

exhibits the missing boundary term. Its value at t=0 does not control its later sign. The original fixed-plane obstacle problem and its physical entire-extension gap are unchanged by this follow-up.
