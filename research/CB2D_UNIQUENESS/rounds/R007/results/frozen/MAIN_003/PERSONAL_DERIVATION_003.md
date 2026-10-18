# R007 MAIN 003 — actual cut transition, affine periods, and the remaining source attack

Date: 2026-10-18. Same native main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; same problem cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY. This is new author mathematics, not a nonauthor review. Earlier numbered results are immutable.

This working proof records the first global attack promptly. The second synthesis will be appended only after the coordinator supplies the frozen B002 and final-version C report. The current derivation is AUTHOR_RESEARCH; no branch exclusion or verified level is claimed.

## 1. Exact object and version boundary

Assume the original hypothetical strictly nested equal-data pair. Write A=D_+\cl(D_-), U=U_- on its original exterior, q_j=partial_nu_j U_j on the two COMPLETE walls, p=exp(lambda z+eta w), lambda eta=-kappa, kappa=k^2/4. The phases are u_q=U and u_barq=U#, whose physical values are U and conjugate(U). Only U-p is outgoing. No second physical illumination is introduced.

The original normalized S and its canonical total-log lift are those of R002 M004, based on the actual outer zero germ. The original disk angular measure is unchanged. R005 C is used only at its inherited scoped audit level: under this pair, the SAME source/S/original mu have mu(Mixed)>0. It does not remove corners.

A002 FINAL is SHA256 113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21, 36141 bytes. I fully read it in two consecutive ranges. R1's source report d24c88748fe0754c781dcdc5558c07fa376d9334927cc062fa0848619b02c1da instead binds the EARLIER d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc, 28087 bytes. Its scope does not certify the final Hartogs proof, density reconstruction or reflection addition. The calculations below reconstruct the parts used; their present use is author reasoning.

The complete sources retain

    U_f = p_f - integral E_f(t_a) f(a) ds
          + (1/(4 pi)) integral J(t_a)[ell_z(a)+ell_w(a)] f(a) ds,
    t_a=(z-a)(w-bar a),       J(t)=sum (-kappa t)^j/(j!)^2,
    (p_q,E_q)=(p,E),         (p_barq,E_barq)=(p^-1,E-iJ/2).

For each wall, A002's specified fixed-cut references give U_f=X_f+Y_f: X is entire in z on a refined exterior w cover, Y entire in w on a refined exterior z cover. I checked the entire-coordinate domain step: the full ii identity glues C_f+Z_f^i=-W_f^i on (D x C) union (C x D*); the two Taylor bounds at radii (r,R),(R,r) give |a_mn| <= sqrt(M1 M2)(rR)^(-(m+n)/2), hence an entire common part. This is extension of source components, not filling S.

The actual equal whole-wall periods B_{-,f}=B_{+,f}=B_f, B_f=integral J(t_a)f ds, cancel in the differences. Their equality on a true common exterior lift and the Cauchy-contour construction then give

    X_{-,f}-X_{+,f}=K_f,       Y_{-,f}-Y_{+,f}=-K_f,                  (1.1)

with K_f entire Helmholtz. K here is A002's transition, NOT the historical source-action constant T-A. No assertion K=0 follows from separate square-root exponential growth.

The important question is whether (1.1), its two correlated phases, and the actual source determine an additional incompatible global condition on S. The next sections compute the transition itself before testing this.

## 2. A base-point variation calculation with every endpoint retained

Let u solve u_ab+kappa u=0 in the actual complex neighborhood of a physical path in A. For fixed field point (z,w) put

    R(a,b;z,w)=J((z-a)(w-b)).

This solves the same Helmholtz equation both in (a,b) and in (z,w). Fix actual finite characteristic paths and their lifts. At a base (a,b) define

    X^[a,b](z,w)= (1/2)u(a,b)R(a,b;z,w)
                 + integral_b^w J((z-a)(w-v)) u_b(a,v) dv,
    Y^[a,b](z,w)= (1/2)u(a,b)R(a,b;z,w)
                 + integral_a^z J((z-v)(w-b)) u_a(v,b) dv.           (2.1)

Their sum is the complete Goursat formula for u. Indeed tJ''+J'+kappa J=0 and J(0)=1 verify the PDE and characteristic data; zero-data coefficient recurrence verifies uniqueness. The factor 1/2 splits the base value, rather than assuming this value zero in the open annulus. The original plane and all source remainders are inside u.

Hold (z,w) fixed. In a local base-point chart the derivative of the first integral with respect to a has integrand

    R_a(a,v)u_b(a,v) + R(a,v)u_ab(a,v)
      = partial_v [R_a(a,v)u(a,v)],

because R_ab=-kappa R and u_ab=-kappa u, with no division by u used. At v=w the factor R_a=0. Thus its endpoint contribution is -R_a(a,b)u(a,b). Differentiation in b instead retains the moving LOWER endpoint -R(a,b)u_b(a,b). Consequently

    partial_a X^[a,b] = (R u_a-u R_a)/2,
    partial_b X^[a,b] = -(R u_b-u R_b)/2,
    d_base X^[a,b] = alpha_u/2,                                    (2.2)
    alpha_u=(R u_a-u R_a) da-(R u_b-u R_b) db.

One also has d_base Y=-alpha_u/2 since the sum is the fixed u(z,w). Direct exterior differentiation gives

    d alpha_u = -2(R u_ab-u R_ab) da wedge db = 0.                  (2.3)

This is not a homogeneous-test claim for p h with variable h: here R and u separately solve the homogeneous equation, whereas L(ph)=4 eta p h' in the earlier convention is still nonzero. No prior forcing or ambient volume term is erased.

Every step of (2.2) is local on legitimate analytic path neighborhoods. Integration along a finite chain transports it on the actual refined lift. It gives an open-path ENDPOINT DIFFERENCE, not zero.

## 3. Actual source formula for the entire two-wall transition

Choose the fixed cut points a_- on Gamma_- and a_+ on Gamma_+, and a finite piecewise smooth physical connector chi from a_- to a_+ through A, transverse at its endpoints. Such a connector exists for the original strictly nested smooth Jordan pair. It is not a path in S and is not asserted to be one. On chi use b=bar a and the right normal n_chi=-i da/ds. Then

    alpha_u|chi = i [R partial_n_chi u-u partial_n_chi R] ds.        (3.1)

At an original zero wall base, u(a,bar a)=0. The specified zero cut-side traces of the A002 references are X_j(z,bar a_j)=0 and Y_j(a_j,w)=0. Formula (2.1), taken from the physical side on that fixed cut lift, therefore agrees with X_j,Y_j. To justify the inner endpoint limit, first keep the field variables in compact genuine exterior charts; N2b's complete logarithmic/Cauchy traces give the required one-sided limits, and the integration-by-parts version of the characteristic formula uses continuous endpoint data. Take this limit before extending the entire coordinate. Equality then propagates by holomorphic uniqueness. At the outer endpoint U already has its actual physical analytic neighborhood. No analytic inner wall or density was assumed.

It follows from (2.2), with the two endpoints in their order, that for chi-compatible refined references

    K_f(z,w)= -(i/2) integral_chi
          [J((z-a)(w-bar a)) partial_n_chi u_f(a)
                -u_f(a) partial_n_chi J((z-a)(w-bar a))] ds.         (3.2)

For references whose prescribed initial paths differ from chi's transport, the EXACT statement is

    K_f=K_f^[chi]+(i ell/2) B_f,                                   (3.3)

where ell is the integer obtained by comparing those actual coordinate lifts. It is common to the two full phases; it is never selected to cancel a value. A change of fixed source cut additionally carries its actual entire partial-arc terms. Formula (3.2) means the compatible convention ell=0, not that every prechosen convention has ell=0.

All integrands in (3.2) are entire Helmholtz functions of (z,w). The finite physical path and smooth actual Cauchy data give uniform compact bounds, so integration proves this independently of A002's cross-domain extension. Reflection gives

    K_barq = -K_q#,                                                (3.4)

on exchanged compatible paths: J#=J, physical u_barq=bar u_q and the prefactor -i/2 conjugates with the opposite sign. Equation (3.3) obeys the same rule because B_q#=B_barq. This reconstructs the reflection relation as author reasoning; it is not covered by R1's earlier-version report.

The fixed coefficient-one incident field appears explicitly upon substituting u_q=p-S_-q_- on chi:

    K_q^[chi]
      = -(i/2) integral_chi [J partial_n p-p partial_n J] ds
        +(i/2) integral_Gamma- q_-(b) integral_chi
              [J_a partial_n_a Phi_k(a,b)
                   -Phi_k(a,b) partial_n_a J_a] ds_a ds_b.          (3.5)

Here J_a=J((z-a)(w-bar a)). Phi_k is the COMPLETE original outgoing kernel E-J Log/(4pi), not a leading singular part. At the inner endpoint the local first derivative bound O(1/|a-b|) is integrable over the two transverse path/source parameters, and the logarithm is integrable as well; the double integral is legitimate. One can alternatively take a truncated connector and its actual smooth-field limit. The reflected formula uses E^c and bar q_-, not a new incident experiment.

The second wall is indispensable to the identification: its actual zero endpoint and actual outer Cauchy germ identify the second prescribed splitting and its q_+. We do NOT substitute p-S_+q_+ for U inside D_+; that integral is its own zero interior branch. The full inner field on chi is original physical U_-.

### True path changes

For a positive physical loop in A winding once about D_-, Green's formula and U=0 on Gamma_- give

    integral_loop alpha_u = i integral_Gamma- J q_- ds = i B_f.     (3.6)

The normal on the positive inner source curve is the material-to-fluid normal, matching (3.1). Therefore changing chi by that loop changes K^[chi] by -i B_f/2. To describe the same prescribed K in (3.3), ell increases by one. The period is not zero: B_q=-H is nonzero for the original source (zero far field would leave the nowhere-zero unit plane on a zero wall). Both walls have the SAME period, which is why their difference is entire and single valued.

This is the explicit actual-source content of the transition. It is a representation and a period accounting result, not a new positive source estimate. The opposite original planes and all full source moments remain, but they do not make the finite cut integral sign definite.

## 4. Restriction to the SAME S: the apparent global constraint cancels

Pull the characteristic components back to a refinement of the ORIGINAL S. For any closed loop in S let m_z,m_w be its coordinate windings. The canonical global log gives m_z+m_w=0; it does not give m_z=m_w=0. The exact component increments are

    delta X_{j,f}= (i m_w/2) B_f,
    delta Y_{j,f}= (i m_z/2) B_f.                                  (4.1)

On a physical positively oriented zero oval their windings are (1,-1). X consequently changes by -iB/2 and Y by +iB/2. The physical loop closes on the total-log lift, but its lift to the separate coordinate covers need not close. Thus neither component is a single-valued function on S to which a zero-period or compact maximum argument may be applied. Their differences K are single valued because the SAME B occurs on the two original walls.

On the actual zero graph,

    X_{-,f}=-Y_{-,f},        X_{+,f}^{cont}=-Y_{+,f}^{cont},
    X_{-,f}-X_{+,f}^{cont}=K_f,
    Y_{-,f}-Y_{+,f}^{cont}=-K_f.                                   (4.2)

The outer components in (4.2) mean the legally continued germ supplied by (1.1), on its actual paths, not the outer material's physical interior zero extension. Adding either line or subtracting the two zero equations cancels K identically. Reflection transports the SAME equalities to the exchanged point and reversed coordinate lift; it adds no sign at a mixed point.

At a regular z-mixed arrival (b(t),c), with the actual fixed integer n and the original cut P, the full trace is

    0=X_{-,f}(b,c)-(i/2) A_{-,f}(t;b,c)+(in/2)B_f(b,c),
    A_{-,f}(t;z,w)=integral_t^P J((z-gamma(s))(w-bar gamma(s)))f(s)ds.

Substituting (3.2)-(3.3) gives, with ALL terms,

    X_{+,f}^{cont}(b,c)+K_f^[chi](b,c)
       +(i(ell+n)/2)B_f(b,c) = (i/2)A_{-,f}(t;b,c).                 (4.3)

This is exactly the old actual trace expressed through the outer component and the computed connector. It contains two correlated original phases, the entire regular reference, the complete lower-end source history and actual integers. Formula (3.4) does not change its right side into a modulus square. Differentiating (4.3) reproduces the full moving lower endpoint and the unchanged complex residual; it cannot supply an extra equation by being counted a second time.

The fixed planes do prove the complementary ray asymptotics and constant phase independence in A002. Those estimates fix one exterior coordinate, one sheet and one sector. On S both coordinates and the refinement may vary; compact mixed contacts are not at infinity. No such ray is proved to lie on S. There is no valid step from those estimates to K=0, absence of (4.3), or a bound on original angular measure.

**First attack's failed implication:** the source-specific entire transition and its reflected companion impose a second independent zero equation beyond the already complete two-phase trace on S. Equations (4.2)-(4.3) show its cancellation exactly. This is not a claim that the full source system is freely realizable or that M is false.

## 5. Distinct physical-source synthesis with C002, before using B's pending result

C002 keeps the compact physical difference h=W_--W_+=U 1_A and its full source sigma=q_- ds_Gamma- -q_+ ds_Gamma+. It derives

    (Delta+k^2)h=sigma,
    sigma_hat(zeta,beta)=(k^2-zeta^2-beta^2) h_hat(zeta,beta).        (5.1)

The complete observed angular jet gives the tangential characteristic restrictions. At zeta=k the second transverse moment is already its first observation derivative. In particular

    f''(0)=-k partial_zeta sigma_hat(k,0)
                       +k^2 partial_beta^2 sigma_hat(k,0)
           =2k^2 h_hat(k,0)-2k^2 h_hat(k,0)=0.                     (5.2)

I recomputed both signs; this is not differentiation of the incident direction or frequency. Its inhomogeneous compact transverse inverse retains h, both ray conditions, tangencies and all hidden-fluid contributions in the nonnested version.

The connector formula now identifies what the entire transition is measuring:

    K_q^[chi]=-(i/2) integral_chi [J partial_n h-h partial_n J]ds,  (5.3)

where the traces are taken INSIDE A before zero extension. The old off-characteristic quotient h is therefore still present in the new characteristic transition. Neither equality of all observed on-shell moments nor analyticity of K eliminates this cut functional. A path loop surrounding just the inner source has B_-, although the complete two-wall difference has B_--B_+=0. Confusing those two cycles would delete precisely (3.6).

This is a real comparison of the actual objects, not an arbitrary density model: h is the same original physical field in A, and (3.5) still fixes its coefficient-one source realization. It reveals why combining the two COMPLETE representations has not supplied an unpaid normal Fourier datum or a sign on (4.3). The source cut sees a partial spatial cycle; the observed equality sees the whole compact source difference.

This is not a rerun of MAIN_002's spectral cross term. That calculation has already retained its outer trace and found exact cancellation at a true zero wall. Here the new object is the actual A002 transition and its physical connector representation. Neither calculation is an exclusion.

## 6. Proof status and pending confluence

The new connector derivation and its comparison with C002 are AUTHOR_RESEARCH and have not been independently reviewed. Their weakest dependency is the precise fixed-cut/path matching at the endpoint, addressed by (3.3); an unidentified integer must remain unidentified, never assigned zero. No claim is made of a global scalar primitive, finite sheet degree, proper projection, compact filling, analytic inner wall, or an original-mu estimate.

The original forcing identities remain unchanged: V_h has forcing -h' U_w in characteristic normalization; (Delta+k^2)(ph)=4 eta p h'; d alpha(U,ph)=2 eta ph' U dz wedge dw in the historical alpha convention. Their ambient volumes/cuts/end terms are retained. The present alpha in (2.2) is explicitly defined and homogeneous in BOTH entries, so its zero exterior derivative does not waive those other forced terms.

Chronology of this saved intermediate section: at its initial write B002 and C's final-version reference review were pending. They have subsequently been supplied, hash checked and fully read; sections 8-10 below record the later synthesis. No earlier report or first-report timestamp has been changed.

## 7. Stronger actual-source restriction on K: an analytic angular density

This is a further calculation using the original source, not a conclusion from separate-coordinate growth alone. For real unit observation omega define the connector functional

    G_chi(omega)=integral_chi exp(-ik omega.a)
                         [partial_n U(a)+ik(omega.n)U(a)] ds,
    C_chi,ell(omega)=G_chi(omega)+ell F(omega).                      (7.1)

The entire J angular identity, proved by expanding the exponential and retaining equal characteristic powers, is

    J((z-a)(w-bar a))=(1/(2 pi)) integral_S1
        exp[(ik/2)(omega_bar z+omega w)] exp(-ik omega.a) d omega.

Insert this into (3.2)-(3.3), differentiate in the physical source variable before integrating, and apply Fubini on the finite path and compact angular circle. The result is the exact representation

    K_q(z,w)=-(i/(4 pi)) integral_S1
          exp[(ik/2)(omega_bar z+omega w)] C_chi,ell(omega) d omega.  (7.2)

No kernel remainder is dropped: (7.2) represents the transition AFTER its full-field connector derivation (3.5), not a replacement of Phi by J in the original field. The coefficient C depends on the complete actual U. Its dependence on the observation angle is entire after complexifying that angle, because the path is finite and its source coordinates and Cauchy data are bounded. Thus this specific K is a Herglotz field with an analytic angular density, a stronger paid statement than an arbitrary entire Helmholtz field of separately bounded growth. This is a mathematical representation of an already determined transition, not an auxiliary physical scattering experiment.

For a positive extra loop, Green's formula gives G_loop(omega)=integral_Gamma- exp(-ik omega.a)q_- ds=-F(omega). Accordingly chi -> chi+loop, ell -> ell+1 leaves C_chi,ell and (7.2) unchanged. This checks the actual period convention again. The companion coefficient is C_barq(omega)=overline(C_q(-omega)) on exchanged compatible paths, so (7.2) yields K_barq=-K_q# with both phases retained.

### The original unit plane contributes an exact endpoint term

Write U=p+s using only the original scattering solution. Let e=J_rot d and omega(theta)=cos(theta)d+sin(theta)e. The normal is the right normal of chi. For theta not 0 modulo 2pi,

    G_chi^p(theta)
      =ik integral_chi (d+omega).n exp[ik(d-omega).a] ds
      =-cot(theta/2){exp[ik(d-omega).a_+]
                              -exp[ik(d-omega).a_-]}.              (7.3)

To verify the sign, J_rot(d+omega)=cot(theta/2)(omega-d), while
(d+omega).n=J_rot(d+omega).tau. Thus the integrand is minus cot(theta/2) times the tangential derivative of the displayed exponential. Its removable limit and opposite-direction value are

    G_chi^p(0)=2ik e.(a_+-a_-),             G_chi^p(pi)=0.           (7.4)

These are fixed coefficient-one data, not adjustable amplitudes. Their coefficient would change for a changed incident field; no such field is introduced. The complete density in (7.2) is

    C_chi,ell = G_chi^p + G_chi^s + ell F.                          (7.5)

G_chi^s is the original outgoing scattered-field connector and cannot be removed. In particular evaluating (7.5) at the incident or opposite observation direction does not annihilate it. The outer and inner endpoint conditions s(a_j)=-p(a_j) do not prescribe the connector's normal Cauchy integral. They therefore do not turn (7.4) into a sign, a nonzero value of K on every common component, or an original-mu estimate.

### Full-wall pairing test

Since K_q has the SAME representation (7.2) on both original physical walls, the actual source Fourier identity gives

    integral_Gamma_j q_j overline(K_q) ds
       =-(i/(4 pi)) integral_S1 F(omega)
                              overline(C_chi,ell(omega)) d omega,
       j=-,+.                                                     (7.6)

Here conjugation is taken only at physical points, so Fubini and the original source transform justify it. The two values are IDENTICAL. In general the right side is a complex cross pairing, not a norm. Even if a special coefficient made one a positive quantity, their difference would still be zero. Thus (7.2) pays an actual angular source class for K and (7.3) isolates its original single-plane contribution, but neither supplies the desired source incompatibility.

The exact remaining quantity for this mechanism is G_chi^s together with its actual deck correction. It is linked to (4.3) through (7.2), not determined by the local zero trace at two cut points. No positivity of mixed-point #, no angular auxiliary incidence, and no deleted current circulation enters this test.

## 8. Confluence with C's post-freeze anchor calculation

After the preceding derivation was saved to native memory, the frozen C_REFERENCE_003 packet was supplied and read. Its independent report has SHA256 5925d338eba523ad6cf97834d11bb4e2275df3ffc461ee57edc66bcf4792e63a and binds the FINAL A002. Its separate SOURCE_ROUTE_ASSESSMENT_003 is C-authored work written after that freeze, not part of its independent acceptance.

I reconstruct the anchor argument directly. Put a=a_+ and use the actual inner references at the compatible physical lift:

    g_f(z)=X_{-,f}(z,bar a),       h_f(w)=-Y_{-,f}(a,w).

Both are entire in their displayed variable. The original physical zero gives g_f(a)=h_f(bar a). Entire Goursat uniqueness yields

    K_f(z,w)=g_f(a)J((z-a)(w-bar a))
       +integral_a^z J((z-v)(w-bar a))g_f'(v)dv
       +integral_bar a^w J((z-a)(w-v))h_f'(v)dv.                    (8.1)

The actual outer-cut zero traces X_+(z,bar a)=0,Y_+(a,w)=0 identify these as the true transition's characteristic data. The identity first holds by boundary limits of the common exterior comparison; it then holds everywhere because K is entire. This proves agreement of (8.1) with (3.2)-(3.3), not an independently chosen transition.

The same construction (8.1) can be made at ANY actual physical zero point a of the inner field in G_-. A connector from the inner cut to that point gives (3.2), with the same endpoint calculation, angular representation and prescribed path periods. This observation does NOT construct an outer closed zero wall or an outer physical source. It shows that the entire/reflected/Herglotz nature of this reanchoring field alone has not yet used the whole outer wall as an additional exclusion input.

For completeness, carrying the outer anchor along its entire ORIGINAL zero wall gives, from (2.2),

    d K^[a]/ds = -(i/2)J((z-a(s))(w-bar a(s))) q_+(s)              (8.2)

on the continuously transported refinement, with the inner reference fixed. At the end of a full turn the change is -iB_+/2. It is precisely the permitted opposite component period, not a failure to close the physical total-log loop. The inner-cut variation has the opposite sign and the actual q_-; B_-=B_+ matches the two periods. Thus using EVERY source point rather than only the anchor reproduces the full actual q_+ source arc and does not eliminate it. No density or wall has been declared free.

The extra source-class test proposed in C's note also has an exact outcome when applied to this actual setting: at an interior z0, the boundary trace of X_f obeys the full backwards Volterra inverse recovering f. Substituting the SAME f already used to construct X_f returns that same f. This can reject a surrogate endpoint solution whose analytic reference was independently prescribed; it is not a new estimate on the actual collar. The actual germ on the connected exterior cover determines its one-sided trace uniquely. The unresolved question is crossing/regularity or incompatibility of that trace with the full moving history, not one-sided determinacy.

Novelty boundary: the angular J identity and the fact that fixed compact J-source integrals produce regular Herglotz fields are old basic source facts. A targeted native-memory screen also flags prior R002 fixed-source/Hardy transition work; that unsupplied full chain is not imported here. No generic Hardy-class theorem or novelty claim over that chain is made. This stage's added calculation is the explicit ACTUAL transition coefficient (7.1)-(7.5), its connector/path convention and fixed-unit-plane endpoint term, followed by the demonstration that these do not add an independent source-exclusion equation.

C's final-version review also qualifies A002's sentence after (2.5): a germ DOES determine the known-domain continuation and its one-sided trace; it need not continue through the smooth source boundary. I adopt precisely that qualification. The quotient comparison is used only in the division-free form (|A|+|B|)|Delta| >= |q||d|; its divided version requires |A|+|B|>0 and its determinant implications require q!=0. A's A003 addendum and R1/C's version-bound reports agree on this algebra, but no new whole-branch audit is thereby supplied.

## 9. Full synthesis with B002: genuine local reflection and a tested singular prolongation

B002 arrived frozen at 16:47:10.960782Z according to the supplied readiness record. Its full 500-line proof, SHA256 8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb, was then read. Its new theorem is AUTHOR_RESEARCH; neither R1's A001 review nor C's A002 review independently reviews B's argument. I reconstruct its substantive mechanism here before attempting a different critical-sector calculation.

### 9.1 The paid nondegenerate mechanism

At the same actual collar write X(z)=(z,phi(z)), v=X', and take the full two-component fixed-field histories F_t from (4.3). They include the original regular reference, the original fixed cut, complete moving arc and actual integer. Define C_t(eta)=overline(F_t(bar eta)) and Y(t)=(bar b(t),bar g(t)); C is an auxiliary conjugated analytic history, not same-point conjugation of U# at a mixed point. Put Pi=[[0,1],[1,0]] and L=DF(X)v. Actual endpoint differentiation gives f/tau=2iL, f=(q,bar q). The holomorphic history system is

    dF(xi)/dz = -J((xi_1-z)(xi_2-Y_1)) L,
    dC(eta)/dz = J((eta_1-Y_1)(eta_2-z)) Pi L,
    dY/dz = -[DC(Y)]^{-1} Pi L.                                  (9.1)

Its initial inverse exists precisely when D=det DF=-i Delta/(2 tau) is nonzero. On fixed bidisks, evaluations DF(X), DC(Y) and their state derivatives are bounded by Cauchy estimates with a positive distance to their boundaries. Thus (9.1) is locally analytic and Lipschitz on the product of two H-infinity history spaces and C^2; it is not an unbounded derivative operator on H-infinity. No moments have been truncated.

A small smooth one-sided cap is simply connected and quasiconvex. Primitives of bounded holomorphic functions, normalized at the boundary initial point, satisfy ||P G||<=Cr||G||. Picard contraction for sufficiently small r constructs a holomorphic state continuous with its first derivative to the source edge. Its boundary trace and the actual histories solve the SAME real-parameter ODE, including both complex residuals; local Lipschitz uniqueness identifies them. In particular Y_1(b)=bar b and Y_1'(b)=bar tau/tau !=0. The inverse of this one-sided holomorphic reflection defines the opposite-side Schwarz function; matching traces glue by Morera. The same construction with Y_2 extends phi. This pays analytic wall/graph continuation for Delta!=0 without assuming it initially.

All these radii depend on the actual point, full histories and inverse determinant. The source phases and their arriving integers are retained; the analytic continuation of the physical field supplied by A001 is not its zero interior source branch. I find a substantive local author proof here, not just the old principal symbol or B001 real ODE. Its independent check remains outstanding.

### 9.2 A first singular prolongation using the full original histories

I test whether the new analytic state, combined with the complete source forcing, removes the rank-one sector. This is a concrete further calculation, not an assertion that a positive-measure set is an arc.

Use field variables x=(x1,x2) in a frozen history and put

    M(t)=D_x F_t(X(b(t))),       D(t)=det M(t),
    v=(1,phi'),                L=Mv=-i f/(2 tau).

Define partial_z along the source path as tau^{-1}d/dt for this calculation; this notation does not presume holomorphic continuation of the parameter. Differentiating the first line of (9.1) at the actual field root and using J'(0)=-kappa gives

    (1/tau) dM/dt
       = D_x^2 F_t(X)[v, .] + kappa(g-bar b) L e_1^T,
    (1/tau) dD/dt
       = grad_x(det D_xF_t)(X).v + kappa(g-bar b)D.                (9.2)

The last equality uses adj(M) M = D I and v_1=1. In particular it is valid at rank one without division by D. In the reflected state the corresponding exact formula is

    (1/tau) d[DC_t(Y)]/dt
       = D_eta^2 C_t(Y)[Y', .]
                         -kappa(Y_2-b) Pi L e_1^T.               (9.3)

At a good rank-one Delta=0 point, Pi L is in image DC by actual conjugacy. Its rank-one kernel therefore remains, and the explicit source term in (9.3) contributes zero to the determinant derivative. This confirms B's undetermined reflected-coordinate direction rather than repairing it.

The original Helmholtz equation supplies a sharper check of (9.2). Write A=Q_q, B=Q_barq, h=B/A along the actual S, with A!=0 and phi'!=0 in this calculation. This is a local good block only. Since both full phases vanish on S, U_zw=U#_zw=0 there and

    B_w-h A_w = A h'/phi'.                                      (9.4)

Here h' is the actual holomorphic z derivative on the exterior graph. At a Delta=0 contact put r(t)=bar q(t)-h(b(t))q(t), so r=0. The exact full-field/source-trace derivative is

    (U_f)_z=P_f+i f/(2 tau),
    (U_f)_zz=(F_f)_zz
       -i kappa(g-bar b)f/(2 tau)
       +i (f/tau)'/(2 tau).                                     (9.5)

The prime in the last term means d/dt. It follows by differentiating the first line along the actual graph; the moving-endpoint term is partial_t P_f=-i kappa(g-bar b)f/2 and F_zw=-kappa F=0 at the root. Thus no regular remainder or lower endpoint has been discarded.

Using the differentiated common-zero equations and (9.4), subtract the two instances of (9.5). With P=P_q=-phi' A-iq/(2 tau), the result at r=0 is

    (F_barq)_zz-h(F_q)_zz
                  =P h' - i r'/(2 tau^2).                       (9.6)

Indeed U#_zz-hU_zz=-(phi')^2(B_w-hA_w)=-phi' A h', and
(bar q/tau)'-h(q/tau)'=q h'+r'/tau. These are the exact terms that a homogeneous treatment of U#-hU would lose.

Now differentiate the frozen determinant in the field variables. At its zero root the mixed field derivatives vanish. At Delta=0 one has P_barq=hP, so

    grad_x(det D_xF_t).v
       =-A[(F_barq)_zz-h(F_q)_zz]
                          +phi' P[B_w-hA_w]
       = i A r'/(2 tau^2).                                     (9.7)

But Delta=-A r and D=i A r/(2 tau); hence the right side is exactly (1/tau)dD/dt at r=0. The apparent first critical-history compatibility is the derivative of the already imposed actual source mismatch, not a new equation on q.

If a point is an accumulation point of the measurable Delta=0 set, differentiability makes dD/dt=0 there. Equation (9.7) then says r'=0 there, which is the same elementary derivative consequence. No interval of zeros is inferred. Conversely a nonzero frozen critical gradient does not by itself forbid this: the actual v may be tangent to its critical set. Assuming a fold inverse, a uniform singular-value bound, or analyticity of the whole source arc would introduce an unpaid hypothesis.

This calculation keeps the nonzero h' forcing and the complete moving endpoint. It specifically defeats the proposed FIRST prolongation repair of the rank-one system. It does not prove that all higher or global source mechanisms must fail, does not establish a nonphysical density model, and does not eliminate any original-mu sector.

### 9.3 What local continuation does and does not do to the original measure

On each actual good collar, split its original measurable arrival set into Delta!=0 and Delta=0. B's theorem supplies a continuation germ at every point of the first part; (9.7) does not remove the second. An extension beyond the original product is not a change of the original S or disk covering, so even the first part can retain positive original mu according to all presently proved statements.

For a legitimate future global crossing test the current identity must be used as an OPEN-path identity, not closed by the new local reflection:

    integral_c T omega =
         W_T(c(1))-W_T(c(0))
         -(i I_T/(2 pi)) Delta_c log(z-a0),
    I_T=integral_Gamma- q_- T ds=integral_Gamma+ q_+ T ds.          (9.8)

It holds for the old entire homogeneous tests on their actual valid paths. A collection of local collar crossings does not prescribe their return endpoints, cycle windings, other source faces or corner/infinity exits. The actual original-mu distribution of those exits has not been determined. Equation (9.8) is inherited, not a new conservation theorem or a new estimate. For T=ph the forced volume term instead remains; it cannot be substituted into (9.8) as homogeneous.

## 10. Completed stage scope and the single remaining source-exclusion arrow

All three formerly pending frozen packets have now been supplied and read: A_RESPONSE_003, C_REFERENCE_003 and B_002. This completes the promised mathematical confluence, not the entire R007 round. The separate CONFLUENCE_002 binds the actual versions and review limits.

The strongest new candidate supplied by this batch is B's complete-history reflection theorem at Delta!=0. The strongest new MAIN calculation is the actual connector/angular formula (3.2)-(3.5),(7.1)-(7.5) for the two-wall transition, with explicit original-unit-plane contribution, true periods and full scattered remainder, followed by its global and singular-history tests. These are AUTHOR_RESEARCH. The main is not a new independent reviewer of the author work being synthesized.

Exactly one first open arrow toward M is retained:

    the complete ORIGINAL two-wall source system, on the SAME S and
    ORIGINAL mu, excludes its positive-mu mixed-arrival witness,
    including both the continuable Delta!=0 and rank-one Delta=0 sectors.

Neither side of this combined coverage debt may be silently deleted. Corners may coexist. General N2 would require this arrow plus the exact original entrance and R005 C; X2 remains separate. No complete M/N2 or original-problem blueprint exists.

The next decision is to freeze B002's genuinely new local-history theorem, its exact A002/A001/collar dependencies and the above nondegenerate-versus-singular limitations for a fresh scoped nonauthor reconstruction and nonleading route assessment within the CURRENT R007 window. This is a bounded review of an actual new proof, not symbolic acceptance, not a full-M review, not automatic round termination, and not permission for another round. If the reconstruction changes the source/cap/ODE/reflection argument, its repaired theorem remains author work until checked. The coordinator owns that decision and capacity.

Reproduction: read the hash-bound full source references and B002; recompute (2.2), the physical normal sign (3.1), the actual loop (3.6), the angular integral and plane endpoint (7.2)-(7.4), and the endpoint derivative (9.5). The failures are exact cancellations, not numerical evidence. All source E/J/log terms live in the original fields or histories; all original resonance spaces and hidden fluid remain untouched.
