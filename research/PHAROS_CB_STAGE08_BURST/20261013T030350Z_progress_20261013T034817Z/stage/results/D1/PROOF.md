# D1 — complete relative-layer adjoint test (live candidate)

Status: exploratory helper derivation; no native submission and no accepted new fact. Geometry is the original arbitrary smooth CB pair at fixed k>0, d, coefficient-one p=exp(ik d.x), under hypothetical equal full far fields. Normals point from material into its own exterior. Every original wall and hidden common-fluid branch is retained.

## First actual formula — saved before further development

Let L=Delta+k^2, W_j=1_{G_j}U_j, V=W_1-W_2, and

    mu=q_1 delta_{Gamma_1}-q_2 delta_{Gamma_2}=LV.

The equal-data hypothesis makes V compactly supported. With Phi_k(x)=exp(ik|x|)/(4 pi |x|), L Phi_k=-delta, define the nonhomogeneous adjoint test

    psi_f=Phi_k*f,       L psi_f=-f.

For any compactly supported L2 forcing f, distributional Green elimination gives the bilinear identity

    integral_{Gamma_1} q_1 psi_f - integral_{Gamma_2} q_2 psi_f
       = <LV,psi_f> = <V,L psi_f> = -integral V f.       (D1.1)

All pairings are bilinear, without implicit complex conjugation; a cutoff equal to one near supp(V) justifies pairing the compact distribution with psi_f. For the actual-field forcing f=conjugate(V), this is

    integral_{Gamma_1} q_1 psi_{conjugate(V)}
      -integral_{Gamma_2} q_2 psi_{conjugate(V)} = -||V||_L2^2. (D1.2)

This is a concrete test and a real elimination formula. It DOES NOT annihilate matching states: its residual is exactly the unknown compact-field mass. For any homogeneous test h with Lh=0 near supp(V), instead <mu,h>=0. Thus homogeneous tests recover only the old nonradiation identity. An assertion that (D1.2)'s left side vanishes would already require a new argument; it is not supplied by complete far-field matching.

The following sections incorporate the complete individual filled-field equations W_j=p-S_j q_j, including all interior values. They compute the exact cost of canceling the two wall rows. The first unpaid arrow remains a source-sensitive annihilation of the retained residual, not its sign.

## 2. The actual nonhomogeneous test with BOTH complete Dirichlet corrections

Let P_j a denote the unique outgoing homogeneous solution in the original G_j with complete Dirichlet trace a. This inverse is the exterior Dirichlet inverse, not the possibly singular interior single-layer trace inverse. Put f=conjugate(V), psi=Phi_k*f, a_j=psi|Gamma_j, and

    z_j=psi-P_j a_j in G_j.

Then

    Lz_j=-f|G_j,       z_j|Gamma_j=0,       z_j outgoing.      (D1.3)

The source f is the actual compact filled difference; its restriction to each own exterior retains every corresponding hidden component. Bilinear Green identity with the actual original U_j gives

    F_{z_j}(-d)=integral_{G_j} U_j f.                         (D1.4)

Here F denotes the FF4 coefficient. The normalization is exact: the outer bilinear flux of p=e^{ik d.x} against an outgoing z is -F_z(-d); the outgoing/outgoing flux against s_j tends to zero. No auxiliary incident data are measured or assumed.

On the common unbounded exterior E, f=0 and

    z_1-z_2=P_2 a_2-P_1 a_1.

Consequently (D1.4) eliminates the complete forcing and yields

    F_{P_2 a_2-P_1 a_1}(-d)
      = integral (W_1-W_2) conjugate(V)
      = ||V||_L2^2.                                         (D1.5)

For completeness, the exact boundary mixed-reciprocity formula is

    F_{P_j a_j}(-d)=integral_{Gamma_j} a_j q_j,               (D1.6)

so (D1.5) agrees, including sign, with (D1.2). The correction that enforces zero values on both complete original walls therefore has exactly the positive mass as its far-field difference at -d. It does not erase that mass.

If H is the union of all bounded common-fluid components, M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2, then

    ||V||^2 = integral_{M_1}|U_1|^2
             +integral_{M_2}|U_2|^2
             +integral_H |U_1-U_2|^2.                       (D1.7)

Walls have volume measure zero. Every hidden component is included; neither U_1=U_2 in H nor any boundary regularity for H is assumed.

Thus the first exact unpaid condition in this explicit construction is

    F_{P_2 a_2-P_1 a_1}(-d)=0, with a_j=(Phi_k*conjugate(V))|Gamma_j.

The measured equality F_{D_1}(.;d)=F_{D_2}(.;d) is the equality of P_1(-p|Gamma1) and P_2(-p|Gamma2) at infinity. It does not supply this equality for a_j. No all-data equality or Green-kernel equality may be imported.

## 3. Keeping the plane: the two complete volume-layer rows

Write S_j q=Phi_k*(q delta_Gammaj). Choose any bounded nonempty open O compactly contained in E. The exact matching system for full-wall densities q_j is

    S_1q_1=p throughout D_1,
    S_2q_2=p throughout D_2,
    S_1q_1-S_2q_2=0 throughout O.                            (D1.8)

This is equivalent to the original scattering matching problem for the fixed geometry: the first two conditions and the normal jumps identify q_j as the actual physical density; the third extends by analyticity through E and gives the same full far field. The whole interiors, rather than only their boundary trace equations, keep all interior resonances.

For smooth compactly supported volume tests f_j in D_j and g in O, bilinear kernel symmetry and Fubini give

    integral_Gamma1 q_1 R(f_1+g)
      +integral_Gamma2 q_2 R(f_2-g)
        = integral p(f_1+f_2),      Rf=Phi_k*f.              (D1.9)

Hence a sought explicit separating triple must satisfy

    R(f_1+g)|Gamma1=0,
    R(f_2-g)|Gamma2=0,
    integral p(f_1+f_2) != 0.                                (D1.10)

This is a concrete full-layer test system, not a claimed existence theorem. For f_j=L eta_j with eta_j compactly supported in D_j and g=0, Rf_j=-eta_j gives the first two equations, but integral p(f_1+f_2)=0 because Lp=0. These immediate compact-potential annihilators therefore fail to separate the actual plane.

## 4. Explicit construction that pays both dual rows — and its exact plane cost

The preceding smooth compact-interior test class can be enlarged lawfully to f_j in L2(D_j), extended by zero, and compact L2 g on R3. This larger class is useful because it admits an actual construction, without an interior inverse or omitted resonant modes. Define the outgoing Dirichlet volume resolvent K_j by

    L K_j h=-h in G_j,       K_j h=0 on Gamma_j.

Take

    v_1^ext=K_1(g|G_1),       v_2^ext=-K_2(g|G_2).

Choose interior H2 functions b_j on D_j whose complete value trace is zero and whose material-outward normal trace equals that of v_j^ext. Such functions are produced by the Sobolev trace lifting for the pair (value, normal derivative); for smooth g supported away from the walls, a collar formula t*r_j(y) times an interior cutoff gives the lift directly. Form the global H2_loc outgoing function v_j equal to b_j in D_j and v_j^ext in G_j. Both value and normal match, so there is no surface delta or derivative-delta in Lv_j.

Set, with g also restricted inside each material,

    f_1=-L b_1-g|D_1,       f_2=-L b_2+g|D_2.             (D1.11)

These f_j vanish almost everywhere outside the ORIGINAL D_j; their distributional supports may reach its boundary. They contain no surface measure. Then

    Lv_1=-(f_1+g),       Lv_2=-(f_2-g),
    v_1=R(f_1+g),       v_2=R(f_2-g),
    v_1|Gamma1=0,       v_2|Gamma2=0.                    (D1.12)

The representation follows by whole-space outgoing uniqueness, not inversion at an interior eigenvalue. Thus this is a concrete solution of BOTH dual row equations for every compact g.

The complete actual source equations now give, with no restriction of g to E,

    0 = integral p(f_1+f_2)-integral g V,
    integral p(f_1+f_2)=integral g V.                   (D1.13)

Indeed kernel transposition turns the left side of the first equation into

    <q_1,v_1|Gamma1>+<q_2,v_2|Gamma2>
      = <S_1q_1,f_1>+<S_2q_2,f_2>
          +<S_1q_1-S_2q_2,g>,

and S_jq_j=p on D_j while S_1q_1-S_2q_2=-V everywhere. No wall piece is deleted. Equivalently, the far-field coefficient of v_1+v_2 at -d equals both sides of (D1.13), by (D1.4).

For g=conjugate(V), the construction yields

    integral p(f_1+f_2)=||V||_2^2.                      (D1.14)

This is a real nonzero plane pairing for a hypothetical DIFFERENT pair, and both full-wall rows vanish. It is nevertheless NOT a contradiction and NOT the required matching-state annihilator: the retained relative volume row has value -V, so its dual contribution is -||V||^2 and cancels the plane term exactly. Setting that row to zero away from E would be precisely the forbidden deletion of the actual filled field.

If g is supported in E, actual matching makes V=0 there and the same fully constructed dual rows give instead

    integral p(f_1+f_2)=0.                              (D1.15)

Thus the construction has a sharp, explicitly paid tradeoff: forcing in measured common exterior gives a true matching-state annihilator but no separation of p; forcing that sees actual V separates p but carries the exact unpaid interior row. Adding any homogeneous correction to Rg does not alter (D1.1).

Independence of the interior lift is also exact. Two choices b_j with identical zero value and the same normal trace differ by a clamped H2 function c_j. Their f_j difference is -L c_j. Green with the entire p and both zero traces gives integral p L c_j=0, so neither (D1.13) nor (D1.14) depends on a hidden lifting choice.

## 5. Regularity and an explicit normal-trace lifting (no resonant inverse)

The force g is compact L2. Locally Rg is H2, so its complete original-wall trace belongs to H^{3/2}. Equivalently, the zero-Dirichlet forced field K_j(g|G_j) is H2 up to each original smooth wall, by local boundary elliptic regularity. Its material-outward normal trace r_j is H^{1/2}. This concerns the individual original smooth wall only; no regularity of the boundary of E or H is invoked.

Here is a direct trace lift at exactly this regularity, so (D1.11) is not contingent on an unspecified interior PDE solution. In an interior collar use coordinates (y,t), t>=0 inward distance, so partial_nu=-partial_t at t=0. On a flattened chart, for a localized r in H^{1/2}(R2), define

    b(y,t)=-chi(t) t exp(-t <D_y>) r(y),
    <D_y>=(1-Delta_y)^{1/2},

with chi smooth, chi=1 near 0 and compactly supported in the collar. Then b|t=0=0 and -partial_t b|t=0=r. The Fourier multiplier calculation gives

    ||b||_{H2(R2 x (0,infinity))} <= C ||r||_{H^{1/2}(R2)}. (D1.16)

Indeed, for lambda=(1+|xi|^2)^{1/2}, the largest second-order terms have squared t-integral bounded by C lambda: |xi|^4 integral t^2 exp(-2lambda t)dt <= C lambda, while the two t derivatives produce (2lambda-lambda^2 t)exp(-lambda t) with the same bound. Mixed and lower terms are smaller; cutoff derivatives are bounded by the same right side. Localize r first with a boundary partition, and multiply each propagated chart expression by a second tangential cutoff equal to one on that localized boundary support. This confines the nonlocal Poisson expression to its chart without changing either prescribed boundary trace. Finite smooth charts and pullback through the smooth collar preserve H2 and assemble the full r. Extend by zero after the collar cutoff. This explicitly constructs the b_j used in (D1.11).

When two H2 pieces have the same value and the same material-normal derivative, their global gluing is H2 locally: integrate first and second weak derivatives by parts on the two sides; the possible interface distributions vanish because the first traces (normal and tangential) agree. Thus (D1.12) carries no hidden sheet source.

For the original actual V, zero Dirichlet extension yields compact H1, hence g=conjugate(V) is within this L2 class. The g used in (D1.14) is therefore admissible without an unjustified global H2 assertion about V itself.

## 6. A single common homogeneous repair is ruled out by the exact same mass

Suppose one tries to replace psi=R(conjugate(V)) by psi+h, where Lh=0 on a neighborhood of supp(V), and to require zero trace on BOTH complete original walls. This cannot work for nonzero V:

    <mu,psi+h>=<mu,psi>=-||V||^2,

while the two zero traces would make the left side zero. Thus no such common repair exists. Independent exterior corrections are lawful but are exactly the fields in (D1.5), whose difference costs the mass. The obstruction is an exact solvability condition, not a lack of a convenient formula.

In the strictly nested subcase, it becomes the familiar full-eigenspace Fredholm obstruction without any spectral truncation. Here V equals U_- on Omega=D_+ minus closure(D_-) and zero elsewhere; U_-|Omega belongs to the complete Dirichlet eigenspace. If a shell function w solved

    Lw=-conjugate(U_-),       w|boundary Omega=0,

then bilinear Green with U_- would yield

    0=integral_Omega U_- Lw=-||U_-||_{L2(Omega)}^2,

which is impossible for the actual nonzero shell field. No claim of simple spectrum, invertible interior Dirichlet operator, or nonresonance is used.

## 7. Exhaustion of this exact dual-test family and the full Cauchy check

For clarity, (D1.11) is not just one fortunate cancellation. Fix ANY two original obstacles and their responses to the prescribed plane, without assuming equality of far fields, and take compact L2 g. Every L2 pair f_j supported in D_j satisfying the two zero wall rows in (D1.12) has the same plane pairing

    integral p(f_1+f_2)=integral g(W_1-W_2).             (D1.17)

Proof: its potentials v_1,v_2 have zero traces and right sides -g,+g in the respective complete own exteriors. Exterior Dirichlet uniqueness therefore identifies them there as K_1(g|G_1), -K_2(g|G_2). Bilinear Green with the two actual U_j, or the direct complete-layer transposition proving (D1.13), gives (D1.17). Conversely, the normal-trace construction in §4 produces such f_j for every g. Differences between all choices are exactly interior fields with zero value and normal traces, whose L-images pair to zero with the entire plane.

For a fixed nonempty open O compactly contained in E, this implies the exact statement

    there exists a dual triple with g in C_c^infinity(O)
    and integral p(f_1+f_2) != 0
       iff U_1-U_2 is not identically zero on O.         (D1.18)

The reverse construction is explicit: choose nonnegative chi in C_c^infinity(O) supported where U_1-U_2 is nonzero, put g=chi conjugate(U_1-U_2), and use (D1.11). Then the plane pairing is integral chi |U_1-U_2|^2>0. The forward implication is (D1.17). Since E is connected and the fields are analytic there, the right side is equivalent to unequal original far fields. Thus this entire zero-wall-row family supplies no independent exclusion mechanism: it can recover an already nonzero physical difference but does not prove one from CB geometry.

The full Cauchy equations have not been replaced by a first-kind trace system. For any full density q_j with S_jq_j=p throughout D_j, the interior value and normal traces are those of p. Continuity of S_j and its material-normal jump give

    gamma_j S_jq_j=gamma_j p,
    partial_nu^int S_jq_j=partial_nu p,
    partial_nu^ext S_jq_j=partial_nu p-q_j.             (D1.19)

Hence u_j=p-S_jq_j in G_j is zero on the complete wall and has normal derivative q_j. Its scattered part is outgoing, so uniqueness identifies it with the actual U_j. Conversely the actual source representation gives the whole-interior equality. Every Cauchy datum is retained, including at interior resonance. Smoothness of the original actual q_j follows from the own-wall regularity; the implication also makes sense in the natural weak trace spaces.

The tests' construction uses neither material/boundary connectedness nor a property distinguishing the fixed plane from another entire incident Helmholtz field, except that the bilinear far-field value at -d is particular to the exact prescribed p. Own-exterior connectedness is used for physical uniqueness and continuation. Consequently the formulas are source-exact but have not produced a new CB-specific restriction.

## 8. Exact original-pair consumer, and present outcome

For an unequal pair of the prescribed smooth regular-open obstacles with connected own exteriors, V cannot vanish identically. If the two regular-open materials differ, one of D_1 minus closure(D_2) or D_2 minus closure(D_1) contains a nonempty ball. On that ball, V is plus or minus the other obstacle's actual total field. If V=0, connected-own-exterior unique continuation would make that total field zero everywhere, contradicting U=p+s with the coefficient-one nonoutgoing plane and outgoing s. Thus under hypothetical equal far fields and unequal obstacles, ||V||_2^2>0.

This makes (D1.5) and (D1.14) strictly positive, but does not make their compensating terms vanish. A valid new consumer would have to force

    F_{P_2 a_2-P_1 a_1}(-d)=0

for the actual a_j=(R(conjugate(V)))|Gamma_j, or otherwise cancel the complete -integral gV row without canceling its equal plane pairing. The given single-column far-field equality supplies neither condition. Assuming full Green-kernel equality, equal outgoing responses for the new a_j, or V=0 in hidden/interior regions would already add the missing information.

Present outcome: exact full-source elimination and an explicitly constructed two-row dual family, with its complete compensation and no-repair obstruction. The requested universal annihilator that ALSO separates the actual unit plane has NOT been obtained. No claim of general N, X, CB or SC uniqueness follows. No new fact was submitted or accepted; no independent verification or formalization is claimed.

## 9. Concentrated N calculation: the actual mixed term and EVERY shell mode

Now label D_1=D_- and D_2=D_+, with closure(D_-) compactly contained in D_+. Let Omega=D_+ minus closure(D_-), u=U_-|Omega, M=||u||_2^2>0, and E_Omega the COMPLETE complex Dirichlet eigenspace at k^2. Then V=1_Omega u. Keep the actual full sources q_-=partial_nu- U_- and q_+=partial_nu+ U_+; they are not arbitrary densities.

For any e in E_Omega define the compact force 1_Omega conjugate(e), the outgoing test

    psi_e=R(1_Omega conjugate(e)),
    A_e=integral_Omega p conjugate(e),
    B_e=integral_Omega u conjugate(e).

The WHOLE-interior outer source equation and the actual inner source equation give separately

    integral_Gamma+ q_+ psi_e = A_e,
    integral_Gamma- q_- psi_e = A_e-B_e.               (D1.20)

These follow directly by transposing each entire layer, using S_+q_+=p in all D_+ and S_-q_-=p-U_- in the true G_-, which contains Omega. Their difference is the exact nonzero mixed term selected by the actual field:

    integral_Gamma+ q_+ psi_u
      -integral_Gamma- q_- psi_u=M>0.                 (D1.21)

No positivity of an arbitrary density has been used. The outer and inner contributions are generally complex; it is their complete correlated difference that equals the strictly positive mass.

There is a further simplification of the paid exterior correction. Since the force lies inside D_+, psi_e is homogeneous and outgoing in G_+, so

    P_+(psi_e|Gamma+)=psi_e in G_+.

Thus the original-plane mixed far-field values are exactly

    F_{P_+(psi_e|Gamma+)}(-d)=A_e,
    F_{P_-(psi_e|Gamma-)}(-d)=A_e-B_e.                 (D1.22)

For e=u, the second value is -integral_Omega s_- conjugate(u), while the first is integral_Omega p conjugate(u); the difference is M. The nonzero source-selected mixed term is therefore already fully priced by two explicit original-boundary outgoing corrections. It cannot be discarded because their forcing data differ from the original -p traces.

This retains all resonances without selecting a preferred eigenfunction. If e_1,...,e_m is any real L2-orthonormal basis of the full real eigenspace and u=sum c_l e_l, then (D1.20) for every e_l gives

    integral_Gamma+ q_+ psi_{e_l}
      -integral_Gamma- q_- psi_{e_l}=c_l,
    sum_{l=1}^m |c_l|^2=M.                            (D1.23)

For any compact g supported in Omega, let Pi be the orthogonal projection onto the entire E_Omega. The exact constructed zero-row test from §4 obeys

    integral p(f_1+f_2)
      = integral_Omega u g
      = (u, Pi(conjugate(g)))_{L2(Omega)},             (D1.24)

where the Hilbert inner product is linear in its first entry. Therefore forcing made orthogonal to the entire resonance space also kills this construction's plane pairing. Conversely the actual resonant choice g=conjugate(u) gives M and retains the whole mass compensation. This identifies precisely why merely projecting the nonhomogeneous force away from the retained resonances does not create a separator in this dual family.

Scope comparison after the main's concentration instruction: A1/FRONTIER.md and A2/FRONTIER.md were read at 03:23:46 UTC. Their complementary projected-plane test and phase-modulated commutator are different constructions. No sibling formula is used as a premise here; (D1.20)–(D1.24) follow from the original complete layer equations already checked above. Agreement about a remaining boundary/volume cost is not verification.

## 10. An explicit ORIGINAL-source kernel for the nonzero mass

The same actual test has a full surface-source formula with no unnamed volume inverse. Define the elementary kernel derivative, with the surface densities held FIXED,

    Xi_k(x-y)=partial_{k^2} Phi_k(x-y)
             = i exp(ik|x-y|)/(8 pi k).

This is a mathematical kernel derivative at the given k; it is not a frequency derivative of any physical measurement or of q_j. Differentiating L Phi_k=-delta gives

    L Xi_k=-Phi_k.

Since conjugate(mu)=L conjugate(V) and V has compact support, distributional convolution commutes with L, hence

    Xi_k*conjugate(mu)
      =(L Xi_k)*conjugate(V)
      =-Phi_k*conjugate(V)=-psi.                     (D1.25)

Therefore the fully actual surface-source identity is

    ||V||_2^2
      = <mu, Xi_k*conjugate(mu)>
      = (i/(8 pi k)) sum_{i,j=1}^2 sigma_i sigma_j
          integral_Gammai integral_Gammaj
          q_i(x) conjugate(q_j(y)) exp(ik|x-y|) dS_y dS_x,
    sigma_1=1, sigma_2=-1.                           (D1.26)

The kernel is bounded and continuous even on the diagonal, and actual densities are smooth on compact complete walls, so every double integral is absolutely defined. Intersections and coincident wall patches are kept by the signed sum, without deleting any source component.

For any real symmetric radial kernel, the resulting quadratic source sum is real by exchanging (i,x) and (j,y) and conjugating. Splitting (D1.26) into real and imaginary parts consequently yields

    sum_{i,j} sigma_i sigma_j
      integral integral q_i(x) conjugate(q_j(y))
             cos(k|x-y|) = 0,

    sum_{i,j} sigma_i sigma_j
      integral integral q_i(x) conjugate(q_j(y))
             sin(k|x-y|) = -8 pi k ||V||_2^2.         (D1.27)

For N, the right side is exactly -8 pi k ||u||_2^2<0. This is a source-selected nonzero scalar with every original same-wall and cross-wall contribution explicit. It is not a positivity assertion for arbitrary surface densities: compact nonradiation mu=LV is essential. Its consumer is still the same unpaid arrow—no given complete Cauchy condition forces this sine-kernel expression to vanish. It explicitly evaluates the boundary price found in (D1.21), rather than removing it.

The kernel identity (D1.26) also holds for any compact H1 field whose L-source is a finite smooth surface layer, whenever the displayed pairings are defined. Its validity for the actual sources therefore supplies exact bookkeeping, not a new restriction specific to the prescribed plane or to CB topology. No novelty or general exclusion is claimed from it.
