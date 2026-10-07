# Exact positive shell and complete incident-kernel audit

RH_MODE = RETHLAS_ONLY. History-aware helper; gpt-6-astra / ultra policy. This is an independent author-side derivation of the parent's proposed chain. It is not a native verifier result or final nonauthor audit. The earlier helper_001 packet is frozen and has not been modified or rerun.

# definition def:fixed-constructed-pair

Use the explicit construction of ../cauchy_helper_001/blueprint.md, whose full proof was developed and read in the preceding helper task, with its exact definitions and nine carrying lemmas, not an acceptance label.

Fix k>0, N=128 and c=1/100. The antipodal spherical midpoint measure mu has 32768 positive atoms, and

    V(y) = integral_S2 exp(i y dot omega) dmu(omega),
    lambda = mu + i c dS/(4pi),
    v_c(x) = V(kx) + i c sin(k|x|)/(k|x|),
    s_c(x) = -c exp(ik|x|)/(k|x|),
    W_c(y) = V(y) - c cos(|y|)/|y|.

The term sin(k|x|)/(k|x|) is analytically continued at x=0. Thus v_c is entire and v_c+s_c=W_c(kx) outside zero.

For each eta in S^2 let rho_1(eta) and rho_2(eta) be the unique roots of W_c(r eta) in

    I_1=[pi-1/4,pi+1/4],
    I_2=[2pi-1/4,2pi+1/4],

respectively, and let D_n have radial radius rho_n(eta)/k. All these objects are the previously specified exact ones; no new approximation or parameter selection is made.

The complete prior proof establishes: rho_n are real analytic, each root lies strictly inside its interval, D_n has a one-sided analytic boundary and connected exterior, and closure(D_1) is contained in D_2. It also gives, uniformly on |y|<=7 with y=r eta,

    |V(r eta)-j(r)|<1/100,
    |partial_r V(r eta)-j'(r)|<1/100,

where j(r)=sin(r)/r. On I_n,

    (-1)^n partial_r W_c(r eta)>1/8-1/50=21/200.

These estimates were proved by full deterministic quadrature and exact rational inequalities. No old numerical certificate is rerun here.

Let Omega=D_2 \ closure(D_1), and G_1=R^3 \ closure(D_1).

# lemma lem:strict-sign-on-the-entire-shell

## statement

For every y=r eta with rho_1(eta)<r<rho_2(eta),

    W_c(y)<0.

Consequently psi(x)=-W_c(kx) is strictly positive on Omega, vanishes on its complete boundary, solves (Delta+k^2)psi=0 there, and is smooth on a neighborhood of closure(Omega). Its gradient is nonzero on both boundary components. The domain Omega is connected.

## proof

Split each radial interval into three pieces.

First suppose rho_1(eta)<r<=pi+1/4. This whole interval lies in I_1. Since W_c(rho_1 eta)=0 and its radial derivative is less than -21/200,

    W_c(r eta)
       = integral_{rho_1}^r partial_t W_c(t eta) dt
       < -(21/200)(r-rho_1)<0.

Next suppose pi+1/4<=r<=2pi-1/4. Throughout this interval,

    sin r <= -sin(1/4),
    11/4<r<7.

Hence

    j(r)<-95/2688,

using sin(1/4)>=1/4-(1/4)^3/6=95/384 and r<7. The original V-j estimate holds on the entire ball of radius7, not just on I_1 and I_2. Therefore on this middle interval one may directly estimate

    |W_c(r eta)-j(r)|
       <= |V(r eta)-j(r)|+c/r
       < 1/100+(1/100)(4/11)
       =3/220.

This explicitly extends the value estimate to the middle region; one must not simply cite the later shell-restricted statement without this step. Since

    3/220<95/2688
    (equivalently 8064<20900),

it follows that

    W_c(r eta)<-95/2688+3/220
              =-3209/147840<0.

Finally suppose 2pi-1/4<=r<rho_2(eta). This interval lies in I_2 and the radial derivative is greater than 21/200. Thus

    W_c(r eta)
       =-integral_r^{rho_2} partial_t W_c(t eta)dt
       <-(21/200)(rho_2-r)<0.

These three pieces cover the complete radial shell, including their endpoints.

The explicit total field W_c is real analytic and solves the dimensionless Helmholtz equation away from zero. The shell closure is separated from zero. Scaling gives the stated smoothness and equation for psi. On each boundary the exact root equation gives zero trace. Its radial derivative has nonzero magnitude, so its full gradient cannot vanish there; no separate Hopf lemma is needed.

Finally the map

    (eta,t) -> k^(-1)[(1-t)rho_1(eta)+t rho_2(eta)]eta

is a smooth bijection from S^2 x (0,1) onto Omega, with smooth inverse

    eta=x/|x|,
    t=(k|x|-rho_1(eta))/(rho_2(eta)-rho_1(eta)).

The denominator is strictly positive. Thus Omega is diffeomorphic to S^2 x (0,1), and in particular connected.

# lemma lem:positive-dirichlet-solution-gives-simplicity

## statement

Let Omega be a bounded connected smooth domain. Let real psi belong to C^infinity(closure(Omega)), be strictly positive in Omega, have psi=0 and grad psi nonzero on the entire boundary, and satisfy (Delta+k^2)psi=0 in Omega. If complex u belongs to C^infinity(closure(Omega)), vanishes on the entire boundary, and satisfies (Delta+k^2)u=0 in Omega, then u is a complex scalar multiple of psi.

## proof

The quotient q=u/psi is smooth in the interior. It also extends smoothly to the boundary. To verify this rather than assume boundedness of the quotient, take any boundary point. Since grad psi is nonzero and psi is a defining function positive inside, use local smooth collar coordinates (z,t) with t=psi>=0 and boundary t=0. The smooth boundary trace condition says u(z,0)=0, and the fundamental theorem of calculus gives

    u(z,t)=t integral_0^1 partial_t u(z,st) ds.

Thus q in these coordinates is the displayed integral, which is smooth up to t=0. The same applies in every collar; on overlaps the extensions agree with u/psi in the interior and hence on the boundary. Therefore q belongs to C^infinity(closure(Omega)).

The exact differential identity is

    div(psi^2 grad q)
       =div(psi grad u-u grad psi)
       =psi Delta u-u Delta psi
       =0.

Multiply by conjugate(q) and integrate over the smooth bounded domain. Integration by parts gives

    0 = integral_boundaryOmega conjugate(q) psi^2 partial_nu q
        - integral_Omega psi^2 grad q dot grad conjugate(q)
      = - integral_Omega psi^2 |grad q|^2.

The boundary integral is zero because psi=0 there and q and its first derivatives have finite smooth boundary values. This is an exact zero, not an unproved limit involving a singular quotient. The remaining integrand is nonnegative and continuous. Since psi>0 throughout Omega, grad q=0 throughout Omega. Connectedness makes q constant, so u=C psi.

The proof works for complex u because the conjugated energy is nonnegative real. No spectral theorem, ground-state multiplicity theorem, boundary analyticity or extra eigenvalue assumption is needed.

# lemma lem:entire-outgoing-uniqueness

## statement

If an entire C^2 complex solution f of (Delta+k^2)f=0 on R^3, k>0, is outgoing outside some ball, then f=0 on R^3.

## proof

Apply Green's identity to f on any sufficiently large full ball. There is no inner boundary. Since k is real,

    Im integral_{|x|=R} conjugate(f) partial_r f =0.

The usual outgoing expansion gives, after R tends to infinity,

    k integral_S2 |f_infinity(eta)|^2 dS(eta)=0.

The outgoing spherical-harmonic expansion outside that ball then shows f=0 there: each outgoing radial Hankel mode has a nonzero far-field coefficient, so zero far field sets every coefficient to zero. Unique continuation for the constant-coefficient Helmholtz equation makes f identically zero on connected R^3.

Equivalently one can separate variables directly and note that an entire regular radial coefficient cannot be a nonzero purely outgoing Hankel mode. This statement places no growth assumption on f in advance; outgoing behavior outside a ball is the assumption that excludes growing entire solutions.

# definition def:full-entire-incident-space

Let E_k be the complex vector space of all entire Helmholtz solutions h on R^3 at frequency k. For h in E_k and j=1,2, write U_j[h]=h+s_j[h] for its unique physical outgoing sound-soft solution outside D_j. Smooth entire incidence has smooth boundary trace, so the classical smooth exterior Dirichlet problem supplies this scattered field. The solution and its far field depend linearly on h.

Define T(h) as the difference of the complete scattered far fields for D_1 and D_2. This definition assumes no angular-density representation or growth condition on h beyond being entire.

# theorem thm:exact-full-relative-kernel

## statement

For the exact constructed obstacles D_1,D_2 in definition def:fixed-constructed-pair,

    ker(T:E_k -> C^infinity(S^2)) = complex span{v_c}.

On finite complex angular measures, the corresponding relative far-field kernel is exactly complex span{lambda}. Its restriction to L^2(S^2) Herglotz densities is injective. In particular D_1 and D_2 have different far fields for every coefficient-one single plane exp(ik x dot d), for every d in S^2.

## hypotheses and dependencies

Use the exact constructed pair, k>0, and the preceding three lemmas. Carrying construction proofs are the complete frozen ../cauchy_helper_001/blueprint.md; no verifier outcome is a premise. Standard physical exterior uniqueness and smooth boundary regularity are used with the exact smooth nested domains. Far-field equality is always full complex equality at the same k and same incident h.

## proof

Let h belong to ker T. On G_2=R^3 \ closure(D_2), the difference s_1[h]-s_2[h] is outgoing, solves the homogeneous Helmholtz equation and has zero far field. The outgoing spherical-harmonic Rellich argument makes it zero there. The incident terms are the same, hence U_1[h]=U_2[h] on G_2.

The field U_1[h] is smooth on closure(Omega). At the inner boundary this is the usual one-sided smooth boundary regularity for its original obstacle, and its Dirichlet trace there is zero. At the outer boundary U_1[h] solves Helmholtz in a full neighborhood because that boundary is strictly outside closure(D_1). Equality with U_2[h] on the exterior side and the zero trace of U_2[h] show U_1[h]=0 on the entire outer boundary as well. Thus its restriction to Omega satisfies every hypothesis on u in lemma lem:positive-dirichlet-solution-gives-simplicity, with psi=-W_c(kx).

It follows that U_1[h] is a scalar multiple of W_c(kx) on Omega, after absorbing the minus sign in the scalar. Write

    U_1[h]=C W_c(kx) on Omega.

Both sides solve the same homogeneous Helmholtz equation on connected G_1. The only singularity of W_c(kx) is at the origin, which belongs to D_1. Unique continuation therefore gives the equality on all of G_1.

Using the exact identity W_c(kx)=v_c(x)+s_c(x), obtain

    h-C v_c = C s_c-s_1[h] on G_1.

The left-hand side is entire. The right-hand side is outgoing outside a ball. Hence the entire function h-C v_c is outgoing outside that ball, and lemma lem:entire-outgoing-uniqueness gives h=C v_c on R^3.

Conversely, the complete construction proves both obstacles have the same field s_c for incidence v_c, and physical scattering is linear. Therefore every C v_c belongs to ker T. This proves the full entire-incident kernel equality.

Now let nu be any finite complex Borel measure on S^2. Its Fourier extension H_nu(x)=integral exp(ik x dot omega)dnu is entire. If the far fields agree for H_nu, the just-proved equality gives H_nu=C v_c=H_{C lambda}. The Fourier-extension map on finite measures is injective: equality yields all coordinate-polynomial moments of nu-C lambda equal to zero by derivatives at x=0, and Stone-Weierstrass plus uniqueness of finite measures gives nu=C lambda. Conversely C lambda clearly belongs to the kernel. Thus the finite-measure kernel is exactly the claimed line.

If nu=g dS for g in L^2, the equation nu=C lambda forces C=0 because lambda has nonzero atoms whereas g dS gives every singleton measure zero. Then g dS=0 and g=0 almost everywhere. This proves injectivity on L^2 densities, not merely the absence of one selected smooth null vector.

For a single plane, nu=delta_d. This cannot equal C lambda: C=0 is impossible, and for C!=0 the right side has 32768 nonzero atoms (as well as a nonzero smooth term), while delta_d has just one. Hence T(exp(ik x dot d)) is nonzero for every d.

## scope limitations and first unsupported arrow

The theorem characterizes the exact relative kernel of these specific two analytic obstacles. They are an exact generalized-incidence ambiguity but are explicitly distinguished by every single plane. This is stronger evidence against a general incoming-regularity argument: the full entire-incident kernel is one dimensional and still generated by a field with singular angular measure, while its L^2 restriction is injective.

It does not prove single-plane injectivity for arbitrary obstacle pairs. The positive real shell is a feature of this auxiliary construction, not an assumption established for a hypothetical original single-plane matching pair. A complex total field for a single plane need not supply a strictly positive real Dirichlet solution on the entire difference region.

First open arrow: Exclude, or exactly realize, an isolated distinct admissible same-data pair for the original coefficient-one single plane wave in the unrestricted class.

## reproducibility

Read the complete exact construction in ../cauchy_helper_001/blueprint.md and the current derivation. No previous arithmetic was rerun. The new middle-interval margin is the displayed exact rational identity 95/2688-3/220=3209/147840; all other new steps are exact PDE/geometry arguments. No numerical certificate, truncated scattering calculation, native verifier output or original-target success is claimed.

