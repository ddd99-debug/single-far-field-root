# N04 whole source-interface audit

**UNVERIFIED NONAUTHOR ADVICE — no native acceptance or verifier verdict.**

**Whole-object conclusion:** I reconstructed all of the frozen proposition,
including S1–S9 and its auxiliary algebra check. At the printed strictly nested
smooth CB hypotheses, and using the precise analytic inputs carried by
2abf707933a28273, I find no substantive gap or required correction. In
particular the converse retains, and then actually eliminates, the possible
inner resonant mode. Neither it nor injectivity assumes that every shell
component meets the outer wall. This conclusion concerns the complete
source/interface proposition only; it supplies no uniqueness verdict.

The checked object is the **22,106-byte, 501-line frozen input**, SHA256
`852a4eb63fffbb693e708e0da45762f55d635b1ca3e5734b7e5c90ccb431003b`.
Its receipt matches. References of the form **N04:L** below refer to that file;
**carrier:L** refers to the decoded complete carrying proof, with its first
heading numbered line 1. Full hashes, paths, read coverage, preserved source
strings and exposure order are in [READ_LOG.json](READ_LOG.json).

## 1. Domains, normals, regularity and the complete shell kernel

Here X_j=H^{-1/2}(Gamma_j), Y_j=H^{1/2}(Gamma_j), Lambda_j:X_j→Y_j,
N_j^±:Y_j→X_j, P:Y_-→Y_+, P^dagger:X_+→X_-, and
G_j^dagger:L²(S²)→X_j. The dual pairings are linear in the first slot;
when the trace is first, `<t,h>` means `conjugate(<h,t>)`. The J Hilbert
adjoint and this dual adjoint are distinct. Only the positive
J=Lambda_(+,i) is inverted. The shell normals are -nu_- and +nu_+.

For e∈E, homogeneous Dirichlet regularity bootstraps to smoothness at both
complete walls. The energy identity and compact H¹_0(Omega)→L²(Omega)
embedding prove finite dimension with every multiplicity. These arguments
apply to the whole possibly disconnected shell. The distributional signs are

    L S_j^+rho = -rho delta_Gamma_j,
    L(1_Omega e) = q_e delta_Gamma_- - r_e delta_Gamma_+.

The zero extension and S_+^+r_e-S_-^+q_e have identical sources; their
difference is an entire outgoing homogeneous field. Entire outgoing
uniqueness proves S1 throughout every region. Thus S1 is a global layer
identity, not an assumed continuation through material. [N04:181–199]

Green against the complete outgoing inner solution with arbitrary datum f
gives `<r_e,Pf>-<q_e,f>=0`, hence P^dagger r_e=q_e. Its outer trace gives
Lambda_+r_e=P Lambda_-P^dagger r_e. Direct adjunction in the J norm gives

    B*=J^{-1}(Lambda_+-P Lambda_-P^dagger).

This places r_e in ker B*. If r_e=0, the same Green identity gives q_e=0,
and S1 gives e=0 everywhere. This is the required component-safe
injectivity argument; outer Cauchy data alone were not used to reach an
unproved collection of components. [N04:201–230]

For the converse take rho∈ker_X B*, sigma=P^dagger rho and
w=S_+^+rho-S_-^+sigma. Its zero outer trace and outgoing uniqueness give
w=0 on the complete G_+. A single layer's exterior-minus-interior normal
derivative is minus its density. Consequently the outer shell derivative is
rho. On Gamma_- let t be the common trace and a,b the shell/material
derivatives in direction nu_-. The exact inner jump is **a-b=sigma**.
Green on the entire shell gives

    <rho,Pf>-<a,f>+<t,N_-^+f>=0,
    <b,f>=<t,N_-^+f>.

For incoming u[t] and conjugate outgoing w[f], the large-sphere bilinear
Wronskian tends to zero: both radial factors are incoming, their leading
terms cancel, and the remainder after integration is O(R^{-1}). The
exterior inner normal is -nu_-. Thus

    (N_-^+)^dagger=N_-^-,        b=N_-^-t.

The accepted representation provides differentiated far-field bounds and
continuity for passage from smooth data to the stated Sobolev spaces.
Now glue **the retained material field w|D_-** to w_-^-[t]. Their traces
and normals both agree; the glued locally H¹ field has no interface source,
is globally homogeneous and incoming, and therefore vanishes. This proves
t=b=w|D_-=0, q_e=sigma and r_e=rho. It proves the printed inverse and,
after regularity, smoothness of arbitrary kernel densities. No interior
Dirichlet uniqueness or real-frequency inverse occurs. [N04:232–274]

The second converse is also complete. Adjunction of the separated-wall
identity gives

    Lambda_-^dagger P^dagger rho=(S_+^-rho)|Gamma_-.

With R the *complete* FF4 far field of w, R=0 and

    (S_+^+-S_+^-)rho-(S_-^+-S_-^-)sigma=i alpha H R=0.

The inner trace therefore vanishes, but the material restriction z remains
a possible Dirichlet eigenmode. The recovered shell field has r_e=rho.
Its **already proved forward identity** gives q_e=P^dagger rho=sigma.
The independent jump relation q_e-partial_nu_-z=sigma then forces the
**full Neumann trace of z** to vanish. Only now does zero extension kill z.
This is the complete compensation requested in the adversarial check.
[N04:276–299; MAIN12:37–80]

## 2. Actual sources and distributional extension

The outgoing representation has FF4 kernel

    (G_jf)(theta)=integral_Gamma_j
       [f partial_nu_j exp(-ik theta.y)
        -(N_j^+f)exp(-ik theta.y)] dS_y.

Its dual, using (N_j^+)^dagger=N_j^-, gives the full incoming source
eta_j[g]=G_j^dagger g=(partial_nu_j-N_j^-)Hg. It is not merely a choice
of solution to Lambda_j^dagger eta_j=H_jg. Exterior flux with obstacle-
outward normals gives

    gamma=k/(16 pi²), alpha=2 gamma=k/(8 pi²),
    Im<N_j^+f,f>=gamma||G_jf||²,
    N_j^+-N_j^-=i alpha G_j^dagger G_j.

Polarization is legitimate on Y_j. Since G_jH_j=-mathcal F_j, the outgoing
source is exactly

    q_j[g]=(partial_nu_j-N_j^+)Hg
          =G_j^dagger(g+i alpha mathcal F_jg).

This proves S2–S3 without deleting any interior resonance. [N04:301–333]

The angular extension is substantive and is justified. The plane and every
angular derivative are smooth into the trace spaces. The displayed G_j
formula bounds every angular derivative by C_l||f||_{Y_j}, using bounded
N_j^+. Thus any finite-order angular distribution defines a bounded
functional of f, and hence an element G_j^dagger g∈X_j. H maps distributions
continuously into smooth Helmholtz fields on compact spatial sets; smooth
boundary regularity makes the associated conormals smooth. The far-field
maps are smoothing in both angular variables. Consequently all identities
used at delta_d extend as identities of these continuous maps; no L² norm
of delta_d or bounded L² cap approximation is invoked. The original
coefficient of delta_d remains exactly one. [carrier:50–60, 188–195,
543–684, 731–741; N04:313–333, 371–397]

## 3. Invertible correction of the entire kernels

Put U=i alpha T*, V=T A. Then I-UV=M and
I-VU=mathcal S_+, which is unitary. The explicit bounded inverse is

    M^{-1}=I+U mathcal S_+^{-1}V.

Thus M* is invertible too, and B_c=M*B. For
K=mathcal S_+*Delta=T B_c T*, both unitary identities give

    K-K*=i alpha K*K=i alpha K K*,
    B_c-B_c*=i alpha B_c*T*T B_c=i alpha B_c T*T B_c*.

Cancellation of the sandwich uses injectivity of T and density of
range(T*); it does not assume a bounded inverse of the compact T. The first
middle identity gives ker B_c⊂ker B_c*, and the second gives the reverse.
Therefore

    ker B=ker B_c=ker B_c*=M^{-1}ker B*,
    M ker B=ker B*=N,       dim_C ker B=m.

This proves S4 without a Fredholm-index import. If “every kernel density is
smooth” is read to include ker B, that is also valid: M-I=-i alpha T*T A
is smoothing into the boundary variables, so x=Mx+i alpha T*T A x is smooth
for x∈ker B. No equality ker B=ker B* is asserted. [N04:335–361]

## 4. The original linked source and source positivity

Matching the prescribed plane gives the common nonzero shell e by Rellich
and continuation on connected G_-. Its physical conormals are exactly
q=q_-[delta_d] and r=q_+[delta_d]. The full source strings are

    L(1_{G_-}U_-)=q delta_Gamma_-,
    L(1_{G_+}U_+)=r delta_Gamma_+,
    L(1_Omega e)=q delta_Gamma_- - r delta_Gamma_+,
    F(theta)=-integral_Gamma_j exp(-ik theta.y)q_j(y)dS_y,
    U_j[delta_d]=p-S_j^+q_j=b-S_j^-q_j,
    S_j^+q_j=p throughout the WHOLE D_j,
    a=HF, b=p+i alpha a.

The whole-material identity follows by matching distributional sources of
the zero-extended exterior field and p-S_j^+q_j and then using entire
outgoing uniqueness. It is not inferred from an interior trace at a
possibly resonant frequency. The sine identity is
Phi^+-Phi^-=i alpha integral_{S²}exp(ik theta.(x-y))dtheta, giving
HF=-(S_j^+-S_j^-)q_j/(i alpha). All FF4 constants agree. [N04:363–394]

In particular the actual incoming and outgoing densities are different:

    z_d=T*delta_d=eta_+[delta_d],       Bz_d=0,
    F=-T A z_d,
    r=z_d+i alpha T*F=M z_d∈ker B*,
    Lambda_+^dagger z_d=p|Gamma_+,     Lambda_+r=p|Gamma_+.

F≠0 follows from the nonzero plane on a nonempty sound-soft wall.
G_+'s dense range makes T* injective on L², so T*F≠0 and r≠z_d.
The carrier's positive evaluation (Tz_d)(d)=||z_d||_J² belongs to this
incoming z_d; it does not identify z_d with r. As a further sign check,
if Qrho(theta)=integral exp(-ik theta.y)rho(y)dS_y, then
Im<rho,Lambda_+rho>=-gamma||Qrho||², and the adjoint layer reverses the
sign. The distinction of the two trace equations is essential.
[carrier:188–195, 245–276; N04:395–403; MAIN11:50–68]

The zero-wall equations give P^+p_-=p_+ and P^-b_-=b_+. Together with
H_+-PH_-=JBT*, they yield the **retained residual**

    i alpha c=(P^--P^+)b_-,
    c=JBT*F=JBr/(i alpha),
    Delta F=G_+c=TBr/(i alpha).

These are S5–S6 in full. B*r=0 does not give Br=0. No positivity argument
in the proof makes that substitution, and no second matched physical
incident is introduced. [N04:405–416]

## 5. Next response and the full nonzero-trace flux

For a=HF, S7 retains

    r_a=T*(F+i alpha mathcal F_+F),
    q_a=G_-^dagger(F+i alpha mathcal F_-F).

On G_+, U_-[F]-U_+[F] is the outgoing c-solution, so the shell field v
has traces (0,c) and nu-conormals (q_a,r_a+N_+^+c). Bounded-domain Green
representation therefore gives exactly

    v=S_+^+(r_a+N_+^+c)-D_+^+c-S_-^+q_a.

Both the double layer and the added DtN source are necessary. Green with
any f∈E gives integral c conjugate(r_f)=0, retaining the full eigenspace.
The shell energy has zero imaginary part, while the c-solution has
outgoing FF4 flux gamma||Delta F||². Hence

    0=Im integral conjugate(c)(r_a+N_+^+c),
    gamma||Delta F||²=-Im integral conjugate(c)r_a
                    =Im(Delta F,mathcal S_+F).

For the last sign, `<r_a,c>=(mathcal S_+F,Delta F)` in the linear-first
convention. This is precisely the expansion of
||mathcal S_-F||²=||mathcal S_+F+i alpha Delta F||². It is not an
additional favorable sign. Replacing r_a by the old r would delete
i alpha T*mathcal F_+F and falsely use an orthogonality that applies only
to r. This checks every term of S7–S8. [N04:418–445]

## 6. All common distributions, dimensions and the auxiliary check

For g∈K_dist the common shell restriction is in E. If it is zero,
continuation on G_- makes the entire Hg outgoing, hence zero. The spatial
derivatives of Hg at zero give all polynomial moments of g. Every spherical
harmonic is a polynomial restriction, and the spherical-harmonic expansion
of a smooth test converges with every derivative. Thus g=0 even for a
distribution: K_dist injects into the full E.

The sine identity expresses U_j[g] as an incoming response to
H mathcal S_jg. Conjugation gives the outgoing response to
H C mathcal S_jg. For common g the two scattering inputs agree, so
Theta=C mathcal S_+ preserves K_dist and
U_j[Theta g]=conjugate(U_j[g]). Applying this twice and using the proved
injection gives Theta²g=g. Smoothing of mathcal F_j and preservation by C
give invariance of K_2. None of this applies an L² unitarity norm to a delta.

The two common inputs delta_d and delta_-d-i alpha C F are independent
modulo L² because d and -d are distinct and CF is smooth. Their span meets
the **entire** K_2 trivially, so

    dim_C K_2+2 ≤ dim_C K_dist ≤ m.

F is nonzero smooth; consequently m=2 implies Delta F≠0, and Delta F=0
implies m≥3. This checks S9 without replacing the regular kernel by a
selected subspace. [N04:447–484]

The final matrix example also checks by hand: M=S_+, r=e_2, B*r=0,
Br=(2i/alpha)e_1 and Delta F=(2/alpha²)e_1. It refutes only the bare
algebraic inference from unitarity and kernel membership. It is not an
obstacle realization or a physical counterexample. [N04:486–501]

## 7. Dependencies, exposure and limits of this read

- The sole internal carrying fact is **2abf707933a28273**, whose baseline
  record has predecessors `[]`. Its full statement and complete proof,
  including all source registers and addenda A–D, were read. The live
  fact_get call returned `Error executing tool fact_get`; the explicitly
  authorized baseline/native record was used instead. Its text-content
  object equals its structured result. This is not a fresh live acceptance
  check. The decoded original statement/proof strings are preserved exactly
  in `read_sources/`, without an added terminal newline.
- The load-bearing carrier scopes are proof §§1–3 and §7; addendum A for
  layers, exterior/DtN maps, radiation and uniqueness; addendum B for
  duality, weak normals and smooth regularity; addendum D for smooth angular
  extension. Their published inputs are AG2020 Lemma 2.1, (2.4)–(2.5),
  Theorem 3.2(a,b,d,e), (3.5); CWGLS2012 Theorems 2.10, 2.15, 2.21,
  2.31, Lemmas 2.5–2.8 and Appendix A.4; Hunter Chapter 4 §4.12,
  Theorems 4.30–4.31. Source paths, precise page locations and available
  local hashes are recorded in the read log. Those external works were
  **not independently reopened** in this bounded check. XXZ2017 and the
  AG preprint are carrier comparison/source-history context, not extra
  premises for the N04 argument.
- [FIRST_DERIVATION.md](FIRST_DERIVATION.md) was saved before opening either
  named main note. Its SHA256 is
  `cd43d2d811bff9bccb69d8a58bd07aacefc167a686bc3c8261c85f9542c29424`.
  Afterwards I read MAIN11 in full (82 lines) and the correctly named
  **MAIN12_FULL_SHELL_ADJOINT_ISOMORPHISM.md** in full (90 lines).
  MAIN11's component qualification is resolved by N04's two-conormal
  argument; MAIN12's retained-mode compensation agrees with the saved
  reconstruction. Its optional Fredholm-index corollary is unnecessary
  because N04 supplies the explicit M argument.
- This is **author-exposed advice, not blind work**: the frozen N04 body
  itself reproduces the Main12 alternative at lines 276–299 before the
  standalone main notes were read. N03's standalone files were not read;
  their history and the main notes' independent authorship are not findings
  of this checker. No main note is promoted to an accepted premise.
- There are no unread portions of the requested frozen candidate, receipt,
  decoded carrier statement/proof, MAIN11 or MAIN12. Other project records,
  worker-local memories, N03 standalone bodies, underlying external papers
  and their foundational references were not audited. No mathematical
  computation, submission, helper, model/account/Goal/Git change or further
  task was undertaken. The only writes are these checker artifacts.

**Earliest exact mathematical gap requiring correction: none found.**
The remaining Br / Delta F information is deliberately retained in the
statement. Its vanishing, a new sign estimate, or general N/X/CB/SC
uniqueness is neither proved nor certified here. Any later worker-native
submission remains the main's responsibility.
