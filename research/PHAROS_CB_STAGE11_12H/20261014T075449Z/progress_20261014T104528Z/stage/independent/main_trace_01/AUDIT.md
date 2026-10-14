# Whole weak-trace and resonant-minimum audit

Native helper sub47, activation 20261014T075449Z. ADVICE ONLY.
Object: the complete current MAIN08--MAIN11 necessary-cost argument.
Author manuscript snapshot hashes and precise reading exposure are in
SOURCES.md. This is not a native verifier verdict or a fact submission.

In the plain-text formula blocks, suffix digits on scalar quantities
denote powers (k2=k squared, rho3=rho cubed, and similarly for e, n and
absolute values); ||.||2 denotes the L2 norm. The regulator e is epsilon,
distinct from basis functions e_j.

## Verdict

**The claimed full limit is correct at its stated necessary-cost scope.**
I found no false coefficient or unresolved mathematical gap in the current
MAIN08--MAIN11 argument. In particular, the weak H1 entrance is sufficient;
the old unsupported C1 assertion about the original f_a is not needed;
and regulator-dependent resonant minimizers, including unbounded ones,
do not invalidate the limit. The local estimate for modes invisible to
the complete trace is the essential step beyond fixed-response convergence.

This conclusion concerns the fixed original strictly nested pair and its
actual response. It proves neither canonical nonradiation, an opposite
inner return, nor general N/X/CB/SC uniqueness. The missing physical
small-o estimate remains a substantive source problem.

There is one important **review-protocol limitation**: my initial file
reads unintentionally exposed MAIN11 section 1 and MAIN08's smooth energy
identity before freezing RECONSTRUCTION_FROZEN.md. I disclosed the exact
ranges there before reading the remaining proofs. The honest label is
**statement-informed, partly proof-exposed reconstruction, followed by a
complete author-exposed proof audit**. It must not be reported as a blind
reconstruction or strict completion of the requested pre-proof firewall.

## 1. Fixed hypotheses and accepted inputs

Fix the original k>0, d in S2 and p=exp(ik d.x), with coefficient one.
Keep the strictly nested CB pair, closure(D_-) compactly contained in D_+,
its complete smooth embedded one-sided boundaries, connected materials,
connected complete boundaries, and connected own exteriors. The complete
complex FF4 far fields agree. No new wave, density, or geometry is chosen.

Let Omega=D_+ minus closure(D_-), U=U_-, and let q and r be the actual
material-outward conormals on Gamma_- and Gamma_+. The actual common field
U is smooth on the closed shell, solves (Delta+k2)U=0, and vanishes on both
walls. Put rho=|U|, zero extended from Omega, and

    J=Im(conjugate(U) grad U),
    a=|J|2/rho3 on {rho>0}, zero on {rho=0},
    mu=rho*a,
    nu=(Delta+k2)rho=a dx+sigma,
    sigma=2|a_R| H2|R+|q|dS_-+|r|dS_+.

Here mu is the nonnegative **function** in MAIN08, not the positive-part
measure named mu elsewhere in accepted a47. R is exactly a47's regular
interior real-analytic nodal-sheet locus; it may be empty. The remaining
interior zero set and both wall-critical sets carry no additional sigma.

Accepted input checks:

* **a47c11bc04d476f2**, assertion 5 and its complete proof, supplies the
  preceding full-space amplitude law, finiteness, integrability of a,
  Lipschitz zero extension, and complete singular classification. Its
  hypotheses are exactly this original strictly nested physical pair.
  Its proof's spectral input also supplies the full Dirichlet eigenspaces.
  Its earlier positive-part, Fourier and angular clauses are not needed
  for this audit. No analytic-wall/simple-divisor condition from e1a is
  imported into the present argument.
* **2abf707933a28273**, the exterior analytic framework actually stated
  and established in its proof addendum A--B, supplies the outgoing
  Dirichlet map at every fixed real k, bounded H1 local dependence on
  H1/2 boundary data, continuation, exterior uniqueness, and the usual
  trace/boundary regularity framework. Both original obstacles satisfy
  its bounded smooth/connected-own-exterior hypotheses. No real-frequency
  single-layer inverse, nonresonance, star-shapedness or trapping condition
  is used. Its symbol Lambda denotes a single-layer map in the main
  statement; that must not be confused with MAIN08's exterior DtN Lambda_+.
* **2c98210dc59fde04**, assertion 3, is needed only for the later consumer
  B(v)=0 => t=0 as a weak outer trace. Apply its one-obstacle statement
  to D_+ and U_+: bounded nonempty smooth complete wall, connected own
  exterior, same coefficient-one plane, actual outgoing solution. The
  common-field identity identifies its q with the present r. The fixed
  real-phase sublevel estimate implies area{r=0}=0. No curve, angle,
  finite-order ansatz or extra hypothesis from its later clauses is used.

All three graph files and saved native S/P hashes match their entry
bindings. Fresh native searches/getters failed, so these are authenticated
saved-native/current-graph inputs, not claimed successful fresh getters.
No unverified N01/N02/main note is treated as an accepted premise. The
source entrance needed below is reconstructed directly in section 7.

## 2. Full measure limit, with the boundary masses retained

On Omega define r_e=(rho2+e2)^(1/2), e>0. This r_e is not zero extended.
It is smooth on the closed shell, equals e on both walls, and has zero
normal derivative there. Direct differentiation gives, almost everywhere,

    V_e=(Delta r_e+k2 r_e)/r_e
       =mu/(rho2+e2)+e2|grad rho|2/(rho2+e2)2
                            +k2 e2/(rho2+e2) >=0.

The equality |grad U|2=|grad rho|2+mu is used only almost everywhere.
At nodal points the right-side representatives can be assigned arbitrary
null-set values. The left side is a bounded smooth coefficient for each
fixed e, so no artificial singularity at fixed e is introduced.

Take

    G_e(t)=t arctan(t/e)/2,
    G_e'(t)=[arctan(t/e)+(t/e)/(1+(t/e)2)]/2,
    G_e''(t)=e3/(t2+e2)2.

For t>=0, G_e'(0)=0, 0<=G_e'<=pi/4 and
|G_e(t)-pi t/4|<=e/2. The critical-node chain rule is valid for the
**actual field**, without assuming a general measure chain theorem:
G_e(|U|) is a smooth function of |U|2, including at zero, since its
expansion is |U|2/(2e)-|U|4/(6e3)+... near zero. Its value and first
normal derivative vanish on both walls. Thus its zero extension has no
wall delta at positive e. Compute its ordinary Laplacian off the
volume-null nodal set; equality almost everywhere and integrability give
the whole-space identity

    Delta G_e(rho)=G_e'(rho)(a-k2 rho) dx+m_e,
    dm_e=e3|grad rho|2/(rho2+e2)2 dx.

Equivalently the measure chain rule has the term G_e'(rho)sigma=0.
There is no unaccounted term at critical nodes. The direct calculation
in MAIN08 section 5 provides a complete justification of its earlier
chain-rule sentence.

Bounded convergence against a+k2 rho and uniform convergence of G_e give

    m_e -> (pi/4)[Delta rho-a dx+k2 rho dx]=(pi/4)sigma.

All measures m_e are nonnegative and supported in the same compact
closed shell. Testing with a cutoff equal to one near that entire set
gives convergence and boundedness of their total masses. Smooth uniform
approximation therefore gives full weak convergence on continuous tests.
Further,

    0<= e mu/(rho2+e2)<=a/2,
    0<= k2 e3/(rho2+e2)<=k2 e,

and both displayed densities tend to zero in L1. Hence

    e V_e 1_Omega dx -> (pi/4)sigma.

**Restriction issue.** These are measures on R3, initially given by
volume integrals over Omega. The limit is supported on closure(Omega).
Restricting sigma to the *open* Omega after taking the limit would remove
the two physical-wall masses and would be wrong. MAIN08--11 do not make
that restriction. H1 shell extensions below are a means of testing this
full measure, not Helmholtz continuation through material.

The constants check directly. At a regular wall, rho=b n+O(n2), n>=0,
and normal scaling uses int_0^infinity (1+u2)^(-2)du=pi/4. At a regular
interior sheet the same calculation has two sides and gives pi/2. Thus
the coefficients are pi|q|/4, pi|r|/4 on the walls and pi|a_R|/2 on R,
exactly pi/4 times the accepted sigma. No coefficient correction is due.

## 3. Weak H1 trace, extension independence, and the form identity

For compactly supported smooth complex h, write L0=||grad rho||_infinity
and R0=||rho||_infinity. Positivity of nu and distributional integration
by parts give

    int |h|2 dnu
      =-2 Re int conjugate(h) grad rho.grad h+k2 int rho|h|2
      <=2L0||h||2||grad h||2+k2 R0||h||2^2
      <=C||h||H1^2.

Both a dx and sigma inherit this bound. Completion constructs continuous
trace maps H1(R3)->L2(nu), L2(a dx), and L2(sigma). The a dx trace equals
the usual Lebesgue representative: take a common almost-everywhere
subsequence of H1 and weighted-L2 approximants. On compact regular sheet
patches and either smooth wall, local flattening and the elementary
one-dimensional trace inequality identify this trace with the ordinary
surface trace. The remaining singular set has zero sigma by a47.

For a shell function w in H1(Omega), use a bounded compactly supported
H1 extension, obtained by smooth boundary charts/reflection. The trace
is independent of that extension: two extensions agreeing in Omega have
the same interior traces and the same one-sided wall traces, while sigma
charges only those pieces. Alternatively, for their difference h=0 on
Omega, the preceding integration identity extends by density; its right
side is zero since rho and grad rho are supported there. Therefore the
nu trace of h is zero. This also proves independence without assigning
point values on an arbitrary null set.

The uniform approximating-measure estimate is equally decisive:

    int |h|2 dm_e
      =-2 Re int conjugate(h) G_e'(rho)grad rho.grad h
           -int G_e'(rho)(a-k2 rho)|h|2
      <=(pi/2)L0||h||2||grad h||2+(pi/4)k2 R0||h||2^2.

Here the negative a term is dropped only in the upper estimate, not in
the exact identity or limit. In particular the constant is independent
of e. If h_j is smooth and converges to h in H1, Cauchy--Schwarz bounds
the difference of its squared integrals against m_e by

    C||h-h_j||H1 (||h||H1+||h_j||H1),

uniformly in e. The same estimate holds for sigma. Passing first e->0,
then j->infinity, gives for every fixed H1 shell function w

    int |w|2 dm_e -> (pi/4)||Tr_sigma w||2^2.

Polarization gives the corresponding fixed sesquilinear limit. It also
gives limits with any fixed smooth cutoff chi: apply it to chi w and w.
This avoids any concern about smoothness of sqrt(chi). For nonnegative
chi the uniform norm bound follows immediately from 0<=chi<=||chi||inf.

The other terms in eP_e vanish for this weak w as well, because
a|w|2 is integrable by the trace bound. Define

    E_e(w)=int_Omega r_e2 |grad(w/r_e)|2,
    P_e(w)=int_Omega V_e|w|2,
    Q(w)=int_Omega (|grad w|2-k2|w|2).

For fixed e all coefficients are bounded, and r_e is bounded away from
zero. The smooth integration-by-parts identity extends to H1 by density:

    E_e(w)-P_e(w)=Q(w).

The boundary contribution is minus int |w|2 partial_n r_e/r_e, which is
zero on BOTH walls regardless of w's outer trace. Consequently

    lim e E_e(w)=lim e P_e(w)=(pi/4)||Tr_sigma w||2^2.       (A)

This proves only the fixed-response O(1/e) estimate. It does not prove
small-o or a finite unregularized quotient energy. MAIN09 correctly
replaces the earlier inappropriate C1 entrance by this H1 argument.

## 4. Uniform coercivity on the entire E

Let E={z in H1_0(Omega;C):(Delta+k2)z=0}, with every multiplicity retained.
The full Dirichlet spectrum on this bounded smooth shell makes E finite
dimensional; boundary elliptic regularity makes its members smooth on
the closed shell. For z in E, Q(z)=0 and hence, for 0<e<=1,

    E_e(z)=P_e(z)>=int mu|z|2/(rho2+1).

The last form is positive definite. Here is the exact physical reason,
which avoids any extra geometric assumption or a connectedness shortcut
for shell modes. If J were zero on a ball where U is nonzero, U would
have a constant phase on that ball. Some nontrivial real linear
combination of Re U and Im U would vanish there. Interior continuation
in the connected own exterior G_- makes it vanish everywhere. This is
impossible for p+s with the unit incident plane: along a remote ray
parallel to d, its imaginary part after any fixed phase rotation is
sin(kR-alpha)+O(1/R), which cannot vanish for all large R.

Thus {mu>0} meets every nonempty open set where U is nonzero. Any nonzero
z has a nonempty open set on which it is nonzero, and the actual analytic
U cannot vanish identically there. Their intersection therefore contains
a smaller set where |z|>0 and mu>0. The integral is strictly positive.
Compactness of the unit sphere of the full finite-dimensional E now gives

    E_e(z)>=c||z||H1^2,   z in E, 0<e<=1, c>0.          (B)

The constant depends on the fixed field, k and geometry. No uniformity
over all CB obstacles is asserted or needed. No shell resonance is
removed and no coercivity of Q on the full H1_0 space is claimed.

## 5. Varying minimizers and all regular nodal patches

Let v be the actual inner-zero H1 response with F(E)=0. In the
linear-first convention, the weak equation Lv=-f gives

    Q(v,z)=F(z)=0 for z in E,
    Q(v+z)=Q(v).                                      (C)

For each fixed e the positive definite quadratic part on E has a unique
affine minimizer z_e. By the fixed competitor z=0 and (A), eE_e(v+z_e)
is bounded. The energy seminorm triangle and (B) give

    E_e(z_e)<=2E_e(v+z_e)+2E_e(v),
    ||z_e||H1<=C e^(-1/2).                            (D)

All fixed finite-dimensional C1 norms obey the same bound. This is an
estimate, not an assumption of bounded minimizers.

Put sigma_R=2|a_R|H2|R and

    K={z in E:Tr_R z=0 in L2(sigma_R)},   E=H direct-sum K,

with any fixed Hilbert complement H. Since all E modes vanish on both
walls, K is also the kernel of Tr_sigma on E. A member of K vanishes
pointwise on every regular R patch: it is smooth, the density is positive,
and its trace vanishes almost everywhere. It vanishes on the walls too.

On a fixed compact regular sheet or noncritical wall patch, use signed
or one-sided normal distance n. There U=n A with |A| bounded below, so
rho is comparable to |n| and |grad rho| is bounded. For k in K,
|k(y,n)|<=C||k||H1 |n|. Every bounded cutoff chi supported in that collar
therefore satisfies

    int chi |k|2 dm_e
       <=C||k||H1^2 e3 int n2/(n2+e2)2 dn
       <=C' e2||k||H1^2.                             (E)

The last integral is O(1/e), not O(1/e2). This is a direct n=e u
rescaling. Write z_e=h_e+k_e. The fixed projections and (D) imply
||k_e||H1=O(e^(-1/2)); hence its local squared m_e norm is O(e), and
tends to zero. This is precisely why an unbounded trace-invisible mode
cannot cancel the local limiting mass. It is stronger than simply
knowing its limiting trace is zero for each fixed mode.

Finitely many regular interior patches detect all trace-visible modes.
Indeed the intersection of the kernels of all local positive trace forms
is K. If a finite intersection L is larger than K, choose z in L minus
K and one patch with a nonzero trace of z. Intersecting with that patch's
kernel strictly lowers the dimension. In at most dim E-dim K steps the
intersection is K. Choose smooth nonnegative tubular cutoffs with sum
chi<=1. Their limiting Gram form is positive definite on H. By (A) and
polarization the corresponding m_e Gram matrices converge to it and are
uniformly positive definite for small e. This is a finite patch argument,
not a global geometric regularity assumption.

Using dm_e<=eV_e dx, (C), and the bounded scaled minimizing energy,

    int chi |v+z_e|2 dm_e<=eP_e(v+z_e)=O(1).

The fixed v term is bounded by the uniform trace estimate. The k_e term
tends to zero by (E). Consequently h_e is bounded in H. Along a sequence
realizing any liminf we may pass to a subsequence on which h_e->h in E's
smooth finite-dimensional topology. We conclude nothing stronger about
k_e than the proved bounds. If K=E, H is zero and this detection step is
empty; if R is empty this includes the entire resonance space.

For any further finite collection of regular sheet/noncritical wall
patches with smooth nonnegative weights summing to chi<=1, the same h
then satisfies

    int chi |v+h_e+k_e|2 dm_e
       ->(pi/4)int chi |Tr_sigma(v+h)|2 d sigma.       (F)

The k_e cross terms tend to zero by Cauchy--Schwarz and (E); convergence
for v is the proved weak H1 limit, not continuity of v at nodes. Strong
finite-dimensional convergence deals with h_e-h.

The rest of eP_e is nonnegative and eQ(v) tends to zero. Hence (F) gives
a lower bound for the full minimizing liminf. To exhaust the trace, take
compact subsets of the regular locus carrying all but an arbitrarily
small amount of the finite measure |Tr_sigma(v+h)|2 sigma. Each is
covered by finitely many such patches. A smooth partition supplies
weights with total at most one and equal to one on that compact set.
Regularity of the finite measure then gives

    liminf e min_E E_e(v+z)
       >=(pi/4)||Tr_sigma(v+h)||2^2
       >=(pi/4)min_E ||Tr_sigma(v+z)||2^2.             (G)

This explicitly justifies the finite regular-patch exhaustion. Critical
sets have no sigma by a47. Varying minimizers could create additional
positive energy near them, but that cannot lower (G). Nor can it create
an omitted positive term in the *minimum limit*: the trace image of E is
finite dimensional and closed, so a fixed trace minimizer z0 exists, and

    limsup e min_E E_e(v+z)
       <=lim eE_e(v+z0)=(pi/4)min_E||Tr_sigma(v+z)||2^2. (H)

Equations (G)--(H) establish the entire limit. There is no exchange of
limit and minimum based merely on fixed-vector convergence.

All modes have zero wall trace and v has zero inner trace. Therefore

    lim_(e->0) e min_(z in E) E_e(v+z)
      =(pi/4)[B(v)+min_(z in E)||Tr_R(v+z)||L2(sigma_R)^2],
    B(v)=int_Gamma+ |r||t|2,  t=Tr_+v,

which is exactly MAIN11 equation (1).

Only shell representatives are varied in this mathematical minimum.
Their zero wall traces leave the original t unchanged; a zero extension
of a nonzero shell mode generally adds conormal surface sources. It is
not substituted for the unique global outgoing response to the original
canonical source.

MAIN10's separate outer-collar proof is also valid: on a regular wall
collar |r_e grad(z/r_e)|<=C||z||H1, so its scaled local energy is O(delta)
under (D). Apply the fixed-H1 limit to chi_delta v, hold delta fixed as
e->0, then let delta->0 and exhaust {r!=0}. The derivative of chi_delta
enters only the comparison with the fixed v, where its scaled error
vanishes; it does not enter the localized z estimate. Its order of
limits is correct.

## 6. Pseudoinverse and full kernel convention

Choose real-valued e_1,...,e_m forming a basis of the real Dirichlet
eigenspace whose COMPLEX span is E. This is the precise interpretation of
MAIN11's phrase "full real basis of E"; it is not a real basis of the
underlying 2m-dimensional complex space. Set

    G_ij=int_R e_i e_j d sigma_R,
    b_i=int_R (Tr_R v)e_i d sigma_R,
    c_R=int_R |Tr_R v|2 d sigma_R.

For coefficients alpha in C^m,

    ||Tr_R(v+sum alpha_j e_j)||2^2
       =c_R+2 Re(alpha* b)+alpha*G alpha.

If c is in ker G, sum c_j e_j has zero nodal trace, so c*b=0. Thus b
belongs to range G over C. Invert G only on its range, keeping the full
kernel, and complete the square:

    min=c_R-b*G^dagger b,
    alpha_min=-G^dagger b+ker G.

The value is real and nonnegative. Complex conjugation in b* is essential;
the printed formula has it. It is basis independent and includes empty
R, G=0, repeated eigenvalues and every trace-invisible mode. The result is
the exact distance of the actual nodal trace to Tr_R(E), not a formula
for freely prescribed source data.

## 7. Actual canonical source and response entrance, independently checked

The necessary-cost theorem needs only the original a-weighted canonical
source's existence, bounded psi, full F(E)=0, and actual H1 response.
It does not need the harder phase regularity, strict positive distance,
uniqueness of e_*, or the later spatial adjoints in N01/N02. These minimal
inputs can be proved directly rather than borrowed as unverified facts.

Use the SAME original theta=arg U, defined a.e. for a dx. Let T be the
closed space of theta-measurable functions in L2(a dx), and P its
orthogonal conditional expectation. Since a is integrable, p and every
smooth E mode belong to this Hilbert space. The image (I-P)E is finite
dimensional and closed, so choose e_* minimizing
||(I-P)(p-e)||L2(a dx) over the ENTIRE E. Define

    g=p-e_*, phi=Pg, psi=(I-P)g, f_a=a psi,
    F_a(w)=int_Omega a psi conjugate(w).

Conditional expectation is an L-infinity contraction. As g is bounded
on the closed shell, phi and psi are bounded. The normal equations give
psi orthogonal to (I-P)E; psi is already orthogonal to T. Thus

    F_a(e)=int a psi conjugate(e)=0 for EVERY e in E.

If a minimizing representative were nonunique, (I-P)e_* and hence psi
and f_a would still be unique; no strict-gap theorem is needed here.
This does not redefine the existing canonical source: it uses precisely
its printed least-squares definition and leaves all original coefficients
in its residual. The stronger N01 assertions can remain separate.

The full trace bound above gives

    |F_a(w)|<=||psi||L2(a dx) ||w||L2(a dx)<=C||w||H1(Omega).

The integral is literal and absolutely convergent. The same estimate on
ambient tests proves the zero-extended f_a is a compact H^-1(R3) source,
while bounded psi and integrable a also give f_a in L1. There is no added
surface distribution. This supplies the all-H1 extension needed for
complete weak Green conormals, not merely a functional on H1_0(Omega).

Let W=Phi_k*f_a, with L Phi_k=-delta, and let K_- be the accepted full
outgoing Dirichlet solution operator. Then

    v_a=W-K_-(Tr_- W) in G_-.

The local H1 mapping of W can be checked explicitly. Cut off Phi_k by a
smooth function equal to one near zero and on the required compact set
of differences. The truncated kernel is integrable and its Helmholtz
derivative is -delta plus a smooth compact term. Its Fourier transform
is bounded at finite frequencies and O((1+|xi|2)^(-1)) at large
frequencies. It therefore maps compact H^-1 to H1 locally. The accepted
boundary trace and exterior solution estimate complete the construction.
This v_a solves Lv_a=-f_a, is outgoing, and has zero complete inner trace.
Exterior uniqueness makes it the actual response, without a shell inverse
or a selected zero resonance convention.

Its outer trace t is H1/2. The source has no outer-wall delta; hence the
shell conormal equals the exterior DtN response Lambda_+t. The full weak
Green equation with the literal F_a gives

    Q(v_a,z)=F_a(z), z in H1_0(Omega),
    Q(v_a)=Re F_a(v_a)+Re <Lambda_+t,t>.

In particular (C) follows on all of E. This proves the actual source's
resonance compatibility without assuming t=0, nonradiation, or any new
source constraint. It also independently pays the old f_a's H1 entrance.
No C1 gain for f_a has been asserted.

The same minimal argument applies separately to the bounded source f_mu
defined by the mu-weighted minimization. It does not identify it with
f_a or with rho f_a. The exact comparison remains

    f_mu=rho f_a+mu[(e_a-e_mu)+(phi_a-phi_mu)(theta)].

Both correction terms remain. No source replacement is used to prove the
old-source cost formula. MAIN08's smooth f_mu consumer can, if desired,
use the stronger bounded-source regularity; the weak proof already
suffices and removes any dependence on that gain.

## 8. Gap list and changes needed for a standalone submission

* **No blocking mathematical gap found in the current candidate.** The
  complete proofs, with their explicitly supplied accepted amplitude
  input, establish the claimed limit. The above details make its brief
  localization/exhaustion and actual-source entrance fully checkable.
* **Procedural exposure gap:** the requested exact pre-proof isolation
  was not met. RECONSTRUCTION_FROZEN.md records the overread before the
  rest of the proof audit. This cannot be repaired by relabeling the run;
  any later truly blind check would need a different unexposed reader.
  No new reader is launched or requested by this advice.
* **Native retrieval limitation:** three fact_search attempts and four
  with-proof getters returned errors. Current graph bytes and saved
  native S/P were authenticated against ENTRY_FACT_BINDINGS. This is the
  authorized fallback, not fresh native acceptance. No infrastructure,
  account, model, API or verification service was changed.
* **Submission wording:** write "real-valued basis whose complex span is
  E" in the pseudoinverse formula. Make explicit that all measure limits
  are on the closed shell as embedded in R3, and all constants are for
  this fixed physical field. These clarify existing content rather than
  repair a false formula.
* **Submission self-containment:** carry the minimal source construction
  in section 7, or its complete checked equivalent, into the integrated
  statement/proof. A bare reference to unaccepted N01/N02 is not a valid
  fact-graph dependency. The necessary entrance is proved here and is
  materially smaller than claiming all of those author manuscripts.
* **Retired regularity:** old MAIN08 v01/v02 are not the audited theorem.
  Their unsupported assertion about f_a remains retired. The current
  MAIN08 correction and MAIN09 weak trace are coherent and sufficient.

No author file was edited. This audit itself is mathematical advice,
not a verifier-accepted predecessor.

## 9. Genuine progress and the remaining physical upper bound

Classification for this specific source-domain mechanism:
**MODEST BUT REAL PROGRESS.** The real new understanding is the exact
complete trace cost, its extension to the original weak source, and the
proof that no choice of the full resonant freedom can evade that cost.
These resolve a genuine domain ambiguity and an actual varying-minimizer
issue. They are stronger than a regular-vortex example or an unspecified
positive budget. The inherited amplitude classification a47 is counted
once, not as a new discovery in this stage.

Compared with the prior N frontier recorded in the current route board
and the 09:55 comparison, the positive weighted form and the phase
projection still did not supply the original response's domain or an
opposite real return. This candidate now computes the leading domain
obstruction precisely. It does not sign the retained real Green/DtN
term or prove an independent actual-source upper bound. The central N
contradiction has therefore **not** been reduced to a routine estimate.

More exactly, put

    D(v)=B(v)+dist_L2(sigma_R)(Tr_R v,Tr_R E)^2.

The theorem proves

    min_E E_e(v+z)=o(1/e)  iff  D(v)=0.

By the actual-wall input 2c98, B(v)=0 is equivalent to t=0 as a weak
trace, and exterior Dirichlet uniqueness then gives nonradiation. The
nodal distance condition is an additional requirement when R is present.
Thus a proof of the optimized small-o bound must establish a condition
which already includes canonical nonradiation; finite resonance
orthogonality supplies only finitely many conormal pairings and does
not establish that condition. A uniform O(1) quotient-energy estimate
would be still stronger, since vanishing leading trace cost does not
exclude slower divergences.

This is a source-specific problem about the same operator R_-f_a and
the same original q/r. The natural weighted positivity and the identity
E_e-P_e=Q(v) have equal positive leading terms and leave the actual real
source return in their finite difference. Neither gives the needed
upper bound for free. Even obtaining nonradiation alone would not supply
the opposite inner plane work used by the larger N route. No claim that
such a physical estimate is false, or that all source approaches fail,
is made. It remains a substantial unresolved physical/analytic step.

General N, X, CB and SC remain independently OPEN.
