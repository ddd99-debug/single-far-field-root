# R002 A: the exact time-reversal orbit and a global correlation boundary

RH_MODE=RETHLAS_ONLY. Round R002, role A, author research. Parent RUN_ID `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`. This initial report was written without reading current N/I/X/M mathematical drafts. It is not a final nonauthor audit. The model/effort requested for this role is gpt-6-astra/ultra; backend execution metadata beyond the task configuration is not independently visible.

## Scope, hypotheses, and assigned exclusion

The complete original problem is copied byte-for-byte to `ORIGINAL_STATEMENT.md`. Fix any previously chosen k>0 and d in S1. The only given illumination is p(x)=exp(ik d dot x), with coefficient exactly one. Each material is a nonempty bounded connected planar open set, its complete boundary is a compact embedded one-sided C-infinity connected curve, and its own exterior is connected. Thus the boundary is a smooth Jordan curve. The actual total field U_D=p+s_D solves (Delta+k^2)U_D=0 in its own exterior and is zero on its complete boundary; only s_D is outgoing. The prescribed far-field normalization is

    s_D(r theta)=exp(i pi/4)exp(ikr)F_D(theta)/sqrt(8 pi k r)+O(r^(-3/2)).

The full target is injectivity of D -> F_D(.;d,k) for all such pairs. The assigned complete branch N2 is exclusion of every strictly nested pair cl(D_-) contained in D_+ for which U_- vanishes on the complete outer wall. The alternative complete branch X2 is exclusion of every realizable nonnested switching/cell system, including hidden common fluid, using the original two actual fields. Neither branch is proved here.

This report develops an independent global mechanism: use exact incoming/outgoing correlation, time reversal and reciprocity to amplify the one input; then compare the resulting incoming space with the complete bounded Dirichlet kernels. The calculation shows precisely where amplification stops. A rigorous operator construction shows that even a genuine obstacle's complete fixed-source column, all unitary/reciprocity correlations, and a two-dimensional distributional common-data kernel do not by themselves force exclusion. This construction is not asserted to be a second physical obstacle.

## Dependencies and import boundaries

1. The original statement fixes the layer sign, normal and far-field normalization. We recompute the needed time-reversal and circle formulas below.
2. Standard constant-coefficient interior unique continuation, outgoing exterior uniqueness, and the elementary entire-wave incoming/outgoing decomposition are used. No new illumination is assumed measured.
3. For complete X2 geometry only, the precise conditional statements of `R001/results/math/C/ACTIVE_FILLED_CELLS.md`, especially sections 3-8, are used: a hypothetical original pair supplies fixed complete nonempty Lipschitz cells Q_j, with the actual field zero on all cell boundary pieces. Their upstream geometric proofs were not among this role's permitted readings, so this is an explicit conditional geometry dependency, not a fresh audit of that chain. The N2 annulus needs none of that chain.
4. `STREAM_VORTEX_PROPOSITION.md`, `ROOT_FULL_SOURCE_RADIATION_001.md`, and `ROOT_ERRATA_001.md` were read completely. The radiation strictness is used only to explain why the exact disk column in the stress test retains stronger actual-source information than an invented constant far field.
5. No external paper theorem is imported. Native theorem-search and web returns are retained in `raw/`; they did not provide a bearing theorem. Reading paths, full ranges and hashes are in `READING_LOG.json`.

## Lemma 1: normalization of the angular scattering operator

For a smooth angular density g define the mathematical test incident field

    P_g(x)=integral_S1 exp(ik x dot omega)g(omega) d omega.

Let U_{D,g}=P_g+s_{D,g} be the corresponding sound-soft solution and let mathcal F_D g be its far field in the problem's normalization. This notation defines mathematical operators for a fixed obstacle; it does not mean their values have been measured for new g. Set

    beta=1/(4 pi),  S_D=I+i beta mathcal F_D,
    (Tg)(omega)=conjugate(g(-omega)).

For smooth g, stationary phase applied to the displayed Herglotz integral gives

    P_g(r theta)=sqrt(2 pi/(kr))[
      exp(i(kr-pi/4))g(theta)
      +exp(-i(kr-pi/4))g(-theta)]+O(r^(-3/2)).

The outgoing coefficient of s relative to the first prefactor is i mathcal F_D g/(4 pi). Hence incoming density is g, in the convention that its physical radial coefficient is g(-theta), and outgoing density is S_D g.

Green's identity with the Dirichlet wall removes the inner boundary flux. The incoming and outgoing radial fluxes at infinity have the same positive constant and opposite signs; cross oscillatory terms cancel in the skew Green form. Thus ||S_D g||_2=||g||_2. Time reversal below provides the inverse, so S_D is unitary. Polarization gives all cross correlations. In particular

    mathcal F_D-mathcal F_D^*=i beta mathcal F_D^* mathcal F_D.

These are complete angular identities, not output truncations.

## Lemma 2: exact conjugation of the physical layer field

Use the original normal and actual q=partial_nu U. Let Phi_out=(i/4)H0^(1), Phi_in=conjugate(Phi_out)=(-i/4)H0^(2). Then both have Helmholtz source -delta and

    Phi_out-Phi_in=(i/2)J0,
    J0(k|x-y|)=(1/(2 pi))integral_S1 exp(ik omega dot (x-y))d omega.

Conjugating the actual identity U=P_g-S_out q gives

    conjugate(U)=P_{Tg}-S_in conjugate(q)
       =P_{Tg}-S_out conjugate(q)+(i/2)integral_Gamma J0(k|x-y|)conjugate(q(y))ds_y.

Since F_g(theta)=-integral_Gamma exp(-ik theta dot y)q(y)ds_y, the last entire term is P_{-i beta T F_g}. Therefore

    h=Tg-i beta T mathcal F_D g=T S_D g,
    conjugate(U_{D,g})=U_{D,h},
    mathcal F_D h=T mathcal F_D g,
    S_D h=Tg.

In particular K_D=T S_D is an antilinear involution:

    K_D^2=I,   S_D T S_D=T.

Together with unitarity this gives T S_D^* T=S_D, which is precisely the far-field reciprocity F_D(theta,omega)=F_D(-omega,-theta). Conversely these identities are consistent with the direct layer calculation. Nothing changes the fixed source without recording the change.

For the sole given plane wave, g=delta_d, the exact second vector is

    h=delta_{-d}-i/(4 pi)conjugate(F_D(-omega;d,k)).                 (TR)

It contains an antipodal atom and a forced smooth part. It is not the incident plane wave from -d. Its total field is exactly conjugate(U_D), not a new independent field in the bounded comparison regions.

The formulas extend to angular distributions. P_g is an entire smooth Helmholtz solution because the exponential is smooth in its angular argument; its physical boundary trace is smooth. The far-field kernel is smooth in both angular variables, so its action on distributions is smooth. The displayed layer proof applies without any asymptotic assertion about general singular densities. In particular the formula applies exactly to the unit Dirac mass.

## Lemma 3: the same physical circle retains the entire source sequence

On C_R(o), with d=(cos alpha,sin alpha), Jacobi-Anger gives the average Fourier coefficient

    [p]_m=exp(ik d dot o)i^m exp(-im alpha)J_m(kR).

The outgoing DtN multiplier is k H_m^(1)'(kR)/H_m^(1)(kR). The Wronskian J_m Y_m'-J_m'Y_m=2/(pi kR) therefore gives, for every signed integer m,

    b_m=[(partial_r-Lambda_out)p]_m
       =-2i exp(ik d dot o)i^m exp(-im alpha)/(pi R H_m^(1)(kR)).   (SRC)

This includes amplitude and all phase correlations; it is not replaced by nonvanishing of the modes. More generally, if g_o(omega)=exp(ik omega dot o)g(omega) and (g_o)_m denotes its average Fourier coefficient, the same calculation gives

    [b_g]_m=-4i i^m (g_o)_m/(R H_m^(1)(kR)).

Thus (TR) has its own forced b_h. Conjugation does not leave the original b unchanged. Equivalently, on this same circle,

    b_h=conjugate(b_g)+(Lambda_in-Lambda_out)conjugate(U_{D,g}).

This is an identity of full circle traces, not a second measurement assumption.

## Lemma 4: common-data space and exact orbit closure

For a fixed hypothetical pair put

    N=ker_{D'(S1)}(S_1-S_2).

If g belongs to N, S_1g=S_2g. Hence K_1g=K_2g=:Kg. Applying S_j K_j=T proves that Kg also belongs to N, and K^2=I on N. Consequently the smallest complex-linear K-invariant subspace generated by delta_d is exactly

    N_atom=span_C{delta_d,h},
    h=T S_1 delta_d=T S_2 delta_d.

It is exactly two-dimensional: h has a unit atom at -d and a smooth remainder, whereas delta_d has its singular support at d, and d and -d are distinct on S1. On this space

    K(a delta_d+b h)=conjugate(a)h+conjugate(b)delta_d.

Every word formed by applying either physical time reversal and taking scalar combinations stays in this space, because the two involutions agree on N. Unitarity's adjoint equation S_j^*(S_j delta_d)=delta_d is the inverse of the same relation. Reciprocity transfers the known column to the row at -d; it does not provide the column at -d. None of these exact operations produces infinitely many independent comparison fields.

On each actual fluid region,

    U_{j,a delta_d+b h}=a U_j+b conjugate(U_j).

Thus the restrictions to each complete cell are precisely the complex span of the original two real phases. This statement keeps the two fields distinct in hidden common fluid.

## Lemma 5: the full comparison kernels do not enlarge this orbit

In complete N2 let A=D_+ minus cl(D_-). For every g in N, outgoing uniqueness gives U_{-,g}=U_{+,g} on G_+. Consequently U_{-,g}=0 on all of Gamma_+, as well as Gamma_-. Its restriction belongs to the complete complex Dirichlet eigenspace E_k(A).

The restriction map N -> E_k(A) is injective. Indeed, if U_{-,g}=0 on A, unique continuation in the connected own exterior gives U_{-,g}=0 there. Then P_g=-s_{-,g} is an entire outgoing Helmholtz solution. The whole-plane Green flux and outgoing uniqueness give P_g=0. Finally the Jacobi-Anger expansion gives (P_g)_m(r)=2 pi i^m J_m(kr)g_m, so g_m=0 for every signed m; hence g=0. The annulus eigenspace is finite-dimensional, with every resonant mode retained. Therefore dim_C N <= dim_C E_k(A).

Conditionally on the complete R001 X2 geometry, exactly the same injection holds into any fixed nonempty full cell V of either Q_j. For every g in N, equality is used only in E to supply zero traces on the other obstacle's exposed outer arcs. All own-wall traces are zero independently. The fixed V is Lipschitz, so restriction belongs to H1_0(V) and its complete Dirichlet kernel. Zero on V propagates through that obstacle's own connected exterior. Hidden fields are never identified. Thus dim_C N <= dim_C E_k(V) for every such V.

On these spaces conjugation is the real structure, because restriction intertwines K with ordinary complex conjugation. The orbit N_atom maps to span_C{U_j,conjugate(U_j)}. No third eigendirection has been obtained, and no eigendirection has been deleted.

## Attempted global exclusion and first unpaid implication

The proposed complete route was:

    identical fixed-source column
      -> finite-dimensional common-data space N, K-invariant
      -> an atomic vector cannot belong to N
      -> exclusion of complete N2 (or each complete X2 realization).

The first arrow is justified above. The second is not justified by finite dimensionality, reciprocity, analyticity and the full source column. The following exact construction tests this implication while retaining all of those stated hypotheses, including a genuine obstacle's complete fixed-source column. Its scope is operator algebra; it does not assume or construct a second boundary geometry.

## Lemma 6: analytic positive smoothing with a prescribed singular kernel

Let T be the antipodal conjugation above. Suppose a=delta_d+r with r real-analytic, and Ta=delta_{-d}+Tr. Their span L has dimension two and L intersect L2={0}. There exists a nonzero positive self-adjoint analytic smoothing operator A such that

    T A T=A,  ||A||_{L2->L2}<1,
    ker_{D'} A=L.

Here real-analytic may be replaced by smooth for the kernel assertion; the analytic conclusion below uses an analytic r. A fully explicit construction is as follows. With the Hilbert pairing linear in its first argument, define

    W={psi in C-infinity(S1): <a,psi>=<Ta,psi>=0}.

Choose two trigonometric polynomials chi_1,chi_2 whose two constraint vectors are linearly independent. They exist: otherwise a nonzero combination of a,Ta would annihilate every trigonometric polynomial and thus be the zero distribution. Form the continuous finite-rank projection Q:C-infinity -> W by subtracting the unique linear combination of chi_1,chi_2 that cancels the two constraints. Put psi_m=Q exp(imt), m in Z. The family spans a C-infinity-dense subspace of W, because Fourier partial sums converge in C-infinity and Q is continuous. W is T-invariant.

Take positive weights w_m=exp(-m^2), and define

    A g=eta sum_{m in Z} w_m [<g,psi_m>psi_m+<g,Tpsi_m>Tpsi_m].   (A)

Choose eta>0 small enough that the sum of weighted rank-one norms is less than one. Every psi_m is a trigonometric polynomial of degree at most max(|m|,deg chi_1,deg chi_2); its coefficients grow at most polynomially in |m|, since a and Ta are distributions. Thus (A) has a jointly entire periodic angular kernel and converges in every C-infinity seminorm. It is self-adjoint, positive, and T-invariant by construction.

For a distribution g, pairing Ag with g is legitimate after smoothing and equals the convergent sum

    <Ag,g>=eta sum_m w_m (|<g,psi_m>|^2+|<g,Tpsi_m>|^2).

If Ag=0, every summand vanishes. Density shows that g annihilates W; the annihilator of this codimension-two closed space is exactly span{a,Ta}. The reverse inclusion follows immediately. This proves the asserted distributional kernel. In particular A is injective on L2 even though its distributional kernel contains atoms plus analytic corrections.

For ||A||<1, ker_{D'}(exp(iA)-I)=ker_{D'}A. Indeed exp(iA)-I=i A B, where B=integral_0^1 exp(itA)dt has no zero on the L2 spectral interval [0,1]. B=I+an analytic smoothing operator. Its L2 inverse extends to distributions by

    B^{-1}f=f-B^{-1}_{L2}(B-I)f.

The formula proves two-sided inversion there, and B commutes with A. Thus the kernel equality does not rely on assigning an L2 norm to a Dirac mass.

## Proposition 7: an exact fixed-column stress test of the global correlation route

For every preselected k>0,d in S1, there are distinct reciprocal unitary operators S_0,S_2 with jointly analytic smoothing differences from I such that:

1. S_0 is the actual scattering matrix of a smooth sound-soft disk for this k.
2. S_2 delta_d=S_0 delta_d exactly, with the actual nonzero complete disk far field and unit-amplitude original source (SRC).
3. Their common-data distributional kernel is exactly span_C{delta_d,T S_0 delta_d}; in particular it has dimension two and contains no nonzero L2 vector.
4. The exact time-reversal orbit, all optical/cross correlations and reciprocity hold. Every property depending only on the actual fixed disk column, including the strict translation-rotation radiation Gram property, is retained.

No statement asserts that S_2 is the scattering matrix of a second sound-soft material. That geometric realization is deliberately outside the tested implication.

### Proof

Rotate coordinates so d=(1,0), retaining coefficient one, and take the disk of radius a=1/k centered at the origin. No restriction on the previously selected k is made. For Fourier mode e^{imt}, separation of variables and J_m=(H_m^(1)+H_m^(2))/2 give

    S_0 e^{imt}=s_m e^{imt},
    s_m=-H_m^(2)(1)/H_m^(1)(1),  |s_m|=1,  s_{-m}=s_m.

Choose v_m=exp(i Arg(s_m)/2) with Arg in (-pi,pi], and define V e^{imt}=v_m e^{imt}. Then V is unitary, V^2=S_0, v_{-m}=v_m, and T V^* T=V. The standard fixed-argument Bessel series give J_m(1)/Y_m(1)=O(4^{-|m|}/(|m|!(|m|-1)!)); hence v_m-1 has factorial decay. In particular V-I has a jointly entire periodic kernel. A finite number of square-root branch choices has no effect on this regularity.

Set a_*=V delta_d=delta_d+r. Its remainder r is analytic. Apply Lemma 6 to a_* and T a_* and obtain A. Define

    S_2=V exp(iA)V.

This is unitary. Moreover

    T S_2^* T=(T V^* T)(T exp(-iA)T)(T V^* T)
             =V exp(iA)V=S_2,

so it is reciprocal. Both S_2-I and S_0-I have analytic kernels: the class of analytic smoothing kernels is closed under composition, and the exponential series converges in every compact complex angular strip. Since A a_*=0,

    S_2 delta_d=V exp(iA)a_*=V a_*=S_0 delta_d.

The far-field convention mathcal F=(4 pi/i)(S-I) shows equality of the complete fixed-source columns. In explicit form the disk column is

    F_0(theta;d,k)=4i sum_{m in Z} [J_m(1)/H_m^(1)(1)]exp(im(theta-alpha)).

This is the actual disk response, not an arbitrary density or an altered illumination. Its incoming vector is exactly delta_d and therefore (SRC) holds on every common physical enclosing circle, with the original location phases restored if coordinates are changed.

Finally

    ker_{D'}(S_2-S_0)
       =V^{-1}ker_{D'}(exp(iA)-I)
       =span_C{delta_d,V^{-1}T V delta_d}
       =span_C{delta_d,T V^2 delta_d}
       =span_C{delta_d,T S_0 delta_d}.

The two generators have separate singular supports d and -d; no nonzero combination is L2. The operator A is nonzero because W is infinite-dimensional, so exp(iA) differs from I and S_2 differs from S_0. All claimed properties follow.

### What this exact test does and does not refute

It refutes the proposed operator implication that unitarity, reciprocity, analytic angular kernels, a finite-dimensional common-data distributional kernel, and a genuine physical obstacle's complete fixed-atom column force that kernel to exclude the atom. It preserves each of those hypotheses. It does not refute the same implication with the additional hypothesis that both operators come from a prescribed strictly nested pair, nor with complete X2 boundary realization. Those stronger implications remain the actual research task.

The test is not a physical counterexample search, an optimization, a dimension count or an indefinite-energy observation. It supplies exact operators and the complete kernel, while preserving the strongest available single-column constraints. It demonstrates that all extra leverage must enter through the second geometry, not through more iterations of the same time-reversal correlation.

## One first open arrow

**For a complete physical N2 pair, prove a geometry-dependent obstruction that excludes delta_d from ker_{D'}(S_- - S_+), beyond the exact two-vector time-reversal orbit and all global scattering correlations.**

A possible stronger sufficient form is regularity N subset L2 for every strictly nested physical pair. That regularity is not asserted; the proposition proves it cannot follow from abstract reciprocal unitary analytic scattering algebra alone. The corresponding X2 version must use the full simultaneous boundary realization, retaining all hidden fields. There is no whole-problem proof and no whole-problem verifier call.

## Reproducibility and outcome

Read the original statement and the recorded permitted files. Check the layer difference Phi_out-Phi_in, the Wronskian on the physical circle, and the involution algebra. For the stress test check each Fourier multiplier of the disk, construct Q from any two trigonometric polynomials with invertible constraint matrix, use the absolutely convergent rank-one sum (A), and verify the final kernel calculation. All operations are exact; there is no floating-point or residual certificate. The choice of chi_j and eta is immaterial once the stated invertibility and norm bound hold. No source code is required for the mathematical construction; retained tool outputs document retrieval and file operations only.

Terminal verdict: CHECKPOINT.
