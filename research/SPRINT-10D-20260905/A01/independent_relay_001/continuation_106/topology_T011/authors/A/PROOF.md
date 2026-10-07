# Complete author proof: aligned Gaussian-web finite-width exclusion

Status: AUTHOR_RESEARCH. All statements below are candidate author mathematics pending exact independent review. No verifier label is a premise. The original CB/SC target is not claimed solved.

## Definitions and physical convention

Work in normalized coordinates y=k O^T x, Oe3=d, with p(y)=exp(i y3). Only this similarity is used. For beta>0 set

    R_beta,delta(omega)=beta+H exp(-((omega3-c)/delta)^2),
    D_beta,delta={r omega: 0<=r<R_beta,delta(omega)},
    K_beta,delta=closure(D_beta,delta).

The two prescribed values are beta_1=b and beta_2=b+h. Fix H,h,b>0 and 0<c<1 throughout. Choose once and for all L>b+h+H+1. Write Sigma=boundary B_L, gamma for its interior H1 trace, and scriptH=H1(B_L;C). Norms and volume inner products are Hermitian; sesquilinear forms below are linear in their first argument. Use the complete spherical harmonic basis Y_lm on S2, with every l>=0 and -l<=m<=l. No angular projection is used.

The actual total field is U_beta,delta=p+s_beta,delta in G_beta,delta=R3 minus K_beta,delta. It solves (Delta+1)U=0, has zero trace on the WHOLE material boundary, and only s is outgoing. The far-field convention is s(r omega)=exp(i r)f(omega)/(4pi r)+O(r^(-2)).

# Lemma 1: complete finite topology and decreasing compact limit

## statement

Each D_beta,delta for positive finite parameters is the interior of a smoothly embedded closed ball. Its whole exterior is connected. For common delta, closure(D_b,delta) lies in D_b+h,delta and the complete boundaries are disjoint. As delta decreases to zero, K_beta,delta decreases to

    K_beta,* = closed B_beta union S_beta,
    S_beta={r omega: beta<=r<=beta+H, omega3=c}.

Every complement G_beta,*=R3 minus K_beta,* is connected. K_b,* is contained in K_b+h,*, so the common unbounded fluid exterior of the two limits is exactly G_b+h,*.

## proof

R_beta,delta is a strictly positive real-analytic function on S2. The map omega -> R_beta,delta(omega)omega is a smooth embedded sphere and specifies the ENTIRE wall. To see the ball topology without inferring it from an isolated component, let chi be a smooth nondecreasing cutoff on [0,1], equal to zero near [0,1/3] and one near [2/3,1]. On closed B_beta use the radial map

    F(r omega)=r[1+chi(r/beta)(R_beta,delta(omega)/beta-1)]omega.

It is the identity near the origin. Its radial derivative is

    1+(R_beta,delta/beta-1)[chi+(r/beta)chi'] >=1,

and it maps the outer sphere to the displayed wall. It therefore has a smooth inverse, including at the origin and boundary, and maps closed B_beta onto K_beta,delta. In particular the material, whole boundary and material fundamental group meet SC, hence CB. For any point in the exterior, increasing r along its ray remains in the exterior; then points can be joined on a sphere of radius greater than beta+H. This proves exterior connectedness and shows that no fluid cavity is discarded.

The difference between the two radial functions is exactly h>0. For EACH FIXED positive delta, compactness makes the strictly nested closed surfaces positively separated. No uniform Euclidean separation as delta tends to zero is asserted; the steep web can destroy it. They share no point, let alone an exposed patch. Every transition from the central part to the long annular bulge is already part of the analytic radial graph; there is no separate ring or omitted attachment wall.

For mu not equal to c, the Gaussian decreases to zero as delta decreases to zero; for mu=c it equals one. Intersecting the decreasing closed star-shaped sets gives precisely K_beta,*. Radial escape still proves connectedness of its complement: along mu=c an exterior point is already beyond beta+H; along other directions it is beyond beta. The nesting for the two beta values follows ray by ray. The conical surface has three-dimensional measure zero; this observation will be used only after proving that its trace condition survives, never to delete its wall. QED.

# Lemma 2: fixed zero-extension spaces retain the screen

## statement

Define closed subspaces of scriptH by

    V_beta,delta={v in H1(B_L): v=0 almost everywhere in D_beta,delta},
    V_beta,*=closure_(H1(B_L))(union_(0<delta<1) V_beta,delta).

The spaces V_beta,delta increase as delta decreases. For ANY sequence delta_n ->0, they converge to V_beta,* in the following precise sense: every element of V_beta,* has strongly converging approximants in V_beta,delta_n, and every weak limit of elements from these spaces belongs to V_beta,*.

Elements of V_beta,* are zero almost everywhere in B_beta and have zero H1 trace on every relatively compact smooth patch of the open screen beta<r<beta+H, mu=c. Smooth test functions compactly supported off K_beta,* belong to V_beta,delta for all sufficiently small delta. Every H1 function supported in a sufficiently small common outer collar of Sigma belongs to every V_beta,delta and to V_beta,*.

## proof

Each V_beta,delta is closed: H1 convergence implies L2 convergence on D_beta,delta and preserves the zero condition. For the finite smooth material it is EXACTLY the zero-extension realization of H1(B_L minus K_beta,delta) with zero material-wall trace and unrestricted outer trace. Indeed zero trace permits extension by zero across the smooth wall in H1; conversely an ambient H1 function zero on one side has the same zero trace from the fluid side. This is a statement about Sobolev membership, not a Helmholtz extension through solid. Variational tests below also vanish inside the solid, and the physical wall is not erased.

Monotonicity follows from Lemma 1. Every v in the union is eventually in V_beta,delta_n; density of that union in V_beta,* gives strong approximants by a diagonal choice. All V_beta,delta_n are subsets of the fixed closed linear space V_beta,*, which is weakly closed. This proves the weak-limit assertion. No unproved regularity of the limiting screen edge enters these two properties.

All finite spaces vanish in B_beta, so the closure does too. Let P be a compact smooth interior conical patch. It lies in the interior of D_beta,delta for every positive delta, because its r values are strictly below beta+H at mu=c. Each v in V_beta,delta is zero in a neighborhood of P and has zero trace on P. The interior trace H1(B_L) -> H^(1/2)(P), obtained by restricting to either of its smooth collars, is bounded. Thus every element of the closure V_beta,* has zero trace there. This proves retention of the actual screen condition even though the screen has zero volume.

For the compact-test assertion, a compact C disjoint from K_beta,* is eventually disjoint from K_beta,delta. Otherwise choose delta_n down to zero and x_n in C intersect K_beta,delta_n; a subsequential limit x belongs to every fixed K_beta,delta and hence to K_beta,*, contradiction. The common outer collar is disjoint from all materials by the choice of L. There is no need to identify V_beta,* with a separately postulated screen Sobolev space or to prove an edge-density theorem. QED.

# Lemma 3: the full outgoing sphere operator and the exact plane load

## statement

Let h_l=j_l+i y_l be the spherical outgoing Hankel function and let T be the outgoing sphere Dirichlet-to-Neumann map, with the normal pointing toward increasing r. In coefficients on the unit angular sphere,

    T Y_lm=t_l Y_lm,  t_l=h_l'(L)/h_l(L).

Let T0 be the exterior decaying Laplace map, T0 Y_lm=-(l+1)Y_lm/L. Then T:H^(1/2)(Sigma)->H^(-1/2)(Sigma) is bounded, T-T0 is compact, and

    Im <Tg,g> = sum_(l,m) |g_lm|^2/|h_l(L)|^2 >=0,

with equality only if g=0. Here g_lm are coefficients of g(L omega), and the L2 surface pairing includes the area factor L^2.

The exact total-field boundary condition on Sigma is

    partial_r U=T gamma U + b_p,    b_p=partial_r p-T gamma p.

The outgoing far-field map from the scattered Dirichlet trace g is bounded into L2(S2) and has coefficients

    f_lm=4pi(-i)^(l+1)g_lm/h_l(L).

## proof and exact dependency scope

Separation of variables on the sphere gives the radial ODE

    a''+2a'/r+[1-l(l+1)/r^2]a=0.

The outgoing condition selects h_l. The real spherical Bessel Wronskian is j_l y_l'-j_l' y_l=1/r^2. It follows from the radial ODE (the Wronskian times r^2 is constant), with the constant fixed by j_0=sin(r)/r, y_0=-cos(r)/r and the standard degree recurrence. It rules out real positive zeros of h_l and gives Im(h_l'/h_l)=1/(L^2|h_l(L)|^2). Expanding the Hermitian pairing proves the displayed nonnegative sum, with every azimuthal mode retained.

Here is explicit full high-degree control, rather than an assumed asymptotic operator estimate. For real z>0 put P_l(z)=z^2|h_l(z)|^2. The recurrence h_(l+1)=(2l+1)h_l/z-h_(l-1), starting with h_0=-i exp(i z)/z and h_1=-exp(i z)(1+i/z)/z, shows that z h_l is exp(i z) times a polynomial in 1/z, of degree l, whose phase-adjusted coefficients alternate real and imaginary. Its squared modulus is consequently a polynomial in z^(-2) with constant term one. Write it as sum_(m=0)^l A_lm z^(-2m). To determine its coefficients without assuming positivity, put q=z h_l and a_l=l(l+1). The radial equation is q''+(1-a_l/z^2)q=0. Differentiating q conjugate(q) three times and substituting that ODE gives

    P_l'''+4(1-a_l/z^2)P_l'+4a_l P_l/z^3=0.

Equating the coefficient of z^(-2m-3) gives

    A_l,m+1=[(2m+1)(l-m)(l+m+1)/(2(m+1))] A_lm.

Since A_l0=1, this proves the exact positive formula

    A_lm=[(l+m)!/(l-m)!] [(2m)!/(4^m(m!)^2)], 0<=m<=l.

Set w_m=A_lm z^(-2m). For 1<=m<=l their adjacent ratio satisfies

    w_(m-1)/w_m = z^2 2m/[(2m-1)(l+m)(l-m+1)]
                 <= 2z^2/[(l+1)(l-m+1)].

With alpha=2z^2/(l+1), iteration yields w_(l-q)/w_l<=alpha^q/q! for 0<=q<=l. Since P_l>=w_l,

    0<= [sum_m(l-m)w_m]/P_l <= alpha exp(alpha).

Taking a real logarithmic derivative and using the Wronskian now gives the exact controls

    Re(h_l'/h_l)+(l+1)/z = [sum_m(l-m)w_m]/(z P_l),
    Im(h_l'/h_l)=1/P_l <= z^(2l)/[(2l-1)!!]^2.

The first right-hand side is O_z((l+1)^(-1)). The second has successive ratio z^2/(2l+1)^2 and hence decays faster than a geometric sequence once l is large; it too is O_z((l+1)^(-1)). Thus at fixed z=L,

    |t_l+(l+1)/L| <= C_L/(l+1).

The finitely many small degrees are included by increasing C_L. This proves boundedness of T in the stated trace spaces. The weighted operator norm of the tail of T-T0 is bounded by a constant times sup_(l>N)|t_l+(l+1)/L|/(l+1), which is O_L((N+1)^(-2)). Its finite-rank harmonic truncations converge in operator norm, proving compactness of the full operator; no physical mode is discarded.

The resulting spherical-operator conclusions agree with the fully staged C096 proof, Component 2, P3, whose scope is a fixed enclosing sphere at positive real frequency. Here the full high-mode estimate has been derived from the exact recurrence; no C096 nested shared-wall conclusion or spectral nonresonance is imported. The fixed-order far-radius expansion h_l(r)=(-i)^(l+1)exp(i r)/r+O(r^(-2)) follows from the same finite polynomial recurrence and gives the far-field coefficients. Boundedness of the whole far-field map also follows immediately from the flux sum and boundedness of T:

    ||f||^2_(L2(S2))=16pi^2 Im<Tg,g> <= C ||g||^2_(H^(1/2)(Sigma)).

For nonsmooth traces the formula follows by density from finite harmonic sums; all maps are bounded, so the limit is the full outgoing solution and its full far field. The outgoing continuation is smooth away from Sigma and has the usual uniform O(1/r) scattered-field decay, for example by its Green representation on a slightly larger sphere. Apply T only to U-p, not to U, to obtain the inhomogeneous b_p formula. QED.

# Lemma 4: coercive reference, invertibility, and physical identification

## statement

On scriptH define

    a(u,v)=integral_(B_L)(grad u dot grad conjugate(v)-u conjugate(v))
           -<T gamma u,gamma v>,
    ell_p(v)=<b_p,gamma v>.

The form a is a continuous coercive form plus a compact form on the FIXED ambient space scriptH. Its restriction to each V_beta,delta and to V_beta,* is invertible onto the corresponding antidual. The solution u_beta,delta of a(u,v)=ell_p(v) is the zero extension of the actual fixed-p total field inside B_L. The solution u_beta,* defines a field U_beta,* in the connected G_beta,* with the same p plus an outgoing scattered field, retaining zero ball trace and zero trace on every smooth interior screen patch.

## proof

Take the Hermitian coercive reference

    a0(u,v)=integral_(B_L)(grad u dot grad conjugate(v)+u conjugate(v))
            -<T0 gamma u,gamma v>.

Since -T0 is nonnegative, a0(u,u)>=||u||^2_H1. Continuity uses the smooth-sphere trace theorem. The difference is

    a1(u,v)=-2 integral_(B_L) u conjugate(v)
             -<(T-T0)gamma u,gamma v>.

The volume term is compact by the compact embedding H1(B_L)->L2(B_L). The boundary term is compact by Lemma 3 and boundedness of the trace. More precisely, if u_n converges weakly to zero in scriptH and v_n is bounded there, then a1(u_n,v_n)->0. Restricting a0 to any closed V gives an isomorphism by coercivity; restricting a1 gives a compact map V->V*. Therefore a restricted to V has Fredholm index zero. It suffices to prove its kernel zero, including for V=V_beta,*.

Suppose u is in the homogeneous kernel on V_beta,*. Taking v=u and imaginary parts gives Im<T gamma u,gamma u>=0, so gamma u=0 by Lemma 3. All compactly supported tests in B_L minus K_beta,* lie in V_beta,* by Lemma 2, so (Delta+1)u=0 there. Every H1 test supported in the common outer collar is also in this space. Green's identity in that collar therefore yields the conormal condition partial_r u=T gamma u=0 on Sigma, in the weak trace sense. One can justify this first using collar test functions and then the smooth-sphere Dirichlet regularity of u; it gives both zero Cauchy traces. Extend u by zero across Sigma. The matching value and conormal traces make this a weak Helmholtz solution across Sigma, with no surface source. It is identically zero on the outer side. Constant-coefficient unique continuation, by local analyticity, forces u=0 throughout the connected G_beta,* inside B_L. The element u is also zero almost everywhere in B_beta by Lemma 2. The remaining screen has volume zero; hence u=0 in the whole ambient H1(B_L). This proves injectivity on V_beta,*.

For finite delta the same argument uses the connected G_beta,delta and zero values in D_beta,delta, and proves injectivity on V_beta,delta. Fredholm index zero now gives existence and bounded inverses on all these spaces. This is a full operator argument; no interior nonresonance or simple-eigenvalue assumption was made.

For an inhomogeneous solution, continue outside Sigma by the outgoing solution s with trace gamma u-gamma p, and put U=p+s there. In the common outer collar the variational equation gives partial_r u=T gamma u+b_p. This equals the exterior derivative of p+s. Values and conormals match on the whole sphere, so weak gluing produces a source-free field across it. Inside B_L minus K, compact tests give Helmholtz. The finite case has the whole zero material trace by the exact zero-extension identification in Lemma 2. It is consequently the actual fixed-p sound-soft field by the same exterior uniqueness argument. In the limiting case the ball and screen traces are those proved in Lemma 2, and the source at infinity is still precisely p. No claim that zero extension solves Helmholtz inside material is involved. QED.

# Lemma 5: full operator stability and strong actual-field convergence

## statement

For each fixed beta,H,c there are C<infinity and delta0>0 such that the inverse of a on V_beta,delta has norm at most C for every 0<delta<delta0. For the actual fixed load ell_p,

    u_beta,delta -> u_beta,* strongly in H1(B_L),
    f_beta,delta -> f_beta,* strongly in L2(S2).

The first convergence is for the exact zero extensions and the second for the complete complex far fields.

## proof

Suppose the inverse bound fails. Since every finite restriction is invertible by Lemma 4, there exist delta_n->0 and v_n in V_beta,delta_n with ||v_n||_H1=1 and

    sup_(w in V_beta,delta_n, ||w||_H1=1)|a(v_n,w)| ->0.       (5.1)

Take a subsequence weakly converging to v in scriptH. By Lemma 2, v belongs to V_beta,*. Given w in V_beta,*, choose w_n in V_beta,delta_n converging strongly to w. Boundedness of a, weak convergence of v_n, and (5.1) yield a(v,w)=0. Lemma 4 implies v=0. By compactness of a1, a1(v_n,v_n)->0. By (5.1), a(v_n,v_n)->0. Hence a0(v_n,v_n)->0, contradicting a0(v_n,v_n)>=1. This proves the uniform inverse bound for all sufficiently small delta, by the sequential characterization of failure.

Let u_*=u_beta,*. For every small delta choose z_delta in V_beta,delta with ||z_delta-u_*||_H1->0; Lemma 2 supplies this also for the continuous delta limit. Since V_beta,delta is a subset of V_beta,*, the equations have the SAME fixed load and imply

    a(u_beta,delta-z_delta,w)=a(u_*-z_delta,w),  w in V_beta,delta.

The just-proved inverse bound and continuity constant M of a give

    ||u_beta,delta-z_delta||_H1 <= C M ||u_*-z_delta||_H1.

The triangle inequality proves strong H1 convergence. Taking traces gives strong H^(1/2)(Sigma) convergence. Subtract the same incident trace gamma p and apply the full bounded far-field map of Lemma 3 to obtain the second conclusion.

This proof is a direct specialization of the compact-perturbation method in Chandler-Wilde, Hewett, Moiola and Besson, *Boundary element methods for acoustic scattering by fractal screens*, paper_id=DOI:10.1007/s00211-021-01182-y, arXiv id=1909.05547, theorem_id=Lemma 2.5. Its complete relevant mathematical statement is: if closed subspaces W_n and W of a Hilbert space have both strong approximation of each w in W by elements of W_n and closure under weak limits from W_n, and a continuous sesquilinear form is coercive plus compact on the ambient space and invertible on W, then it is eventually uniformly invertible on W_n and solutions for any fixed bounded load converge strongly to the solution on W. The paper calls those two space conditions Mosco convergence (Definition 2.2). Its Sections 2.2--2.3, including the full proof of Lemma 2.5, were read in the locally downloaded published PDF. That abstract lemma has no planar-screen assumption; the planar geometry belongs to later applications. Here all its hypotheses, especially limiting injectivity and the correct common ambient spaces, have been independently proved above. We do not use a theorem label as evidence of them. QED.

# Lemma 6: the limiting full far fields are different

## statement

For beta_1=b, beta_2=b+h, the fields constructed in Lemmas 4--5 satisfy

    q:=||f_b,*-f_b+h,*||_(L2(S2)) >0.

## proof

Assume instead that these far fields agree. All-mode Rellich uniqueness outside a sphere gives equality of the scattered fields there; equivalently every outgoing spherical harmonic coefficient of their difference is zero. Interior analyticity propagates equality of total fields throughout the connected common fluid exterior G_b+h,* (Lemma 1). This inference concerns only locations where both fields exist.

The interval

    J=(max(b+H,b+h), b+h+H)

has length min(H,h)>0. The portion {r omega: r in J, omega3=c} belongs to the INTERIOR of the larger conical screen and lies strictly beyond the ENTIRE smaller compact K_b,*, whose maximum radius is b+H. Hence U_b,* is an actual analytic fluid field in a neighborhood of every relatively compact patch of this portion. U_b+h,* has zero screen trace there by Lemma 2. On either fluid side its value equals U_b,* by the preceding common-exterior equality. Equality of H1 traces thus forces the analytic trace U_b,* to vanish on the patch. Since a smooth function zero almost everywhere on a patch is zero everywhere, U_b,*(r omega_c)=0 for every r in J and each fixed omega_c with omega_c,3=c.

For a fixed such omega_c the function r -> U_b,*(r omega_c) is real analytic on the entire connected interval (b+H,infinity), which lies in its actual fluid. The one-dimensional analytic identity principle extends its zero values from J to that whole interval. But Lemma 4 gives the unchanged coefficient-one plane and outgoing remainder, so

    U_b,*(r omega_c)=exp(i r c)+O(1/r),  r->infinity.

Its absolute value is at least 1/2 for all sufficiently large r, contradiction. Thus q>0.

This is the source-specific step not supplied by abstract convergence or the local trace-cost diagnostic. It uses the exposed straight-cone tail outside the whole smaller support. It uses neither the old shared-smooth-wall theorem (the limits are screens) nor oblique-axis/high-azimuthal uniqueness, and it never evaluates U2 in the smaller shell or U1 inside its own material. QED.

# Theorem A106-W: fixed aligned Gaussian-web family excludes exact same data at small positive width

## statement

Fix the original k>0, d in S2 and p_d(x)=exp(i k d dot x), coefficient one. Choose O in SO(3) with Oe3=d and let b,H,h>0 and c in (0,1) be fixed finite constants. For delta>0 set

    R_1,delta(omega)=b+H exp(-((omega3-c)/delta)^2),
    R_2,delta(omega)=b+h+H exp(-((omega3-c)/delta)^2),
    D_j,delta^phys=k^(-1)O{r omega:0<=r<R_j,delta(omega)}.

Let f_j,delta^phys be their actual full complex far fields for p_d in the convention s(r theta)=exp(i k r)f(theta)/(4pi r)+O(r^(-2)). There exist delta_*>0 and epsilon_*>0, depending on the fixed data, such that

    ||f_1,delta^phys-f_2,delta^phys||_(L2(S2)) >= epsilon_*

for every 0<delta<delta_*. Every such pair consists of distinct strictly nested smooth ball-like SC, hence CB, materials with connected entire boundaries and connected entire exteriors, and with no shared walls.

## proof

Lemma 1 supplies all topology, fluid and no-shared-wall assertions for each finite positive delta. By Lemma 5, the normalized complete far fields converge to those in Lemma 6. Set q=||f_b,*-f_b+h,*||>0. Choose delta_*>0 so that for all 0<delta<delta_*,

    ||f_b,delta-f_b,*||+||f_b+h,delta-f_b+h,*||<q/2.

The triangle inequality gives ||f_b,delta-f_b+h,delta||>=q/2. Return to x=Oy/k. The physical scattered field is s(k O^T x), so its far field is k^(-1)f(O^T theta); rotation preserves the L2(S2) norm. Take epsilon_*=q/(2k)>0. The physical incident field is exactly exp(i k d dot x), with unchanged unit coefficient. No zero-width object is offered as a physical obstacle and no limiting root is inferred. The limit only gives a strict open mismatch that persists for all sufficiently small positive widths. QED.

## First open arrow, limitations and reproduction

For the precise family the first unproved extension is a source-specific complete response mechanism at finite widths outside this sufficiently thin regime, including a bound adequate for a joint physical matching root. This theorem supplies no such mechanism. It is not a proof of general CB/SC uniqueness, not P1/P2, and not a numerical certificate. The constants q,delta_* are existential, with no explicit computable lower bound or rate, and no uniformity under h->0, H->infinity, or simultaneous parameter retuning. An altered design with the same outer screen rim does not have the exposed tail J and is not excluded by this argument.

Reproduction consists of checking Lemmas 1--6 in order and the final scaling. The only source theorem consulted for the convergence method is fully stated above; its exact source PDF and extraction remain under authors/A/downloads. C096 Component2 P3 supplies the unchanged outgoing-sphere background, reconstructed in Lemmas 3--4; no historical acceptance is used. No new floating computation, interval sweep, optimization, model helper, Lean run, or verification service was performed.
