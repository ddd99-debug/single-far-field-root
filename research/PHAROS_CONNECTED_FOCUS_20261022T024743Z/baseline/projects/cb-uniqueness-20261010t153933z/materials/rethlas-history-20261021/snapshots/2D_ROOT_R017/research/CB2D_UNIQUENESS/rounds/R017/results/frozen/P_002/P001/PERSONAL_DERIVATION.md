# P001: finite translations, the cross-wall source spectrum, and the curvature cost of continuation

RH_MODE=RETHLAS_ONLY. Independent P author, CB2D-R017. TERMINAL_DUAL_TRACK.
Activation: CB2D-R017-20261021T073820Z-74452e8e.
T0: 2026-10-21 07:38:20 UTC. Stage return by 09:00 UTC; round hard end 13:38:20 UTC.
Requested model/effort: gpt-6-astra/ultra; backend weights UNKNOWN.
All results here are AUTHOR_RESEARCH. There has been no independent acceptance, whole-problem verification, or formal verification. This first draft uses no current-round C/main/R exchange.

The original fixed k,d, coefficient-one plane, complete complex far field, all original wall sources, both phases, all zeros and complete kernels remain. The two principal attacks below are finite spatial translation/cross-source positivity and analytic continuation through the actual outer wall. Neither is a new symmetry-family search, an extension of the R016 source-zero certificate, or a physical change of incident wave.

## 1. Exact setting and the standard endpoint

Let D and Omega be original legal materials with closure(D) strictly contained in Omega. Set

    A=Omega\closure(D), Gamma=boundary(D), Sigma=boundary(Omega),
    delta=dist(Gamma,Sigma)>0, L=Delta+k^2,
    p(x)=exp(ik d.x), U_j=p+s_j.

All wall normals nu_D,nu_Omega point from their respective material into fluid. The annular outward normal is -nu_D on Gamma and nu_Omega on Sigma. Suppose, provisionally, that the complete original far fields agree, F_D=F_Omega=F. Rellich and continuation give U_D=U_Omega outside Omega. Consequently U=U_D on A has zero trace on both walls and its outer conormal is the actual q=q_Omega. This never equates fields in a hidden common-fluid component of a general nonnested pair.

For the N2[2] gate, let K=ker_R(-Delta_A-k^2) have dimension exactly two. The actual u=Re U_D and v=Im U_D are linearly independent on A. Indeed a real combination vanishing on A continues to zero throughout the connected G_D. Along lines x=c d+R e, with e perpendicular to d, the limit as R tends to infinity is a cos(kc)+b sin(kc), which cannot vanish for every c unless a=b=0. Only the original incoming plane and decay of its scattered part are used.

Thus u,v themselves form the complete real kernel basis. In any other real basis phi=(phi1,phi2)^T, q_vec=(Re q,Im q)^T=C Psi with a constant invertible real C and Psi=(partial_nu phi1,partial_nu phi2)^T on ALL Sigma. Conversely, this full equality constructs a complex kernel field whose zero value and normal derivative agree with the actual exterior U_Omega. Weak integration by parts cancels the complete interface source; local regularity then makes the glued field homogeneous in G_D. It has the original incoming plane, outgoing scattered part, and zero inner trace. Exterior uniqueness identifies it as U_D.

This reconstructs the GL(2,R) interface only. It neither divides by a normal/source value nor supplies a new exclusion. Every higher-multiplicity statement would require its entire 2-by-m coefficient system; no such branch is reduced to this gate.

The basic continuation used here can be checked by the harmonic lift exp(kt)h(x) of a Helmholtz solution, followed by interior analyticity and propagation through overlapping balls. Outgoing uniqueness uses the complete Fourier-Hankel expansion outside an enclosing circle: zero full far field sets each outgoing coefficient to zero, followed by continuation. There is no angular truncation.

## 2. The complete source pairings used below

Write beta=1/(4pi), P=int_(S1)|F|^2. For an outgoing homogeneous field z outside Omega, with complete boundary trace f and far field F_z in the original normalization, the actual total field U_Omega gives

    int_Sigma f conjugate(q)
       =F_z(d)-i beta int_(S1)F_z conjugate(F),                 (2.1)
    int_Sigma f q=F_z(-d).                                    (2.2)

These are the full original-source Green identities, not an arbitrary loading relation. Their carrying local source is R001_FULL_SOURCE.md, read in full; the bilinear version is also reconstructed here. On an enclosing physical circle, the outgoing-outgoing bilinear Wronskian tends to zero. The plane part of the Wronskian is -F_z(-d), as follows from

    F_z(theta)=int_Sigma[-ik(theta.nu)f-partial_nu z]
                             exp(-ik theta.x) ds.

The material-to-fluid normal is the negative of the inner normal for the exterior integration domain. Since U_Omega=0 on Sigma, this gives (2.2). For (2.1), the outgoing conjugate cross-flux is i/(4pi) int F_z conjugate(F); the incident term evaluates F_z(d). The normalization follows from k|exp(i pi/4)/sqrt(8pi k)|^2=1/(8pi), with twice that coefficient in the cross-Wronskian.

The actual F is not identically zero. Otherwise the outgoing scattered field would vanish by Rellich, and its nonempty zero wall would require p=0, contrary to |p|=1. F is smooth by the compact full-source representation. In particular it is nonzero on an open angular arc. These are the only nonvanishing facts used below; pointwise q nonvanishing is not assumed.

## 3. First attack: exact finite translations of the same actual field

### Statement

For every real h with |h|<delta, define

    B(h)=int_Sigma conjugate(q(x)) U_D(x+h) ds_x,
    A(h)=int_Sigma q(x) U_D(x+h) ds_x.

Then

    B(h)=i beta [exp(ik d.h)P
                   -int_(S1)exp(ik theta.h)|F(theta)|^2 dtheta], (3.1)
    A(h)=-2i sin(k d.h)F(-d).                                 (3.2)

The integrals are over the whole physical wall. No source zero, normal zero, phase, or far-field tail is removed.

### Proof

For |h|<delta the translated material D-h stays inside Omega. In its exterior define the mathematical derived field

    z_h(x)=U_D(x+h)-exp(ik d.h)U_Omega(x).

Both terms solve the same equation outside Omega. Their incident parts cancel EXACTLY because p(x+h)=exp(ik d.h)p(x). Thus z_h is outgoing there; it is not a second physical illumination. Its complete boundary trace is U_D(x+h), and its far field is

    F_(z_h)(theta)=[exp(ik theta.h)-exp(ik d.h)]F(theta).

The shifted outgoing far-field factor follows directly by expanding |r theta+h|=r+theta.h+O(r^-1). Substitution into (2.1) gives (3.1), since F_(z_h)(d)=0. Substitution into (2.2) gives (3.2). This proves the finite, untruncated identities.

### Strict transverse consequence

Choose any unit e perpendicular to d and put h=t e. For 0<|t|<delta,

    A(t e)=0,
    Im B(t e)=beta int_(S1)[1-cos(kt theta.e)]|F(theta)|^2>0.    (3.3)

For fixed nonzero t the zeros of 1-cos(kt theta.e) cannot contain an open angular arc. The nonzero continuous F therefore makes the integral strictly positive. If additionally |kt|<=pi, the elementary inequality 1-cos z>=2z^2/pi^2 gives the paid bound

    Im B(t e)>=2 beta k^2 t^2/pi^2
                       int_(S1)(theta.e)^2|F|^2>0.             (3.4)

This is a finite-shift restriction on the actual annular continuation. It is not a small residual, a second incident wave, or merely two further Taylor coefficients of the old phase-shear identity.

### What complete rank two actually adds

Use the actual real basis phi1=u, phi2=v, and extend it into the outer collar using the same actual U_D. Define the REAL matrix

    M_ij(t)=int_Sigma partial_nu(phi_i)(x) phi_j(x+t e) ds_x.

Let S(t)=int sin(kt theta.e)|F|^2 and C(t)=int[1-cos(kt theta.e)]|F|^2. Equations (3.1)--(3.2) give all four entries:

    M(t)=(beta/2) [[S(t), C(t)],[-C(t), S(t)]],                (3.5)
    det M(t)=(beta^2/4)[S(t)^2+C(t)^2]>0                     (3.6)

for each nonzero |t|<delta. In particular, for |kt|<=pi,

    det M(t)>=beta^2 k^4 t^4/pi^4
                   [int(theta.e)^2|F|^2]^2.                  (3.7)

For an arbitrary real kernel basis, the corresponding matrix changes by real congruence, so the determinant sign is invariant and the congruence factor is retained. The special scalar-plus-skew form refers specifically to the physical (u,v) basis; it is not asserted in every normalization. The normal pair may vanish at points. No division is used in obtaining any entry.

One immediate source-specific screen follows at t=0 without making it the main result: M'(0)=int_Sigma(e.nu) Psi Psi^T, in the physical basis, is a scalar multiple of the identity. In an arbitrary basis its nonzero value must be definite. A geometry with an indefinite transverse normal-moment matrix cannot satisfy matching. This is a conditional screen; arbitrary smooth geometry has not been shown to force indefiniteness.

### Full translation positivity has unbounded rank

Put H(t)=int exp(ikt theta.e)|F|^2. For any distinct real t_1,...,t_N in a sufficiently short interval and complex z_1,...,z_N with sum z_j=0,

    sum_(l,m) conjugate(z_l) z_m i B((t_m-t_l)e)
       =beta int |sum_m z_m exp(ik t_m theta.e)|^2 |F|^2.      (3.8)

The right side is strictly positive for a nonzero coefficient vector. On an angular subarc where F is nonzero and theta.e is a local coordinate, vanishing would make an exponential polynomial vanish on a real interval. Its first N derivatives at a point give a nonsingular Vandermonde matrix in the distinct t_m. Hence all z_m would vanish. Thus the positive form in (3.8) has rank N-1 for arbitrary N. All offsets can be taken arbitrarily small.

This was an actual attempted exclusion: an unbounded-rank positive translation form might contradict a complete two-dimensional annular kernel. The attempted next line is FALSE as a general rank inference. Translates phi_j(x+h) have nonzero traces on both fixed walls, and near Gamma they may not even be defined in the original fluid. They are not elements of K. Dimension(K)=2 does not bound the rank of their translated correlations. Treating the complete kernel correctly leaves the wall/volume defects in Section 4. No finite-rank conclusion is claimed.

## 4. The exact missing translated source, including its forced sign reversal

### Global zero-extension equation

Let W_D=U_D in G_D and W_D=0 in D, solely as a mathematical H1_loc extension. The full original source equation is

    L W_D=q_D delta_Gamma.

For all h in R2 define

    B_0(h)=int_Sigma conjugate(q_Omega(x))W_D(x+h)ds_x.

In distributions in h,

    L_h B_0=mu,
    mu(h)=int_Sigma int_Gamma conjugate(q_Omega(x))q_D(y)
                                      delta(h-y+x)ds_y ds_x.  (4.1)

This is a finite compactly supported complex measure. Its support lies in Gamma-Sigma and therefore avoids the open ball |h|<delta. On that ball B_0=B, and (3.1) is homogeneous, consistently. At translated contact with the inner material, (4.1) is the complete retained source. It cannot be called zero because it is absent near h=0.

Use the full spatial Fourier transform Q_j(xi)=int_(Gamma_j)exp(-i xi.x)q_j(x)ds. Then

    mu_hat(xi)=Q_D(xi) conjugate(Q_Omega(xi)),
    mu_hat(k theta)=|F(theta)|^2.                             (4.2)

Both individual actual sources appear in (4.1)--(4.2). Equality on the characteristic circle uses the assumed complete original far-field equality, not independent freedom to select either density. In particular mu is NONZERO.

This also explicitly defeats a global analytic-continuation shortcut for the zero extension: the entire right side of (3.1) is a homogeneous Helmholtz function of h, whereas the actual globally defined B_0 has the nonzero forcing (4.1). Analytic continuation of the germ and continuation of the physical zero extension are different operations.

### A paid off-characteristic sign theorem

Define the real continuous function

    H_cross(xi)=Re[Q_D(xi) conjugate(Q_Omega(xi))].

Under the hypothetical strictly nested matching,

    H_cross(k theta)=|F(theta)|^2,
    H_cross(xi_*)<0 for some real xi_* with |xi_*|!=k.         (4.3)

Here off-characteristic Fourier variables are mathematical tests, not extra physical illuminations.

Proof: choose a nonzero real smooth eta supported in a ball of radius less than delta/4. Its autocorrelation eta*eta_tilde is supported in |h|<delta/2, where mu and its Hermitian symmetrization vanish. Fourier duality therefore gives the exact identity

    int_(R2) H_cross(xi)|eta_hat(xi)|^2 dxi=0.                (4.4)

All integrals converge: each Q_j is bounded by its full L1 source norm and eta_hat decays faster than every polynomial. H_cross is strictly positive near at least one point k theta_0, by continuity and F(theta_0)!=0. The Fourier transform of a nonzero compactly supported eta is real analytic and cannot vanish on that open set. Thus the integral of the positive part in (4.4) is strictly positive. The negative part must have the same positive integral. Continuity supplies xi_* with strict negative value; it cannot be on the physical circle. This proves (4.3), with all tails retained.

There is also a concrete weighted cost. Set a=|F(theta_0)|^2>0 and

    L0=(int_Gamma |y||q_D|)(int_Sigma |q_Omega|)
        +(int_Gamma |q_D|)(int_Sigma |x||q_Omega|).

It bounds |grad H_cross|. L0 is positive under the nonzero matching hypothesis; otherwise H_cross would be a positive constant, contradicting (4.4). Put r=a/(2L0), and choose eta nonnegative with integral one, supported in a ball of radius less than min(delta/4,1/[3(k+r)]). Then |eta_hat|>1/2 on B(k theta_0,r), and H_cross>=a/2 there. Consequently

    int (H_cross)_- |eta_hat|^2
       =int (H_cross)_+ |eta_hat|^2 >=a pi r^2/8.              (4.5)

The origin in L0 is arbitrary and fixed. This is an exact symbolic source/separation cost, not an evaluated constant or a lower bound for a far-field discrepancy. It records a compulsory sign reversal, rather than inventing global positivity.

### First positivity attempt and its scope

The attempted bridge was that passivity, original incoming normalization, and complete rank two might promote nonnegative radiation power in (4.2) to nonnegative full spatial spectrum. Equations (4.3)--(4.5) show exactly what a successful positivity theorem would have to contradict. None has been established. Radiation passivity only controls the physical circle. The next section tests the proposed promotion using a complete smooth rank-two shell, rather than deleting modes or testing an unrelated finite matrix.

## 5. Exact full-kernel test: on-shell positivity does not imply full positivity

This is a diagnostic of a mathematical implication, NOT an original-plane counterpair, NOT a near-root, and NOT a proposed symmetric construction route. Its densities are the actual normals of the specified annular eigenfield, but are NOT asserted to be either original-plane obstacle source.

Take the normalized annulus 1<r<2. Let lambda be the first radial Dirichlet eigenvalue for angular order m=1. If v=sqrt(r)R, the radial problem is

    -v''+(m^2-1/4)r^(-2)v=lambda v, v(1)=v(2)=0.

The variational comparison with the interval Dirichlet Laplacian gives

    pi^2+3/16 <=lambda<=pi^2+3/4.

The m=0 first eigenvalue is strictly below lambda: adding 1/r^2 to its form raises its first value by at least 1/4. Every m>=2 first value is at least lambda+(m^2-1)/4. All second or later radial values are above lambda, since already the m=0 second value is at least 4pi^2-1/4>pi^2+3/4. Fourier decomposition is complete on this annulus. Hence the ENTIRE real kernel at kappa=sqrt(lambda) is exactly

    span_R{R(r)cos(theta), R(r)sin(theta)}.                   (5.1)

The first radial eigenfunction R can be chosen positive. This follows by minimizing the radial Rayleigh quotient, replacing a minimizer by its absolute value, and using the ODE uniqueness/maximum principle. Simplicity follows from the constant ODE Wronskian. The zero endpoints and positivity give R'(1)>0>R'(2); a zero endpoint derivative would make the ODE solution zero. For any prescribed original k this diagnostic rescales by x=(kappa/k)y; no physical illumination is assigned by that rescaling.

Put w=R(r)exp(i theta), a(theta)=R'(1)exp(i theta) on the inner circle, b(theta)=R'(2)exp(i theta) on the outer circle. Its compact shell zero extension satisfies

    (Delta+kappa^2)w_0=a delta_(r=1)-b delta_(r=2).

Thus the full characteristic source transforms agree. At xi=rho(cos alpha,sin alpha), angular integration gives

    Q_a(xi)=-2pi i R'(1)J1(rho)exp(i alpha),
    Q_b(xi)=-4pi i R'(2)J1(2rho)exp(i alpha),
    Q_a conjugate(Q_b)
      =8pi^2 R'(1)R'(2)J1(rho)J1(2rho).                     (5.2)

The last expression is strictly negative for all sufficiently small positive rho. On rho=kappa it equals |Q_b|^2 and is strictly positive. To check nonzero without a rounded root: kappa^2<=pi^2+3/4<12, and for y=x^2/4<=3 the convergent J1 series gives

    J1(x)/(x/2)>=1-y/2+y^2/12-y^3/144>=1/16>0.

The omitted tail begins positive and is alternating with decreasing magnitudes; the displayed cubic decreases on [0,3], since its derivative is -[(y-4)^2+8]/48. Therefore J1(kappa)>0 and Q_a is nonzero on the physical circle. The characteristic equality makes Q_b nonzero as well.

For completeness the J1 facts used here are definitional and directly checkable: expand exp(-iz cos(theta)) into its absolutely convergent power series and integrate its angular first coefficient to obtain J1(z)=sum_(j>=0)(-1)^j(z/2)^(2j+1)/(j!(j+1)!). Termwise differentiation gives the radial Bessel ODE. No imported numerical root or Bessel certificate is a premise.

This example retains a complete rank-two kernel, smooth strictly separated Jordan walls, both real phases, and nonzero source radiation. It invalidates an inference from these spectral/two-wall facts plus nonnegative ON-SHELL cross-spectrum to full positive type. It does not refute a theorem that genuinely uses the coefficient-one original plane: that is precisely the additional unsupplied bridge. Nor does equal radiation of these two shell sources establish equality of the two actual obstacle responses.

## 6. Distinct second attack: analyticity forced by the actual second wall

The second mechanism is spatial analytic continuation, not the translation rank or source-power argument.

### Analytic-zero-curve lemma, including arbitrary normal-zero order

Let h be a nontrivial real analytic Helmholtz solution in a neighborhood of a point of a C-infinity embedded curve on which h=0. Then the curve is real analytic near that point.

Proof: translate and rotate only local coordinates so the point is zero and the curve is y=g(x), g(0)=g'(0)=0. Let P_m be the first nonzero homogeneous Taylor term of h. It exists by analyticity and nontriviality. The lowest-degree PDE term makes P_m harmonic, and the smooth zero curve gives P_m(1,0)=0. A nonzero homogeneous harmonic polynomial in two dimensions with this zero direction is a nonzero multiple of Im(x+iy)^m, so partial_y P_m(1,0)!=0.

The convergent Taylor series factors

    h(x,xz)=x^m H(x,z), H analytic,
    H(0,0)=0, partial_z H(0,0)!=0.

The analytic implicit function theorem gives a unique analytic z=z(x) near zero with H(x,z(x))=0 and z(0)=0. For nonzero x, the original graph has g(x)/x tending to zero and solves the same equation, so g(x)=x z(x). Equality continues through zero. Thus the original smooth curve is analytic even if m is arbitrarily high and the normal derivative vanishes there. The analytic implicit theorem here is the local inverse theorem for a nonzero analytic derivative; its convergent power-series/contraction proof uses no scattering assumption.

### Application to the SAME original nested field

Under matching, Sigma lies strictly inside G_D. The actual Re U_D is real analytic on a full neighborhood of Sigma and is not identically zero, by the original-plane independence argument of Section 1. The lemma applies at every outer-wall point, including every q=0 point. Hence

    a hypothetical strictly nested same-data pair has
    a real-analytic OUTER wall Sigma.                        (6.1)

This proves an exclusion for non-real-analytic outer walls as a consequence of the original hypotheses; it does not assume analytic geometry in order to prove a general statement. It applies to general nested matching, not only rank two. No conclusion that the inner wall is analytic follows.

The actual q on Sigma is then a real-analytic complex function of local analytic arclength. Under complete rank two, all complete kernel elements are real combinations of u,v, so both normal traces extend analytically as well. Their common zero set on the compact outer circle is finite, and each zero has finite order. If common zeros accumulated, analytic uniqueness on the curve would make q identically zero; zero Cauchy data and continuation would then contradict the original plane. This retains every zero and arbitrary finite order. It does not assign ordinary winding through zeros or assert that zero-free winding must mismatch.

### Attempt to propagate the second wall by reflection

A tempting continuation attack is to reflect the actual U_D oddly across the now-analytic Sigma and iterate toward the inner core. The Helmholtz body term must first be checked.

Choose a local analytic parametrization of an outer arc and extend it holomorphically to a conformal map f(z), f'!=0, mapping the real axis to that arc. Both sides of the arc are actual fluid for D. Let

    W(z)=U_D(f(z)), V(z)=k^2|f'(z)|^2.

The exact conformal chain rule gives

    (Delta_z+V(z))W(z)=0.                                   (6.2)

Put R(z)=-W(conjugate(z)), the ordinary conformal odd reflection, without conjugating the field value. Direct differentiation gives

    (Delta_z+V(z))R(z)=[V(z)-V(conjugate(z))]R(z),             (6.3)
    E=W-R,
    (Delta_z+V)E=-[V(z)-V(conjugate(z))]R,
    E=partial_y E=0 on y=0.                                 (6.4)

Equation (6.4) retains the complete variable-coefficient body forcing. The first normal derivative agrees because R_y(x,0)=W_y(x,0). The zero Cauchy data therefore do not make E vanish: it solves an INHOMOGENEOUS equation.

The forcing cannot disappear on all outer arcs. Write log f'=a+i b. The Cauchy-Riemann equations imply a_y=-b_x. If the speed of the real parametrization is |f'| and its signed curvature is kappa_c=b_x/|f'|, then

    partial_y V(x,0)=-2k^2|f'(x)|^3 kappa_c(x).               (6.5)

Were V(z)=V(conjugate(z)) on a collar, (6.5) would force the arc to be straight. Conversely, if W=R on a collar, (6.3) and (6.2) would imply (V-V_ref)R=0. A nontrivial analytic W has no open zero set, so V=V_ref there; again the arc is straight. A smooth closed Jordan wall cannot be straight on every arc. Thus ordinary conformal point reflection necessarily fails on some arc of this very field, not merely for an unrelated test solution. Source/common-normal zeros do not remove this conclusion.

No global analyticity of the inner wall or passage through D is obtained. The nonlocal correction required by (6.4) is substantive. The incoming term is also fully present: W=(p composed with f)+(s_D composed with f). Neither reflection of this sum nor reflection of its plane part is a new outgoing field with the original plane at infinity. Applying an exterior uniqueness theorem to R without these conditions would be invalid.

### Why the complete double kernel does not delete the reflection correction

This can be checked without an abstract appeal to an unknown reflection theorem. Build a smooth outer-collar lifting r from the locally reflected fields using a finite partition of unity, and cut it off before Gamma. Every local reflected field has the same zero value and conormal q at Sigma, so the glued lifting does too. Its zero outer value and vanishing near Gamma give r in H^2(A) intersect H0^1(A). Its FULL physical Lr contains the pulled-back defect (6.3), every partition derivative, and every cutoff term; it need not be zero.

Let P_K be the L2 orthogonal projection onto the complete kernel and Q_K=I-P_K. The equation for the correction z=w-r with zero values on both walls is

    Lz=-Lr,
    Q_K z=-Q_K r,
    z=-Q_K r+c_1 phi1+c_2 phi2.                              (6.6)

The Q_K inverse exists on the spectral complement of this fixed bounded smooth annulus; it keeps every other eigenmode, including all eigenvalues below k^2. No sign or quantitative gap is claimed. The two Fredholm compatibility equations int phi_i Lr=0 hold automatically by Green's formula because r and phi_i both have zero wall values. They are not extra original-source restrictions.

Requiring zero outer conormal for z makes the full w=r+z=P_K r+sum c_i phi_i match q. This is exactly the original full normal matching condition again. Dropping Lr, taking the correction zero, or discarding the complete kernel would invent an exclusion. Reflection has therefore supplied the genuine analyticity consequence (6.1) and an exact curvature/body obstruction, but it has not supplied the missing global continuation.

The search-discovered Savina arXiv:1009.1262 is not a carrying dependency. Its PDF download failed before extraction; no theorem or proof from it is imported. Equations (6.2)--(6.6) are the direct chain-rule and complete spectral calculations above.

## 7. What is paid, what fails, and the one open arrow

The strongest paid actual-source relation is the full finite-translation pair (3.1)--(3.2), including strict positivity (3.3), all four rank-two entries (3.5), and the complete translated source (4.1). It implies the necessary off-characteristic sign reversal and weighted negative spectral cost (4.3)--(4.5). It neither supplies a forbidden global positive form nor drops the other wall. The independent continuation route forces outer analyticity even at high-order zeros, but has the nonzero curvature forcing (6.3).

The attempted exclusions fail at identified steps:

1. Complete annular rank two does not make fixed-geometry translates kernel elements or bound their correlation rank. Their changed wall values and inner source (4.1) remain.
2. Positive on-shell radiation power does not imply full spatial Fourier positivity. A fully reconstructed smooth rank-two shell in Section 5 defeats that inference at the spectral/source level. An actual-plane theorem furnishing additional positivity is missing, not refuted by that nonphysical diagnostic.
3. Analytic outer geometry does not make conformal reflection homogeneous. The curvature-dependent volume term (6.3) is nonzero somewhere. Its full-kernel solvability conditions in (6.6) are automatic and do not replace conormal matching.

**One first open arrow:** exclude, using the original coefficient-one plane, a complete rank-two annular continuation satisfying (3.1)--(3.7) together with its NONZERO cross-wall source (4.1). The derivation does not justify promoting its local translation positivity to global positivity or global homogeneous continuation. The second route identifies exactly the curvature correction that would have to supply genuinely new information at this arrow.

This is not a mature N2[2], general-branch, U, or B proof, and no whole-problem blueprint has been submitted. A future complete candidate would require two fresh nonauthor full-chain rebuilds organized by the coordinator; none is claimed here.

| Target | P001 state |
|---|---|
| N2[2] | OPEN; arbitrary complete rank-two analytic-outer case remains, with all source/normal zeros retained |
| U | OPEN; no original full-class uniqueness proof |
| B | OPEN; no original-plane equal-data different pair |
| Certified near-root | NONE |
| General N2 | OPEN; (3.1)--(3.4), (4.1)--(4.5), and (6.1) are necessary relations without a rank restriction |
| X2 | UNCHANGED; no identification or removal of hidden fluid |
| X0 | UNCHANGED; no new completion |
| M | UNCHANGED; old R005 C same-source/same-S/original-mu scope retained |

## 8. Reproduction, dependencies and limits

Reconstruct (2.1)--(2.2) with the stated normals and 2D normalization; insert the actual translated outgoing field to verify (3.1)--(3.7). Check (3.8) by finite expansion and the Vandermonde argument. Apply the distributional source equation to B_0 to obtain (4.1), Fourier transform both actual source sheets for (4.2), and test against a compactly supported autocorrelation for (4.4). The sign and cost follow from continuity and the displayed full-source derivative bound. These are exact analytic calculations, without a finite-output approximation.

For the diagnostic, use the complete Fourier decomposition, the interval variational comparisons, endpoint ODE uniqueness, and the displayed convergent J1 series. The exact-rational companion script checks only the listed scalar inequalities; it is not a spectral solver, forward-response computation, or independent audit. Its one attempted invocation returned empty output and produced no stdout artifact. Execution success is therefore NOT established and no computational check is marked passed. The analytic proofs above carry the inequalities independently; the script and actual failure are retained for reproduction.

For the continuation branch, check the blow-up h(x,xz), its simple directional root, and the analytic implicit step before using any conformal coordinates. Then apply the chain rule to BOTH W and R, verify the curvature formula, and retain every term of the cutoff lifting in (6.6). No boundary point is deleted and no analytic approximation of the original geometry is made.

Local carrying sources are the exact original problem, current task contract, R001_FULL_SOURCE, and the standard forward/regularity facts reconstructed above. R016 C001, P001, P002 and MAIN003 are read for scope and failure avoidance, not as new acceptance. R001 geometry and errata were read for the broader branch boundary; no general X2 theorem is being carried through this nested calculation. READ_LEDGER gives the actual bytes/read scopes. The failed paper download and initial file-location errors remain explicit. No prohibited memory/search service, role, nested model, Git/Goal action, old replay, or approval change occurred.

Terminal stage verdict: **CHECKPOINT**. This frozen stage return is not round completion.
