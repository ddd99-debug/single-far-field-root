# Exact small-component forces under the original plane illumination

Independent bounded author proof and review of the proposed mechanism. No native-verifier outcome is a premise.

The full carrying small-ball source read for this task is c011 verification/M66_universal_satellite_backflow_v1/proof.md. Its five complete lemmas and final scope were read, not just its statement or a verdict. The new force calculation, compact-center uniformity, physical constructions and distinctions are proved below. A byte-exact copy of that complete proof is retained as DEPENDENCY_M66_PROOF.md.

## 1. Exact hypotheses and results

Fix the ORIGINAL real k>0, real unit d, and coefficient-one incident p(x)=exp(ikd dot x). Let D be any nonempty bounded one-sided C-infinity open sound-soft obstacle whose individual exterior G is connected. No connectedness of D itself is assumed. Let U=p+u^s be its exact outgoing physical total field, and write

    u^s(r theta)=exp(ikr)f(theta)/r+O(r^-2).

For a compact set C contained in G and a sufficiently small radius epsilon>0, set

    D_(epsilon,c)=D union B_epsilon(c),       c in C,

and let U_(epsilon,c) be its exact physical field for the SAME p,k. Write nu for the normal from the added ball into its exterior. Define its mechanical component force by

    F_epsilon(c)=-integral_(boundary B_epsilon(c)) T(U_(epsilon,c))nu,
    T(V)=Re(grad V tensor grad conjugate(V))
                  -(1/2)(|grad V|^2-k^2|V|^2)I.             (1.1)

The force is the whole vector in (1.1). It is not the force summed over every obstacle component.

The following statements hold.

1. Uniformly for c in every such fixed compact C,

    F_epsilon(c)
       =-4pi epsilon Re(conjugate(U(c))grad U(c))+O(epsilon^2)
       =-2pi epsilon grad |U(c)|^2+O(epsilon^2).             (1.2)

The exact force is continuous in c. Constants can depend on D,k,C; no estimate as C approaches the original boundary or infinity is asserted.

2. For EVERY nonempty background D, there is a fixed compact radial center interval C outside a large ball, chosen BEFORE epsilon, with two fixed endpoint centers c_+,c_- such that, for every sufficiently small epsilon>0,

    F_epsilon(c_+) dot d<0,
    F_epsilon(c_-) dot d>0.

There is also c_epsilon in that same interval with

    F_epsilon(c_epsilon) dot d=0.                           (1.3)

At all these centers the original U is bounded away from zero. The new full far field differs from the background far field, uniformly by upper and lower positive constants times epsilon in L^2.

Statement (1.3) concerns only the longitudinal component. No assertion that the full vector vanishes for a general background is made.

3. For every prescribed k,d, one can choose the background D to be a sufficiently small centered ball. The interval C can then be chosen on the rear axis -R_+ d. Rotational symmetry makes EVERY exact F_epsilon(c) on this interval parallel to d. Thus for every sufficiently small fixed epsilon there is a center c_epsilon for which

    F_epsilon(c_epsilon)=0                                  (1.4)

as a whole vector, with the same admissible geometry and strictly changed full complex far field. The same family contains strictly negative and strictly positive longitudinal forces.

For every added sphere its torque about its own center is exactly zero. At the whole-vector zero-force configurations in item 3 its torque about every origin is exactly zero. This follows pointwise from the true whole Dirichlet boundary, as proved at the end of Section 7.

This is an actual original-plane physical force countertest, not an equal-data construction. It does not assert a zero total force on the two-component obstacle or solve the original inverse-obstacle question.

## 2. What is imported from the complete small-ball construction

Let G_D(x,y)=Phi_k(x,y)+H_D(x,y), with

    Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|),

be the outgoing Dirichlet Green function of the original background. The full M66 proof constructs H_D by a fixed combined-layer inverse on the original boundary. It proves that H_D and its prescribed finite derivatives are jointly bounded on every compact source/observation set away from that boundary. The same holds for its far field G_D^infinity(theta,y), and that far field is nonzero as a function of theta for every y in G.

The exact small-ball field has the representation

    U_(epsilon,c)(x)
       =U(x)-epsilon integral_(S^2)
          G_D(x,c+epsilon eta)mu_(epsilon,c)(eta)d eta.       (2.1)

Its exact zero-trace equation on the added sphere is

    [S_(k epsilon)+epsilon R_(epsilon,c)]mu_(epsilon,c)
          =U(c+epsilon omega),                             (2.2)

where

    S_t mu(omega)=integral_(S^2)
       exp(it|omega-eta|)mu(eta)/(4pi|omega-eta|)d eta,
    R_(epsilon,c)mu(omega)=integral_(S^2)
       H_D(c+epsilon omega,c+epsilon eta)mu(eta)d eta.

On degree-l harmonics S_0 has eigenvalue 1/(2l+1), so it is an isomorphism H^s to H^(s+1). The complete kernel proof in M66 gives

    S_t=S_0+it M+O_(H^s to H^(s+1))(t^2),
    M mu=(1/(4pi))integral_(S^2)mu.

Inverting (2.2) by the norm-convergent Neumann series gives the actual density, not a truncated approximate solution. At a fixed center set

    U_0=U(c),      g=grad U(c),      beta=ik+4pi H_D(c,c).

For any fixed scaled compact annulus outside the unit ball, the resulting expansion is

    U_(epsilon,c)(c+epsilon y)
       =U_0 a(r)+epsilon[h(r)g dot omega-beta U_0 a(r)]
                    +R_(epsilon,c)(y),                     (2.3)
    r=|y|,       omega=y/r,
    a(r)=1-1/r,      h(r)=r-r^-2,
    ||R_(epsilon,c)||_(C^1)<=C epsilon^2.

The symbol R for the remainder in (2.3) is distinct from the regular-part operator in (2.2); neither is used without its displayed meaning.

Here is why the needed CENTER uniformity follows from the actual construction, rather than from a pointwise O statement. Choose a compact thickening C' of C inside G. For small epsilon all points c+epsilon omega lie in C'. The fixed original combined-layer inverse does not depend on c. Every finite derivative of H_D on C' times C' and of U on C' is bounded. The same estimates used in (2.2), with these suprema, give

    S_(k epsilon)+epsilon R_(epsilon,c)
         =S_0+epsilon beta(c) M+O(epsilon^2)

uniformly in c in the stated operator norm. Consequently the perturbation of the identity after applying S_0^-1 is at most C epsilon for every center. Choose epsilon once so it is less than 1/2. The Neumann inverses are then uniformly bounded. The density and field Taylor remainders are uniform too, including the C^1 scaled remainder in (2.3). No center-dependent diagonal sequence is being passed off as a uniform estimate.

All maps in (2.2) depend continuously, indeed smoothly, on c in a neighborhood of C. The resolvent identity proves continuous dependence of the inverse and the exact density. Formula (2.1), evaluated on a fixed scaled sphere |y|=2, then proves continuous dependence of the exact field and physical first derivatives on c. This will give continuity of the exact force.

The representation is physical: it solves Helmholtz outside D and the added ball, is zero on the old boundary by the Green function and on the new boundary by (2.2), and differs from the original p only by outgoing fields. The added ball is separated from D. The new exterior is connected: any path in G crossing a small ball can be rerouted on a slightly larger concentric sphere still contained in G. This sphere is connected. Hence the standard exterior Dirichlet uniqueness identifies (2.1) with the actual physical total field.

## 3. The pressure coefficient and its sign, including every leading term

Fix a scaled radius r=2; the calculation also works at any fixed r>1. For small epsilon the annulus epsilon<|x-c|<2epsilon is outside the obstacles. Since div T=0 for a Helmholtz solution there, the divergence theorem gives

    integral_(boundary B_epsilon(c))T nu
       =integral_(|x-c|=epsilon r) T omega.                 (3.1)

Both displayed normals point radially away from the ball center. The mechanical force is MINUS either of these fluxes.

The physical gradient is epsilon^-1 times the y gradient. Differentiating the genuine C^1 expansion (2.3) gives

    grad_x U_(epsilon,c)=v+b+b_0+O(epsilon),
    v=U_0 omega/(epsilon r^2),
    b=h'(r)(g dot omega)omega+(h(r)/r)P_omega g,
    b_0=-beta U_0 omega/r^2,
    P_omega=I-omega tensor omega.                          (3.2)

The O(epsilon) remainder is uniform on the entire scaled sphere and over C. Also the field itself is uniformly bounded there.

For vectors v=A omega and b, the traction of the gradient cross term in T is

    Re(v tensor conjugate(b)+b tensor conjugate(v))omega
             -Re(v dot conjugate(b))omega
       =Re(conjugate(A)b).                                 (3.3)

The first and last radial terms cancel exactly. This formula fixes the stress sign without importing a mechanical-pressure convention.

The pure v term gives (|A|^2/2)omega and integrates to zero on the sphere. The cross term with b_0 is also a constant times omega and integrates to zero, for every complex beta. Thus the first radial correction in (2.3) does NOT contribute to the order-epsilon force.

It remains to integrate (3.3) with A=U_0/(epsilon r^2) and b as in (3.2). The elementary sphere averages are

    integral omega tensor omega=(4pi/3)I,
    integral P_omega=(8pi/3)I.

Since h'=1+2r^-3 and h/r=1-r^-3,

    h'+2h/r=3,
    integral_(S^2)b=(4pi/3)(h'+2h/r)g=4pi g.

Multiplying the traction by the physical area epsilon^2 r^2 yields

    integral_(|x-c|=epsilon r) T omega
       =4pi epsilon Re(conjugate(U_0)g)+O(epsilon^2).        (3.4)

Here all omitted terms have the claimed integral order. Products among the bounded vectors b,b_0 are O(1) in the physical stress. The O(epsilon) gradient remainder times v=O(epsilon^-1) is also O(1). The mass term k^2|U_(epsilon,c)|^2 I/2 is O(1), and all those terms acquire the area factor O(epsilon^2). The constants are uniform over C. No boundary expansion with curvature of order epsilon^-1 was needed, because the flux was computed on |y|=2.

Taking the negative in (3.1) proves (1.2), with its -4pi coefficient. The continuity established after (2.3), or the same exact flux integral on |y|=2, proves continuity of F_epsilon(c).

## 4. Uniform exact data change on the center interval

Taking the far field of (2.1) and using the uniform exact density expansion gives

    f_(D_(epsilon,c))-f_D
       =-4pi epsilon U(c)G_D^infinity(.,c)
                                      +O_(C^m(S^2))(epsilon^2),       (4.1)

uniformly on any fixed compact C and for every prescribed finite m. The far-field/source kernels and their derivatives are uniformly smooth there, so the same Taylor argument applies uniformly; it is not restricted to a fixed center.

If |U(c)|>=u_*>0 for c in C, define

    g_* = min_(c in C)||G_D^infinity(.,c)||_(L^2).

This minimum is positive. The norm is continuous on C, and no G_D^infinity(.,c) is zero: otherwise Rellich and continuation on connected G minus {c} would annihilate the Green function there, contradicting its singularity 1/(4pi|x-c|). Removing one point from a connected open subset of R^3 leaves it connected, as polygonal paths can be detoured around a small sphere contained in that open set.

The leading coefficient in (4.1) has norm at least 4pi u_* g_*. The uniform remainder and reverse triangle inequality therefore give positive constants c_*,C_* such that

    c_* epsilon <= ||f_(D_(epsilon,c))-f_D||_(L^2)
                         <= C_* epsilon                  (4.2)

for every c in C and all sufficiently small epsilon. In particular (4.2) still applies when the center is later selected by the exact zero-force condition.

## 5. Oscillatory intensity-gradient signs in every physical background

The background far field f is not identically zero. If it were zero, Rellich and connectedness would give u^s=0 in G, leaving the nonvanishing plane p as a zero-Dirichlet total field on the nonempty original boundary. This is impossible.

Choose a real unit theta not equal to d with f(theta) not zero. Such a choice requires only continuity: a nonzero continuous function cannot be supported at the single point d. Set

    eta=1-theta dot d>0,      C_0=f(theta) not zero,
    alpha=k eta>0.

An outgoing layer representation on a fixed enclosing sphere gives the full differentiated far-field estimate

    u^s(x)=exp(ikr)f(omega)/r+O(r^-2),
    grad u^s(x)=ik omega exp(ikr)f(omega)/r+O(r^-2),
    r=|x|, omega=x/r.                                     (5.1)

The errors in (5.1) are uniform in omega. They follow by Taylor expansion of the compact-surface kernels and their x derivatives, so a derivative of an unspecified big-O remainder is not being assumed.

Differentiate |U|^2=1+2Re(conjugate(p)u^s)+|u^s|^2 in the FIXED direction d. Because partial_d conjugate(p)=-ik conjugate(p), equation (5.1) yields

    partial_d |U(r theta)|^2
      =(2k/r)Re[i(theta dot d-1) C_0 exp(ik eta r)]
                                                    +O(r^-2)
      =(2k eta/r)Im[C_0 exp(i alpha r)]+O(r^-2).            (5.2)

This is a directional derivative along d evaluated on the ray r theta, not the derivative along that ray. The derivative of |u^s|^2 is O(r^-2). Changes of the angular amplitude and of 1/r in the differentiated leading term are also O(r^-2), already encompassed by the exact derivative formula (5.1).

Write C_0=|C_0|exp(i phi). For large integers n choose

    r_n^+=(pi/2-phi+2pi n)/alpha,
    r_n^-=(3pi/2-phi+2pi n)/alpha.

The leading sine values in (5.2) are +1 and -1. The error has a fixed bound C r^-2. Choose n once and for all so large that both radii exceed the background enclosure and make that error smaller than half the absolute leading term. Also ensure |u^s|<1/2 throughout the exterior region containing the entire radial interval. Then, at the fixed endpoints c_+=r_n^+ theta and c_-=r_n^- theta,

    partial_d |U(c_+)|^2>0,
    partial_d |U(c_-)|^2<0,       |U|>=1/2 on C,             (5.3)

where C={r theta:r_n^+<=r<=r_n^-}. This compact interval lies inside G.

Only AFTER these endpoints and C have been fixed, choose epsilon small enough for the uniform expansion (1.2). Its leading longitudinal term is -2pi epsilon partial_d|U|^2. The two exact longitudinal forces therefore have the opposite signs stated in Section 1. Their continuous dependence on r and the intermediate value theorem give (1.3).

This proves positive, negative and exact zero longitudinal forces for every background, at suitable far-away fixed center intervals. It does not prove these signs in every exterior open set. It does not promote a longitudinal zero to a full-vector zero without a symmetry argument.

## 6. A genuine centered-ball background with nonzero backscatter

We construct the special background at the same prescribed k rather than postulate nonzero backscatter for an arbitrary sphere.

Let D=B_a(0), with a>0 to be chosen small. The empty-background version of the unit-sphere equation is immediate and uses no background Green correction:

    S_(ka) mu_a=exp(ika d dot omega).

The exact small-parameter inverse from Section 2, now on this one sphere, gives

    mu_a=1+a[3ik d dot omega-ik]+O_(H^s)(a^2)               (6.1)

for a sufficiently small positive a. To check (6.1), expand the right-hand side as 1+ika d dot omega+O(a^2), use S_0(1)=1 and S_0(d dot omega)=(d dot omega)/3, and the first perturbation S_(ka)-S_0=ika M+O(a^2). This is a bounded inverse applied to an exact equation; every remainder is controlled in a fixed Sobolev operator norm.

The actual outgoing scattered field and its far field are

    u_a^s(x)=-a integral_(S^2) Phi_k(x,a omega)mu_a(omega)d omega,
    f_a(theta)=-(a/(4pi)) integral_(S^2)
                      exp(-ika theta dot omega)mu_a(omega)d omega.   (6.2)

It has precisely the coefficient-one incident p and exact zero trace on B_a. Integrating (6.1), and expanding the exponential in (6.2), gives

    f_a(theta)=-a+ik a^2+O_(C^0(S^2))(a^3).                (6.3)

The order-a terms containing omega have zero average; the constant -ika in the density supplies the displayed +ik a^2. For nonvanishing it is enough to retain f_a=-a+O(a^2). Choose and FIX a>0 small enough that the uniform error from -a is less than a/2. Then

    |f_a(-d)|>=a/2>0.                                     (6.4)

There is no floating-point root, approximate plane illumination or unbounded-mode truncation in this choice. The fixed inverse estimates prove the existence of a permitted positive radius for every k.

## 7. From a longitudinal zero to the exact whole-vector zero

Apply the construction of Section 5 to this fixed ball background, with theta=-d. Equation (6.4) makes this choice valid. Here eta=2, and the center interval lies on the rear axis c=-t d.

For clarity, the corresponding derivative with respect to t is

    (d/dt)|U_a(-t d)|^2
       =-partial_d|U_a(-t d)|^2
       =-(4k/t)Im[f_a(-d)exp(2ikt)]+O(t^-2).

Consequently the longitudinal mechanical force is equivalently
2pi epsilon(d/dt)|U_a(-t d)|^2+O(epsilon^2); this agrees with the signs in the directional-derivative convention of Section 5.

For a center c=-t d the obstacle B_a(0) union B_epsilon(c) is invariant under every proper rotation R fixing d. The plane p is also invariant. Thus U_(epsilon,c)(Rx) and U_(epsilon,c)(x) are outgoing physical solutions of the same zero-Dirichlet problem. Exterior uniqueness gives equality.

The stress tensor therefore transforms as T(Rx)=R T(x)R^T. The center c is fixed by R, its added sphere is invariant, and its outward normal transforms by R. Changing variables in (1.1) gives

    F_epsilon(c)=R F_epsilon(c)

for every rotation about d. The only real vectors fixed by all such rotations are multiples of d. Thus the exact component force is parallel to d at every center of the interval, not just to leading order.

The endpoints have strictly opposite longitudinal forces for every sufficiently small fixed epsilon. The continuous scalar component vanishes at some c_epsilon, and symmetry then forces the WHOLE vector to be zero, proving (1.4).

All obstacles in this argument are the union of two disjoint positive-radius balls. They are bounded one-sided C-infinity open domains with two smooth boundary components and connected individual exterior, as permitted in the original problem. Their common incident wave is exactly p. Uniformly on the chosen interval |U_a(c)|>=1/2, so (4.2) guarantees that the full complex far field of each two-ball obstacle, including the zero-force member, is different from the original one-ball far field.

Finally, define the mechanical component torque about any origin o by

    Tau_o=-integral_(boundary B_epsilon(c))
                         (x-o) cross [T(U_(epsilon,c))nu].

On the actual sound-soft boundary the tangential derivatives vanish, so
Tnu=|partial_nu U_(epsilon,c)|^2 nu/2. Since x-c=epsilon nu,
the integrand for Tau_c vanishes pointwise. Hence Tau_c=0 for every
center. Splitting x-o=(x-c)+(c-o) gives

    Tau_o=Tau_c+(c-o) cross F_epsilon(c).

Thus at the exact whole-vector zero above, every Tau_o is zero as well.
No boundary-pressure approximation enters this torque conclusion.

## 8. Review conclusion and limits

The proposed -4pi epsilon coefficient, its mechanical sign and the O(epsilon^2) integrated remainder are correct under the complete M66 hypotheses. The first radial correction cancels from the order-epsilon resultant; it cannot be discarded before that cancellation is checked. A fixed compact center interval permits a genuinely uniform radius threshold by the common unit-sphere inverse.

The complete actual construction closes both the general longitudinal and the special full-vector tests. The stronger whole-vector conclusion uses the exact axial symmetry of BOTH the two-ball geometry and the original plane illumination. It is not inferred from a leading gradient zero.

Neither construction has equal data between the background obstacle and the obstacle with the added ball. No statement says that the entire obstacle has zero net force, that every component of every obstacle can be balanced, or that a general background has a center with zero full force. The bounds are not uniform over all backgrounds or all centers, and no limit with the center escaping while epsilon is fixed is used.

These are scoped physical countertests to componentwise force-coercivity proposals. They do not solve the original single-plane uniqueness or exact-pair alternative. The parent owns any fresh submission; this author performed none.
