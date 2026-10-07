# B2 A-torus counterattack: the actual correlation leaves a wall moment

ONE bounded author attempt after convergence, in the same B2 context. Exact object and initial endpoint are those of A2/001 and A2/012, read FULL. M007's supplied thin-shell calculation excludes that particular endpoint; it is NOT a premise excluding arbitrary (a,b). No new geometry or spectral count is introduced here.

Fix original k>0, L=4/k, p=exp(ikz), coefficient one, and

    D(a,b)={(rho-L)^2+(z-b cos(3phi))^2<a^2}, 0<a<L.

Every equation below is on the actual own exterior of its named member. The physical field is U=p+s, all true walls are zero, and only s is outgoing. Complete spherical/angular tails remain. Far fields use s=e^(ikr)f/r+O(r^-2); the 1/(4pi) in the reciprocity formulas below matches this convention.

## 1. Honest parameter scope

The derivation is valid along any compact smooth finite path of the same family with a bounded away from 0,L and with all materials/cutoffs inside a fixed Sigma. For definiteness one possible analytic control range is

    1/(8k)<=a<=31/(8k),  |b|<=1/(8k), z0=tau=0,
    Sigma=partial B_(10/k).

All such materials satisfy rho<=63/(8k), |z|<=4/k, and so are inside Sigma. Smooth axial cutoffs may be one throughout those walls and supported in rho<8/k, |z|<5/k, away from the axis. This is an exact operator/geometry range, NOT a claim that this whole range survives every old exclusion. No nonscreened near-root or inverse is supplied. M007's specific endpoint is outside this example box, and its proof is not extrapolated to it. No additional eigenvalue/count calculation is performed. The source-correlation obstruction below occurs before any useful estimate can be asserted on a separately certified nonscreened subset.

## 2. Exact global cutoff cancellation at the actual physical source

Let h be a REAL smooth compactly supported function equal to cos(3phi) on a collar of the current whole wall. It includes the genuine radial/axial cutoff transitions used for the ambient shear. The instantaneous physical velocity is X=h e_z. Define

    P=partial_z-ik,
    T=(ik-partial_z)U=-P s,
    C_h=2 grad h dot grad+Delta h.

The field T solves Helmholtz and is outgoing. Its full far field is ik(1-hat x_z)f. On the ENTIRE true wall,

    T|Gamma=-nu_z sigma,  sigma=partial_nu U.          (A1)

Here nu is material-outward. Let V be the actual Eulerian shape derivative for this velocity. Differentiating the zero-wall trace and using exterior uniqueness gives

    V=P_D[h T|Gamma],                                (A2)

where P_D is the full outgoing Dirichlet solver, not a chosen density.

The gauged material derivative is V-hT. The constant-coefficient commutator is exact for the FULL h, including h_z and all cutoff derivatives:

    [Delta+k^2,h]T=C_h T,
    (Delta+k^2)(V-hT)=-C_h T.                        (A3)

Its true wall trace is zero. Since h vanishes near Sigma, the compact gauge term -hT has zero outer trace; the ENTIRE radiation of the solved commutator source in (A3) is exactly the radiation of (A2). Thus cutoff forcing cannot be dropped or estimated as independent useful radiation. Its cancellation removes a coordinate term while retaining the genuine weighted boundary trace hT.

This conclusion is valid for the actual T, not arbitrary outgoing densities. It does not assert a bound of P_D[hT] by the known far-field multiplier of T.

## 3. The tempting F6 skew cancellation fails at the true wall

In the collar h=cos(3phi), the angular operator in A2 F6 is

    K=(6 sin(3phi) partial_phi+9 cos(3phi))/rho^2=-C_h.

On a complete periodic angular cylinder without a material boundary, K is formally skew-adjoint in physical volume measure. That observation tempts one to set the real pairing of K T with T to zero. It is invalid in the actual fluid: at fixed rho,z the fluid may not contain a whole angular circle, and the TRUE T has nonzero wall trace (A1). Zero-extending it through material would add a source.

There is an exact calculation with all cutoffs retained. Choose an outer integration sphere beyond supp h, so its boundary contribution is zero. The divergence identity

    Re[bar(T) C_h T]=div(|T|^2 grad h)

on the actual fluid gives, since its inner normal is -nu,

    Re int_G bar(T)(-C_h T) = int_Gamma |T|^2 partial_nu h. (A4)

All integrands with h derivatives have compact support. For the torus c=b cos(3phi), its actual normal from A2/001 has

    nu_z=sin chi/N,
    nu_phi=3b sin(3phi) sin chi/(rho N),
    partial_nu h=-(9b sin^2(3phi)/rho^2) nu_z.

Substitute the ACTUAL source trace T=-nu_z sigma:

    Re int_G bar(T)(-C_h T)
      =-b int_Gamma [9 sin^2(3phi)/rho^2] nu_z^3 |sigma|^2 dS. (A5)

This is a true-generated-load moment. No boundary density or phase has been chosen. Its weight changes sign with nu_z. The actual |sigma|^2 has no proved symmetry equating the two incident-facing halves. Therefore formal skewness supplies neither zero nor a definite sign. This calculation identifies the omitted physical term in the proposed cancellation; it does NOT claim the moment itself is nonzero for every (a,b).

The beta^2 P T term in A2 F6 also has physical boundary flux when paired with T. For a local coefficient g=|grad_perp h|^2, integration by parts produces both a true-wall g nu_z |T|^2 term and cutoff-transition terms involving partial_z g. Outside the cutoff-one collar the finite flow has h_z!=0 and further exact metric/gauge terms, so F6 cannot replace the whole B_Psi. No local quadratic expression is asserted to sign the global finite source.

## 4. Full-radiation test: the inherited translation zero is lost as a deduction

For a mathematical test direction -hat x, let U_{-hat x} be the same obstacle's total field for exp(-ik hat x dot x), and sigma_{-hat x}=partial_nu U_{-hat x}. This is an adjoint/reciprocity test solve, not an extra physical source or a control in the candidate. Green's formula for the outgoing Dirichlet solution of trace g, together with the outgoing-outgoing Wronskian cancellation, gives the exact full-angle identity

    (P_D[g])^infinity(hat x)=(1/(4pi)) int_Gamma g sigma_{-hat x} dS.

One direct derivation: the representation of P_D[g] gives (4pi)^-1 int[-partial_nu P_D[g]-ik hat x dot nu g] exp(-ik hat x dot y). Apply the zero outgoing flux identity against the scattered part of U_{-hat x}, whose wall value is -exp(-ik hat x dot y); the first term becomes g times that scattered field's conormal. Adding the incident conormal produces the displayed total conormal. No complex conjugate is inserted into this bilinear reciprocity identity.

With the actual g=hT=-h nu_z sigma,

    V^infinity(hat x)=-(1/(4pi))
       int_Gamma h nu_z sigma sigma_{-hat x} dS.      (A6)

For h=1 on the wall, V=T by uniqueness, giving the exact translation Ward identity

    -(1/(4pi)) int_Gamma nu_z sigma sigma_{-hat x} dS
        =ik(1-hat x_z) f(hat x).                    (A7)

At the forward direction hat x=e_z, its unweighted integral is zero. Multiplication by h=cos(3phi) cannot be passed through the actual boundary solver. A claimed inherited forward zero for the shear would require the additional specific physical relation

    I(a,b):=int_Gamma cos(3phi) nu_z sigma sigma_{-e_z} dS=0. (A8)

That relation is not implied by A7.

The SAME family gives a precise symmetry check using the TRUE source. The isometry S:(rho,phi,z)->(rho,phi+pi/3,-z) preserves D(a,b), swaps p with exp(-ikz), and preserves outgoing radiation. Uniqueness gives sigma_{-e_z}(x)=sigma(Sx). In wall coordinates S:(chi,phi)->(-chi,phi+pi/3). The product sigma(x)sigma(Sx) is S-even. The unweighted nu_z is S-odd, recovering A7's forward zero. But cos(3phi) is also S-odd, so the product cos(3phi)nu_z is S-EVEN. The exact symmetry does not cancel I(a,b). This keeps the actual cos/sin illumination relation; no free phase or asymmetric load has been inserted.

Equation A8 is an explicit source-dependent missing scalar moment before any proposed pointwise translation-factor cancellation can be claimed for the FULL shear radiation. It is not a proof that a general norm estimate is impossible. No nonzero value of I or of A5 has been fabricated. A useful norm/sign estimate on surviving parameters would have to control these actual moments (and all other directions), not just cite the factor 1-hat x_z in T's own radiation.

## 5. Finite change, radius interaction and every angular order

Let q(t)=(a(t),b(t)) be any actual smooth finite path in the allowed compact geometry range. At each t the original physical U_t, its sigma_t, and T_t belong to the CURRENT own fluid. On its whole wall the true normal velocity is

    v_n=[dot a+dot b sin chi cos(3phi)]/N_t.

The exact finite far-field difference is the integral of the complete outgoing derivatives:

    f_1(hat x)-f_0(hat x)=-(1/(4pi)) int_0^1 int_Gamma_t
              v_n(t) sigma_t sigma_{t,-hat x} dS dt.  (A9)

Using dS=a_t rho N_t dchi dphi, its integrand is

    a_t rho [dot a+dot b sin chi cos(3phi)]
           sigma_t(chi,phi) sigma_{t,-hat x}(chi,phi).

This is an exact finite response identity, not a small-amplitude expansion. Compact forward well-posedness justifies differentiability along a fixed smooth path; no quantitative inverse or gain is inferred. It pays the radius/shear interaction by using the actual fields at every t. In the sequential A2 construction, F6 must use the field AFTER radius expansion. Replacing it by the original T0 before that expansion would change A9.

Even the collar generators exhibit the interaction. With D_R=(rho-L)partial_rho+(z-c0)P and D_H=hP, one has [D_R,D_H]=-D_H in the cutoff-one collar. Their full cutoff extensions have the corresponding additional derivative terms. They are not two commuting independent source controls.

There is one useful exact countercheck at b=0: the ACTUAL field and radius derivative occupy the entire m=0 angular sector, while hT has only m=+/-3 and the axisymmetric Poisson solver preserves those sectors. The radius and corrugation derivatives are consequently orthogonal in a rotation-invariant complete H^(1/2)(Sigma) norm. Thus the shear cannot cancel the first-order radius response there. This is an old symmetry/derivative diagnostic, not a finite correction theorem; finite b introduces interactions through the actual sigma_t in A9. No polar degree is truncated, and at b!=0 C3 symmetry alone permits every m in 3Z.

The full outer residual and its desired gain are measured on Sigma. No small far-field norm is transferred backwards into H^(1/2)(Sigma). The inverse in A2 F4 remains the complete B_Psi^-1. In particular a sign for the trial pairing in A5, even if proved, would not be the residual pairing: the latter tests the source against B_Psi^{-*} TrSigma^* R, not against the translation solution T. No identity making those two physical/dual fields equal has been established.

## 6. Bounded attempt outcome and exact first unpaid arrow

The attempted useful mechanism was to inherit translation-field radiation cancellation through the gauged finite shear and use it to compensate the finite radius change. The global cutoff calculation A2-A5 and the actual forward moment A6-A8 show exactly where that deduction stops. The bulk formal skew cancellation leaves a nonzero-as-an-expression signed WALL moment of the actual plane response, and the translation's forward zero becomes a DIFFERENT, unproved weighted reciprocity moment. Finite radius change replaces both factors by actual changed fields. No sign, cancellation, nonradiating source or useful finite range bound follows from the existing correlation alone.

No new endpoint, no certified nonscreened near-root, no spectral retuning and no model/numerical estimate has been manufactured. The parameter family is not disproved. The earlier exact A2 endpoint remains excluded only by its own supplied thin-shell proof. This competitor has produced a precise source-level failure of the proposed automatic estimate, not a second main program or new terminal claim.

Exactly one first unpaid physical arrow: control the actual weighted full-radiation pairing in A9 (already including the scalar A8 and boundary moment A5) on a genuinely surviving parameter range strongly enough to pay a finite original-p residual correction, with the full inverse, cutoff, radius/shear interaction and all angular orders. A generic product of forward operator norms, arbitrary conormal densities or chosen two-phase port data would not pay it.

Evidence: AUTHOR_RESEARCH only; no nonauthor review, service submission, formalization, floating calculation, parameter scan, optimization, model test or new source call. Reproduce by differentiating the actual zero wall, applying the global commutator/divergence identities, checking S on the exact surface parametrization, and using full Green reciprocity. The former B2 geometry is not reused as a field or source in any of these equations.
