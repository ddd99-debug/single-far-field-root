Run_id: 20260909T014255Z_a1b8a6a0cef8. Statement: # Binding scope clarification for parts C and D

In parts C and D of the complete text below, require explicitly that
the outer obstacle D_b is nonempty and that the shell

    A = D_b \ overline{D_a}

is a nonempty connected open set. Retain all stated smoothness,
boundedness, nesting and connected-individual-exterior hypotheses.
The inner obstacle D_a may be empty when the original admissible class
allows it; its boundary condition is then vacuous and its scattered
field is zero.

This convention is binding for C and D and for every supporting general
incidence-kernel or Cauchy-realization lemma used for C or D in the
appended complete proofs. It takes priority over an occurrence of
"connected shell", "nested geometry", or similar language there that
does not explicitly say nonempty. In particular, it supplies the nonempty
open shell in the restriction/unique-continuation argument and the
nonempty boundary patch in the injectivity argument for C_b.

These conditions hold automatically for all radial families in A and B.
No quantifier, coefficient choice, neighborhood, or conclusion of A or B
is changed. The original fixed-k, fixed-direction, coefficient-one-plane
uniqueness problem retains its entire stated admissible class, including
the empty obstacle if that class permits it. No nonemptiness condition
is added to the original Goal. Its empty-obstacle branch is proved
separately after the preserved original text.

The following original complete text is preserved byte for byte. Its
scope in C and D is interpreted with the preceding convention. A final
supplement proves the empty-obstacle branch; it does not assert a
solution of the remaining original problem.

---

# One canonical smooth auxiliary pair with flat actual far-field contrast

Complete scoped candidate, prepared for fresh checking. The general Borel
theorem used here is bound to the observed complete mathematical version
fd13ec7d99ef07e2259cd8350f58e655be9d49ef2f474acfbab1b2017bbd47fe.
Its native generation was still running when observed. Neither its eventual
status nor any previous native verdict is a mathematical premise.

Fix k=1, d=e_z, and let a<b be the first two positive zeros of the
spherical Bessel function j_1. Put

    Psi(theta)=theta_x+i theta_y,
    U0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(i x_z),
    r_*=a/2, X={x in R^3:|x|>r_*}.

U0 is interpreted by its regular entire extension at zero. Fix the exact
canonical first-order field W_p=p+V_p and real velocities f_R of M33,
the exact M47 quadratic choices v2, Zs, g_R, and the exact direct M48
third-order choices v3, Ts, h_R. No coefficient of those constructions is
reselected. In particular set

    v1=p-U0, s1=V_p, s2=Zs, s3=Ts,
    U1=W_p-U0, U2=v2+Zs, U3=v3+Ts,
    f_(R,1)=f_R, f_(R,2)=g_R, f_(R,3)=h_R, R=a,b.

For n>=4 define one infinite sequence recursively by the explicit
degree-n load, real rank-five graph correction with f_(b,n)=0, and
radial Cramer formulas in PROOF.md. At every such step the regular
degree-one coefficient is set to zero. These formulas depend only on
the already fixed prefix and n, never on a terminal truncation order N.

There exist epsilon0>0 and ONE common incident curve I(t), one outgoing
field curve S(t) on X, and two real graph-displacement curves H_R(t),
defined for real |t|<epsilon0, with all the following properties.

1. I(t,z) is entire and solves (Delta+1)I=0 in z for every t. It is
   C-infinity in t in the compact-open holomorphic spatial topology,
   including all fixed complex spatial derivatives. Its exact jets are

       I(0)=U0, I'(0)=p-U0, I^(n)(0)=n!v_n, n>=2.

   For every real parameter it is distribution-Herglotz with the
   plus-sign, complex-linear pairing E mu(x)=<mu,exp(i x dot omega)>.
   For t!=0 the correction I(t)-[(1-t)U0+t p] has a finite smooth
   spherical-harmonic density. The complete density can include the
   plane-wave Dirac mass t delta_(e_z); it is not asserted smooth.

2. S(t) is an actual smooth outgoing Helmholtz field on the same X for
   every t, with actual smooth full far field S^infinity(t). The curve
   is C-infinity on all real compact subsets of X and in every far-field
   C^m norm. Its jets are S(0)=0 and S^(n)(0)=n!s_n for every n>=1.

3. H_R is a real C-infinity curve with values in C-infinity(S^2),
   H_R(0)=0 and H_R^(n)(0)=n!f_(R,n). The domains

       D_R(t)={0} union {r theta:0<r<R+H_R(t,theta)}

   are bounded open smooth deformed balls with connected individual
   exteriors. For this one parameter interval,
   closure(D_a(t)) is contained in D_b(t); in particular they are
   distinct. Both whole boundaries stay in fixed collars inside X.
   Their first and second graph jets are precisely the fixed M47 f_R
   and g_R, and I''(0)/2 is precisely its fixed v2.

4. Let u_(R,t)^s be the actual outgoing scattered field of D_R(t)
   under the same I(t), with zero total field on the entire boundary
   and a common far-field normalization. For every q,m,L in N_0 there
   are C_(q,m,L)<infinity and 0<epsilon_(q,m,L)<=epsilon0 such that

       ||partial_t^q[(u_(a,t)^s)^infinity
                        -(u_(b,t)^s)^infinity]||_(C^m(S^2))
                    <=C_(q,m,L)|t|^L, |t|<epsilon_(q,m,L).

   This is one actual family flat to all orders, including parameter
   derivatives. It is not a separately chosen family for each L.

No convergence of the formal Taylor series or analyticity in t is claimed.
Neither exact same data at a nonzero t, graph continuation to one, nor the
original fixed coefficient-one plane-wave alternative follows. M50, M53,
and any assertion about this v2 being non-tempered are not premises.

The carrying complete proofs and primary dependency are specified by
SOURCE_BINDING.json and MINIMUM_SUBMISSION.md. The original Goal remains
open; this application has not been submitted by this author to a verifier.


# Additional complete scoped statements B--D

All conventions are those of part A. A curve is flat if every parameter
derivative at zero is zero in every fixed indicated smooth seminorm.

B. Given ANY smooth positive separated radial graphs based at the above
a,b, and a complex Helmholtz family U(t,x) jointly smooth on ONE fixed real
neighborhood containing all closed moving shells, based at U0, with both
whole moving traces flat, there are five fixed real quadratic inner graph
controls and five smooth scalar coefficients eta_j(t), all flat at zero,
such that changing only the inner graph by sum eta_j h_j gives an exact
Dirichlet eigenvalue 1 of real multiplicity at least two on the corrected
shell. There is a smooth complex Dirichlet eigenfield W(t), with independent
real and imaginary parts, whose pullback differs flatly from U(t). Every
graph and field Taylor jet is preserved. Both enclosed obstacles remain
bounded smooth, strictly nested with connected individual exteriors.
No global realization of W is asserted. In particular this theorem applies
to the single actual canonical family constructed in part A.

C. For smooth admissible nested obstacles with closure(D_a) inside D_b and
connected shell, at any fixed k>0 the vector space of globally entire
Helmholtz incidences giving identical scattered far fields embeds linearly
into the complex Dirichlet eigenspace of that shell at k^2. It is finite
dimensional, and contains only zero if k^2 is not an eigenvalue.
Consequently for ANY smooth nested radial family with a nonzero smooth
entire incident family and actual flat far-field contrast there is a common
positive smooth dilation c(t)=1+flat, preserving every graph/incident jet
and actual flat contrast, and a sequence t_n decreasing to zero, such that
at each t_n NO nonzero entire incidence gives exact equal far fields for
the dilated pair. This rules out universal incidence-only repair of
arbitrary smooth jet realizations; it does not rule out graph corrections
or the specific corrected family in B.

D. For the same nested smooth geometry, let W solve Helmholtz smoothly
on the closed shell, vanish on both whole boundaries, and put
q=partial_nu W on Gamma=boundary(D_b), with nu pointing out of D_b.
Let T_b be the outgoing exterior Dirichlet-to-Neumann map and
C_b v=partial_nu v-T_b(v|Gamma). W has a common global entire-incident
plus outgoing realization on the exterior of D_a if and only if
q belongs to range(C_b) in that incident class. The same equivalence holds
for distribution-Herglotz incidence, and for the singleton containing the
specified coefficient-one plane p_d (then the condition is q=C_b p_d).
C_b is injective. Nonzero W requires nonzero incident.
At k=1 and D_b=B_R, in an orthonormal real spherical-harmonic basis,
the only possible regular incident coefficients are
c_lm=i R^2 h_l(R) q_lm. Entire realization is equivalent to
sup_(l,m) A^l |q_lm|<infinity for every A>0. Distribution-Herglotz
realization is equivalent to polynomial growth in l of h_l(R)q_lm,
uniformly in m. For one normalized real zonal harmonic per l>=2,
q_l=eta^l, 0<eta<1, gives real-analytic zero-Dirichlet local Cauchy
data with an actual Helmholtz germ on eta R<r<R/eta, but no entire
realization. The sequence q_l=(2R)^l/(2l-1)!! has entire realization
but no distribution-Herglotz realization. These hostile Cauchy germs
are not asserted to have a second zero boundary.

These statements and the complete supporting lemmas are to be verified
as a single scoped theorem, with all dependencies and the actual canonical
application. No exact physical pair for the fixed coefficient-one plane,
original uniqueness, convergence of the formal series, or membership of
the particular repaired q in the Cauchy range is claimed.


---

# Complete supplement: empty-obstacle branch of the original fixed-plane problem

Fix k>0 and a real unit direction d. Keep the exact incident field

    p_d(x) = exp(i k d dot x)

with coefficient one. Suppose the original admissible class allows the
empty obstacle, and suppose two admissible obstacles have the same full
far field for this incident, with at least one obstacle empty. Then both
obstacles are empty, so they are equal.

Indeed, the scattering solution for the empty obstacle is the incident
itself and its scattered field and far field are zero. Let D be the
other obstacle. Its actual outgoing scattered field therefore has zero
far field. Rellich's lemma implies that this field vanishes outside a
ball containing D. Unique continuation in the connected exterior of D
then implies that it vanishes throughout that exterior.

If D is nonempty, its boundedness and openness imply that its boundary
is nonempty. Smooth exterior boundary regularity permits taking the
trace of the total field on that boundary. Since the scattered field
vanishes, the total trace equals p_d, but the sound-soft boundary
condition requires it to equal zero. This contradicts

    |p_d(x)| = 1 for every real x.

Hence D is empty as well. If the admissible class already excludes the
empty obstacle, this branch is simply absent. The argument imposes no
new condition on the original class.

This proof specifically uses the fixed coefficient-one plane, which
has no real zeros. It does not justify a nonempty-boundary argument for
an empty outer obstacle in the separate general entire-incidence
statements. For D_a=D_b=empty, all entire incidences have the same zero
far field and C_b is the zero map; this is why the explicit C/D scope
convention is necessary.

No assertion here realizes the spectrally repaired field by the fixed
plane at nonzero parameter. In particular, the exact condition
q=C_b p_d for the particular repaired q remains to be proved. The
original uniqueness problem outside this elementary empty-obstacle
branch remains unresolved.
. Proof:
# Binding scope clarification for parts C and D

In parts C and D of the complete text below, require explicitly that
the outer obstacle D_b is nonempty and that the shell

    A = D_b \ overline{D_a}

is a nonempty connected open set. Retain all stated smoothness,
boundedness, nesting and connected-individual-exterior hypotheses.
The inner obstacle D_a may be empty when the original admissible class
allows it; its boundary condition is then vacuous and its scattered
field is zero.

This convention is binding for C and D and for every supporting general
incidence-kernel or Cauchy-realization lemma used for C or D in the
appended complete proofs. It takes priority over an occurrence of
"connected shell", "nested geometry", or similar language there that
does not explicitly say nonempty. In particular, it supplies the nonempty
open shell in the restriction/unique-continuation argument and the
nonempty boundary patch in the injectivity argument for C_b.

These conditions hold automatically for all radial families in A and B.
No quantifier, coefficient choice, neighborhood, or conclusion of A or B
is changed. The original fixed-k, fixed-direction, coefficient-one-plane
uniqueness problem retains its entire stated admissible class, including
the empty obstacle if that class permits it. No nonemptiness condition
is added to the original Goal. Its empty-obstacle branch is proved
separately after the preserved original text.

The following original complete text is preserved byte for byte. Its
scope in C and D is interpreted with the preceding convention. A final
supplement proves the empty-obstacle branch; it does not assert a
solution of the remaining original problem.

---

# Canonical applicability of the complete Borel realization theorem

All coefficients are coefficients of t^n, without factorials. Parameter
derivatives at zero are therefore n! times these coefficients. The exact
canonical seed and all source bytes are those in STATEMENT.md and the
source binding. No native verdict is used as a premise.

## 1. A prefix-preserving recursion, rather than separate finite existences

The complete M48 finite-order companion supplies an explicit induction
operation in Sections 4--5. Its formula has no final-order parameter N.
We record that operation to define a single sequence by ordinary recursion.
First fix degrees zero through three exactly as in STATEMENT.md; the
quadratic and direct third proofs establish their whole trace equations.

Suppose coefficients through n-1 have already been fixed, where n>=4.
Put kappa_R=j_1'(R) and tau=y_1(b)/y_1(a), and define

    L_(R,n)=sum_(j=0)^(n-1) sum_(s=1)^(n-j)
       [partial_r^s U_j(R)/s!]
       sum_(k_1+...+k_s=n-j; 1<=k_i<=n-1)
                      product_(i=1)^s f_(R,k_i).                 (1)

Every sum in (1) is finite. It is the coefficient of t^n in the trace
of the finite field sum_(j<n)t^j U_j on the graph
r=R+sum_(j<n)t^j f_(R,j). Its lower trace coefficients vanish.
For fixed n this finite field is an actual Helmholtz field on r>0,
and the small moving shell is contained in a fixed annulus there.

The real current Im(conjugate(P_t) grad P_t) of that finite field has
zero divergence. Its trace first begins at order n. Thus the order-n
flux on the R-graph, with the outward-from-the-ball normal, is exactly

    -t^n R^2 kappa_R Im int_(S^2) conjugate(Psi)L_(R,n) dOmega.

Corrections of order t in normal, area or normal derivative first
contribute at order n+1. Equality of the two actual shell fluxes gives

    b^2 kappa_b Im int conjugate(Psi)L_(b,n)
      =a^2 kappa_a Im int conjugate(Psi)L_(a,n).                    (2)

The Wronskian gives tau=a^2 kappa_a/(b^2 kappa_b). Consequently, writing
the full degree-one projection as

    P_1(L_(b,n)-tau L_(a,n))
           =delta_+ Psi+delta_- conjugate(Psi)+delta_0 theta_z,

we have delta_+ real. There is no assumption that delta_0 vanishes.
Define the new real graph coefficients deterministically by

    f_(b,n)=0,
    f_(a,n)=1/(tau kappa_a) {
       delta_+ +(5/4)[delta_- conjugate(Psi)^2+conjugate(delta_-)Psi^2]
       +(5/2)[delta_0 theta_z conjugate(Psi)
                           +conjugate(delta_0)theta_z Psi] }.       (3)

The whole-sphere polynomial projections 4/5 and 2/5 in the complete
M48 proof show that (3) solves all three complex degree-one compatibility
equations. Reality follows from (2). No division by Psi occurs, so the
two poles are included. Set

    F_(R,n)=-L_(R,n)-kappa_R Psi f_(R,n).

Then P_1 F_(b,n)=tau P_1 F_(a,n). For every harmonic degree l!=1 and
every m define

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_(n,lm)=[F_(a,n,lm)y_l(b)-F_(b,n,lm)y_l(a)]/Delta_l,
    beta_(n,lm)=[j_l(a)F_(b,n,lm)-j_l(b)F_(a,n,lm)]/Delta_l.        (4)

For l=1 define alpha_(n,1m)=0 and
beta_(n,1m)=F_(a,n,1m)/y_1(a). All denominators are nonzero: the
complete all-degree argument proves Delta_0!=0 and Delta_l>0 for l>=2,
and the root Wronskian gives y_1(a)=-1/(a^2 kappa_a)!=0.

Finally define, using the whole convergent series,

    v_n=sum_(l,m)(alpha_(n,lm)+i beta_(n,lm))j_l(r)Y_lm,
    s_n=sum_(l,m)(-i beta_(n,lm))h_l(r)Y_lm,
    U_n=v_n+s_n=sum_(l,m)(alpha_(n,lm)j_l+beta_(n,lm)y_l)Y_lm.     (5)

These are uniquely specified by the already fixed prefix and (1)--(5).
Adding the degree-n graph term changes the degree-n trace only by
kappa_R Psi f_(R,n), and adding t^n U_n changes it only by U_n(R).
Their sum cancels F_(R,n); earlier coefficients are unchanged.

The induction operation maps every prefix satisfying the stated class
and trace invariants to one longer prefix with the same invariants.
Starting from the fixed seed and repeatedly applying this one operation
therefore defines a sequence for all integers n. Restricting that sequence
to order N gives the identical prefix for every later N. This is an
application of recursion on the natural numbers, not a compactness or
diagonal selection from unrelated finite-N existence statements. None
of the size constants or small physical intervals from the finite-N
theorem enter the definition.

## 2. The actual field classes and one common exterior

Here are the exact invariants propagated by the complete finite-order
proof. Each fixed order has finite azimuthal support. Every real graph
coefficient and each fixed positive-radius trace or radial derivative
has the angular form

    sum_(|m|<=M_n) exp(i m phi)(1-theta_z^2)^(|m|/2) A_m(theta_z),

where A_m is entire of finite exponential type. This class is an algebra,
is closed under conjugation and fixed polynomial factors, and is
equivalent in a fixed finite azimuthal band to the full harmonic estimate
|F_lm|<=C A^l/l!. Thus the finite products in (1) remain in the class.

At each order n, the all-degree determinant estimate in the companion
gives the actual bounds

    |alpha_(n,lm)|<=C_n A_n^l,
    |beta_(n,lm)|<=C_n A_n^l/(l!)^2.                               (6)

The constants may depend on n. This dependence is harmless for Borel
realization; its cutoffs are chosen using each coefficient's own finite
seminorms. There is no uniform-in-n or convergence assertion.

For completeness, the regular solid-harmonic/Bessel series and (6)
give normal convergence of v_n on every compact subset of C^3, with
all complex derivatives. In particular v_n is a global smooth
Helmholtz solution, and not merely a solution inside the two-sphere
shell. The exact identity (alpha+i beta)j-i beta(j+i y)=alpha j+beta y
explains the incident/outgoing split in (5).

The companion's finite Hankel polynomial proves, for positive real r,

    |h_l(r)|<=(2l-1)!! r^(-l-1) exp(r^2/(l+1)).                   (7)

Fixed radial derivatives have only finitely many shifts and polynomial
factors; angular derivatives likewise introduce polynomial factors on
the real sphere. Since (2l-1)!!/l!<=2^l, (6)--(7) give a summable
factorial majorant on every annulus 0<r0<=r<=M0 for every fixed spatial
derivative. Thus each s_n is an actual smooth Helmholtz field on all
r>0. At any fixed positive sphere its smooth outgoing series equals
the unique spherical outgoing Dirichlet extension, because its full
harmonic coefficients are exactly those of that extension. This proves
radiation and a smooth actual far field without interchanging an
infinite sum and a nonuniform large-radius limit.

The same invariant holds for all seed fields. U0 is one finite regular
mode. The canonical first solution has A1 coefficients X_l,Y_l on the
inner sphere. Dividing them by h_l(a), using
|h_l(a)|>=(2l-1)!!a^(-l-1) and (2l-1)!!>=l!, gives the A2 outgoing
bound, up to harmless fixed harmonic-normalization powers. Its incident
is p-U0, which is entire. M47 supplies (6) for Z=v2+Zs, and the
complete direct third proof supplies it for T=v3+Ts. Their graph
coefficients belong to the same real angular algebra.

Consequently the single predetermined choice r_*=a/2 works for every
s_n. Restrict the above fields to X={r>a/2}. For each n, all compact
smooth norms there and every fixed norm of its actual far field are
finite. No n-dependent collar boundary is chosen or intersected.

## 3. Exact discharge of the Borel hypotheses

The observation snapshot's formal-data items 1--5 now have the following
unconditional mathematical realizations from the complete canonical
proofs.

1. The plus-sign Funk--Hecke identity gives
   U0=E[Psi/(4pi i) dOmega]. It is entire, zero on both whole spheres,
   and its scattered part at the base is zero.
2. v1=p-U0 is retained exactly. All higher v_n are the entire fields
   just proved, including the original fixed v2, not a substituted
   second incident coefficient.
3. s1=V_p and all s_n are actual smooth radiating fields on the one
   X, with actual C-infinity far fields, by Section 2.
4. The initial graph coefficients are real analytic real functions,
   and (3) is a real whole-sphere polynomial at every later order.
5. The seed satisfies every trace coefficient through order three.
   Section 1's recursion cancels order n and retains all earlier
   orders. Any specified coefficient of the formal trace uses only
   a finite prefix, hence is exactly zero. This is precisely the
   formal chain-rule condition (H), with all angular modes and poles
   retained, and without assuming convergence of its formal series.

The direct third seed is intentionally kept as originally chosen:
its real correction includes the cubic interpolation shift. It is not
replaced by applying (3) at n=3, and none of its lower-order data is
altered. Similarly, the endpoint-preserving finite polynomials obtained
by adding -t^(N+1)sum_(j=2)^N v_j are not used as the formal sequence.
That N-dependent endpoint alteration would change a later coefficient
and cannot supply the coherent sequence required here.

## 4. One smooth family and its actual physical far fields

Apply the complete Borel theorem, in the exact observed version attached
to this packet, to the now constructed data. Its finite-regular-wave
approximation and dyadic flat interpolation lemmas apply to each v_n.
The simultaneous small cutoffs delta_n are chosen from finitely many
seminorm bounds for each n, with summable derivative estimates.
They give one smooth incident/outgoing/graph family with exactly these
jets. At every nonzero parameter there are only finitely many active
orders, and each active incident approximation is itself a finite
regular-wave sum. Thus pointwise Herglotz membership and actual
outgoingness are properties of the actual functions, not limits of
uncontrolled density or radiation conditions.

That theorem's graph lemma supplies one common parameter interval with
positive radii, strict nesting, connected exteriors and fixed collars
inside X. Its full chain-rule calculation makes both boundary residuals
flat in all fixed parameter and angular derivatives.

In fact there is a fixed neighborhood of the entire closed shell,
not only separate collars. Choose

    eta=min(a/8,(b-a)/8,1/8),
    O={x:a-2 eta<|x|<b+2 eta}.

Its closure is a compact subset of X. By the joint smoothness just
proved, U(t,x)=I(t,x)+S(t,x) is jointly smooth and solves the Helmholtz
equation on this one O, with U(0)=U0. Shrink the single parameter
interval once more so that both ||H_R(t)||_(C^0)<eta. Then every
closed moving shell {a+H_a(t,theta)<=r<=b+H_b(t,theta)} lies inside
O, while both complete boundary traces of U remain flat in all fixed
parameter and angular derivatives. This verifies the fixed-real-
neighborhood hypothesis of a shell-only spectral repair, if that
separate theorem is applied. It proves no extension property for any
subsequently repaired field.

The actual scattering step deserves an explicit distinction. Denote
the common approximate total field by I(t)+S(t), and let r_R(t) be
its pulled-back boundary residual. The unique outgoing correction
e_R(t) on the actual exterior has datum -r_R(t). Therefore

    I(t)+S(t)+e_R(t)

is the actual sound-soft total field. The common outgoing part S(t)
cancels in the contrast, leaving exactly

    L_a(t)[-r_a(t)]-L_b(t)[-r_b(t)],                               (8)

where L_R is the true outgoing Dirichlet-to-far-field map on the moving
graph. The Borel proof's direct-problem regularity lemma proves that
L_R(t) is C-infinity in operator norm from C^(1,alpha) to every fixed
far-field C^m. Its primary theorem applies to the reference balls,
fixed real k=1, smooth injective radial maps and a fixed outer annulus;
the exact source applicability is documented separately. There is no
restriction excluding the interior eigenfrequencies a,b.

For fixed q, differentiating (8) is a finite Leibniz sum. Every
derivative of L_R is locally bounded in the relevant operator norm,
and every derivative of r_R is flat. The continuous inclusion
C^2(S^2) into C^(1,alpha)(S^2) then gives the asserted estimate for
every fixed q,m,L. This proves actual complete far-field flatness,
not only a formal equality of Taylor coefficients.

The exact jets preserve I''(0)=2v2, H_R'(0)=f_R and H_R''(0)=2g_R.
All higher coefficients also refer to the one fixed recursion. Borel
realization does not assert convergence of that series. Smooth flat
contrast need not be zero at nonzero parameters, and the construction
does not keep the coefficient-one plane wave as its fixed incidence.
These logical boundaries are part of the conclusion.


# Complete accompanying file: BOREL_FLAT_FAMILY.md

```text
# One smooth flat two-boundary family from compatible formal data

RH_MODE = RETHLAS_ONLY. Mathematical role: GPT-6 Astra / ultra, inherited.
Problem id: `relay001/continuation_009_third_pass`.
History: the third-pass input, its direct new references, M51 sections 1–7,
and the main retained all-finite-orders proof through section 7. These are
mathematical inputs, not certification verdicts. This is a complete **scoped
conditional candidate**, for a fresh controller check. It is not a proof of
either original alternative. No whole-original verifier has been called.

The construction below proves the optional Borel proposal with one necessary
precision: the correction to the prescribed affine incidence has a finite
smooth harmonic density at nonzero parameters; the full incidence includes
the prescribed plane-wave Dirac density and is distribution-Herglotz.

## Conventions and the exact dependency boundary

Fix any real k>0 and d in S2, and write p(x)=exp(ik x·d). Complex distribution
pairings are linear in the test function, and

    E_k mu(z)=<mu(omega), exp(ik z·omega)>.

Let 0<r_*<a<b. Write X={x in R3: |x|>r_*}. All outgoing coefficients below
are actual smooth Helmholtz solutions on this common X, not merely formal
outgoing germs. Far fields use one fixed normalization.

The formal-data hypotheses are:

1. U0 is an entire Helmholtz field, U0=E_k mu0 for some distribution mu0,
   and U0(a theta)=U0(b theta)=0. Its outgoing part is zero.
2. v1=p-U0. For every n>=2, vn is a globally smooth solution of
   (Delta+k^2)vn=0 on R3. Lemma 1 supplies its entire complex extension.
3. For n>=1, sn is smooth on X, solves Helmholtz, is outgoing, and has its
   actual smooth far field sn^infinity. Set Un=vn+sn.
4. For R=a,b and n>=1, f_(R,n) is a real-valued C-infinity function on S2.
5. Every coefficient of the following two formal traces is zero:

       [sum_(j>=0) t^j Uj]((R+sum_(n>=1)t^n f_(R,n))theta), R=a,b.       (H)

Here U0 is as in item 1. At any fixed coefficient order, (H) means only
the finite chain-rule expression built from the indicated spatial derivatives
and graph coefficients. No convergence of either formal series is assumed.

The relevant retained allorder proof gives a method for obtaining such data
from its specified seed, with stronger angular estimates. This packet does
not reconstruct the upstream first-order numerical inverse/certificate, and
does not declare that optional seed certified. Items 1–5 are explicit
hypotheses of the scoped theorem. They are not assumptions inserted into the
original fixed-plane uniqueness problem.

The auxiliary dipole application has k=1, U0=j1(r)(theta_x+i theta_y), and
a,b the first two positive roots of j1. Then item 1 holds with a finite smooth
density. On a<r<b, Re U0 and Im U0 are orthogonal in L2 and have the same
strictly positive norm: their cross angular integral is zero, their squared
angular integrals equal 4pi/3, and j1 is not identically zero there.

# lemma lem:finite_regular_approximation

## statement

Every globally smooth solution v of (Delta+k^2)v=0 on R3 extends holomorphically
to C3 and is the limit, with all complex derivatives on each complex compact,
of finite spherical regular-wave sums. Each finite sum is E_k of a smooth
finite spherical-harmonic density.

## proof

Choose an orthonormal complex spherical-harmonic basis Y_lm. The angular
coefficient of v(r theta) solves the radial Helmholtz equation. Smoothness
at the origin excludes the singular solution y_l, so it is c_lm j_l(kr)
with a constant c_lm. Completeness of the spherical harmonics recovers v
from these coefficients on every real sphere; smooth angular Fourier
convergence follows by repeatedly applying the spherical Laplacian.

Put E_l=(2l+1)!!. The full defining regular series is

    j_l(w)=w^l/E_l * sum_(q>=0) (-w^2/2)^q /
                         [q! product_(s=1)^q (2l+2s+1)].              (1)

For each fixed positive R, its factor after (kR)^l/E_l differs from one
in absolute value by at most exp((kR)^2/[2(2l+3)])-1. This is <=1/2 for
all sufficiently large l. Thus angular L2 projection on |x|=R gives

    |c_lm| <= 2 ||v(R·)||_(L2(S2)) E_l/(kR)^l                         (2)

in that tail, uniformly in m. Only finitely many smaller l are excluded.

The solid harmonic H_lm(z), restricting to r^l Y_lm(theta), has the integral

    H_lm(z)=E_l/(4pi l!) int_S2 (z·omega)^l Y_lm(omega) dOmega.        (3)

One checks the constant by the degree-l harmonic projection of
(z·omega)^l on real z; both sides are polynomials, so the equality extends
to complex z. Cauchy–Schwarz gives
|H_lm(z)| <= E_l |z|^l/(sqrt(4pi) l!). Multiplying by the entire series
in z·z obtained from (1) therefore bounds the regular wave on |z|<=M by

    |j_l(kr)Y_lm(theta)| <= (kM)^l/(sqrt(4pi) l!)
                                  exp(k^2 M^2/[2(2l+3)]).          (4)

This notation at complex z means its polynomial-times-entire-series
extension, so there is no choice of a complex square root or polar angle.
Moreover

    E_l/l! = (2l+1) binom(2l,l)/2^l <= (2l+1)2^l.

Choose the real radius R>2M in (2). Equations (2)–(4), summed over the
2l+1 values of m, give a geometric majorant times a fixed polynomial in l.
There is therefore normal convergence on every complex ball. Cauchy
estimates on larger balls give normal convergence of each fixed complex
derivative. The limit equals v on real spheres by the original angular
expansion and extends through the origin. Each summand is Helmholtz, so
the limit is too.

Finally the Funk–Hecke/plane-wave identity, with these conventions, is

    int_S2 exp(ik x·omega)Y_lm(omega)dOmega
                           =4pi i^l j_l(k|x|)Y_lm(x/|x|).           (5)

It follows either by angular projection of the exponential or by its
power series and the harmonic projection used in (3). Hence a finite sum
with coefficients c_lm has density
(4pi)^(-1) sum i^(-l)c_lm Y_lm. This proves the assertion. ∎

# lemma lem:flat_finite_wave_interpolation

## statement

For each entire Helmholtz field v there is a smooth curve V(t) in the
compact-open holomorphic topology, for |t|<1/4, with V(0)=v, such that
V(t)-v is flat at zero after every fixed number of parameter and complex
spatial derivatives. For every t!=0, V(t) is a finite regular-wave sum.

## proof

Use increasing seminorms

    p_j(w)=max_(|alpha|<=j) sup_(|z|<=j) |partial_z^alpha w(z)|,
    j>=1.

By Lemma 1 choose a finite sum P_j with p_j(P_j-v)<=2^(-j^2).
Choose a nonnegative smooth eta supported in [1/2,2], positive in the
interior, and flat at both endpoints. For 0<|t|<1/4 define

    w_j(t)=eta(2^j |t|)/sum_(i>=1)eta(2^i |t|),
    V(t)=sum_(j>=1)w_j(t)P_j.                                         (6)

The denominator is positive. At every nonzero t only at most three
indices occur, and the sums are locally finite away from zero. An active
index satisfies |j-log2(1/|t|)|<=1. On each dyadic fundamental interval,
rescale t by its dyadic length. The denominator becomes a finite smooth
positive function on a fixed compact interval; its minimum is positive.
Differentiating the quotient then gives, for each fixed q,

    |partial_t^q w_j(t)| <= C_q |t|^(-q)                              (7)

on its support, uniformly in j. The same calculation holds on the
negative half-line. The endpoint flatness makes all joins smooth.

Since sum w_j=1, for every fixed p_m, q and L, for sufficiently small |t|
all active j>=m and

    p_m(partial_t^q(V(t)-v))
           <=3 C_q |t|^(-q) max_active_j 2^(-j^2)
           <=C_(m,q,L)|t|^L.                                        (8)

For q>0 use sum partial_t^q w_j=0; for q=0 subtract v directly. The last
bound holds because j=log2(1/|t|)+O(1). Define V(0)=v. Difference quotients
and (8), inductively in q, show differentiability in every seminorm and
V^(q)(0)=0 for q>=1. This proves the full curve assertion, including
complex compact topology, without any uniform bound on the density. ∎

# lemma lem:simultaneous_borel_estimate

## statement

The data in items 1–4 have a simultaneous smooth Borel realization with
the exact affine incident part U0+t(p-U0), the given outgoing/graph first
coefficients, the prescribed higher jets, and finite-harmonic incident
correction at every nonzero parameter. It is smooth on common field
collars and in the actual outgoing far-field topology.

## proof

For n>=2 apply Lemma 2 to vn and call the curve Vn(t). Fix T=1/8.
For the outgoing coefficient space use the increasing seminorms

    q_j(s)=||s||_(C^j(K_j)) + ||s^infinity||_(C^j(S2)),
    K_j={r_*+1/(j+1)<=|x|<=r_*+j+1}.

These compact annuli exhaust X. They include, eventually, any chosen
fixed inward and outward collars of the two spheres. Real graph seminorms
are the usual C^j norms on S2. On the product of incident, outgoing and
the two graph spaces put

    P_j(v,s,f_a,f_b)=p_j(v)+q_j(s)+||f_a||_(C^j)+||f_b||_(C^j).

Define the smooth product curve

    F_n(t)=(Vn(t),sn,f_(a,n),f_(b,n)).

For each n>=2 the finite number

    M_n=1+max_(1<=j<=n, 0<=h<=n) sup_(|t|<=T) P_j(F_n^(h)(t))        (9)

exists. This is where each coefficient's own constants enter. No
uniform-in-n analytic majorant is assumed.

Choose a real smooth chi with chi=1 on [-1/2,1/2] and chi=0 outside
[-1,1]. For 0<delta<=min(T,1), Leibniz's formula gives, for j<=n and
q<=n-1,

    sup_t P_j(partial_t^q[t^n chi(t/delta)F_n(t)])
                                      <=C_n M_n delta^(n-q).        (10)

Indeed a summand with a derivatives on t^n, b on chi, and c on F_n has
a+b+c=q and is bounded on |t|<=delta by

    q!/(a!b!c!) * n!/(n-a)! * ||chi^(b)||_infinity
                       * M_n delta^(n-a-b)
    <=that constant * M_n delta^(n-q).

The last inequality uses delta<=1 and c>=0. Sum the finitely many
constants and maximize over q<=n-1 to obtain an explicit finite C_n.
Outside the support the summand and all derivatives are zero. Choose
successively

    0<delta_n<min(T/2,2^(-n),delta_(n-1)/2),
    C_n M_n delta_n <=2^(-n).                                      (11)

For n=2 omit the previous delta. Equations (10)–(11) ensure

    sup_t P_j(partial_t^q[t^n chi(t/delta_n)F_n(t)])<=2^(-n)
                     whenever j<=n and q<=n-1.                     (12)

Now set

    I(t)=U0+t(p-U0)+sum_(n>=2)t^n chi(t/delta_n)Vn(t),
    S(t)=t s1+sum_(n>=2)t^n chi(t/delta_n)sn,
    h_R(t)=t f_(R,1)+sum_(n>=2)t^n chi(t/delta_n)f_(R,n).             (13)

For fixed j,q, all terms n>=max(j,q+1,2) obey the summable bound (12).
The omitted terms are finite smooth curves. Thus every parameter
derivative converges uniformly in every fixed field, graph and far-field
seminorm on [-T,T]. Uniform convergence of a function and its successive
derivatives gives a C-infinity curve: this follows successively by the
fundamental theorem of calculus in each complete ambient Banach space
of derivatives on a compact. The compatible limits give the asserted
Fréchet smoothness. Restricting holomorphic curves to real compacts
also gives all mixed real spatial and parameter derivatives.

At any t!=0, only finitely many n have |t|<delta_n. Consequently I(t)
is an actual entire Helmholtz field, S(t) is a finite sum of actual
outgoing fields on the common X, and its actual far field is the same
finite sum of sn^infinity. At zero I(0)=U0 and S(0)=0. Hence outgoingness
holds at every parameter; it has not been inferred from coefficientwise
Sommerfeld asymptotics. The uniform sums in q_j prove smoothness of
the actual farfield curve as well as of its common collar fields.

For a fixed n, chi(t/delta_n)=1 near zero, and Vn(t)=vn plus a flat
curve. Thus t^n chi(t/delta_n)F_n(t) has just its prescribed degree-n
jet: its q-th derivative at zero is zero unless q=n, and at q=n it is
n! times (vn,sn,f_(a,n),f_(b,n)). Termwise differentiation at zero is
legitimate by (12), for every fixed q. Therefore

    I^(n)(0)=n!vn, S^(n)(0)=n!sn,
    partial_t^n h_R(0)=n!f_(R,n), n>=1,                             (14)

with I(0)=U0, and the defined v1=p-U0.

For t!=0, each active Vn(t) is itself a finite sum from Lemma 2.
Its finite sum in (13) has a smooth finite-harmonic density lambda_t.
Thus

    I(t)=E_k[(1-t)mu0+t delta_d+lambda_t], t!=0;
    I(0)=E_k mu0.                                                   (15)

This proves pointwise distribution-Herglotz membership. It does not
assert smoothness or boundedness of these densities in D'(S2).
For a finite-harmonic mu0, the full density in (15) generally is not
smooth, owing to t delta_d. The finite-harmonic claim applies to the
correction lambda_t. ∎

# lemma lem:flat_boundary_and_graphs

## statement

For the construction (13), there is a common epsilon>0 on which
Gamma_R(t)={(R+h_R(t,theta))theta} bound distinct strictly nested
admissible smooth obstacles D_R(t). If (H) holds, then

    r_R(t,theta)=[I(t)+S(t)]((R+h_R(t,theta))theta)

is C-infinity and flat at zero in every C^m(S2), after every fixed
number of parameter derivatives.

## proof

The real curves h_R are C-infinity and h_R(0)=0. Choose eta>0 smaller
than (a-r_*)/3 and (b-a)/4. Decrease epsilon so that
||h_a(t)||_infinity+||h_b(t)||_infinity<eta for |t|<=epsilon.
Then both radii remain above r_*, stay in fixed disjoint collars,
and their pointwise gap is at least b-a-eta>0.

For any positive smooth radius rho(theta), the map theta->rho(theta)
theta is an embedding: radial projection gives its inverse on the image,
and for tangent xi its differential has norm squared
rho^2|xi|^2+(d rho[xi])^2>0 when xi!=0. The set consisting of the origin
and 0<r<rho(theta) is open (it contains the minimum-radius ball), bounded,
has exactly this smooth boundary, and has connected exterior. Indeed
every exterior point can be moved radially to a sphere beyond the maximum
radius, and that sphere is connected. The positive gap gives strict
inclusion of the inner closure in the outer obstacle. Hence both satisfy
the original admissibility definition, for these auxiliary incidences.

Put U(t)=I(t)+S(t). Lemma 3 gives joint C-infinity regularity of U on
the common real collars. The composition with the jointly smooth graph
is therefore jointly C-infinity. More explicitly, any mixed derivative
of fixed finite order is a finite chain-rule sum of spatial derivatives
of U and parameter/angular derivatives of h_R, all on fixed compact
sets. The uniform seminorm convergence in Lemma 3 justifies each such
operation.

Its n-th parameter derivative at zero is precisely n! times the finite
formal coefficient in (H), because (14) gives the same finite jets.
It is therefore zero for every n. Taylor's theorem in C^m(S2), applied
to partial_t^q r_R, gives, for every fixed q,m,L>=0,

    ||partial_t^q r_R(t)||_(C^m)<=C_(q,m,L)|t|^L,
                                     |t|<=epsilon_(q,m,L).         (16)

For L>=1 use the integral remainder of order L; for L=0 use continuity.
This is one fixed family on one common epsilon interval. The constants
and smaller estimate intervals may depend on the displayed finite
indices; there is no limit in truncation order. ∎

# lemma lem:actual_smooth_scattering_transfer

## statement

For the smooth positive radial graphs above, the outgoing
Dirichlet-to-far-field operator L_R(t) is a C-infinity operator curve
from C^(1,alpha)(S2) to C^m(S2), for every fixed m and 0<alpha<1,
on one sufficiently small interval. Its derivatives of each fixed
order are bounded on compact parameter subintervals. Consequently
flat pulled-back boundary data give flat actual far fields, including
all fixed parameter and observation derivatives.

## dependency, exact imported theorem and applicability

Source: Dalla Riva, Luzzini and Musolino, *Multi-parameter analysis of the
obstacle scattering problem*, paper_id `DLM2022_PertHelm`, theorem_id
`Theorem 4.1`, arXiv `2110.05393v2`.
[Primary paper](https://arxiv.org/abs/2110.05393).

Its complete applicable statement is: fix 0<alpha<1 and a bounded
connected C^(1,alpha) reference domain Omega with connected exterior.
Let A consist of injective C^(1,alpha) boundary maps with injective
differential. For bounded open Omega0 and maps whose exterior contains
closure(Omega0), the unique outgoing exterior Dirichlet solution with
boundary datum g composed with the inverse boundary map, restricted to
closure(Omega0), is jointly real analytic in that map, k with Im k>=0,
and g in C^(1,alpha), with values in C2(closure(Omega0)). Analyticity at
the closed k-half-plane means local analytic continuation.

Here choose Omega=B_R, phi_t(R theta)=(R+h_R(t,theta))theta, fixed real
k>0, and a fixed annulus surrounding a sphere beyond both graphs.
The lemma above verifies all geometry assumptions. This connected-domain
theorem is used only for these balls, not to restrict the original target.

The downloaded PDF and extracted text are in the new `refs/borel`
directory. The proof was read, including its layer-potential inverse
(Propositions 3.1–3.4) and Theorem 4.1. It works by an invertible combined
layer operator and analytic inversion, without excluding interior
Dirichlet eigenfrequencies. It is a direct-problem theorem and supplies
no injectivity for the inverse obstacle problem.

## proof

Identify g on the reference sphere with g(theta). Apply the imported
theorem to a fixed closed annulus A containing a sphere S_M of radius
M>b+1, with a slight exterior margin. Its solution map

    B(phi,g)=u[phi,k,g]|A

is real analytic into C2(A), and is linear in g. Its derivative with
respect to g is thus the bounded operator B(phi,·) itself, independent
of g. Differentiation of the analytic map shows that phi->B(phi,·)
is real analytic in operator norm from C^(1,alpha) to C2(A).
Composing with the smooth phi_t proves C-infinity operator dependence
on t and locally bounded derivatives. Smoothness of phi_t in that
Banach norm follows from its C-infinity sphere seminorms (C2 embeds
continuously into C^(1,alpha)).

For an outgoing Helmholtz solution, Green's representation at S_M
gives its far field in the usual exp(ikr)/r normalization:

    Fw(hat x)=1/(4pi) int_(S_M)
       [w(y) partial_(nu_y) exp(-ik hat x·y)
                      -partial_nu w(y) exp(-ik hat x·y)] dS_y.      (17)

This follows from Green's identity with exp(ik|x-y|)/(4pi|x-y|)
in the exterior, then its uniform large-|x| expansion for bounded y.
The outgoing outer-sphere term vanishes in that identity. Every
observation derivative of the two kernels in (17) is bounded on
S2 times S_M; hence (17) defines a bounded map F:C2(A)->C^m(S2)
for each m. A different common normalization changes just a fixed
nonzero factor. Therefore L_R(t)=F B(phi_t,·) has all the asserted
operator properties, including every finite observation norm.

If g(t) is flat in C^(1,alpha), Leibniz's formula gives

    partial_t^q[L_R(t)g(t)]
          =sum_(j=0)^q binom(q,j)L_R^(j)(t)g^(q-j)(t).              (18)

Each fixed operator factor is bounded and each datum factor is flat.
Thus the result is O(|t|^L) in C^m for arbitrary fixed L. Formula
(18) proves flatness of parameter derivatives as well; a bound only
on undifferentiated scattering would not establish that assertion. ∎

# lemma lem:physical_flatness_does_not_mean_equality

## statement

There is an explicit auxiliary smooth family with distinct admissible
constant nested obstacles, pointwise distribution-Herglotz incidence,
and full complex far-field difference flat at zero but nonzero at
every nonzero parameter. This tests the flatness-to-equality inference;
it does not meet the prescribed nonzero first jet v1=p-U0.

## proof

Take k=1, U0=j1(r)(theta_x+i theta_y), p=exp(ix_z), and the constant
balls B_a and B_b at the first two positive roots of j1. Define

    tau(t)=exp(-1/t^2) for t!=0, tau(0)=0,
    I(t)=U0+tau(t)p.

Both balls have zero scattered field under U0. The incidence is
entire, distribution-Herglotz, and smooth with all higher jets zero.
Scattering is linear, so its actual far-field contrast is

    tau(t) [F_(B_a)(p)-F_(B_b)(p)].                                 (19)

This bracket is nonzero. The plane wave's degree-zero radial term is
j0(r). For B_R its scattered degree-zero radial coefficient is
-j0(R)/h0(R), where h0=j0+i y0 never vanishes on R>0. Thus equality
of the two degree-zero far fields would imply

    j0(a)y0(b)-j0(b)y0(a)=0.

The left side is sin(b-a)/(ab). Write a=pi+delta1,
b=2pi+delta2, with tan(delta_i)=i pi+delta_i and 0<delta_i<pi/2.
Since tan(delta)-delta is strictly increasing, delta2>delta1;
therefore pi<b-a<3pi/2 and the sine is nonzero. The degree-zero
far-field multiplier from h0's outgoing asymptotic is also nonzero.
This proves (19) is nonzero for every t!=0, while it and all its
parameter/observation derivatives are flat. ∎

## Scope, first open arrow, and reproducibility

This packet proves a formal-to-smooth-flat realization statement.
It cannot promote a smooth flat residual to zero: the preceding exact
auxiliary countertest makes that inference false. It neither proves
nor refutes an exact correction theorem with additional assumptions.
Even exact two-boundary zeros under the varying incidence would leave
the original coefficient-one fixed plane wave to be reached while
retaining distinct admissible boundaries. No such endpoint is asserted.

The first open arrow for this route is exactly:

    one smooth compatible auxiliary family with flat boundary residual
        => an exact two-boundary zero family with the required incidence control.

The original target is still alternative A or B in
`data/relay001/continuation_009_third_pass.md`; its hypotheses have not
been narrowed. A scoped statement must not replace that final target.

To reproduce: read the input and the named complete proofs; follow
(1)–(18) and the formal data items 1–5. The construction chooses finite
partial sums and positive cutoffs by proved existence inequalities,
not by a claimed numerical computation. The source acquisition script
and log are in `logs/.../borel`. Existing Poppler produced the extracted
paper text. No computational certificate, runtime installation, formal
proof, native whole-problem verification or final independent audit is
claimed. A fresh scoped review remains a controller action.

# theorem thm:borel_flat_actual_family

## statement

Assume precisely formal-data items 1–5 above. Then there are epsilon>0,
one C-infinity entire incident-field curve I(t), one C-infinity curve
S(t) of actual outgoing Helmholtz fields on the common X, and two real
C-infinity radial graph curves Gamma_a(t), Gamma_b(t), for
|t|<epsilon, with the following properties:

* I(t) has exactly the prescribed jets n!vn, with I(0)=U0 and
  I'(0)=p-U0; it is smooth on all complex spatial compacts. The affine
  part U0+t(p-U0) is retained exactly.
* I(t) is distribution-Herglotz at every parameter. For t!=0 the
  correction I(t)-U0-t(p-U0) has a finite smooth harmonic density.
* S(t) has exactly jets n!sn and is smooth both on every real compact
  of X and in its actual C-infinity far-field topology; outgoingness
  holds at each parameter.
* The graphs have exactly jets n!f_(R,n), and bound bounded smooth
  strictly nested obstacles with connected exteriors on this one
  parameter interval. U(t)=I(t)+S(t) is smooth on fixed collars of
  both moving boundaries. Its two boundary residuals are flat.
* Let u_(R,t)^s be the actual physical outgoing scattered field for
  D_R(t) under this common auxiliary incident I(t). For every fixed
  q,m,L>=0 its full complex far-field contrast satisfies

      ||partial_t^q[(u_(a,t)^s)^infinity
                    -(u_(b,t)^s)^infinity]||_(C^m(S2))
                                      <=C_(q,m,L)|t|^L             (20)

  for sufficiently small |t|. This is one family flat to all orders,
  not a separate family for each finite order.

No exact equality at a nonzero parameter, no analytic parameter
dependence, no smooth density-distribution curve, and no realization
of the original fixed-plane alternative are conclusions of this theorem.

## proof

Lemmas 1–3 produce the actual fields, all topologies and exact jets;
Lemma 4 supplies the admissible graphs and residuals r_R. By Lemma 5
let e_R(t) be the unique outgoing solution exterior to D_R(t) with
boundary datum -r_R(t). Then

    I(t)+S(t)+e_R(t)

solves Helmholtz, has zero total boundary value, has entire incident
part I(t), and has outgoing scattered part S(t)+e_R(t). Uniqueness
of the exterior Dirichlet problem therefore identifies it with the
actual total scattering field. The two actual scattered fields
share the same S(t). Their far-field difference is exactly

    L_a(t)[-r_a(t)]-L_b(t)[-r_b(t)].                                (21)

Flatness (16), the continuous inclusion C2(S2)->C^(1,alpha)(S2),
and the differentiated estimate (18) prove (20). This completes
the conditional scoped proof. ∎

Terminal verdict for the original problem: **CHECKPOINT**.

```


# Complete accompanying file: SPECTRAL_REPAIR_ATTACK.md

```text
# Flat spectral repair on actual shells, and the remaining global field condition

RH_MODE=RETHLAS_ONLY; problem_id=`relay001/continuation_009_third_pass`.
This is a scoped candidate proof, not a solution of original alternative A or B. Its purpose is to test and partly implement exact removal of the new Borel family's flat defect. No whole-original verifier has been called.

## 1. Precise setting and definitions

For the construction use frequency 1, the first two positive zeros a<b of j_1, and

`Omega_0={a<|x|<b}`, `U_0(x)=j_1(|x|)(theta_x+i theta_y)`.

A real parameter family is smooth in a local spatial topology if every fixed spatial seminorm, with every parameter derivative, is continuous on one common parameter interval. A family is flat at zero if every parameter derivative at zero vanishes in all those seminorms. Taylor's theorem then gives O(|t|^N) for every fixed derivative, seminorm and N. Flatness does not assert zero at a nonzero t.

Assume the following concrete output of a Borel construction, or any other construction, is given on a common interval around zero:

* Two real smooth radial graphs `r=r_a(t,theta)` and `r=r_b(t,theta)`, smooth in t and theta, with initial radii a,b. They remain positive and strictly separated. Let Omega_t be the shell between them.
* A complex Helmholtz family U(t,x), smooth jointly in t and x on a fixed real neighborhood of the closed base shell large enough to contain every Omega_t. Its base value is U_0.
* Both composed traces `U(t,r_R(t,theta)theta)` are flat at t=0 in every smooth sphere norm, R=a,b.

No convergence of its formal series is assumed. The separate `BOREL_FLAT_FAMILY.md` is intended to establish this input from explicitly compatible formal data; this proof does not revalidate an optional upstream seed. The global entire-plus-outgoing split is not needed for the spectral repair theorem, and crucially is not asserted for its repaired field.

Use the smooth reference maps

`T_t(r theta)=[r+(1-s(r))(r_a(t,theta)-a)+s(r)(r_b(t,theta)-b)]theta`,

where s(a)=0,s(b)=1 and s is fixed smooth. For small t these are diffeomorphisms from the closed reference annulus to the new closed shells. They extend smoothly a little beyond each boundary. Similar maps with additional inner displacements will be used below. Their Jacobians are positive. The two enclosed radial obstacles separately have connected exteriors; no claim about a connected exterior for the shell as an obstacle is made.

## 2. Dependencies and source interpretation

The elementary spectral facts used are these: on a bounded smooth domain the real Dirichlet Laplacian, with domain `H^2 intersect H^1_0` in L2, is self-adjoint with compact resolvent, has a discrete positive spectrum of finite multiplicities tending to infinity, and has smooth eigenfunctions. On such domains the Dirichlet elliptic estimate gives `||u||_(H^(s+2)) <= C_s(||(-Delta-z)u||_(H^s)+||u||_(L2))` for fixed z and integers s>=0. These follow from the Dirichlet variational inverse after a positive shift, Rellich compactness, the compact self-adjoint spectral theorem, and smooth boundary elliptic regularity. The statements require neither simple eigenvalues nor a connected boundary.

For the concentric base, the complete retained all-order proof, sections 3–4, proves that `j_l(a)y_l(b)-j_l(b)y_l(a)` vanishes only at l=1. Separation of variables then shows that eigenvalue 1 has exactly the three-dimensional real eigenspace

`span{j_1(r)theta_x,j_1(r)theta_y,j_1(r)theta_z}`.

In degree 1 the inner zero of j_1 and nonzero y_1 force the irregular coefficient to vanish. The normalized real basis is `phi_i=c j_1(r)theta_i`, where

`c=[(4pi/3) integral_a^b j_1(r)^2 r^2 dr]^(-1/2)>0`.

No finite-dimensional seed certificate is needed for this base eigenspace statement. The retained phase proof accounts for every angular degree.

Primary literature was consulted before using domain-variation ideas: J. Haddad and M. Montenegro, *The C^r dependence problem of eigenvalues of the Laplace operator on domains in the plane*, paper_id=`HaddadMontenegro2016`, arXiv_id=`1505.02453v4`, theorem_id=`Theorem 1; proof via Theorem 3`. The full relevant theorem says: if a bounded domain in R^n admits the divergence theorem, a C^(r+1) curve of C1 embeddings starts at the identity, lambda_0 is a multiple Dirichlet eigenvalue with C1-up-to-boundary basis u_i, and the polynomial det(A-mu B) has a simple real root mu, where `A_ij=integral_boundary (partial_nu u_i)(partial_nu u_j)(V dot nu)` and `B_ij=integral_domain u_i u_j`, then a C^r eigenpair branch exists with derivative lambda'(0)=-mu. [Source](https://arxiv.org/abs/1505.02453).

The definition of embeddings, the complete theorem and its proof's pulled-back form/boundary integration were read in the downloaded extraction. Its simple-root hypothesis is unsuitable for maintaining a double eigenvalue. Thus that eigenbranch theorem is not applied to our family. Instead the entire isolated cluster is represented by a smooth matrix; we prove the smoothness and the bilinear Hadamard identity required here. Individual ordered eigenvalues need not be selected differentiably. This distinction avoids adding an unproved spectral-simplicity assumption.

# lemma lem:smooth_cluster

## statement

For smooth finite-parameter perturbations of the base shell, the isolated cluster near eigenvalue 1 has a smooth real rank-three orthogonal spectral projection after unitary pullback to L2(Omega_0). It has local smooth real orthonormal frames, smooth in every fixed spatial Sobolev norm. In such a frame the compressed operator L-1 is a smooth real symmetric 3 by 3 matrix. At the base its derivative in an outward boundary normal displacement h is

`H_ij=-integral_(boundary Omega_0) h (partial_nu phi_i)(partial_nu phi_j) dS`.

## proof

For a perturbation map T with Jacobian J, use the unitary pullback `u -> J^(1/2)(u composed with T)`. The transformed Dirichlet operator L has common domain `H^2(Omega_0) intersect H^1_0(Omega_0)`. Its differential coefficients depend smoothly on the parameters, so L varies smoothly as a bounded map from that domain with H2 norm to L2. This is a finite-parameter assertion; no inverse function theorem on an unqualified Frechet space is used.

Choose a small circle in the complex plane around 1 containing no other base eigenvalue. The base resolvent maps L2 boundedly to the common H2 domain. The resolvent identity and its Neumann series give a smooth uniformly bounded perturbed resolvent all along this circle for parameters sufficiently small. Integrating it gives a smooth finite-rank spectral projection P. Since it is the projection of a self-adjoint real operator onto a real spectral cluster, P is orthogonal and preserves real functions. Its rank stays three, for projections within operator norm less than one have the same finite rank.

The elliptic estimate and the same resolvent identity in higher Sobolev spaces yield smoothness in each fixed Sobolev norm. Explicitly, for every positive integer N and any fixed scalar c_0, the same projection equals `(2pi i)^(-1) integral_contour (z-c_0)^(N-1)(z-L)^(-N) dz`. The scalar residue at every enclosed eigenvalue is one. Repeated resolvents and elliptic regularity therefore give arbitrary finite smoothing order and its parameter derivatives. Apply P to the initial basis and orthonormalize by a smooth positive Gram-matrix inverse square root. This gives the stated frame and smooth compressed matrix. This construction does not diagonalize that matrix.

For its derivative, let u_i(s) be the corresponding physical orthonormal frame. At s=0 every u_i is an eigenfunction at 1, and its Eulerian derivative has boundary value `u_i'=-h partial_nu phi_i`, obtained by differentiating the zero boundary trace. Differentiate the bilinear expression

`integral_(Omega_s) [grad u_i(s) dot grad u_j(s)-u_i(s)u_j(s)]`.

Integration by parts using `-Delta phi_i=phi_i` converts the two interior differentiated terms to boundary terms `u_i' partial_nu phi_j` and `u_j' partial_nu phi_i`. The moving-domain term is `h partial_nu phi_i partial_nu phi_j`, since both zero traces make the gradients normal at the boundary. Substitution gives `-2h product+h product=-h product`. Changes of frame within the eigenspace do not add a term: the undifferentiated compressed L-1 is zero. This proves the formula with the claimed sign. ∎

# lemma lem:flat_quasimodes

## statement

Under the input hypotheses, there is a smooth real orthonormal frame q_1(t),q_2(t),q_3(t) of the above cluster for Omega_t such that the first two columns of its compressed L_t-1 are flat. Its first two vectors span projections of two Dirichlet quasimodes that agree, to every parameter order, with the pulled-back real and imaginary parts of U(t).

## proof

Pull U(t) back to the fixed annulus, including the unitary Jacobian factor. Its two boundary traces remain flat, since multiplication by the smooth Jacobian preserves flatness. On the reference annulus, fix collar cutoffs and extend a pair of sphere functions inward as a function constant in the normal collar coordinate times the cutoff. This is a continuous linear extension `C^infinity(boundary Omega_0) -> C^infinity(closure Omega_0)` with the prescribed boundary values. Subtract this extension from each of the pulled-back real and imaginary parts. The results w_1,w_2 have zero Dirichlet trace, differ from the original fields by flat functions, and satisfy

`(L_t-1)w_i(t)=flat` in every fixed Sobolev norm.

The equation follows because the original U solves Helmholtz exactly and the subtracted function, together with every derivative, is flat. At zero, w_1,w_2 are `j_1(r)theta_x` and `j_1(r)theta_y`, hence linearly independent.

Let P_t be the cluster projection. The complement spectrum stays a positive distance from 1. The operator `L_t-1+P_t` is invertible for small t, including on the cluster where its eigenvalues are close to 1. Thus

`(1-P_t)w_i=(L_t-1+P_t)^(-1)(1-P_t)(L_t-1)w_i`.

The elliptic estimates show this is flat in every Sobolev norm. Therefore v_i=P_t w_i remain independent and have `(L_t-1)v_i` flat. Gram-Schmidt on v_1,v_2 gives q_1,q_2 with the same property, and completion using the projection of phi_z gives q_3. Smoothness and realness follow from smooth projection and ordinary nondegenerate Gram-Schmidt. At zero this is exactly the ordered normalized x,y,z basis. The matrix entries against q_1 or q_2 of L_t-1 are flat; symmetry gives both columns and rows. ∎

# lemma lem:five_controls

## statement

At the concentric shell, inner radial quadratic displacements can independently control the five entries `(11,22,12,13,23)` of the compressed L-1 matrix. Five fixed real quadratic functions give the identity as the derivative on these entries.

## proof

For an inner radial displacement h(theta), the outward normal displacement of the shell is -h. Also `partial_nu phi_i=-c kappa_a theta_i` there, with kappa_a=j_1'(a) nonzero. The preceding lemma gives

`H_ij=c^2 a^2 kappa_a^2 integral_(S2) h(theta) theta_i theta_j dOmega`.

For a real symmetric matrix M define

`h_M(theta)=theta^T [(5M-(tr M)I)/2] theta`.

The sphere fourth moment `integral theta_i theta_j theta_p theta_q=(4pi/15)(delta_ij delta_pq+delta_ip delta_jq+delta_iq delta_jp)` implies

`integral h_M theta_i theta_j=(4pi/3) M_ij`.

Consequently the derivative equals gamma M, where `gamma=(4pi/3)c^2 a^2 kappa_a^2>0`. Take M to be the five symmetric matrices with respectively sole diagonal entry 11 or 22, or the symmetric pair of entries 12,13,23 equal to one. The five displacements h_M/gamma have exactly the claimed independent derivatives. This calculation is exact; no approximate rank test is used. ∎

# theorem thm:flat_spectral_repair

## statement

For every family satisfying the hypotheses of Section 1, there are five smooth real scalar functions eta_j(t), all flat at zero, and five fixed real quadratic sphere functions h_j, such that replacing only the inner graph by

`r_a^*(t,theta)=r_a(t,theta)+sum_(j=1)^5 eta_j(t)h_j(theta)`

produces the following properties on one common small parameter interval:

1. The two radial obstacles remain smooth, bounded, positive, strictly nested, and individually have connected exteriors. Every original graph Taylor coefficient is unchanged.
2. The Dirichlet Laplacian on the corrected shell has an eigensubspace of real dimension two at eigenvalue 1. Its total multiplicity may be three; exact multiplicity two is not claimed.
3. A smooth complex field W(t) solves `(Delta+1)W=0` exactly on the corrected shell, has zero trace on both boundaries exactly, and agrees to every parameter order, after reference pullback, with the original U(t). Its real and imaginary parts remain independent for small t.

The statement does not assert a globally entire incident field plus outgoing extension for W(t).

## proof

Add the five inner controls of lem:five_controls to the given graphs and use the resulting unitary reference maps to form L_(t,eta) and its cluster projection P_(t,eta). Starting with the frame q_i(t) from lem:flat_quasimodes, project it into this new cluster and orthonormalize smoothly. Call the result e_i(t,eta). At eta=0 it is exactly q_i(t). For the compressed real symmetric matrix

`A_ij(t,eta)=<e_i(t,eta),(L_(t,eta)-1)e_j(t,eta)>`,

let F(t,eta) list entries `(11,22,12,13,23)`. Then F(0,0)=0, F(t,0) is flat, and its eta derivative at (0,0) is the identity by lem:five_controls. Derivatives of the chosen frame introduce no additional base term because A(0,0)=0.

The ordinary finite-dimensional smooth implicit-function theorem gives a unique small smooth eta(t) with eta(0)=0 and F(t,eta(t))=0. This use of the theorem has a proved invertible Jacobian, not merely a dense infinite-dimensional range. To verify flatness without assuming analyticity, write

`0=F(t,0)+B(t)eta(t)`,

`B(t)=integral_0^1 D_eta F(t,s eta(t)) ds`.

B(t) is smooth and invertible near zero. Hence `eta(t)=-B(t)^(-1)F(t,0)` is flat in every parameter derivative.

After this correction the compressed matrix has the form diag(0,0,A_33). The cluster is an invariant subspace of L, so e_1 and e_2 are exact eigenfunctions with eigenvalue 1, not just vectors with two zero Rayleigh quotients. Positivity/separation of the radial graphs follow by continuity and smallness; the extra correction is real and quadratic spatially. It is flat in t, so all graph jets are preserved.

For the field statement, the two projected quasimodes v_i=P_t w_i can be written `v_i=sum_(j=1)^2 q_j(t) C_ji(t)` with a smooth real invertible 2 by 2 matrix C(t). Replace q_j by e_j(t,eta(t)) in this formula and undo the corrected unitary pullback. Each result is an exact real Dirichlet eigenfunction on the corrected shell. Since eta is flat, e_j(t,eta(t))-q_j(t) is flat in every fixed Sobolev norm. Since v_i-w_i and the boundary lifting are flat, these exact fields agree to every parameter order with Re U and Im U under their respective reference maps. Combine them as real part plus i times imaginary part to obtain W. Independence persists from the base and invertibility of C. ∎

## 3. Why the theorem does not remove the physical far-field defect

This corrects the bounded-shell equation and its two zero traces exactly, including all the original formal jets. It gives no prescribed Cauchy data at infinity. Even with real-analytic spatial graphs at each nonzero t, a local continuation across a boundary need not continue globally as an entire incident field plus an outgoing field. The Dirichlet eigenfunction was obtained from a bounded-domain spectral projection, not from a global Helmholtz function space.

The retained `LINEAR_SCALE_DIAGNOSTIC.md` supplies an explicit relevant distinction: fully analytic, resonance-compatible two-sphere traces can have normalized regular coefficients with only geometric decay. At a sufficiently large real radius their forced incident coefficients fail even to tend to zero. Hence analytic shell solvability alone does not imply global entire incidence. That retained example is about prescribed nonzero traces; it is not a counterexample to global realization of the particular repaired zero-boundary eigenfield above. The latter remains an unproved implication, not a falsified claim.

Nor has the original fixed coefficient-one plane been recovered. The variable incident family before this spectral repair was auxiliary, and this repair has not even supplied a global incident for W(t). The exact original problem is unchanged.

# lemma lem:incidence_kernel

## statement

Let D_- and D_+ be smooth admissible obstacles with closure(D_-) contained in D_+. Assume their shell Omega=D_+\closure(D_-) is connected. At a fixed k>0, the vector space of globally entire Helmholtz incidences whose scattered far fields agree for these two obstacles embeds linearly into the complex Dirichlet eigenspace of the shell at k^2. In particular its dimension is finite and no nonzero incidence works when k^2 is not a shell eigenvalue.

## proof

For such an incidence v, let U_- be the inner-obstacle total field. Rellich's lemma and exterior unique continuation make U_-=U_+ on the connected exterior of D_+. Thus U_- vanishes on both shell boundaries, solves Helmholtz in the shell, and belongs to H^1_0 there by ordinary smooth boundary regularity. It gives the stated eigenfunction.

If that eigenfunction is zero, unique continuation in the connected inner exterior gives U_-=0 throughout. Thus v equals the negative of an outgoing scattered field outside a ball. A globally regular Helmholtz field cannot also be outgoing unless it is zero: apply Green's imaginary flux identity in a large ball, the outgoing far-field identity, Rellich, and then global unique continuation. Equivalently each global regular j_l mode contains an incoming part, so an outgoing regular expansion is zero. Therefore the restriction map is injective. Compact-resolvent Dirichlet spectral theory proves the dimension and nonresonance conclusions. ∎

# theorem thm:flat_nonresonant_realizations

## statement

Suppose one has any smooth nested radial family and a smooth nonzero entire incident family near t=0 with actual flat far-field difference. The full collection of its graph and incident Taylor jets does not force incidence-only exact solvability of those realized graphs. There is a flat common dilation of the two graphs preserving every jet and the flat far-field difference, and a sequence t_n decreasing to zero, such that at each t_n no nonzero entire incident field produces equal scattered far fields for the dilated obstacles.

## proof

Take t_n=2^(-n) for n>=n_0, with n_0 sufficiently large that all bump intervals below lie inside the common parameter interval, and radii delta_n=t_n/8 so their positive bump intervals are disjoint. Let beta be a fixed real smooth compactly supported function in (-1,1), equal to one at zero. Write lambda_j(t_n), j>=1, for the positive Dirichlet eigenvalues of the actual undilated shell at t_n, repeated with multiplicity. Under common spatial dilation by c>0 its eigenvalues become c^(-2)lambda_j(t_n). The forbidden scale factors for retaining k^2 in the spectrum are the countable set `{sqrt(lambda_j(t_n))/k:j>=1}`. This set cannot fill any nonempty open interval.

Choose real a_n, as small as necessary, with `1+a_n>0`, `1+a_n` outside that set, and

`0<|a_n|<=2^(-n^2) delta_n^n t_n^n`.

Define `c(t)=1+sum_n a_n beta((t-t_n)/delta_n)` for positive t and c(t)=1 on t<=0, with c=1 also off the bump supports. For each fixed derivative order q and power N, on the n-th support

`|partial_t^q(c-1)|/|t|^N <= C_q |a_n| delta_n^(-q) t_n^(-N)`.

The right side tends to zero faster than a geometric sequence. Disjointness gives smooth extension and flatness at zero. Multiplying both graph radii by c(t) preserves all their jets, positivity, nesting and connected exteriors. Keep the incident family unchanged.

The direct exterior solution operator and its far-field map depend smoothly on the graph and incident traces in fixed local norms, by `lem:actual_smooth_scattering_transfer` in the Borel packet (the primary analytic direct-solution theorem followed by the outer Green representation). Composition with a flat perturbation changes every parameter jet by zero. The actual far-field difference therefore remains flat. At t_n, however, the corrected shell has no eigenvalue k^2 by construction. Lemma incidence_kernel shows that no nonzero entire incidence can give exact equality there. The original incident remains nonzero for small t because its value at zero is nonzero on some fixed compact. ∎

This is an exact countertest involving genuine obstacles and the Helmholtz scattering problem, not a floating-point residual. It refutes a universal inference from the formal jets, or a universal incidence-only repair for arbitrary smooth Borel realizations. It does not rule out specially chosen flat graph corrections, as the preceding spectral-repair theorem itself demonstrates on the shell. It does not assert that the particular Borel construction supplied by another worker has the deliberately inserted nonresonances.

## 4. Exact transformation to the original fixed k,d

Let Q be an orthogonal matrix with Q e_z=d and use y=k Q^T x. If the normalized auxiliary graphs enclose D, the physical graphs enclose `(1/k)QD`. Smoothness, boundedness, nesting, and connected exterior are preserved. A normalized Helmholtz field V gives `V_phys(x)=V(k Q^T x)`, solving `(Delta_x+k^2)V_phys=0`. The normalized plane exp(i y_z) becomes exactly exp(i k x dot d), with coefficient one. If a normalized outgoing field has convention `s(y)=e^(i|y|)s^infinity(yhat)/|y|+O(|y|^(-2))`, then

`s_phys^infinity(xhat)=(1/k)s^infinity(Q^T xhat)`.

Thus exact equality and flatness transform with the same fixed factor for both obstacles. This normalizes only the auxiliary constructions; no nonexistent terminal pair is being claimed.

## 5. Verification and first open arrow

The positive result is a complete candidate proof of flat spectral repair on bounded shells under its stated Borel-family hypotheses. The negative result is an exact countertest to incidence-only repair from arbitrary realized jets. No approximate eigenvalue computation, numerical rank determination, or native proof-verifier run is claimed. The finite-dimensional control rank was derived from the exact fourth moment; the spectral projection and implicit function theorem were applied with their hypotheses stated and checked.

The first unresolved implication after the positive spectral repair is:

**The repaired exact complex Dirichlet shell field, with all retained formal jets, admits a globally entire incident plus outgoing exterior realization compatible with the required incidence class.**

Even that would not establish an admissible exact endpoint for the coefficient-one plane, nor alternative A for all arbitrary nonnested obstacles. Those original requirements remain unproved. All results here are scoped author-side work for a separate controller fresh check.

Terminal verdict: **CHECKPOINT**.

```


# Complete accompanying file: CAUCHY_REALIZATION_BOUNDARY.md

```text
# Exact Cauchy criterion for realizing the repaired shell field globally

RH_MODE=RETHLAS_ONLY; problem_id=`relay001/continuation_009_third_pass`.
This is a complete scoped reduction and range countertest. It is not an original-target proof and has no whole-original verifier verdict.

## Definitions and dependencies

Fix the original k>0. Let D_a and D_b be bounded smooth admissible obstacles with closure(D_a) contained in D_b and connected shell Omega=D_b\closure(D_a). On Gamma=boundary(D_b), use the unit normal pointing out of D_b. Let T_b be the exterior outgoing Dirichlet-to-Neumann map: for a smooth boundary function g, solve the unique outgoing Helmholtz exterior problem with trace g, and put T_b g equal to its normal derivative. Smooth boundary regularity and exterior Dirichlet well-posedness make this a continuous map C-infinity(Gamma) to itself, with the usual one-derivative loss in Sobolev estimates.

For a globally smooth entire Helmholtz incident v, define

`C_b v=partial_nu v-T_b(v|Gamma)`.

This is exactly the normal derivative of its physical total field on Gamma: its scattered trace is -v, so the scattered normal derivative is -T_b v. No far-field normalization enters this map. The exterior well-posedness and dependence on smooth boundaries are the direct-problem dependencies stated in full in `BOREL_FLAT_FAMILY.md`. The sphere calculations below use the regular-wave/distribution coefficient identities proved there and in `FLAT_CORRECTION_ATTACK.md`; they are also explicitly derived below.

# theorem thm:cauchy_realization_criterion

## statement

Let W be a smooth Helmholtz field on the closed shell, with W=0 on both boundary components, and q=partial_nu W on Gamma, using the outward radial side of the shell at Gamma. Then W admits a common entire-incident plus outgoing realization on the exterior of D_a, and hence equal scattered far fields for D_a,D_b, if and only if

`q belongs to range(C_b)`

on the chosen class of entire incidents. The same equivalence holds after restricting that class to distribution-Herglotz fields, or to the single specified plane p_d. The realizing incident, if it exists, is unique. If W is nonzero, that incident is nonzero.

## proof

If W is the shell restriction of a common physical total field with incident v, its outer Cauchy data give q=C_b v by definition. Conversely suppose q=C_b v. Let U_b=v+s_b be the physical total field exterior to D_b. Its trace is zero and its normal derivative on Gamma is q. Glue U_b outside D_b to W in the shell. Their Dirichlet and normal traces agree. Green's identity against test functions crossing Gamma shows that the glued function solves Helmholtz weakly across that interface: the possible interface terms cancel exactly. Local elliptic regularity then gives a smooth Helmholtz function on the full connected exterior of D_a. The boundary condition on D_a is zero. Its difference from v is outgoing at infinity because it agrees there with s_b. Exterior uniqueness therefore identifies it with the physical field for D_a. Its outgoing far field is the same as for D_b.

If C_b v=0, the corresponding exterior total field has zero Dirichlet and Neumann traces. Extend by zero across a boundary patch; Green's identity and unique continuation give zero total field throughout the exterior. The entire v then equals an outgoing field outside a ball and must vanish. To see the last assertion, the imaginary part of the whole-ball Green identity has zero flux; the outgoing far-field identity forces zero far field, and Rellich and unique continuation give v=0. Thus C_b is injective. If W is nonzero, an incident zero would instead give the zero outgoing Dirichlet solution and then zero W by Cauchy uniqueness, a contradiction. ∎

The plane endpoint is therefore the exact equality `q=C_b p_d`, not just unrestricted range membership. One cannot replace it by an arbitrary entire incident and call the original problem solved.

# lemma lem:spherical_cauchy_range

## statement

At normalized k=1 with D_b=B_R, expand a smooth q on the sphere as `sum q_lm Y_lm(theta)` in an orthonormal basis. The unique possible entire incident has regular coefficients

`c_lm=i R^2 h_l(R) q_lm`, where `h_l=j_l+i y_l`.

An entire realization exists if and only if q's coefficients are supergeometric:

`for every A>0, sup_(l,m) A^l |q_lm| < infinity`.

A distribution-Herglotz realization exists if and only if `h_l(R)q_lm` is polynomially bounded in l uniformly in m. These are different conditions.

## proof

For regular incident coefficient c_lm, the outgoing spherical Dirichlet multiplier is h_l'(R)/h_l(R), so the normal total-field coefficient is

`c_lm [j_l'(R)-j_l(R)h_l'(R)/h_l(R)]`

`= -i c_lm/[R^2 h_l(R)]`.

Here the Wronskian `j_l y_l'-j_l' y_l=1/R^2` fixes the sign. h_l(R) never vanishes for positive real R. Solving gives the displayed forced coefficients.

Put E_l=(2l+1)!! and D_l=(2l-1)!!. For a global smooth Helmholtz field, regularity at the origin eliminates y_l. At every positive real radius M, the fixed-radius estimate `j_l(M) ~ M^l/E_l` then forces `|c_lm|/E_l` to decrease faster than every geometric sequence. Conversely that condition and the solid-harmonic regular-series bound prove normal convergence on every complex compact, with all derivatives. The detailed regular-series proof is Lemma finite_regular_approximation of the Borel packet: its extra geometric factor from complex solid harmonics is absorbed by the quantifier 'every'.

The full finite Hankel polynomial, or the fixed-radius limits proved in the retained allorder proof, gives

`|h_l(R)|=(1+o(1))D_l R^(-l-1)`.

Since E_l=(2l+1)D_l,

`|c_lm|/E_l=(1+o(1)) R^(1-l)|q_lm|/(2l+1)`.

Multiplication by a fixed geometric sequence and a polynomial does not change supergeometric decay. This proves the first criterion.

Finally `E_1 mu=sum 4pi i^l mu_lm j_l(r)Y_lm` under the fixed convention. A distribution on the compact sphere has polynomially bounded harmonic coefficients, and every polynomially bounded coefficient sequence defines a distribution: repeated spherical-Laplacian integration by parts makes coefficients of a smooth test function decrease faster than every power, giving a continuous pairing. Thus distribution-Herglotz incidence is equivalent to polynomial growth of c_lm. The forced formula proves the second criterion. ∎

# lemma lem:local_analytic_cauchy_data_are_insufficient

## statement

There are real-analytic q on a sphere for which the zero-Dirichlet Cauchy problem has a Helmholtz solution on a real annular neighborhood of the sphere but no global entire-incident plus outgoing realization. There are also q satisfying the entire-realization criterion but not the distribution-Herglotz criterion.

## proof

Choose one normalized real zonal harmonic Y_l at each degree. For the first assertion fix 0<eta<1 and let `q=sum_(l>=2) eta^l Y_l`. The geometric decay gives a real-analytic sphere function. The explicit local field

`W(r,theta)=R^2 sum_(l>=2) eta^l [j_l(R)y_l(r)-y_l(R)j_l(r)]Y_l(theta)`

has W(R)=0 and partial_r W(R)=q. The fixed-radius estimates give locally uniform convergence with all derivatives for `eta R<r<R/eta`, shrinking the annulus slightly to control any fixed derivatives. Thus it is an actual smooth Helmholtz Cauchy solution near the sphere. Its q coefficients are not supergeometric, so the preceding lemma forbids entire realization.

For the second assertion put `q_l=(2R)^l/D_l`, l>=2, on those same harmonics. The factorial denominator gives supergeometric decay. But `|h_l(R)q_l|=(1+o(1))2^l/R`, which is not polynomially bounded. It therefore has an entire realization and no distribution-Herglotz realization. Both conclusions concern exact infinite series, not finite-mode tests. ∎

These hostile Cauchy data do not include a second zero boundary, so they are not counterexamples to the global realization of the specific shell eigenfield constructed by spectral repair. They demonstrate the genuine missing range condition. Likewise the parameter-flat range countertest in `FLAT_CORRECTION_ATTACK.md` does not automatically apply to that correlated eigenfield.

## Original-target boundary and reproduction

The combined constructive route now reaches an exact bounded-shell eigenfield after flat shape changes. Its first open arrow is specifically membership of its outer normal derivative in `range(C_b)` with the required global incidence control. No proof or counterexample for that particular membership has been obtained. Reaching `C_b p_d` at a parameter endpoint, with two distinct admissible obstacles, is a further original condition. The positive spectral result is not substituted for that condition.

All calculations above are analytic and reproducible from the displayed radial Wronskian, regular series, Hankel asymptotics and gluing argument. No numerical data, exterior runtime modification, formal build or whole-original verification is claimed. The original alternatives remain unresolved.

Terminal verdict: **CHECKPOINT**.

```


# Complete accompanying file: PRIMARY_SOURCE_APPLICABILITY.md

```text
# Actual outgoing solution operator: exact imported scope

The Borel proof imports one direct-problem regularity theorem relevant to
the present application: Dalla Riva, Luzzini and Musolino,
*Multi-parameter analysis of the obstacle scattering problem*,
[arXiv:2110.05393v2](https://arxiv.org/pdf/2110.05393v2), Theorem 4.1.

I read its already downloaded primary text at the geometry assumptions
(1), definition of the class of boundary maps, Theorem 2.3 and its
real-positive-k injectivity argument, Propositions 3.1--3.4 with their
proofs, and the complete Theorem 4.1 proof and Remark 4.2. No new source
was downloaded for this application. The exact local primary files are
bound in SOURCE_BINDING.json; PDFs and complete extracted paper text are
not copied into this public application directory.

The imported conclusion, in the specialization used here, is as follows.
Fix 0<alpha<1 and a bounded connected C^(1,alpha) reference domain Omega
with connected exterior. Let phi range over the open class of injective
C^(1,alpha) boundary maps with injective differential. Choose a bounded
open Omega0 whose closure is contained in the corresponding exterior.
For fixed real k>0 and boundary data g in C^(1,alpha)(partial Omega),
the unique outgoing exterior Dirichlet solution, with physical data
g composed with phi inverse, restricted to closure(Omega0), depends
jointly real analytically on (phi,k,g), with values in C^2(closure(Omega0)).
The source gives the wider k-half-plane statement and explains local
analytic continuation at its boundary; this application needs only
the fixed real value k=1.

The source's layer formulation uses a combined operator
-I/2+W+(1-i Re k)V. Its invertibility is proved for the full specified
k-half-plane, not only away from interior Dirichlet eigenfrequencies.
For real positive k, the imaginary part of its Green identity directly
forces a kernel density to vanish. The analytic operator inversion in
Propositions 3.2--3.4 and the fixed-domain potential formula prove
Theorem 4.1. Thus the resonant radii a,b of the current auxiliary
construction do not violate this exterior theorem.

For the application, choose Omega=B_R, R=a or b, and identify its
boundary with S^2. The maps

    phi_t(R theta)=(R+H_R(t,theta))theta

are C-infinity curves into the required Banach space. Their positive
radii make them injective immersions; their exterior is connected by
radial paths to a sufficiently large sphere. Choose Omega0 to be a
fixed open annulus with closure strictly outside all graphs in the
common small parameter interval. All assumptions are thereby met.

The solution map is linear in g. Its partial derivative with respect
to g is therefore the corresponding bounded linear operator, independent
of g. Differentiability of the analytic map implies analytic dependence
of this operator in operator norm. Composition with the C-infinity curve
phi_t yields locally bounded derivatives of every fixed finite order.

On a fixed sphere inside the annulus, the exterior Green far-field
formula is a bounded linear map from C^2 of the annulus into C^m of
the observation sphere for every fixed m: differentiating its two
exponential kernels any fixed number of times is uniformly bounded
on the compact integration sphere. This promotes the source's
fixed-spatial C^2 conclusion to the exact observation topology needed
here. It imports neither an inverse-problem uniqueness theorem nor
analytic dependence of the Borel parameter curve.

The primary PDF SHA256 is
f13763dad51aaf9b68cc5349ff0448f9d9ea2e6ce8a1d343994f4a661cec97e4;
the existing extracted text SHA256 is
ec14c38e616f13f710092a3f4a7c4bb0c874d625824b473db9b033edf987cc24.
The relevant printed pages are 2 and 7--11. The mathematical import is
Theorem 4.1 under the assumptions just enumerated. No other result from
the source is being used to infer inverse obstacle uniqueness.

```


# Complete accompanying file: proof.md

```text
# Curved incidence admits an actual realization at every fixed finite order

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Companion to the complete third-order PROOF.md in this directory.
The assertion concerns actual scattering at every fixed finite truncation.
It asserts neither convergence in the truncation order nor a physical
fixed-plane counterexample. No native verdict is a premise.

## 1. Statement, conventions, and the fixed seed

Let k=1, d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi and p=e^(ix_z).
Use coefficients of epsilon^j, without factorials. Keep the precise
canonical first-order field and the frozen quadratic construction:

    U_1=W_p-U_0=(p-U_0)+V_p,
    U_2=Z=v_2+Z^s,
    rho_(R,1)=f_R, rho_(R,2)=g_R, R=a,b.                 (1.1)

Keep also the third-order choices in this directory's PROOF.md:

    U_3=T=v_3+T^s, rho_(R,3)=h_R.                       (1.2)

In particular the choices of f,g,v_2, their second total coefficient,
and the direct third construction are not modified in the induction.
All seed fields satisfy their whole-boundary Taylor equations.
The first-order and quadratic proofs, and the direct third proof,
are complete carrying dependencies, not prior verification verdicts.

For every fixed integer N>=3 there exist entire Helmholtz functions
v_4,...,v_N, holomorphic on all of C^3, and real-valued real analytic
sphere functions rho_(R,4),...,rho_(R,N), so that with

    I_epsilon^(N)=(1-epsilon)U_0+epsilon p
                                      +sum_(j=2)^N epsilon^j v_j,
    r_R^(N)(epsilon,theta)=R+sum_(j=1)^N epsilon^j rho_(R,j)(theta), (1.3)

the two genuine radial obstacles enclosed by these graphs have full
complex scattered far-field difference O(epsilon^(N+1)) in every
fixed C^m(S^2) norm as real epsilon tends to zero. For sufficiently
small |epsilon| the graphs are positive and strictly nested; the
obstacles are bounded, one-sided, smooth deformed balls and their
individual exteriors are connected.

There are common Eulerian total coefficients U_j=v_j+U_j^s for
2<=j<=N. Each U_j^s is outgoing and extends smoothly as a Helmholtz
field to all r>0. Each fixed j has finite azimuthal support. Its
regular coefficients grow at most geometrically and its irregular
coefficients obey a factorial-square bound. The constants and the
finite azimuthal support may depend on j and N.

The same graphs satisfy the same O(epsilon^(N+1)) conclusion for

    I_epsilon^(N,end)=I_epsilon^(N)
                           -epsilon^(N+1)sum_(j=2)^N v_j. (1.4)

This polynomial incident field equals p at epsilon=1. Only the
incident formula, not graph admissibility or far-field agreement,
is claimed at that endpoint. The endpoint-preserving polynomials
for different N are not one fixed analytic incident path.

The case N=3 is the direct third theorem. The case N=2, separately,
is exactly the already fixed quadratic construction. The following
argument proves the finite induction, including all angular degrees,
actual inward collars, and actual Taylor remainders.

## 2. An angular algebra and a radial field class

Call a sphere function admissible angular data if it has the form

    F(theta)=sum_(|m|<=M) e^(im phi)(1-t^2)^(|m|/2) F_m(t), (2.1)

where M is finite and every F_m is entire of finite exponential type:
|F_m(z)|<=C exp(A|z|), after changing finite constants as needed.
This is a smooth, real analytic whole-sphere expression: the factor
e^(im phi)(1-t^2)^(|m|/2) is Psi^m for m>=0 and bar(Psi)^(-m)
for m<0, interpreted as polynomial expressions in the real coordinates.

These functions form an algebra, closed under real conjugation.
Indeed multiplying orders m and n leaves an additional nonnegative
integer power (1-t^2)^((|m|+|n|-|m+n|)/2). Finite products and these
fixed polynomials preserve finite exponential type. Real and
imaginary parts therefore remain in the same class.

For finite azimuthal support, (2.1) is equivalent, after changing
constants, to an A1 spherical coefficient bound

    |F_lm|<=C A^l/l!.                                   (2.2)

Here and below Y_lm is an orthonormal complex spherical-harmonic
basis. To prove the forward direction, Cauchy's inequality and
minimization of e^(Ar)r^(-n) give Taylor bounds C A_1^n/n!.
The Taylor polynomial of F_m through degree l-|m|-1, multiplied
by the order-m factor, contains no degree-l harmonic. Orthogonality
leaves a uniform Taylor remainder C B^l/l!, with the fixed shift
absorbed by increasing B. For the reverse direction, write
Y_lm as a fixed normalization times
e^(im phi)(1-t^2)^(|m|/2) P_l^(|m|)(t), with the conventional
constant or sign for negative m. At fixed m the normalization and
the derivative contribute only powers of l. The finite Legendre
coefficient formula bounds the remaining polynomial by
C^l(1+l)^q(1+|t|)^l. Summing (2.2) yields entire amplitudes of
finite exponential type. Finitely many low degrees cause no issue.

Consider also the class of Helmholtz fields

    U(r,theta)=sum_(l,m)[alpha_lm j_l(r)+beta_lm y_l(r)]Y_lm(theta),
    |alpha_lm|<=C A^l, |beta_lm|<=C A^l/(l!)^2,
    alpha_lm=beta_lm=0 if |m|>M.                        (2.3)

For each field M,C,A are finite; no uniform bound over future
induction steps is part of the definition.

We next verify all convergence and interpolation properties needed
for (2.3). This also makes explicit that the inward collar is an
actual consequence of coefficient estimates.

## 3. Complete radial estimates, with no hidden finite resonances

Put D_l=(2l-1)!! and E_l=(2l+1)!!. For real r>0,

    r^2|h_l(r)|^2=Q_l(r)
      =sum_(q=0)^l [(l+q)!/(l-q)!] binom(2q,q)/(4^q r^(2q)). (3.1)

This finite identity follows from the finite outgoing Hankel
polynomial, or by its three-term recurrence and its conjugate;
the l=0 value is 1 and the l=1 value is 1+r^(-2).
All coefficients are positive. The highest coefficient is D_l^2.
Writing its coefficients A_(l,q), their backward ratio is exactly

    A_(l,q-1)/A_(l,q)
       =2q/[(2q-1)(l+q)(l-q+1)].

It is at most 2/[(l+1)(l-q+1)]. Summing backward from q=l gives

    D_l r^(-l-1) <= |h_l(r)|
       <=D_l r^(-l-1) exp(r^2/(l+1)).                  (3.2)

The regular series gives

    |j_l(r)|<=r^l E_l^(-1)
                          exp(r^2/[2(2l+3)]).           (3.3)

The recurrences j_l'=j_(l-1)-(l+1)j_l/r and the identical
y,h derivative recurrences show that every fixed radial derivative
only introduces finitely many index shifts and polynomial factors.
Consequently a field (2.3) and all its spatial derivatives converge
on each real compact annulus 0<r_0<=r<=M_0. At a fixed positive radius
every such derivative has A1 angular coefficients, hence belongs
to (2.1). These are actual Helmholtz fields throughout r>0.

For completeness, the fixed-radius asymptotics required for the
interpolation bound have a short whole-series proof. The finite
Hankel formula, proved inductively from h_0=-i e^(ir)/r,
h_1=-e^(ir)(1+i/r)/r and h_(l+1)=(2l+1)h_l/r-h_(l-1), is

    h_l(r)=(-i)^(l+1)e^(ir)/r
                     sum_(q=0)^l i^q(l+q)!/[q!(l-q)!(2r)^q].

Reverse the finite sum to get the exact normalization

    i r^(l+1)h_l(r)/D_l
        =e^(ir)sum_(s=0)^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_(q=0)^(s-1) 2(l-q)/(2l-q).           (3.4)

The empty product is one; every factor in the allowed range is
in (0,1]. For fixed s, p_(l,s)->1. Dominated convergence against
r^s/s! proves that (3.4) tends to one, uniformly on fixed real
compact radial intervals. Taking its real part shows

    U_l(r):=-r^(l+1)y_l(r)/D_l ->1.

Likewise the full regular series

    J_l(r):=E_l j_l(r)/r^l
       =sum_(s>=0)(-r^2/4)^s/[s!(l+3/2)_s] ->1.        (3.5)

Thus at a,b both J_l,U_l lie between 1/2 and 2 in some sufficiently
large tail. No integer-order formal asymptotic is being used
without its whole-series remainder.

Now let Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a). The only zero determinant
is l=1. For l=0 the formula is sin(b-a)/(ab). Since the j_1 zeros
satisfy a=pi+arctan(a) and b=2pi+arctan(b), one has
pi<b-a<3pi/2. Therefore Delta_0!=0.

For l>=2 the positive polynomial (3.1) is strictly greater than Q_1
at every positive radius. The continuous outgoing phase derivative
is 1/Q_l(r), by the Wronskian j_l y_l'-j_l' y_l=1/r^2.
The l=1 phase increases by exactly pi between the consecutive
j_1 zeros a,b: its derivative is positive, its real part vanishes
at both endpoints and nowhere between, and the imaginary part
never vanishes at a real-part zero. It follows that the l>=2 phase
increment belongs to (0,pi), so

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0, l>=2.        (3.6)

This accounts for every finite angular degree, not merely a tail.

Finally set xi=a/b. The smaller-product/larger-product ratio in
Delta_l is at most 16xi^(2l+1), by (3.5). It is at most 1/2 in a
sufficiently large tail, where

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (3.7)

All finitely many nonzero determinants can be absorbed into constants.

## 4. Whole-sphere interpolation by an entire incident plus an outgoing field

Suppose F_a,F_b belong to (2.1) and satisfy

    P_1 F_b=tau P_1 F_a, tau=y_1(b)/y_1(a).             (4.1)

For l!=1 set

    alpha_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.     (4.2)

For l=1 set alpha_1m=0 and beta_1m=F_(a,1m)/y_1(a).
Equation (4.1) supplies the other trace for all three m.

The A1 data and (3.7) give, using D_l/l!<=2^l and E_l>=(l+1)!,

    |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.         (4.3)

For example the numerator of alpha is bounded by a geometric
factor times D_l C A^l/l!, and division by (3.7) changes only
a geometric and polynomial factor. The numerator of beta has
the additional E_l^(-1), yielding the second factorial in (4.3).
The same finite azimuthal support is retained.

Let U be the field (2.3) with these coefficients and define

    v=sum_(l,m)(alpha_lm+i beta_lm)j_l(r)Y_lm(theta),
    U^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta).          (4.4)

Then U=v+U^s, because y_l=(h_l-j_l)/i. Section 3 proves smooth
convergence throughout r>0, including inward collars, and the
two whole traces equal F_a,F_b.

The entire assertion is stronger than existence in a shell.
Let H_lm(x)=r^lY_lm(theta) denote the homogeneous harmonic polynomial.
The exact regular summand is

    j_l(r)Y_lm(theta)=H_lm(x)
       sum_(s>=0)(-1)^s(x.x)^s/[2^s s!(2l+2s+1)!!].     (4.5)

For finite |m|<=M, on every complex ball |x|<=L the finite Legendre
formula bounds |H_lm(x)| by C^l(1+l)^q L^l. The remaining series
is bounded by E_l^(-1) exp(C_L/[2(2l+3)]). Equation (4.3) proves
normal convergence on every compact subset of C^3, with all
complex derivatives. Thus v is globally entire and solves
(Delta+1)v=0.

At any sphere r=r_0>0 the outgoing sum has a smooth trace.
Its unique outgoing spherical Dirichlet extension has coefficients
exactly -i beta_lm. Therefore it equals the sum in (4.4) on
compact radial intervals and is radiating, with a smooth full far
field. This avoids interchanging an infinite angular series with
a nonuniform large-radius asymptotic. The interpolation lemma is
proved with its required entire, outgoing, and collar properties.

## 5. The exact finite induction step and its moving flux

Assume an integer n>=4 is fixed and the coefficients through n-1
have been constructed, retaining the seed (1.1)--(1.2). Every U_j
belongs to (2.3), every rho_(R,j) to the real part of (2.1), and
the whole boundary coefficients through n-1 vanish. Define the
finite exact Helmholtz field and the real graph displacement

    P_epsilon^<n=sum_(j=0)^(n-1) epsilon^j U_j,
    d_R^<n=sum_(j=1)^(n-1) epsilon^j rho_(R,j).

Each fixed P_epsilon^<n solves Helmholtz on r>0. Its trace on the
actual lower-order graph has the expansion

    P_epsilon^<n((R+d_R^<n)theta)
                       =epsilon^n L_(R,n)+O(epsilon^(n+1)). (5.1)

The remainder holds in every fixed C^m(theta) norm, by finite
Taylor expansion of fields smooth on a fixed inward/outward collar.
For an entirely explicit load, with [epsilon^q] denoting polynomial
coefficient extraction,

    L_(R,n)=sum_(j=0)^(n-1) sum_(s=1)^(n-j)
       [partial_r^s U_j(R)/s!]
       sum_(k_1+...+k_s=n-j; 1<=k_i<=n-1)
                             product_(i=1)^s rho_(R,k_i). (5.2)

There is no s=0 contribution since j<n. Every sum here is finite.
Section 2 and the radial bounds prove that L_(R,n) belongs to
(2.1), with finite azimuthal support and A1 coefficients.

The spheres move with outward-from-the-ball normal and area

    nu_R=theta+O(epsilon), dS=(R^2+O(epsilon))dOmega,
    partial_(nu_R)P_epsilon^<n=kappa_R Psi+O(epsilon).

The boundary trace first begins at epsilon^n, so every O(epsilon)
normal, area, or normal-derivative correction first affects flux
at epsilon^(n+1). There is no lower-order geometric term to add.
The exact current Im(bar(P_epsilon^<n)grad P_epsilon^<n) has
divergence zero on the actual moving shell. Its flux through
either graph, with the outward-from-the-ball normal, is

    -epsilon^n R^2 kappa_R Im int bar(Psi)L_(R,n)dOmega
                                             +O(epsilon^(n+1)).

The inner shell normal has the opposite orientation; the divergence
theorem therefore equates the two displayed outward-from-ball
fluxes. Dividing their equality by epsilon^n and taking epsilon
to zero yields

    b^2 kappa_b Im int bar(Psi)L_(b,n)
       =a^2 kappa_a Im int bar(Psi)L_(a,n).             (5.3)

The Wronskian at the roots gives
tau=a^2 kappa_a/(b^2 kappa_b). Hence if

    P_1(L_(b,n)-tau L_(a,n))
                      =delta_+ Psi+delta_- bar(Psi)+delta_0 t, (5.4)

then Im delta_+=0.

The real map rho -> P_1(Psi rho) has real rank five, exactly the
hyperplane with real Psi coefficient. Its complete elementary
projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P_1(Psi^3)=0,
    P_1(Psi t bar(Psi))=(2/5)t,
    P_1(Psi t Psi)=0.

The coefficients are respectively int(1-t^2)^2/int(1-t^2)=4/5
and int t^2(1-t^2)/int t^2=2/5. Also P_1(Psi)=Psi.
Necessity of a real Psi coefficient is
int bar(Psi)Psi rho=int|Psi|^2rho in R for real rho.

Consequently choose the explicit real sphere polynomials

    rho_(b,n)=0,
    rho_(a,n)=1/(tau kappa_a) {
       delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
                +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi] }. (5.5)

No division by Psi, and thus no singularity at its zeros, occurs.
Set

    F_(R,n)=-L_(R,n)-kappa_R Psi rho_(R,n).

Equations (5.4)--(5.5) give P_1F_(b,n)=tau P_1F_(a,n), so
Section 4 supplies U_n=v_n+U_n^s in (2.3), with v_n entire and
U_n^s outgoing. Adding epsilon^n rho_(R,n) to the displacement
introduces at degree n exactly kappa_R Psi rho_(R,n): only
U_0'(R) multiplies this new coefficient. Adding epsilon^n U_n
introduces exactly U_n(R). Therefore the entire degree-n boundary
coefficient is zero, and all earlier coefficients are unchanged.

This proves a full induction step. It is not a generic assertion
about arbitrary smooth data: the angular algebra, A1 estimates,
factorial-square outgoing bounds, and finite azimuthal support
have all been propagated at this step.

For n=3, the separately fixed direct construction uses a different
but equivalent choice of real graph correction. Its load is
Q_R^(3)+kappa_R Psi[-2f_Rg_R/R+(8/R^2-1)f_R^3/6];
the added bracket is real. Thus its moving flux supplies exactly
the same missing real condition, and its chosen h_R satisfies
the same full boundary equation. Sections 2--4 of the direct proof
establish this seed without changing it to (5.5).

The base U_0 is a finite regular mode. The canonical U_1 satisfies
(2.3): its incident coefficients are geometric and its outgoing
coefficients X_l/h_l(a),Y_l/h_l(a) obey A2 by the actual A1 bound
and the lower Hankel bound (3.2), with fixed normalization powers.
The frozen U_2 and direct U_3 satisfy (2.3) by their complete radial
constructions. Their real graph coefficients belong to (2.1).
This verifies every induction hypothesis at the start.

For any chosen finite N, finitely many applications of the step
construct the coefficients through N. No limiting operation in N
has been used.

## 6. The finite algebra produces actual O(epsilon^(N+1)) far fields

We give an error argument for genuine solutions, not only formal
coefficient identities. Fix N and all its now constructed data.
Choose epsilon_N>0 so that both polynomial graphs are positive,
smooth, strictly nested, and remain in disjoint fixed collars
of a and b for |epsilon|<epsilon_N. Set

    P_epsilon^(N)=sum_(j=0)^N epsilon^j U_j.

This is an actual Helmholtz field on r>0 and has entire incident
part I_epsilon^(N). Its remaining part is the finite outgoing
polynomial sum epsilon V_p+sum_(j=2)^N epsilon^j U_j^s.
On both actual graph boundaries the whole residual is

    P_epsilon^(N)|Gamma_R^(N)
                             =O(epsilon^(N+1)) in every C^m. (6.1)

This follows from ordinary finite Taylor's theorem on the fixed
collars and the coefficient identities already proved. Finitely
many fields and derivatives are involved; its constants may depend
on N,m and all constructed coefficients.

For clarity the necessary actual scattering estimate is uniform
on these small moving graphs. Fix an outer sphere S>b+1. Pull
each varying annulus back by a smooth radial map equal to the
identity near S and near its inner sphere equal to the graph
displacement. The coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic for small epsilon.
Use the exact outgoing Dirichlet-to-Neumann map on S.

The fixed-annulus form is an isomorphism at epsilon=0. Its real
part becomes coercive after a positive mass shift, by the
nonpositive real part of the outgoing spherical DtN; the mass
term removed is compact. Its kernel vanishes: the imaginary
part of the form forces zero outer trace since every outgoing
DtN harmonic multiplier has strictly positive imaginary part,
and then outer Cauchy uniqueness and continuation force the
field to vanish. Fredholm index zero proves invertibility.
The smoothly perturbed pulled-back form remains uniformly
invertible by the Neumann inverse for small epsilon.

In particular the radiating solution of homogeneous Helmholtz
with inner Dirichlet datum g_epsilon has a bound, on the fixed
outer sphere,

    ||u_epsilon|S||_(H^(1/2)) <= C_N
                ||g_epsilon pulled back to S_R||_(H^(1/2)). (6.2)

To see this for inhomogeneous inner traces, use a fixed bounded
H^(1/2)-to-H^1 extension supported away from S, subtract it,
and apply the inverse on the fixed space with zero inner trace.
The maps near the inner sphere identify the trace norms
uniformly. This proves (6.2) without a hypothetical convergent
shape series.

Let u_(R,epsilon) be the actual total scattering field for the
entire incident I_epsilon^(N) and the R-graph. The difference

    E_(R,epsilon)=u_(R,epsilon)-P_epsilon^(N)

is outgoing on the actual exterior: the incidents cancel, and
each outgoing polynomial coefficient extends smoothly to the
actual boundary because it is defined on all r>0. Its Dirichlet
trace equals the negative residual (6.1). Estimate (6.2) shows
that its outer trace is O(epsilon^(N+1)) in H^(1/2).

The outgoing trace-to-far-field map at the fixed sphere is bounded
H^(1/2)->C^m(S^2) for every fixed m. Indeed its exact Green formula
has smooth observation kernels and the DtN maps H^(1/2) to
H^(-1/2). Thus

    E_(R,epsilon)^infinity=O(epsilon^(N+1)) in every C^m.

Both actual scattered fields differ from the same outgoing
polynomial by this order. Subtracting proves the claimed
far-field difference. This direct boundary-residual estimate
also provides a genuine finite Taylor remainder; it does not
presume that a formally solvable infinite series converges.

The same pulled-back inverse depends smoothly on epsilon by
its Neumann formula and smooth coefficients. On each fixed
compact subset of a base exterior, the uniform H^1 residual
estimate and local elliptic estimates give the corresponding
O(epsilon^(N+1)) field remainder. Hence the finite polynomial
coefficients U_j are also the genuine Eulerian coefficients,
not merely chosen functions with matching far-field coefficients.

The obstacle exteriors are connected because the obstacles are
positive radial deformed balls. Existence and uniqueness for
the entire incident are provided by the same truncated inverse
and outgoing extension. No bounded incident norm at infinity or
Herglotz representation is needed: its traces on the fixed
outer sphere are smooth.

## 7. The endpoint-preserving finite polynomial and limits of the result

For (1.4), let w=-sum_(j=2)^N v_j, a fixed entire Helmholtz field
for this N. The change in incident field is epsilon^(N+1) w.
For each of the same actual obstacles, linearity and the uniform
fixed-annulus inverse imply a scattered far-field change
O(epsilon^(N+1)) in every C^m. Equivalently its fixed-sphere
forcing is epsilon^(N+1)(partial_r w-Tw), a fixed smooth datum.
This proves that (1.4) has the same finite-order agreement.
Its value at one is p by direct algebra.

No estimate in this argument is uniform in N. It proves actual
realizations for each finite truncation, not a common positive
radius of convergence of the shape/incident coefficients.
Even geometric regular coefficients at each fixed j do not
supply a common globally entire norm over all j. Neither
epsilon_N nor the far-field remainder constants are controlled
as N tends to infinity. Therefore one cannot set N=infinity,
pass to an exact equal-data pair, or continue these obstacles
to epsilon=1 using this theorem.

Likewise the different endpoint-preserving polynomials in (1.4)
are not claimed to be Taylor truncations of one fixed analytic
illumination path. Their algebraic endpoint is a statement
about the incident field only. The original coefficient-one
plane uniqueness/counterexample Goal remains open.

No numerical experiment, native verification, Git/GitHub, Goal/B
action, installation, purchase, or recursive worker was used
for this finite-order argument.


# Complete accompanying file: PROOF.md

```text
# Third-order curved-incidence construction with all shell resonances resolved

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded third-order result. All frozen first/second-order fields,
velocities and files are unchanged. No native verdict is a premise.

## 1. Fixed lower-order data and exact conclusion

Use k=1, d=e_z, the first two positive j_1 zeros a<b, and

    Psi(theta)=theta_x+i theta_y, t=theta_z,
    U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z),
    kappa_R=j_1'(R), tau=y_1(b)/y_1(a), R=a,b.

Fix precisely the canonical first-order field W_p=p+V_p and real
velocities f_R. Fix also g_R, the entire v_2, and the common total
second coefficient Z=v_2+Z^s constructed in the frozen
curved_incident_test/PROOF.md, including its choice of zero regular
l=1 coefficient. Put W=W_p-U_0. Their exact whole-boundary identities are

    W_R+kappa_R Psi f_R=0,
    Z_R+f_R W_R'+kappa_R Psi(g_R-f_R^2/R)=0.             (1.1)

Primes denote radial derivatives evaluated at the base radius, and
the coefficients of epsilon^j, rather than raw j-th derivatives,
are used throughout.

There exist real analytic real third graph coefficients h_a,h_b
and an entire Helmholtz incident v_3, holomorphic on all of C^3,
such that the genuine obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R
                              +epsilon^2 g_R+epsilon^3 h_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p
                                +epsilon^2 v_2+epsilon^3 v_3 (1.3)

have full complex scattered far-field difference O(epsilon^4) in
every fixed C^m(S^2) norm as real epsilon tends to zero. The first
and second coefficients in (1.1) are held fixed, not reselected.
The common third field is T=v_3+T^s with T^s outgoing and smooth
on r>=a. We assert an entire incident class, not bounded illumination
or a finite-measure Herglotz representation.

This is a local finite-order statement. The plane coefficient in
(1.3) is epsilon. No convergence of an all-order scheme, control
at epsilon=1, or exact original fixed-plane data equality is asserted.

## 2. The full third-order boundary Taylor equation

The l=1 radial equation is

    j_1''+(2/r)j_1'+(1-2/r^2)j_1=0.

At either root it gives

    j_1''(R)=-2kappa_R/R,
    j_1'''(R)=(8/R^2-1)kappa_R.                         (2.1)

The second identity follows by differentiating the displayed ODE:
j_1'''+(2/r)j_1''+(1-4/r^2)j_1'+4j_1/r^3=0.

Substitute the actual radial displacement
d=epsilon f_R+epsilon^2 g_R+epsilon^3 h_R into
U_0(R+d)+epsilon W(R+d)+epsilon^2 Z(R+d)+epsilon^3 T(R+d).
The coefficients of degrees zero, one and two vanish by (1.1).
The complete coefficient of degree three is

    T_R+f_R Z_R'+g_R W_R'+(f_R^2/2)W_R''
                  +f_R g_R U_0''(R)+(f_R^3/6)U_0'''(R)
                  +h_R U_0'(R).

Therefore define

    Q_R^(3)=f_R Z_R'+g_R W_R'+(f_R^2/2)W_R'',
    c_R=(8/R^2-1)/6,
    eta_R=h_R-2f_R g_R/R+c_R f_R^3.                    (2.2)

The exact required third boundary equation is

    T_R+Q_R^(3)+kappa_R Psi eta_R=0.                    (2.3)

No term in this load is omitted. In particular W is the actual
interpolation derivative W_p-U_0. Since g_R already has the frozen
second-order interpolation correction, no new unrecorded shift of
g_R is made here. Once real eta_R is chosen, the real third graph
coefficient is

    h_R=eta_R+2f_R g_R/R-c_R f_R^3.                    (2.4)

## 3. A legitimate moving-surface flux calculation

The use of a moving shell requires actual fields on a collar inside
r=a, not an assumed continuation of an arbitrary smooth outgoing
field. That extension follows here from the established coefficient
bounds.

The canonical X_l,Y_l obey |X_l|+|Y_l|<=C A^l/l!. The outgoing
coefficients X_l/h_l(a), Y_l/h_l(a), with the fixed polynomial
normalization factors for their azimuthal orders, are consequently
bounded by C A_1^l/(l!)^2. Indeed
|h_l(a)|>=(2l-1)!! a^(-l-1) and (2l-1)!!>=l!.
The frozen Z^s has the same A2 coefficient bound. For any fixed
0<r_0<M,

    |h_l(r)|<=(2l-1)!! r^(-l-1)exp(r^2/(l+1)),
                                        r_0<=r<=M.     (3.1)

Its fixed radial derivative recurrences and angular derivative
bounds then make the outgoing series converge with all derivatives
on this whole compact annulus. Thus W and Z solve Helmholtz on
R^3 minus the origin, and in particular on a fixed collar containing
both slightly inward and outward deformations of the two spheres.
The incident parts are entire. This extension uses the actual A1/A2
data and is not a general assertion about smooth scattering fields.

Consider the finite polynomial of genuine Helmholtz fields

    P_epsilon=U_0+epsilon W+epsilon^2 Z.

For each real epsilon it solves Helmholtz on that fixed collar.
Use the quadratic surfaces

    Gamma_R(epsilon): r=R+epsilon f_R+epsilon^2 g_R.

Their shell is contained in the collar and remains smooth and nested
for sufficiently small epsilon. Taylor expansion and (1.1) give,
uniformly in theta with all fixed derivatives,

    P_epsilon|Gamma_R
       =epsilon^3 B_R+O(epsilon^4),
    B_R=Q_R^(3)+kappa_R Psi[-2f_R g_R/R+c_R f_R^3].     (3.2)

Let nu_R(epsilon) be the outward normal of the ball enclosed by
Gamma_R, on both the inner and outer surface. The real graph geometry
and the smooth field imply

    nu_R(epsilon)=theta+O(epsilon),
    dS_R(epsilon)=[R^2+O(epsilon)]dOmega,
    partial_(nu_R(epsilon))P_epsilon
                       =kappa_R Psi+O(epsilon).        (3.3)

Here the base angular gradient of U_0 vanishes because j_1(R)=0.
No area or normal correction of lower order is suppressed: the
first nonzero boundary trace is order epsilon^3, so each O(epsilon)
correction in (3.3) first contributes at order epsilon^4.

The current J_epsilon=Im(bar(P_epsilon)grad P_epsilon) has divergence
zero, since the field solves Helmholtz with real wavenumber.
The divergence theorem on the actual moving shell gives equality of
the fluxes with the two outward-from-the-ball normals. Equations
(3.2)--(3.3) give the complete leading flux

    int_Gamma_R J_epsilon.nu_R dS
       =-epsilon^3 R^2 kappa_R
                          Im int bar(Psi)Q_R^(3)dOmega
                                      +O(epsilon^4).   (3.4)

The real multiple of kappa_R Psi in B_R contributes no imaginary
part. Comparing the two fluxes and dividing by epsilon^3 proves

    b^2 kappa_b Im int bar(Psi)Q_b^(3)dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a^(3)dOmega.        (3.5)

This is the true third-order compatibility identity. It is derived
from a finite exact Helmholtz field and the actual moving surfaces;
no unconstructed infinite expansion is used.

## 4. All three complex l=1 equations, including m=0

The Wronskian at a j_1 zero gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (4.1)

Write the whole degree-one projection as

    P_1(Q_b^(3)-tau Q_a^(3))
          =delta_+ Psi+delta_- bar(Psi)+delta_0 t.       (4.2)

Unlike the second-order load, a nonzero m=0 coefficient is permitted
here. The norms are ||Psi||^2=||bar(Psi)||^2=8pi/3 and
||t||^2=4pi/3. Each delta is the corresponding complex orthogonal
projection coefficient. Equation (3.5) implies Im delta_+=0.

The image of the real map eta -> P_1(Psi eta) is exactly the real
hyperplane of degree-one fields whose Psi coefficient is real.
Necessity follows from int bar(Psi)Psi eta=int|Psi|^2 eta in R.
For sufficiency, the exact projections are

    P_1(Psi)=Psi,
    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P_1(Psi^3)=0,
    P_1(Psi t bar(Psi))=(2/5)t,
    P_1(Psi t Psi)=0.                                  (4.3)

The second coefficient is
int(1-t^2)^2/int(1-t^2)=4/5. For the fourth, the only possible
degree-one order is zero, and the coefficient is
int t^2(1-t^2)/int t^2=2/5. The two zero projections have
azimuthal orders three and two. These computations identify the
full real rank five, not only an axial subspace.

In particular choose real polynomial functions

    eta_b=0,
    eta_a=(1/(tau kappa_a)){
       delta_+
       +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
       +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi]}.     (4.4)

Their reality uses precisely Im delta_+=0. Equations (4.2)--(4.4)
give P_1(tau kappa_a Psi eta_a)=P_1(Q_b^(3)-tau Q_a^(3)).
Thus for the target traces

    F_R^(3)=-Q_R^(3)-kappa_R Psi eta_R                  (4.5)

we have

    P_1 F_b^(3)=tau P_1 F_a^(3).                       (4.6)

This resolves every complex l=1 resonance, including both real
components of the possibly nonzero m=0 coefficient. All real
corrections are global sphere polynomials; no division by a
vanishing Psi is used. Equation (2.4) now defines the real analytic
third graph functions h_R.

## 5. The whole third load retains the factorial estimate

We verify the required regularity quantitatively instead of assuming
that arbitrary smooth shell data produce an entire incident field.
For a finite set of azimuthal orders, a field of the form

    sum_m exp(im phi)(1-t^2)^(|m|/2) F_m(t),             (5.1)

with each F_m entire of finite exponential type, has spherical
coefficients bounded by C A^l/l!. The proof is the same direct
Taylor/orthogonality estimate: truncate F_m through degree l-|m|-1,
which yields no degree-l projection, and bound the entire Taylor
remainder on [-1,1] by C A^l/l!. Conversely, A1 spherical coefficients
with finitely many fixed azimuthal orders give such entire amplitudes
by the finite associated-Legendre formula and its polynomial
normalization factors. Finite products preserve (5.1): opposite
azimuthal signs add an integer power of 1-t^2, and entire finite-type
amplitudes are closed under finite products.

The fields W_p and every fixed radial derivative at a or b have this
property by the canonical A1 bound. Subtracting U_0 adds only degree
one. The frozen Z has radial coefficients alpha_lm j_l+beta_lm y_l,
where |alpha_lm|<=C A^l and |beta_lm|<=C A^l/(l!)^2, and its azimuthal
orders are -1,1,3. At a fixed positive R the regular Bessel bound,
the irregular bound (3.1), and the fixed derivative recurrences give
A1 spherical coefficients for Z and each fixed radial derivative.
Therefore they too satisfy (5.1).

The frozen f has orders -1,1. The frozen second correction is
g=h^(2)+f+f^2/R, where h^(2) is the real degree-zero/two polynomial
in the previous construction. Hence g has orders in {-2,-1,0,1,2}
and satisfies (5.1). It follows from the exact load (2.2) that

    |Q_(R,lm)^(3)|<=C B^l/l!, and |m|<=4.               (5.2)

For specificity the union of possible orders is {-2,-1,0,1,2,3,4}:
f Z' has -2,0,2,4; the g W' and f^2 W'' terms fill the indicated
remaining orders. No claim that the m=0 load vanishes is made.
Adding the finite polynomial in (4.5) preserves (5.2).

## 6. Entire v_3 and genuine outgoing common third field

Let F_(R,lm)^(3) be the orthonormal harmonic coefficients of (4.5).
For l!=1 use the exact radial solution

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_lm=[F_(a,lm)^(3)y_l(b)-F_(b,lm)^(3)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)^(3)-j_l(b)F_(a,lm)^(3)]/Delta_l. (6.1)

The complete radial proof in the second-order construction gives
Delta_0!=0 and Delta_l>0 for all l>=2, including every shell mode.
In a sufficiently large tail it proves the quantitative estimate

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (6.2)

For clarity its ingredients are
j_l(R)=R^l J_l(R)/(2l+1)!!,
y_l(R)=-(2l-1)!! R^(-l-1)U_l(R), with both J_l,U_l eventually
between 1/2 and 2. The ratio of the smaller product in Delta_l to
the larger is at most 16(a/b)^(2l+1), hence below one half.
All finite nonzero determinants are absorbed in the constant.

At l=1 set alpha_1m=0 and beta_1m=F_(a,1m)^(3)/y_1(a).
Equation (4.6) supplies both boundary values for all three m.

Combining (5.2) and (6.2), using
(2l-1)!!/l!<=2^l and (2l+1)!!>=(l+1)!, gives

    |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.         (6.3)

Define the exact common fields

    v_3=sum_(l,m)(alpha_lm+i beta_lm)j_l(r)Y_lm(theta),
    T^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta),
    T=v_3+T^s.                                        (6.4)

The sign follows from y_l=(h_l-j_l)/i. Therefore T equals the radial
j/y solution (6.1) and has the required traces F_R^(3).

We record the global convergence explicitly. With the homogeneous
harmonic polynomial H_lm(x)=r^lY_lm(theta),

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (6.5)

For the finite set |m|<=4, on a complex ball of radius M the harmonic
polynomial is bounded by C^l(1+l)^q M^l, by its finite Legendre formula.
The remaining series is bounded by
[(2l+1)!!]^-1 exp(C_M/[2(2l+3)]). Thus (6.3) proves normal convergence
of the regular sum on every compact subset of C^3, with all complex
derivatives. It is genuinely entire and solves Helmholtz termwise.

Equation (3.1) and (6.3) similarly prove smooth convergence of the
outgoing sum on every real compact annulus r_0<=r<=M, r_0>0. Its
smooth inner-sphere trace has the unique outgoing spherical Dirichlet
extension with exactly the coefficients in (6.4). This identifies
the sum with a radiating solution and a smooth full far field,
without a nonuniform infinite large-radius interchange. Consequently

    T_R+Q_R^(3)+kappa_R Psi eta_R=0, R=a,b,             (6.6)

holds on the complete boundaries. No merely local shell solution is
being used as an entire incident coefficient.

## 7. Actual O(epsilon^4) agreement, not a formal third-order identity

Use the cubic graphs (1.2), with h_R now fixed by (2.4),(4.4), and
the cubic entire incident path (1.3). They are smooth genuine nested
deformed balls for sufficiently small real epsilon, by positivity
and the fixed gap b-a.

The fixed-domain outgoing-DtN proof gives smooth dependence on epsilon
in H1 and every fixed spatial C^m collar norm. Briefly, choose a fixed
outer sphere S>b+1 and the radial pullback equal to the identity near S
with displacement chi(r)(epsilon f+epsilon^2 g+epsilon^3 h). Its
coefficients are smooth in epsilon in every fixed spatial norm and
uniformly elliptic. The unperturbed truncated form is invertible:
a coercive mass shift makes it Fredholm of index zero, and its kernel
vanishes by the strictly positive imaginary part of the outgoing
DtN form, followed by outer Cauchy uniqueness. A Neumann inverse near
zero and smooth elliptic regularity prove smooth solution dependence.
The incident right side is
<partial_r v_epsilon-T v_epsilon,trace test> on the fixed outer sphere.
The cubic entire input is smooth there, and causes no change in
invertibility or regularity.

This argument supplies four bounded parameter derivatives in each
fixed norm, hence a genuine Taylor remainder O(epsilon^4) after the
coefficients of degrees zero through three are subtracted. It is
a finite differentiation statement, not a claim of convergence of
an all-order series. The exact proof of this fixed-domain mechanism
is included in the complete physical two-jet source; the smooth
Neumann inverse and local elliptic estimates just stated apply
to this finite fourth-derivative remainder as well.

The actual zero-order field is U_0. The first coefficient is W and
the second is the frozen Z by their unchanged incident coefficients
and boundary identities (1.1). Exterior outgoing Dirichlet uniqueness
identifies these with the genuine Eulerian coefficients for each
obstacle. The genuine third coefficient has incident v_3. Its boundary
trace is (2.3), so its difference from the constructed T is outgoing
with zero whole boundary trace. The same uniqueness identifies it
with T. Thus both obstacle families have common scattered coefficients

    0, V_p, Z^s, T^s

through degrees zero, one, two and three.

On the fixed outer sphere the scattered trace-to-far-field map is

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                -(T phi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for every fixed m, by the smooth
observation kernels and the bounded DtN. Hence the genuine far-field
Taylor remainders are O(epsilon^4) in every C^m. The common four
coefficients prove the claimed far-field difference.

## 8. Scope and the sharp finite-order boundary

There is no unremovable shell resonance at this third order when
an entire incident v_3 is allowed. The previously absent m=0
compatibility is real work: (4.3)--(4.4) corrects its two real
components, while the remaining real codimension-one condition
is supplied by the actual moving-surface flux with its true
normal and area orders.

The fixed f,g,v_2,Z from the second-order construction are retained.
A new v_3 is selected; it is not asserted to equal the preset
-v_2 in the earlier endpoint-preserving cubic path. The theorem
does not prove third-order matching for that particular preset
third incident coefficient.

This direct third-order theorem makes no assertion about higher
orders. The separate companion FINITE_ORDER_REALIZATION.md proves
an actual realization for every fixed finite truncation while
retaining this third-order seed. It does not provide uniform
coefficient bounds, a common global entire-function norm, a
convergent incident/shape series, or graph control to epsilon=1.
Those are different problems and are not consequences of the
finite A1/A2 estimates here. The original fixed coefficient-one
plane Goal and every previously frozen result are unchanged.

No native verifier, additional numerical experiment, Git/GitHub,
Goal/B action, installation, purchase, or recursive worker was
used by this author.

```


# Complete accompanying file: PROOF.md

```text
# Whole-boundary composition fails in the proposed global entire angular spaces

Complete bounded function-space countertest, `/root/azimuthal_audit`, 2026-09-08 UTC. This does not assert nonexistence of an exact solution manifold. It identifies a failure of an open product-domain formulation of the nonlinear boundary map, using the actual canonical first velocities and an arbitrarily small genuine outgoing monopole. No native verdict is a premise.

## 1. Exact setup and conclusions

Normalize k=1. Let a<b be the first two positive zeros of j_1 and let the complete canonical first-order field and velocities be those constructed in `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`. Put

    Psi(theta)=theta_x+i theta_y,
    Psi_minus(theta)=theta_x-i theta_y,
    U_0(x)=j_1(r)Psi(x/r),
    kappa_R=j_1'(R), R=a,b.

The origin value of U_0 is its entire continuation. The complex angular quadric is

    Q={theta in C^3: theta_x^2+theta_y^2+theta_z^2=1}.

The squares are complex bilinear, not Hermitian. On Q, Psi and Psi_minus are independent holomorphic coordinate functions; Psi_minus is the complex conjugate of Psi only on the real sphere. The canonical real first velocity has the complete holomorphic extension

    f_R(theta)=-[Psi K_R(theta_z)+Psi_minus K_R#(theta_z)]/kappa_R,    (1.1)
    K_R(t)=sum_(l>=2) T_R,l Y_l P_l''(t),
    T_a,l=1, T_b,l=h_l(b)/h_l(a),
    K_R#(t)=overline(K_R(overline(t))).

The nonzero real kappa_R and complete coefficients Y_l are those of the supplied first-order proof. That proof establishes convergence with every derivative, the entire functions K_R, and the real analytic real velocities on S^2. Section 2 below proves K_R is not identically zero; this is not an additional assumption.

Let h_0(r)=-i exp(ir)/r, the outgoing spherical monopole at k=1. For an entire Helmholtz field v on C^3 and a nonzero complex scalar lambda consider the genuine whole-boundary residual on the real radial graph

    r=R+epsilon f_R(theta),
    B_R(epsilon,lambda;v)(theta)
      =v((R+epsilon f_R(theta))theta)+lambda h_0(R+epsilon f_R(theta)). (1.2)

For sufficiently small real epsilon this is a well-defined smooth trace on a positive real radial graph. It is a trial boundary residual, not an assertion that this trial field satisfies sound-soft boundary conditions.

The conclusions proved here are:

(a) For each R=a,b, every sufficiently small nonzero real epsilon, every lambda!=0, and every entire v, the trace (1.2) has no holomorphic extension to all Q. This includes v=U_0 and arbitrarily small lambda. Therefore a nonlinear whole-boundary map on an open product neighborhood containing these shape and outgoing directions cannot take values in a space of globally holomorphic angular functions. In particular it cannot take values in a fixed A1 class or the union of finite exponential types.

(b) Exponential radius coordinates

    rho_R,epsilon(theta)=R exp(epsilon f_R(theta)/R)                 (1.3)

remove the radius zeros globally on Q and have the same actual first velocity. The monopole trace h_0(rho_R,epsilon) is then holomorphic on all Q. For every fixed nonzero real epsilon, however, it lies in no class with a bound

    |F(theta)|<=C exp(A(1+||theta||)^p), C,A<infinity, 0<p<infinity.   (1.4)

Thus log-radius coordinates do not close the nonlinear map in any fixed finite-order/type angular class. This is a separate growth conclusion, not a claim that all holomorphic Fréchet formulations fail.

(c) Even in the elementary zonal additive direction f(theta)=theta_z, the full monopole trace has a parameter Taylor series of zero radius in every fixed weighted entire Banach space

    X_(A,p)={F entire on C: ||F||_(A,p)=sup_t |F(t)|exp(-A|t|^p)<infinity},
    A>0, 0<p<infinity.                                               (1.5)

Every coefficient in that series is nevertheless an entire polynomial. This is an exact quantitative failure of a proposed fixed-type convergence estimate, rather than an inference from a large finite coefficient table.

## 2. The actual canonical K_R is nonzero and has finite exponential type

We first make explicit why a full A1 spherical-harmonic target is a subspace of O(Q), including all azimuthal orders. Let Y_lm be orthonormal on the real unit sphere and extend it to Q by its homogeneous harmonic polynomial. The complexified addition formula gives

    sum_(m=-l)^l |Y_lm(theta)|^2
      =(2l+1)P_l(||theta||^2)/(4pi), theta in Q.                    (2.0)

One may obtain this formula by extending the usual polynomial addition identity from each real sphere variable to Q and its conjugate; its two sides are restrictions of polynomials in the two variables. Equality on the real sphere is uniqueness on a totally real local chart, followed by polynomial continuation. Equivalently the ordinary solid-harmonic addition polynomial identity gives it directly after theta.theta=1 and bar(theta).bar(theta)=1. Here ||theta||^2=sum |theta_j|^2>=1, since |theta.theta|=1. For u>=1, the elementary Legendre integral

    P_l(u)=(1/pi)integral_0^pi [u+sqrt(u^2-1)cos(v)]^l dv

implies P_l(u)<=(2u)^l. The integral identity itself follows by summing its geometric generating series near zero: the integral of `[1-s(u+sqrt(u^2-1)cos v)]^(-1)` is `(1-2us+s^2)^(-1/2)`, the Legendre generating function.

If the full coefficients obey `|c_lm|<=C A^l/l!`, Cauchy--Schwarz in m and (2.0) bound their degree-l sum by

    C'(2l+1)(sqrt(2)A||theta||)^l/l!.

Summation is locally uniform on every compact subset of Q and has a finite exponential-type bound, after absorbing the linear factor. Each summand is holomorphic. Therefore the entire angular series lies in O(Q), and local Cauchy estimates give normal convergence of all derivatives. The same conclusion holds for an A1 bound stated on the degree-l coefficient l2 norm. Thus the A1 implication in conclusion (a) applies to the complete spherical expansion, not just a selected azimuthal truncation.

First K_R is not identically zero. If it were, multiplication by `(1-t^2)exp(2i phi)` would give an identically zero smooth spherical function. Orthogonality of the complete m=2 harmonics, justified by the proven absolute smooth convergence, forces T_R,l Y_l=0 for every l>=2. All T_R,l are nonzero by the outgoing Hankel identity, so Y_l=0 at every degree.

The original complete first-order boundary system, including its two low rows, would then force

    j_l(b)-overline(tau_l)j_l(a)=0 for every l,
    tau_l=h_l(b)/h_l(a).                                           (2.1)

This is impossible already at every sufficiently large l. To prove it without a finite sampling argument, let E_l=(2l+1)!! and xi=a/b<1. The elementary beta integral in the full first-order proof gives

    |j_l(a)|<=a^l/E_l,
    j_l(b)>=b^l/E_l [1-b^2/(2(2l+3))].                              (2.2)

For the lower bound use cos(bs)>=1-b^2s^2/2 in its real integral and

    integral_-1^1 s^2(1-s^2)^l ds / integral_-1^1 (1-s^2)^l ds
      =1/(2l+3).

The bracket in (2.2) is at least 1/2 for all sufficiently large l. The complete positive Hankel-square bound gives

    |tau_l|<=xi^(l+1)exp(b^2/(l+1)).

Consequently

    |tau_l j_l(a)|/j_l(b)
      <=2xi^(2l+1)exp(b^2/(l+1)) ->0.                               (2.3)

This contradicts (2.1). The argument applies to both R=a and R=b, so neither K_R is zero.

For completeness the canonical f_R itself belongs to a finite exponential-type angular class. The actual infinite first-order row estimate is

    |S_l|<=C16^l/(2l-3)!!+30l H_(l-2)^*||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Since the infinite solution S is bounded by the complete finite-inverse plus analytic-tail proof, this implies `|S_l|<=C A^l/l!` after increasing constants. It also implies that bound for Y_l=S_l-S_(l+2). The transfer T_R,l costs only a geometric factor. The finite coefficient formula for P_l and its fixed derivatives then yields

    |K_R(t)|<=C exp(B(1+|t|)),
    |f_R(theta)|<=C' exp(B'(1+||theta||)).                            (2.4)

All polynomial factors are absorbed in a larger finite B'. Thus the countertest uses the actual first velocity lying in the proposed finite-type input class, not an unrelated nonanalytic shape direction.

## 3. An explicit complex curve and unavoidable radius zeros

Fix either R. Because K_R is nonzero entire, there exists a real t_0 in (-1,1) such that K=K_R(t_0)!=0. A rational such t_0 may be chosen by density: otherwise the entire function would vanish identically. Set s_0^2=1-t_0^2>0. Since t_0 is real, K_R#(t_0)=bar(K).

For z in C* define

    theta_x(z)=[z+s_0^2/z]/2,
    theta_y(z)=[z-s_0^2/z]/(2i),
    theta_z(z)=t_0.                                                 (3.1)

This is a holomorphic map from C* into Q. Direct substitution gives

    theta_x(z)^2+theta_y(z)^2=s_0^2,
    Psi(theta(z))=z, Psi_minus(theta(z))=s_0^2/z.

Its image is an unbounded complex curve in Q. Its circle |z|=s_0 is exactly the real latitude at t_0. Along the whole complex curve,

    f_R(theta(z))=-[Kz+s_0^2 bar(K)/z]/kappa_R,
    rho(z)=R-epsilon[Kz+s_0^2 bar(K)/z]/kappa_R.                    (3.2)

For every epsilon!=0, the equation rho(z)=0 is the quadratic

    K z^2-(R kappa_R/epsilon)z+s_0^2 bar(K)=0.                    (3.3)

Both the leading and constant coefficients are nonzero. The fundamental theorem of algebra therefore gives two roots with multiplicity, and every root belongs to C*. No root at infinity or at z=0 is being used as a purported pole in the domain. Explicitly the roots are

    z_+/-=[R kappa_R/epsilon +/- sqrt((R kappa_R/epsilon)^2
                                  -4s_0^2|K|^2)]/(2K).          (3.4)

A double root is allowed; the pole argument below uses its actual multiplicity. For sufficiently small real epsilon the discriminant is nonzero, but that strengthening is unnecessary.

Choose a small real interval with `|epsilon| ||f_R||_(C0(S^2))<R/2`. The real radius is then positive everywhere and the graph is a genuine real analytic surface. At the same time (3.3) still has its complex zeros, none of which lies on the real latitude circle because the radius there is positive. The phenomenon persists under arbitrarily small real shape perturbations.

## 4. Genuine poles, uniqueness of extension, and the open product-domain failure

Let z_0 be a root of (3.3), of multiplicity m>=1. Since rho is nonconstant holomorphic near z_0,

    rho(z)=c(z-z_0)^m+O((z-z_0)^(m+1)), c!=0.

The exact outgoing function has Laurent expansion

    h_0(w)=-i/w+1+O(w).

Thus lambda h_0(rho(z)) has a pole of order m, with nonzero leading coefficient `-i lambda/c`. On the other hand the vector rho(z)theta(z) is holomorphic at z_0 and equals the origin there. For every globally entire incident v, `v(rho(z)theta(z))` is holomorphic at z_0. It cannot cancel this pole. In particular the entire base U_0 cannot cancel it.

It remains to verify that this complex pole really prevents an entire extension of the prescribed real trace; one must not merely display an irrelevant branch. Suppose an extension G in O(Q) existed. Then G(theta(z)) would be holomorphic on C*. On |z|=s_0 it equals exactly the real trace (1.2), hence the displayed meromorphic expression in (3.2). Both are holomorphic in a neighborhood of this circle, since rho is positive there. The one-variable identity theorem implies equality on C* minus the finite zero set of rho; that domain is connected. The equality contradicts the pole at z_0, where G(theta(z)) is holomorphic. No ambiguity of an outgoing square-root branch is involved: the branch along the real graph is the positive radius and its explicit analytic continuation is rho(z).

The monopole lambda h_0 is a genuine outgoing Helmholtz field on every real region r>0, smooth on r>=a and on a fixed inward collar. It has just one nonzero spherical mode. It belongs to every ordinary outgoing A2 coefficient space and tends to zero in such a space as lambda tends to zero. Its use is therefore legitimate even if the proposed outgoing space is much smaller than all smooth outgoing fields.

This proves (a) precisely as a failure of a nonlinear map on an **open product neighborhood**. Any such neighborhood containing the continuous shape direction epsilon f_R and the outgoing direction lambda h_0 contains nonzero sufficiently small values of both parameters. Taking the incident field to be U_0 already produces a boundary residual outside O(Q). Consequently the map cannot be assigned a Banach-space right inverse in that proposed domain/codomain formulation; the underlying nonlinear map is not defined there with the claimed values.

This does not show that a constrained or correlated set of exact solutions is empty. Exact solutions may enforce cancellation among many field components, or use a different shape parametrization and boundary-function scale. A right inverse in finite complex collars is also a different question. The countertest does not establish failure of every analytic-scale or Fréchet method and does not rule out a convergent exact solution manifold.

## 5. Exponential radius removes poles but breaks every finite-order bound

Use (1.3), with the actual same first velocity. It is nonzero and holomorphic everywhere on Q, and is real positive on S^2 for every real epsilon. The monopole composition h_0(rho_R,epsilon) is therefore holomorphic on Q.

On the explicit curve (3.1), write

    f_R(theta(z))=A z+B/z,
    A=-K/kappa_R!=0, B=-s_0^2 bar(K)/kappa_R!=0.

Fix real epsilon!=0. For x tending to positive infinity, set

    c_x=(R/epsilon)(x-i pi/2).

Solve `A z_x+B/z_x=c_x` using the root with

    z_x=c_x/A+O(1/x).

This root exists for all sufficiently large x by the quadratic formula, choosing its square root asymptotic to c_x. It belongs to C*, has |z_x| comparable to x, and gives `||theta(z_x)||<=C(1+x)` from (3.1). At these exact points,

    rho_R,epsilon(theta(z_x))=R exp(x-i pi/2)=-iR exp(x),
    |h_0(rho_R,epsilon(theta(z_x)))|
       =R^(-1)exp(R exp(x)-x).                                     (5.1)

For every finite A_0,p,C_0 with p>0, the logarithm of (5.1) eventually exceeds `log C_0+A_0(1+||theta(z_x)||)^p`. This proves the failure of (1.4) at every finite order and type. It uses the full composition, not a bound on individual Taylor coefficients.

If a proposed formulation uses log-radius coordinates, the canonical input `epsilon f_R/R` belongs to a finite-exponential-type class of order one by (2.4), hence to the union of finite-order classes. Its monopole boundary output does not belong to that union. No claim is made that the canonical input has order strictly less than one. For fixed shape the full residual is linear in the field. If both the U_0 trace and the U_0+lambda h_0 trace were in the union, their difference would be also; (5.1) rules this out. Thus changing to nonvanishing radius coordinates does not repair a finite-order target on an open product neighborhood containing this canonical input direction.

This conclusion is only about finite-order targets. It does not contradict the holomorphy just proved in O(Q), and it does not by itself preclude an all-growth holomorphic Fréchet scale.

## 6. An exact zero-radius Taylor countertest in fixed entire Banach norms

Here an elementary zonal direction gives a particularly transparent norm calculation. Take any fixed R>0 and the real smooth additive radius `R+epsilon t`, t=theta_z. For |epsilon|<R this is a positive real graph. Its monopole trace is

    h_0(R+epsilon t)=sum_(n>=0) a_n epsilon^n t^n,
    a_n=-i exp(iR)(-1)^n R^(-n-1) sum_(j=0)^n (-iR)^j/j!.          (6.1)

This expansion follows by multiplying the exact exponential and geometric series for |epsilon t|<R. The finite sum tends to exp(-iR), of modulus one. Hence for all sufficiently large n,

    |a_n|>=(1/2)R^(-n-1).                                         (6.2)

For the explicit norm (1.5), direct optimization of r^n exp(-A r^p) gives

    ||t^n||_(A,p)=(n/(A p e))^(n/p), n>=1.                       (6.3)

Therefore

    ||a_n t^n||_(A,p)^(1/n)
       >=(1/R)(2R)^(-1/n)(n/(A p e))^(1/p) ->infinity.            (6.4)

Every coefficient is an entire polynomial and belongs to X_(A,p). Nevertheless the series has zero radius of convergence in that Banach space, for every fixed finite p and A. In particular there is no analytic Banach-valued boundary-composition germ with these Taylor coefficients. The conclusion also follows from the actual pole at `t=-R/epsilon`, but (6.4) pinpoints the exact failure of a uniform type estimate despite arbitrarily many finite jets.

For a path tending to the base field one may multiply the outgoing monopole by lambda=epsilon. This only shifts the coefficient index and leaves the zero-radius conclusion unchanged. These are genuine Helmholtz outgoing trial fields, not the harmonic function 1/r with the wrong wavenumber.

## 7. Research and dependency boundary

The canonical conclusions (a),(b) use the complete supplied first-order construction, its actual bounded infinite inverse and coefficient formulas, and the elementary beta/Hankel estimates already proved there. Section 2 supplies the previously unstated fact K_R!=0. The geometric curve, polynomial radius zeros, genuine Laurent pole, one-variable extension contradiction, exponential-radius growth and Banach coefficient estimate are derived completely here. No general shell eigenfunction is presumed to extend to a globally entire illumination.

The result diagnoses two concrete proposed function-space bridges. Additive global entire angular graph coordinates fail because a legitimate outgoing direction produces complex poles; nonvanishing exponential coordinates avoid those zeros but leave every fixed finite-order/type angular class. An all-growth holomorphic formulation with a suitable nonlinear right inverse is not disproved. This countertest does not construct or exclude an exact equal-data obstacle pair, does not continue the auxiliary family to epsilon=1, and does not resolve the original single-plane Goal.

```


# Complete accompanying file: LINEAR_SCALE_DIAGNOSTIC.md

```text
# What the linear radial interpolation does and does not lose

Separate exact diagnostic; it is not a nonlinear convergence theorem. Use the same a<b and the whole radial j/y interpolation of the complete curved-incident proof. Degree-one compatibility is assumed already enforced. The following distinguishes finite analytic collars, global entire angular data, and fixed factorial types.

Write D_l=(2l-1)!!, E_l=(2l+1)!!, and let F_a,lm,F_b,lm be the prescribed boundary coefficients. For l!=1 the uniquely determined regular/singular coefficients of a shell solution are

    alpha=(F_a y_l(b)-F_b y_l(a))/Delta_l,
    beta=(j_l(a)F_b-j_l(b)F_a)/Delta_l,
    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).

The complete fixed-radius normalized Bessel limits give

    Delta_l=(b/a)^l/[a(2l+1)](1+O(1/l)),
    j_l(R)=R^l/E_l(1+O(1/l)),
    y_l(R)=-D_l R^(-l-1)(1+O(1/l)).

Substituting these bounds into the exact formulas yields, for all sufficiently large l,

    |alpha_lm|/E_l
      <=C[b^(-l)|F_b,lm|+(a/b^2)^l|F_a,lm|],
    |beta_lm|D_l
      <=C[a^l|F_a,lm|+(a^2/b)^l|F_b,lm|].                 (1)

The factors independent of l are included in C. The nonresonant finite degrees and the explicitly compatible l=1 choice only add finite-dimensional bounded terms.

Define p_T(F)=sup_lm T^l|F_lm| for T>0. The right side of (1) shows continuity between the corresponding all-radius Fréchet sequence spaces, with explicit geometric rescalings:

    p_T(alpha/E)<=C[p_(T/b)(F_b)+p_(Ta/b^2)(F_a)],
    p_T(beta D)<=C[p_(Ta)(F_a)+p_(Ta^2/b)(F_b)],           (2)

apart from the stated finite-dimensional terms, whose constants may depend on T. This is a concrete linear radius loss, not an unexplained factorial loss after proper normalization.

If the boundary coefficients decrease faster than every geometric sequence, then so do alpha/E and beta D. The regular solid-harmonic formula has the denominator E_l, so these estimates already give a globally entire incident field with coefficients alpha+i beta. To check the extra beta/E term, note `|beta|/E_l=|beta|D_l/(D_lE_l)` and D_lE_l>=1.

The outgoing series similarly converges on every compact set of the radial product C* times the complex angular quadric. To justify the complex-radius bound explicitly, the exact finite formula is

    h_l(rho)=(-i)^(l+1)exp(i rho)/rho
                  sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2rho)^m].        (2a)

It follows from the initial h_0,h_1 and the three-term radial recurrence, by direct substitution of the finite coefficients. Relative to the absolute m=l term `D_l|rho|^(-l-1)`, the term m=l-p is

    (2|rho|)^p/p! product_(j=0)^(p-1)(l-j)/(2l-j)
       <=|rho|^p/p!.

Thus on r_0<=|rho|<=M, (2a) is at most `exp(2M)D_l r_0^(-l-1)`. This is precisely D_l times a geometric factor, as required by the second estimate in (2). The complex angular addition-formula bound from the main proof and its multiplicity contribute only a geometric factor and a polynomial in l, absorbed into a larger T. Local Cauchy estimates then give all derivatives on compact sets. No real-radius estimate has been silently reused at complex rho.

Thus A1 data are sufficient for *geometrically bounded unnormalized regular coefficients*, but A1 is not necessary for the weaker conclusion of a global entire incident field. Properly normalized supergeometric boundary coefficients suffice. This distinction does not supply a nonlinear inverse: the main proof shows that an additive-radius nonlinear trace does not even preserve the all-growth entire angular target, and exponential-radius coordinates require new all-growth estimates.

There is also an exact failure for a merely analytic shell trace. Fix any eta in (0,1) and prescribe

    F_a=0,
    F_b(t)=(1-2eta t+eta^2)^(-1/2)-eta t
          =sum_(l>=0,l!=1) eta^l P_l(t).                 (3)

The positive real branch in (3) is real analytic on a neighborhood of [-1,1], since its first branch point is `(eta+eta^(-1))/2>1`. Both boundary data are real analytic and have zero degree-one coefficients, hence satisfy every shell resonance compatibility. They admit the exact smooth shell solution from radial interpolation.

For l>=2 in the unnormalized P_l basis, F_b,l=eta^l and F_a,l=0. The asymptotic formulas above give

    alpha_l/E_l=(eta/b)^l(1+O(1/l)),

with alpha_l positive for all sufficiently large l; beta_l is real as well. If this shell solution had a decomposition into an incident field entire on R^3 and an outgoing field on r>=a, uniqueness of the outgoing radial h_l mode and the regular j_l mode would force the incident coefficient to be alpha_l+i beta_l. That high-degree coefficient is unaffected by the free resonant l=1 mode.

Choose a fixed real radius r>b/eta. The elementary j_l lower bound gives `j_l(r)>=r^l/(2E_l)` for all sufficiently large l. Hence the magnitude of the incident degree-l coefficient on that sphere is at least

    |alpha_l+i beta_l|j_l(r)
      >=alpha_l j_l(r)>=c(eta r/b)^l.                    (4)

Passing to orthonormal Y_l0 changes this by only a polynomial factor. The coefficients in (4) do not even tend to zero. This contradicts the L2 coefficient decay of a continuous, and in particular of an entire, incident field on that fixed sphere. Therefore these fully analytic and shell-compatible traces have no globally entire-incident plus outgoing realization.

This explicit example is about interpolation of prescribed shell traces, not sound-soft zero boundaries of an actual original pair. It rules out the specific shortcut from a generic analytic shell extension to global entire illumination. It is consistent with (1)--(2): its boundary coefficients are only geometric, not supergeometric. No nonlinear convergence or nonexistence of an exact solution manifold follows from this diagnostic.

```


# Complete accompanying file: proof.md

```text
# Entire quadratic incident correction and actual second-order agreement

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded exact construction. No frozen linear-path theorem is changed;
no verifier verdict is a premise. The original fixed-plane Goal is unchanged.

## 1. Exact statement

Let k=1, d=e_z, and let a<b be the first two positive zeros of j_1.
Put Psi(theta)=theta_x+i theta_y, U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z)
and kappa_R=j_1'(R). The origin value of U_0 is its entire extension.
Use the complete canonical first-order field W_p=p+V_p and its real
analytic real velocities f_a,f_b, so that V_p is outgoing and smooth
on r>=a and

    W_p(Rtheta)=-kappa_R Psi f_R, R=a,b.                  (1.1)

There exist a globally entire Helmholtz function v_2 and real analytic
real functions g_a,g_b such that the actual radial obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R+epsilon^2 g_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2       (1.3)

have full complex scattered far-field difference O(epsilon^3) in every
fixed C^m(S^2) norm. The regular coefficients defining v_2 grow at most
geometrically, and its series extends holomorphically to all of C^3.
The common outgoing second-order remainder is smooth on r>=a. No
finite-measure Herglotz representation or bounded real-space incident
field is asserted for v_2.

The same graphs give O(epsilon^3) agreement for the endpoint-preserving
polynomial incident path

    v_epsilon^end=(1-epsilon)U_0+epsilon p
                                   +epsilon^2(1-epsilon)v_2. (1.4)

This incident field is exactly p at epsilon=1, but admissibility and
far-field agreement of the graphs are proved only for small epsilon.
There is no assertion of data equality at nonzero epsilon or graph
control at epsilon=1. The plane coefficient is epsilon in both paths.

Small epsilon makes (1.2) positive, smooth, strictly nested radial
graphs, hence bounded one-sided smooth obstacles with connected
individual exteriors. The result is a curved-illumination test at an
auxiliary Herglotz base, not an original coefficient-one plane pair.

## 2. Actual complete quadratic load has factorial angular decay

Define Q_R=f_R partial_r W_p(R). The canonical W_p has azimuthal modes
0,2 and f_R has modes -1,1, so Q_R has only -1,1,3. With t=theta_z,
s=sqrt(1-t^2) and the complete first-order amplitudes

    K_R=sum Y_l h_l(R)P_l''/h_l(a),
    A_R=partial_r[p+sum X_l h_l(r)P_l/h_l(a)] at R,
    L_R=sum Y_l h_l'(R)P_l''/h_l(a),

direct multiplication gives the exact three components

    Q_R^(-1)=-exp(-i phi)s K_R# A_R/kappa_R,
    Q_R^(1)=-exp(i phi)s[K_R A_R+(1-t^2)K_R# L_R]/kappa_R,
    Q_R^(3)=-exp(3i phi)s^3 K_R L_R/kappa_R.             (2.1)

Here F#(t)=conjugate(F(conjugate(t))). These are whole-sphere smooth
expressions: the factors exp(-i phi)s, exp(i phi)s and exp(3i phi)s^3
are bar(Psi), Psi and Psi^3.

The full first-order construction, rather than merely smoothness,
gives constants C,A with

    |X_l|+|Y_l|<=C A^l/l!.                               (2.2)

Indeed its exact row bound is |S_l|<=|q_l|+
30l H_(l-2)^*||S||_infinity, where
|q_l|<=C16^l/(2l-3)!! and
H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!]. Both terms satisfy an A1 bound
after changing the geometric constant. The fixed finite certificate
and the analytic infinite-tail inverse prove the bounded S used here.
Passing to Y_l=S_l-S_(l+2), applying the triangular B tail, and adding
the incident coefficients to form X all preserve A1. No finite
truncation is used to infer (2.2).

For each fixed R, the multipliers h_l(R)/h_l(a), h_l'(R)/h_l(a)
grow at most geometrically times a polynomial in l, by the complete
Hankel bounds and h_l'=h_(l-1)-(l+1)h_l/R. The finite Legendre formula
bounds its polynomial coefficients and fixed derivatives by C^l
times a polynomial in l. Thus K_R,A_R,L_R and every product in (2.1)
are entire functions of t of finite exponential type C exp(A|t|).

In an orthonormal spherical-harmonic basis their full coefficients
therefore satisfy

    |Q_(R,lm)|<=C B^l/l!, Q_(R,lm)=0 unless m=-1,1,3.    (2.3)

For a direct proof, each component is exp(im phi)s^|m|F_m(t), with
F_m entire of finite exponential type. Cauchy's estimate gives
Taylor coefficients bounded by C A^n/n!. Its Taylor polynomial
through degree l-|m|-1, multiplied by exp(im phi)s^|m|, is a
combination of spherical harmonics of degrees below l. Orthogonality
against degree l leaves only the uniform Taylor remainder, bounded
by C B^l/l! after the fixed shifts are absorbed. The L2 norm of the
test harmonic is one. This proves (2.3) at every sufficiently large
degree; finitely many exceptions enlarge C. Mere smoothness or
supergeometric decay would not supply the particular A1 estimate
needed below.

## 3. Explicit real correction for every l=1 resonance equation

Set tau=y_1(b)/y_1(a), which is real and nonzero. Because (2.1) has
no azimuthal order zero,

    P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi).        (3.1)

Both basis functions have squared norm N=8pi/3, and

    delta_+=N^-1 int bar(Psi)(Q_b-tau Q_a)dOmega,
    delta_-=N^-1 int Psi(Q_b-tau Q_a)dOmega.             (3.2)

The coefficient delta_+ is real. Indeed
div Im(bar(W_p)grad W_p)=0 in a<r<b and (1.1) imply

    b^2 kappa_b Im int bar(Psi)Q_b dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a dOmega.           (3.3)

At a j_1 zero, the Wronskian j_1 y_1'-j_1' y_1=1/R^2 gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (3.4)

This proves Im delta_+=0. No condition is imposed on delta_-.

Choose the real polynomial functions

    h_b=0,
    h_a=delta_+/(tau kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau kappa_a). (3.5)

The exact degree-one projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi), P_1(Psi^3)=0.     (3.6)

For the first, the only possible degree-one order is m=-1, and its
coefficient is int|Psi|^4/int|Psi|^2
=(32pi/15)/(8pi/3)=4/5. The second has order three. Consequently

    P_1(tau kappa_a Psi h_a)=P_1(Q_b-tau Q_a).

Define desired Dirichlet traces

    F_R=-Q_R-kappa_R Psi h_R.                           (3.7)

Then

    P_1(F_b)=tau P_1(F_a).                              (3.8)

This is every complex degree-one compatibility equation: m=0 is
identically zero, m=-1 is corrected by the two real quadratic
parameters, and the remaining imaginary m=1 condition is supplied by
the actual flux (3.3). The real constant in h_a corrects its real
part. No division by Psi occurs at a pole. The added finite polynomial
preserves (2.3) and its finite azimuthal support.

## 4. Exact radial solution and the entire/outgoing split

Choose orthonormal Y_lm, with the l=1 phases proportional to Psi,
bar(Psi) and theta_z. For l!=1 put

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    B_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.        (4.1)

All these determinants are nonzero. For l=0 their nonvanishing follows
from sin(b-a)!=0, since b-a is in (pi,3pi/2). For l>=2,

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0.              (4.2)

The complete all-degree proof is the positive-Hankel argument in the
homogeneous-kernel source: the continuous outgoing phase derivative is
1/[r^2|h_l(r)|^2]; the positive Hankel-square polynomial increases
strictly from l=1 to every l>=2, whereas the l=1 phase increment
between a and b is pi. Every l>=2 increment is therefore in (0,pi).
Thus (4.2) excludes all extra shell resonances.

At l=1 choose

    A_1m=0, B_1m=F_(a,1m)/y_1(a).                     (4.3)

Equation (3.8) gives both boundary values. The unused regular
degree-one coefficient is set to zero for definiteness.

The quantitative tail is essential. Write D_l=(2l-1)!! and
E_l=(2l+1)!!. For each fixed R>0 the complete normalized Bessel
series give, in a sufficiently large tail,

    j_l(R)=R^l J_l(R)/E_l, y_l(R)=-D_l R^(-l-1)U_l(R),
    1/2<=J_l(R),U_l(R)<=2.                              (4.4)

For J the complete power series with denominator (l+3/2)_s tends
to one directly. For U the complete localized integral and its
entire factorial remainder, proved in the supplied Bessel-symbol
source, give U_l(R)->1. Only these fixed-radius eventual positive
bounds are needed; no complex-degree continuation is assumed.

The ratio j_l(a)|y_l(b)|/[j_l(b)|y_l(a)|] is at most
16xi^(2l+1), xi=a/b. It is below 1/2 in a sufficiently large tail.
Together with (4.4), this yields

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (4.5)

By (2.3), (3.7) and (4.1),

    |A_lm|<=C(l+1)xi^l D_l
             [|F_(a,lm)|b^(-l-1)+|F_(b,lm)|a^(-l-1)],
    |B_lm|<=C(l+1)xi^l
             [a^l|F_(b,lm)|+b^l|F_(a,lm)|]/E_l.

Since D_l/l!<=2^l and E_l>=(l+1)!, fixed constants C,H give

    |A_lm|<=C H^l, |B_lm|<=C H^l/(l!)^2               (4.6)

for all l,m, with finite exceptions absorbed in C. This computation
shows exactly why the regular coefficients are geometric, not merely
coefficients of a field with a finite convergence radius.

Define

    v_2=sum_(l,m)(A_lm+i B_lm)j_l(r)Y_lm(theta),
    Z^s=sum_(l,m)(-i B_lm)h_l(r)Y_lm(theta), r>=a,
    Z=v_2+Z^s.                                         (4.7)

The sign is fixed by y_l=(h_l-j_l)/i: Z equals
sum(A_lm j_l+B_lm y_l)Y_lm. Its two boundary values are exactly F_a,F_b
once convergence is established.

Here is a global entire proof for the regular sum. Let
H_lm(x)=r^lY_lm(theta) be the homogeneous harmonic polynomial. Then

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (4.8)

For the finite azimuthal orders -1,1,3, the finite Legendre formula
and its polynomial normalization factors bound |H_lm(x)| on a
complex ball of radius M by C^l(1+l)^q M^l. The remaining series
there is bounded by E_l^-1 exp(C_M/[2(2l+3)]). Equations (4.6),(4.8)
give normal convergence of v_2 on every compact subset of C^3,
with every complex derivative. Each term is entire and solves
(Delta+1)u=0, so the sum does also. We assert this entire class;
geometric regular coefficients alone would not establish a finite
Herglotz measure or bounded real-space illumination.

For the outgoing sum, the exact bound

    |h_l(r)|<=D_l r^(-l-1)exp(r^2/(l+1))               (4.9)

on each real compact radial interval [a,M], its derivative recurrence,
and (4.6) prove convergence with every spatial derivative up to a.
Its inner trace has A1 spherical coefficients. The unique outgoing
spherical Dirichlet solution with this smooth trace has precisely
the coefficients -i B_lm h_l(r), so it equals this sum on compact
radial intervals. This proves outgoing radiation and a smooth full
far field without an invalid interchange with a nonuniform
large-radius asymptotic. Thus

    Z(Rtheta)+Q_R+kappa_R Psi h_R=0, R=a,b,             (4.10)

holds on the entire boundaries, with one common globally entire
incident v_2 and one common outgoing remainder on r>=a.

## 5. Actual moving obstacles and the O(epsilon^3) far-field error

Set

    g_R=h_R+f_R+f_R^2/R.                                (5.1)

These are real analytic real functions. The zero-order total field
for either ball is U_0 with zero scattered part. For incidence (1.3),
the first Eulerian coefficient is

    W=W_p-U_0=p-U_0+V_p,                                (5.2)

because it has the correct incident coefficient and the trace
-kappa_R Psi f_R. Outgoing Dirichlet uniqueness identifies it with
each obstacle's genuine shape derivative.

In the convention of coefficients of epsilon and epsilon^2, the
second whole-boundary Taylor equation is

    Z_R+f_R partial_r W(Rtheta)
                    +kappa_R Psi(g_R-f_R^2/R)=0.         (5.3)

This follows from partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Substituting
partial_r W=partial_r W_p-kappa_R Psi and (5.1) makes (5.3)
exactly (4.10). The constructed Z has incident coefficient v_2.
The difference between it and the genuine second Eulerian
coefficient is therefore outgoing with zero whole boundary trace.
Exterior Dirichlet uniqueness identifies them for each base obstacle.

To specify the actual remainder, use a fixed outer sphere S>b+1
and the map

    (r,theta) -> [r+chi(r)(epsilon f_R+epsilon^2 g_R)]theta,

equal to the identity near S. For small epsilon it is a smooth
diffeomorphism of the fixed annulus. Use the exact outgoing DtN T
at S. Its multipliers h_l'(S)/h_l(S) are O(l+1), with nonpositive
real form and strictly positive imaginary form, by the positive
Hankel polynomial and Wronskian. Adding a positive mass term to
the fixed-annulus Helmholtz form makes its real part coercive;
the removed mass term is compact. A zero kernel is proved by the
imaginary part, outer Cauchy uniqueness and continuation. Thus the
base form is invertible.

The pulled-back volume coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic. The right side is
<partial_r v_epsilon-Tv_epsilon,trace test> on the fixed sphere.
A Neumann series around the inverse at zero gives smooth parameter
dependence in H1. Smooth Dirichlet elliptic regularity on the inner
collar and interior regularity across S upgrade the Taylor remainder
to O(epsilon^3) in each fixed spatial norm after the first three
coefficients are subtracted. The complete physical two-jet proof
gives this fixed-domain argument for smooth graph paths; its proof
uses an arbitrary entire incident field on S, so replacing its
linear right side by the quadratic (1.3) changes no invertibility
or regularity step. In particular no Herglotz norm of v_2 is required.

On S the outgoing trace-to-far-field map is exactly

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                 -(Tphi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for each m because all observation
derivatives of the kernels are smooth. The genuine scattered
far fields therefore have O(epsilon^3) Taylor remainders in each
C^m norm. Their zero-order coefficients vanish; their first
coefficients are both V_p^infinity; their second coefficients are
both (Z^s)^infinity. Subtraction proves the assertion for (1.3).

The endpoint-preserving path (1.4) adds only the third incident
coefficient -v_2. The same actual fixed-domain argument is smooth
in epsilon and its coefficients through degree two are identical.
Thus its actual far-field difference is also O(epsilon^3).
All these assertions concern small epsilon only.

## 6. Exact resolution and scope

The test shows that the linear-path second-order obstruction can
be removed by a globally entire quadratic incident coefficient.
The finite resonance is corrected by the real polynomial (3.5);
the whole forcing, not a finite angular subset, is solved by
(4.1)--(4.8). The all-order regular coefficient bound is what
distinguishes this construction from an unproved shell extension.

For the frozen linear incident path the second coefficient had to
be purely outgoing. Here the regular part in (4.7) is supplied as
the changed incident coefficient. This is exactly the changed
hypothesis, so there is no conflict with the all-first-order
linear-path nonexistence theorem. No old assumptions or files
are changed.

The construction gives actual second-order agreement, not exact
data equality at nonzero epsilon, a higher-order convergent scheme,
control up to epsilon=1, or a fixed coefficient-one plane pair.
No native, Git/GitHub, Goal, B, installation, paid operation or
recursive worker was used by this author.



# Complete accompanying file: COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md

```text
# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.

```


# Complete accompanying file: certify_complex_dipole.py

```python
"""Rigorous finite-block certificate used with the written analytic tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"complex_dipole_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq(j*(j-1),2*(2*j+1)) for j in range(132)]
blocks=[]
for start,last in ((2,128),(3,129)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))

```


# Complete accompanying file: complex_dipole_certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: CERTIFICATE_REPLAY.certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md

```text
# The homogeneous kernel and robustness of the m=1 second-order defect

Independent exact companion, 2026-09-09. No native verifier was called.
This concerns only the auxiliary complex dipole base, not an original
coefficient-one plane counterexample.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE` for the transfer-sign theorem.
- `CONDITIONAL_ON_EXPLICIT_M0_M2_COMMUTATOR_INJECTIVITY` for the complete
  kernel classification and robustness for all first-order solutions.

The stated injectivity premise is exactly the homogeneous infinite
operator treated in Sections 3–7 of the full first-order author proof,
not a conclusion inferred from a finite truncation or an earlier PASS.
The argument below does not reproduce that finite Arb certificate.
It makes the premise precise, derives the full-kernel conclusion from
it, and proves that its only freedom cannot alter the nonresonant
m=1 second-order forcing.

## 1. Exact all-degree signs of the outgoing transfer factors

Let a,b be the first two positive roots of j_1; k=1. Put

    tau_l=h_l(b)/h_l(a),  h_l=j_l+i y_l.

Then

    Im tau_0<0,  Im tau_1=0,  Im tau_l>0 for every l>=2.     (1.1)

**Proof.** Since h_l has no positive real zero, choose a continuous
argument alpha_l(r) on [a,b]. The Wronskian gives

    alpha_l'(r)=Im(h_l'(r)/h_l(r))
               =1/[r^2|h_l(r)|^2]>0.                       (1.2)

Use the exact positive polynomial

    |h_l(r)|^2=sum_{m=0}^l c_lm r^(-2m-2),
    c_lm=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].                 (1.3)

For each fixed m>=1 its coefficient strictly increases with l>=m:

    c_(l+1),m/c_lm=(l+1+m)/(l+1-m)>1.

The m=0 coefficient is one, and the additional coefficients are
positive. In particular |h_l(r)|^2>|h_1(r)|^2 for every l>=2 and r>0.

From h_1(r)=-exp(ir)(1+i/r)/r, a continuous argument is
alpha_1=r+pi+atan(1/r). At a and b, tan R=R and the two roots lie in
successive positive tangent branches, so

    b-a=pi+atan b-atan a,
    alpha_1(b)-alpha_1(a)=pi.                              (1.4)

Equations (1.2)–(1.4) imply

    0<alpha_l(b)-alpha_l(a)<pi,  l>=2.

Thus their sine, and hence Im tau_l, is positive. For l=1 the sine
vanishes. Finally h_0=-i exp(ir)/r, so its argument increment is b-a,
which by (1.4) belongs to (pi,3pi/2). This sine is negative. QED.

The identity (1.3) and its elementary bounds are included in Section 9
of SECOND_ORDER_RANGE_AUDIT.md. This proof establishes the strict
signs for all angular degrees without numerical sampling.

## 2. The precise m=0/2 injectivity premise

Write Psi=theta_x+i theta_y, t=theta_z, and Q_l(t)=(1-t^2)P_l''(t).
Define B on rapidly decreasing coefficient sequences by

    (BY)_j=-j(j-1)Y_j
           +2(2j+1)sum_{l>j, l=j mod 2}Y_l,
    Y_0=Y_1=0.

The premise is:

    [B diag(tau)-diag(bar(tau))B]Y=0
      and Y rapidly decreasing  ==>  Y=0.                 (2.1)

In the first-order proof this follows from bounded invertibility on
ell-infinity of the explicit tridiagonal tail operator. More precisely,
put S_j=sum_{l>=j,l=j mod 2}Y_l, delta_j=tau_j-bar(tau_j),
d_j=j(j-1)/[2(2j+1)] and e_j=tau_j-bar(tau_(j-2)). Subtracting rows
turns (2.1) into HS=0 with

    (HS)_j=[1+d_j delta_j/e_j+d_(j-2)delta_(j-2)/e_j]S_j
      -[d_(j-2)delta_(j-2)/e_j]S_(j-2)
      -[(1+d_j)delta_j/e_j]S_(j+2),  j>=2.                  (2.2)

Missing S_0,S_1 terms have zero coefficients. The full author proof
shows all e_j nonzero and H invertible on ell-infinity by a finite
Arb inverse together with a quantitative infinite-tail estimate.
For the present theorem it is enough to assume precisely (2.1).

## 3. Complete homogeneous kernel under that premise

**Theorem 3.1.** Assume (2.1). Let W be a smooth outgoing Helmholtz
solution on r>=a such that

    W(R theta)=Psi(theta) h_R(theta),  R=a,b,
    h_a,h_b real and smooth on S^2.                        (3.1)

Then

    W(x)=t_0 i h_1(r)Psi(theta) for some real t_0.          (3.2)

In particular the homogeneous first-order kernel is one-dimensional
over R. All boundary and outgoing hypotheses in this statement are
part of the theorem; it does not classify arbitrary shell solutions.

**Proof.** An azimuthal mode m of W corresponds to mode m-1 of h_R.
Because h_R is real, its modes occur in conjugate pairs. Hence the
W phase condition decomposes into independent pairs

    m <--> 2-m,

with the singleton m=1. Smooth azimuthal projections are obtained by
integration of the rotation action and preserve both Helmholtz and
outgoing radiation. Keeping the real h_R modes -1,1 gives the paired
W sectors 0,2 and preserves (3.1), including smooth pole behavior.

Write that pair as

    W_02=sum X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi)sum Y_l h_l(r)/h_l(a) Q_l(t).

Smoothness implies rapid decrease of X,Y; the nonunit harmonic norms
are polynomial in l, which does not change this property. At r=a,
the phase condition says W_0=bar(W_2) as polar amplitudes, giving
X=bar(BY). At r=b it says diag(tau)X=bar(B diag(tau)Y). Taking the
conjugate of the latter and eliminating X gives exactly (2.1).
Therefore Y=0 and X=0.

Subtract this zero pair and call the remaining outgoing field W_*.
It still satisfies (3.1), and has no m=0 or m=2 modes. Pointwise,

    bar(W_*(a,theta)) W_*(b,theta)
        =|Psi(theta)|^2 h_*,a(theta)h_*,b(theta) in R.

Using an orthonormal spherical harmonic basis and writing c_lm for
the inner coefficients, orthogonality gives

    0=Im integral bar(W_*(a))W_*(b) dOmega
      =sum_(l,m) Im(tau_l)|c_lm|^2.                        (3.3)

The sum converges absolutely, since the boundary data are smooth
and tau_l are bounded. There is no l=0 contribution: its only
azimuthal mode would be m=0, already removed. By (1.1), every l>=2
coefficient in (3.3) vanishes. Only l=1 remains.

Of the l=1 possibilities, m=0 is absent. The m=-1 phase partner
would be m=3, which cannot occur at degree one, so (3.1) also forces
m=-1 to vanish. Thus W_*(a)=c Psi with c real, and outgoing separation
gives W=c h_1(r)Psi/h_1(a). Since h_1(a)=i y_1(a) and y_1(a) is
nonzero real, this is exactly (3.2). Conversely i h_1(R)=-y_1(R)
at either root, so every field (3.2) satisfies (3.1). QED.

## 4. The nonresonant m=1 quadratic defect is invariant

Take the additive particular plane direction W_p=exp(iz)+V in
azimuthal sectors 0,2, with real f_p,R in sectors -1,1 and

    W_p(R)=-kappa_R Psi f_p,R.

By Theorem 3.1, every other smooth outgoing correction for the same
incident direction differs by

    W_t=W_p+t i h_1(r)Psi,  t in R.

Its velocity is

    f_t,R=f_p,R+t f_0,R,
    f_0,R=y_1(R)/kappa_R,                                 (4.1)

because i h_1(R)=-y_1(R). For Q_t,R=f_t,R partial_r W_t(R),

    Q_t,R-Q_p,R
      =t[f_p,R i h_1'(R)Psi+f_0,R partial_r W_p(R)]
         +t^2 f_0,R i h_1'(R)Psi.                         (4.2)

The bracket has only azimuthal sectors 0,2: its first term is a
product of modes -1,1 with mode 1, and its second is a real constant
times the 0,2 derivative. Hence it makes no m=1 contribution. The
last term is a constant multiple of Psi and therefore lies entirely
in (l,m)=(1,1). It follows exactly that

    q_t,R,l=q_p,R,l for every l>=2.                        (4.3)

Here q means the imaginary coefficient in the positive basis
exp(i phi)s P_l', as in the range audit. Consequently the entire
nonresonant transfer defect N(t) of that audit, and the rapid-decay
condition for C_l, are independent of the homogeneous freedom.

For completeness the l=1 imaginary increment is t^2 y_1(R), since
Im(i h_1'(R))=j_1'(R)=kappa_R. It satisfies the resonance relation
automatically because tau_1=y_1(b)/y_1(a).

For the interpolating incidence derivative W_p-U_0, the same claim
holds. Its extra derivative -kappa_R Psi, multiplied by real f,
does not contribute to any imaginary m=1 coefficient of degree
l>=2. No incident-path convention is being silently changed.

Thus any rigorous nonresonant m=1 second-order obstruction for the
explicit particular plane direction would apply to every smooth
first-order solution of that direction, under (2.1). The obstruction
itself is not established by this kernel theorem.

## 5. Proof boundary

This companion uses the complete first-order author statement/proof
as an explicit conditional source for (2.1), at SHA-256
`7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
It does not claim a separate fresh verification of that certificate.
The transfer sign proof and reduction of all other azimuthal sectors
are independent exact calculations.

The auxiliary base is a complex Herglotz field. There is no continuation
to the target coefficient-one plane, no exact original same-data pair,
and no claim that first-order kernel classification is an implicit
function theorem. The actual higher-order noncancellation problem
remains exactly as specified in Section 11 of the range audit.

```


# Complete accompanying file: SECOND_ORDER_RANGE_AUDIT.md

```text
# Second-order compatibility and outgoing range at the complex dipole base

Independent bounded mathematical audit, 2026-09-09. Author: finite_span_attack.
No native verifier was called for this report. All claims below are scoped
to the auxiliary two-sphere continuation problem. The original inverse
obstacle problem with coefficient-one plane incidence remains unresolved.

Dependency tags:

- `UNCONDITIONAL_FROM_AUXILIARY_SPHERICAL_BASE`: Sections 1–6, 9 and 10.
- `CONDITIONAL_ON_EXPLICIT_FIRST_ORDER_FIELD`: Sections 7–8 and the
  application of Section 6 to that field. The field is specified below;
  no earlier native verdict is used as a mathematical premise.
- `UNRESOLVED_ACTUAL_FORCING_NONCANCELLATION`: Section 11.

The conclusions are: the Taylor and angular identities are correct; for
the first two positive j_1 roots there are no other shell resonances;
the single remaining real Green compatibility is automatic. Nevertheless,
the m=1 outgoing phase problem has a separate, exact infinite range
condition. A real-analytic forcing can satisfy every shell compatibility
and fail that condition. For the actual plane-generated forcing, the
precise range defect and a useful entire-function growth test are derived,
but failure of its range condition is not proved here.

## 1. Base, conventions and second-order Taylor equation

Set k=1, d=e_z, r=|x|, t=theta_z, and

    s=sqrt(1-t^2),  Psi=theta_x+i theta_y=s exp(i phi),
    U_0(x)=j_1(r) Psi(theta).

Let a<b be the first two positive zeros of j_1; equivalently they are the
zeros of sin r-r cos r in (pi,3pi/2) and (2pi,5pi/2). They are simple.
Write kappa_R=j_1'(R), R=a,b. All spherical area integrals below use
dOmega, rather than the area measure R^2 dOmega on the physical sphere.
The outgoing spherical Hankel convention is h_l=j_l+i y_l.

Assume a twice differentiable candidate expansion, in a topology strong
enough to differentiate the boundary equation twice,

    U_epsilon=U_0+epsilon W+epsilon^2 Z+o(epsilon^2),
    r_R(epsilon,theta)=R+epsilon f_R(theta)+epsilon^2 g_R(theta)
                        +o(epsilon^2),

where f_R,g_R are real smooth. For a linear incident path, Z is purely
outgoing. Since j_1''(R)=-2 kappa_R/R, Taylor expansion at fixed theta gives

    W_R+kappa_R Psi f_R=0,                                  (1.1)
    Z_R+f_R partial_r W_R+kappa_R Psi(g_R-f_R^2/R)=0.          (1.2)

Define

    Q_R=f_R partial_r W_R,  h_R=g_R-f_R^2/R.

Thus the second-order problem is

    Z_R+Q_R+kappa_R Psi h_R=0,  h_R real.                    (1.3)

There is no angular Taylor derivative for a fixed-angle radial graph.
The factor 1/2 in the second radial Taylor term is precisely what gives
-kappa_R Psi f_R^2/R. This term belongs in the reconstructed g_R even
though it is absorbed into h_R when solving the phase equation.

For the additive incident path U_0+epsilon exp(iz), W=W_p=exp(iz)+V.
For the interpolating path (1-epsilon)U_0+epsilon exp(iz), W=W_p-U_0.
They have the same traces (1.1), and their Q_R differ by
-kappa_R Psi f_R. This difference is a real multiple of Psi. Consequently
it changes the real second displacement but none of the phase or
imaginary-projection conditions used below.

If W_p has azimuthal sectors 0,2 and f_R has sectors -1,1, Q_R has sectors
-1,1,3. Reality of (Z_R+Q_R)/Psi requires the m=3 amplitude to be the
conjugate of the m=-1 amplitude, and the m=1 amplitude to be real.
Smooth extension of this quotient at the poles remains a separate
condition; all sufficiency statements below check it in the m=1 block.

## 2. The associated-Legendre identity holds at every degree

Use the Condon–Shortley convention

    P_n^1=-s P_n',  P_n^3=-s^3 P_n'''.

Then, for every n>=3,

    P_n^3=-(n-1)(n-2)P_n^1
           +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j^1.       (2.1)

Here is an all-degree proof. Differentiating the Legendre differential
equation gives

    (1-t^2)P_n'''=4tP_n''-(n-1)(n+2)P_n'.

The usual polynomial derivative recurrence yields

    tP_n'=nP_n+P_{n-1}',
    tP_n''=(n-1)P_n'+P_{n-1}'',
    P_{n-1}'=sum_{0<=j<=n-2, j=n mod 2}(2j+1)P_j.

Substitution gives

    (1-t^2)P_n'''=-(n-1)(n-2)P_n'
                     +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j'.

Multiplying by -s proves (2.1). The j=0 derivative vanishes. Thus (2.1)
is not inferred from any finite matrix experiment. The accompanying
exact rational polynomial check is only a transcription check.

This triangular identity alone proves neither invertibility nor range
surjectivity for the resulting m=-1/3 radial commutator.

## 3. Complete shell resonance classification for these two radii

**Proposition 3.1.** On the annulus A={a<r<b}, the complex Dirichlet
kernel of Delta+1 is exactly

    span_C { j_1(r) theta_x, j_1(r) theta_y,
             j_1(r) theta_z }.                              (3.1)

In particular it has complex dimension three. No angular degree other
than l=1 resonates between these two spheres.

**Proof.** Separating spherical harmonics and writing psi(r)=r u_l(r),
the radial equation is

    -psi''+l(l+1)r^(-2) psi=psi,  psi(a)=psi(b)=0.            (3.2)

Since a,b are consecutive simple zeros, phi(r)=-rj_1(r)>0 on (a,b).
It solves (3.2) for l=1. For compactly supported smooth psi,
integration by parts gives the ground-state identity

    integral_a^b (|psi'|^2+(2/r^2-1)|psi|^2) dr
        = integral_a^b phi^2 |(psi/phi)'|^2 dr >=0.          (3.3)

By density the nonnegative left-hand side extends to every H_0^1
function. For l>=2, adding the strictly positive term
[l(l+1)-2] integral |psi|^2/r^2 rules out a nonzero solution of (3.2).
For l=1, a second-order ODE with the left endpoint value zero has a
one-dimensional solution space once its derivative is chosen; hence
its radial kernel is exactly the span of rj_1.

For l=0, a nonzero solution would require b-a to be an integer multiple
of pi. The root intervals give pi/2<b-a<3pi/2, so that multiple could
only be pi. But b=a+pi would imply tan b=tan a=a, whereas tan b=b.
This is impossible. Separation of variables proves (3.1). The positive
roots used here are indeed the first two: sin r-r cos r is positive
before its first crossing in (pi,3pi/2), and tan r-r is strictly
increasing between its poles with exactly one positive zero in each
of the displayed intervals. Simplicity follows either from its
derivative r sin r or from uniqueness for the radial ODE. QED.

This proof uses consecutiveness. It does not assert the same resonance
classification for an arbitrary pair of positive j_1 roots.

## 4. All shell Green conditions reduce to one real scalar

For smooth complex boundary values s_a,s_b, the Dirichlet problem

    (Delta+1)Z=0 on A,  Z|r=a=s_a,  Z|r=b=s_b

is solvable if and only if

    b^2 kappa_b integral theta s_b dOmega
       -a^2 kappa_a integral theta s_a dOmega=0 in C^3.      (4.1)

Necessity is Green's identity against (3.1), with the inner normal
equal to -partial_r. For sufficiency, extend the boundary data smoothly
into the annulus and solve the resulting zero-Dirichlet inhomogeneous
equation. The self-adjoint Dirichlet Laplacian has compact resolvent;
its eigenfunction expansion solves on the orthogonal complement of
the kernel, and orthogonality is exactly (4.1). Elliptic regularity
then supplies a smooth solution. This is ordinary bounded-annulus
solvability; no outgoing extension is asserted in this paragraph.

Apply (4.1) to s_R=-Q_R-kappa_R Psi h_R. If Q_R has sectors -1,1,3,
the theta_z equation is zero. We may restrict real h_R to sectors
0,2,-2, which also contribute zero to the theta_z equation. Put

    C=b^2 kappa_b integral (theta_x,theta_y)Q_b dOmega
       -a^2 kappa_a integral (theta_x,theta_y)Q_a dOmega.

For an arbitrary real h,

    integral (theta_x,theta_y) Psi h dOmega
       =(A_xx+iA_xy, A_xy+iA_yy),
    A_uv=integral theta_u theta_v h dOmega in R.             (4.2)

The image of (4.2) is exactly the three-dimensional real subspace

    {(v_x,v_y) in C^2 : Im v_x-Re v_y=0}.                   (4.3)

To see surjectivity, let h range over the real span of theta_x^2,
theta_x theta_y, theta_y^2. Its moment map is the Gram matrix of
these three independent functions. That matrix is positive definite,
because a nonzero quadratic of this form cannot vanish identically
on the sphere. These functions have only sectors 0,2,-2. Since the
nonzero weights b^2 kappa_b^2 and a^2 kappa_a^2 do not change the
image, h at just one boundary can remove every component of C in
(4.3). The sole remaining real compatibility is therefore

    Im integral bar(Psi)
       [b^2 kappa_b Q_b-a^2 kappa_a Q_a] dOmega=0.           (4.4)

Thus (4.4), not six independent real obstructions, is the complete
shell Fredholm obstruction after allowing the unknown real second
displacements in the prescribed sectors.

For Q_R=f_R partial_r W_R and (1.1), (4.4) is automatic. Indeed
J=Im(bar(W) grad W) has div J=0 because W solves a real-coefficient
Helmholtz equation throughout A. Its integrated radial flux gives

    b^2 Im integral bar(W_b) partial_r W_b dOmega
       =a^2 Im integral bar(W_a) partial_r W_a dOmega.

Substitute W_R=-kappa_R Psi f_R with f_R real. The result is precisely
(4.4). This proves that there is no further *shell resonance*
obstruction in this setting. It does not prove the outgoing phase
problem solvable.

## 5. The exact m=1 outgoing phase equations

Use the positive convention

    T_l(t)=s P_l'(t)=-P_l^1(t),
    N_l=integral |exp(i phi)T_l|^2 dOmega
       =4pi l(l+1)/(2l+1),  l>=1.                          (5.1)

In particular exp(i phi)T_1=Psi. Write the m=1 part of Q_R as

    Q_R^(1)=exp(i phi) sum_{l>=1} qtilde_R,l T_l(t),
    q_R,l=Im qtilde_R,l in R.

A smooth outgoing m=1 field exterior to the inner sphere has the form

    Z^(1)=exp(i phi) sum_{l>=1} c_l [h_l(r)/h_l(a)]T_l(t).

Set tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l. The two phase equations in
this sector are

    Im c_l=-q_a,l,
    Im(tau_l c_l)=-q_b,l.                                  (5.2)

There are no zero denominators sigma_l for l>=2. In fact sigma_l=0
is equivalent to the real two-by-two determinant of j_l,y_l at a,b
being zero, hence to a nonzero real radial solution vanishing at both
endpoints. Proposition 3.1 excludes it. At l=1, tau_1 is real, and

    q_b,1=tau_1 q_a,1                                     (5.3)

is required; Re c_1 is free. The Wronskian j_1 y_1'-j_1' y_1=r^(-2)
at a root yields

    1/y_1(R)=-R^2 kappa_R,
    tau_1=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b).

Consequently (5.3) equals (4.4), with the common normalization N_1.
For l>=2, (5.2) determines exactly

    c_l=C_l-i q_a,l,
    C_l=[Re(tau_l) q_a,l-q_b,l]/sigma_l.                    (5.4)

No conjugate of an outgoing solution is being treated as outgoing.
Only the real and imaginary parts of its numerical boundary
coefficients have been separated.

## 6. A necessary and sufficient smooth range criterion for this block

Call a sequence rapidly decreasing if sup_l (1+l)^m|c_l|<infinity for
every integer m>=0. Suppose the m=1 data have the smooth divisibility

    Q_R^(1)=Psi F_R(t),  F_R in C^infinity([-1,1]).

Then the isolated m=1 part of (1.3) admits a smooth outgoing Z^(1)
on r>=a and real smooth axisymmetric h_a,h_b if and only if (5.3)
holds and the sequence C_l in (5.4), l>=2, is rapidly decreasing.

**Proof.** Smooth spherical harmonic coefficients are rapidly
decreasing. In this unnormalized convention the squared norm (5.1)
is only polynomial in l, so the same characterization applies.
Thus necessity follows from (5.4).

Conversely, q_a,l are rapidly decreasing by smoothness. Choose any
Re c_1 and the coefficients (5.4). The resulting inner sphere data
are smooth. Their unique outgoing spherical Poisson solution has the
displayed radial coefficients. The series and every spatial derivative
converge on r>=a locally: the ratios h_l(r)/h_l(a) and fixed radial
derivatives are bounded by a fixed polynomial in l uniformly on each
compact radial interval [a,L], as follows from the Hankel estimates
in Section 9 and h_l'=h_{l-1}-(l+1)h_l/r. Thus the solution is smooth
up to the inner sphere; alternatively this is the smooth exterior
Dirichlet solution for those data.

The phase equations make (Z_R^(1)+Q_R^(1))/Psi real away from the
poles. It extends smoothly across them: its Z contribution is
sum c_l [h_l(R)/h_l(a)]P_l'(t), which converges with every derivative
on [-1,1], since fixed derivatives of P_l grow only polynomially in
l there. Dividing by kappa_R gives the required real h_R. QED.

Therefore failure of this criterion excludes any full second-order
solution, even if additional azimuthal sectors are allowed: the m=1
projection of the real h term is controlled only by the real m=0
component of h. Passing finite truncations is insufficient.

## 7. Exact actual forcing and its weighted-current identity

Here we apply the preceding formulas to the explicitly constructed
plane direction, conditional on the stated smooth first-order field.
The author source uses

    V=sum_{l>=0} X_l h_l(r)/h_l(a) P_l(t)
       +exp(2i phi) sum_{l>=2} Y_l h_l(r)/h_l(a)
                                   (1-t^2)P_l''(t),
    W_p=exp(irt)+V,
    K_R(t)=sum_{l>=2} Y_l h_l(R)/h_l(a) P_l''(t),
    W_p(R)=(1-t^2)bar(K_R)+Psi^2 K_R,
    f_R=-(Psi K_R+bar(Psi)bar(K_R))/kappa_R.                 (7.1)

The coefficients X_l,Y_l decrease faster than every geometric
sequence in the source's construction. In particular K_R is entire
in t. A bar on these functions in formulas restricted to real t means
ordinary complex conjugation; its entire extension is K_R^#(t)
=overline(K_R(overline(t))).

Define the complete radial derivatives

    A_R(t)=partial_r[exp(irt)+sum X_l h_l(r)/h_l(a)P_l(t)]|R,
    L_R(t)=sum Y_l h_l'(R)/h_l(a)P_l''(t).

Then partial_r W_p=A_R+Psi^2 L_R. Multiplication in (7.1) gives the
actual three quadratic amplitudes, including their signs:

    Q_R^(-1)=-exp(-i phi) s bar(K_R) A_R/kappa_R,
    Q_R^(1) =-exp( i phi) s [K_R A_R
                              +(1-t^2)bar(K_R)L_R]/kappa_R,
    Q_R^(3) =-exp(3i phi) s^3 K_R L_R/kappa_R.              (7.2)

Thus the m=1 forcing is smoothly divisible by Psi, and its quotient
extends to an entire function of t. This is the actual expression
whose projection enters (5.4); a different analytic forcing is not
a substitute for its analysis.

There is a useful coordinate-free expression for those coefficients.
Define

    F_l(R)=Im integral P_l'(t) bar(W_p(R)) partial_r W_p(R)
                   dOmega.

Then exactly

    q_R,l=-F_l(R)/(kappa_R N_l).                            (7.3)

Indeed the projection test function is Psi P_l', and from (1.1)
the imaginary part of bar(Psi) f_R partial_r W_p equals
-Im(bar(W_p)partial_r W_p)/kappa_R. Other azimuthal sectors integrate
to zero. Formula (7.3) follows.

Set J=Im(bar(W_p)grad W_p). Weighted integration of div J=0 gives

    b^2 F_l(b)-a^2 F_l(a)
       =integral_A grad(P_l'(t)) dot J dx
       =integral_A [P_l''(t)/r](d-t e_r) dot J dx.           (7.4)

For l=1 the right side vanishes because P_1'=1, recovering the
automatic compatibility. For l>=2 it is a genuine bulk term.
Ordinary current conservation therefore supplies no automatic
vanishing identity for every higher weighted moment. Formula (7.4)
does not assert that the actual bulk term, or the different transfer
defect in (5.4), is necessarily nonzero.

Replacing W_p by W_p-U_0 changes Q_R by -kappa_R Psi f_R. Its m=1
projection has real coefficients (the m=0 part of real f_R is real),
so every q_R,l and all range conclusions are unchanged.

## 8. Entire growth is a necessary test for the actual defect

The following converts the small denominator issue into a precise
analytic target. Define the exact transfer defect function

    N(t)=sum_{l>=2} n_l P_l'(t),
    n_l=Re(tau_l) q_a,l-q_b,l.                              (8.1)

For the actual forcing (7.2), this is an entire function. To justify
the coefficient assertion directly, if F is entire then its Taylor
polynomials approximate it uniformly on [-1,1] faster than every
geometric rate. Weighted orthogonality of P_l' against lower-degree
polynomials with weight 1-t^2 bounds its derivative-Legendre
coefficient by that approximation error times a polynomial in l.
Thus q_R,l are supergeometrically decreasing. Multiplication by
Re tau_l preserves that property, since tau_l is geometrically
bounded. This proves local uniform convergence of (8.1).

**Necessary growth condition.** If the actual m=1 second-order problem
has a smooth outgoing solution, there are finite constants C_0,C_1
such that, for every complex t,

    |N(t)| <= C_0 exp(C_1 sqrt(1+|t|)).                     (8.2)

**Proof.** By Section 6, n_l=sigma_l C_l with C_l rapidly decreasing.
Section 9 gives |sigma_l|<=C (ab)^l/(D_l E_l), where
D_l=(2l-1)!! and E_l=(2l+1)!!. Since D_l>=l! and E_l>=(l+1)!,
we may use the weaker denominator (l!)^2. The elementary Legendre
recurrence bounds the sum of absolute polynomial coefficients of
P_l by 3^l. Hence, with M=1+|t|,

    |P_l'(t)|<=l 3^l M^l.

Rapid decrease makes l|C_l| uniformly bounded. The absolute sum in
(8.1) is consequently bounded by a constant times

    sum_{l>=0} (3ab M)^l/(l!)^2 <= exp(2 sqrt(3ab M)).

The last inequality follows, for x>=0, by bounding the even terms of
exp(2 sqrt x): 4^l/(2l)! >=1/(l!)^2. This proves (8.2). QED.

In particular, strictly positive exponential growth along any complex
ray for the exact N would rule out a smooth second derivative. More
generally, any established growth exceeding order 1/2 suffices.
No such lower bound for the actual N is proved in this report.

## 9. Rigorous small denominators and an exact hostile forcing

For real R>0 the elementary spherical identities imply

    |j_l(R)|<=R^l/E_l,
    D_l R^(-l-1)<=|h_l(R)|
          <=D_l R^(-l-1)exp(R^2/(l+1)).                     (9.1)

For clarity these are all-order bounds. The first follows from

    j_l(R)=R^l/[2^(l+1)l!] integral_{-1}^1
                    exp(iRs)(1-s^2)^l ds

and the beta integral. For the second use the finite positive identity

    |h_l(R)|^2=sum_{m=0}^l
       [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] R^(-2m-2).

The m=l term is D_l^2 R^(-2l-2). Relative to it, the ratio between
successive terms p-1 and p, p=l-m, is

    2(l-p+1)R^2/[p(2l-2p+1)(2l-p+1)]
       <=2R^2/[p(l+1)].

The exponential series bounds the sum by exp(2R^2/(l+1)); take square
roots. The finite identity can also be proved by the initial values
and the spherical recurrence; it is recorded in DLMF 10.49.17–18.

As j_l,y_l are real on the positive axis,

    |sigma_l|
      <=|j_l(b)|/|h_l(a)|
          +|j_l(a)||h_l(b)|/|h_l(a)|^2
      <= a(ab)^l/(D_l E_l)
          [1+(a/b)^(2l+1)exp(b^2/(l+1))]
      <= C(a,b)(ab)^l/(D_l E_l).                           (9.2)

Thus the denominators in (5.4) are superfactorially small even though
they are all nonzero for l>=2.

Consider now the explicit analytic forcing, distinct from (7.2),

    Q_a=0,
    Q_b=i exp(i phi) sum_{l>=2} T_l(t)/l!
       =i Psi sum_{l>=2} P_l'(t)/l!.                       (9.3)

Its quotient by Psi is entire, so it is globally real analytic on
the sphere and smoothly divisible at both poles. It has no l=1
coefficient. All shell Green conditions are therefore satisfiable
by the real second displacements, by Section 4. Every finite m=1
system is also solvable. But (5.4) forces

    |C_l|=1/[l! |sigma_l|]
       >=D_l E_l/[C(a,b) l! (ab)^l]
       >=(l+1)!/[C(a,b)(ab)^l] -> infinity.                (9.4)

It cannot be the boundary sequence of a smooth outgoing field.
This gives an exact counterexample to the implication
“analytic forcing plus all shell Green compatibilities implies
outgoing phase solvability.” It is not a counterexample to second
order solvability for the specific plane-generated forcing.

## 10. The remaining l=1 freedom has a genuine auxiliary realization

The free real coefficient in the normalized l=1 channel is not an
extra scalar obstruction. There is an exact auxiliary family with
the original Herglotz incident field U_0 fixed. For small real delta set

    C(delta)=(exp(2i delta)-1)/2,
    U_delta=[j_1(r)+C(delta)h_1(r)]Psi
           =exp(i delta)[cos(delta)j_1(r)-sin(delta)y_1(r)]Psi.

The implicit function theorem gives real simple roots a(delta),b(delta)
near a,b of cos(delta)j_1-sin(delta)y_1. Both complete spherical
boundaries are zero boundaries of the same total field, and its
scattered part C(delta)h_1 Psi is outgoing with its source at the
origin, hidden in both balls. Their individual exteriors are connected.

At delta=0, C'(0)=i and

    R'(0)=y_1(R)/kappa_R,
    partial_delta U_delta|0=i h_1(r)Psi.

At r=a the normalized boundary coefficient i h_1(a)=-y_1(a) is real,
exactly the free direction in (5.4). Taking delta of order epsilon^2
illustrates the second-order homogeneous freedom. This family uses
the complex Herglotz incident field j_1 Psi, not coefficient-one
plane incidence. It provides no original-goal counterexample.

## 11. What remains open for the actual plane direction

The source's exact first-order tail equation HS=q implies, for large j,

    |S_j-q_j|<=30j H^*_(j-2) ||S||_infinity,
    H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!].

Thus its leading tail is indeed controlled by the explicit forcing q,
with a superfactorial correction. This statement alone does not
establish the asymptotics of (8.1): (7.2) contains products of K with
its conjugate and with complete incident and outgoing radial
derivatives, followed by a transfer difference between two radii.
Possible cancellation must be treated at that combined level.

The root's 768-bit finite-matrix probe shows very large forced
coefficients stable across cutoffs 48,64,80. It explicitly does not
enclose the infinite first-order tail. Its output is therefore useful
diagnostic evidence, not a proof that C_l fails rapid decrease.

An independently checked basis conversion: in the recorded probe,

    T=+(K D0+bar(K)D2)/kappa_R

is used before imaginary projection. The controller confirms that
the probe uses the negative Condon–Shortley basis P_l^1=-sP_l',
whereas this report uses T_l=+sP_l'. In (7.2), Q_R^(1)=-exp(i phi)s T;
its projection against P_l^1 therefore has the positive integrand
implemented in that program. Consequently its stored q_a,q_b and
`forced_inner_coefficient_real` are the negatives of the q and C
defined in (5.4). Their magnitudes and the growth diagnostic are
unchanged. This is a basis conversion, not a mathematical sign error.
This audit preserves the source bytes and records that conversion.

The first exact unclosed condition is now explicit: prove that the
actual sequence

    [Re(tau_l)q_a,l-q_b,l]/Im(tau_l)

is not rapidly decreasing, or prove a lower growth bound contradicting
(8.2) for the entire function (8.1). Neither shell compatibility nor
a finite sequence of large coefficients settles this. The coupled
m=-1/3 outgoing range also remains independent; this report does not
certify its infinite inverse. No claim of a nonlinear continuation,
or of its impossibility, is made.

## 12. Inputs, sources and reproducibility boundary

Full author files read for this audit (relative to continuation_006):

- `root_second_order/SECOND_ORDER_RESEARCH.md`, SHA-256
  `4c304b14ccce0aa16d7e3e1f5e79dd22b3c4265cd219802309e438e221f8f6ec`.
- `shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`,
  SHA-256 `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`.
- `root_second_order/actual_forcing_arb_probe.py`, SHA-256
  `3ec898b4b8c8766fa24b26131577c1487b73f5e5f5bd81d2cd4a712b28b09c6e`.

The diagnostic JSON header and representative entries were read, not
promoted to an infinite certificate:

- `root_second_order/actual_forcing_arb_probe.json`, SHA-256
  `2073f7a193cbd5283b65f51ce64b790ba39669bc52a0e60fe1986777dd132a43`.

Primary normalization locators are
[DLMF 10.50.1, spherical Wronskian](https://dlmf.nist.gov/10.50.E1),
[DLMF 14.7, associated Legendre polynomials](https://dlmf.nist.gov/14.7),
and [DLMF 10.49.18, finite Hankel-square identity](https://dlmf.nist.gov/10.49.E18). The Taylor,
all-resonance exclusion, moment-map reduction, exact range test,
weighted-current identity and hostile forcing are derived here.

`exact_angular_checks.py` uses only the Python standard library and
exact rational arithmetic. Its finite checks are supporting
transcription tests, while Sections 2–9 contain the all-degree proofs.
No Arb finite block was rerun here. No native verifier, installation,
publication or B work was performed. The report is an author-level
independent mathematical audit awaiting any controller-selected review.

```


# Complete accompanying file: ACTUAL_BESSEL_SYMBOLS_v3.md

```text
# Actual Bessel symbols and a full reflected-sector bound

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. This new bounded calculation concerns the explicit actual first-radiation formula supplied in `FIRST_BORN_ACTUAL_REDUCTION.md`. It changes neither that frozen source nor any earlier packet. Its conclusions are the local real Mellin representation and reflected upper bound below; a separate, explicitly conditional final section identifies exactly what a uniform ideal Watson theorem would additionally imply.

The unrestricted fixed-plane sound-soft obstacle uniqueness Goal remains unresolved. No obstacle pair or nonlinear continuation is constructed.

## 1. Exact data and notation

Use k=1 and the fixed first two positive zeros a<b of j_1. Put ξ=a/b, β=b²/a, E=1−ξ², C=ξ/(2b²E), χ_a³=b⁴/a, γ_a=2bC/E. All these constants are positive. Set

    D_l=(2l−1)!!,  d_l=l(l−1)/(2(2l+1)),  p_l=(−i)^l.

For sufficiently large integer l, use the actual real standing data

    ν_l=y_l(b)/y_l(a),   e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),   v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0).

The explicit first-radiation sequence is

    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,

where

    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2}.

Finally

    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0),
    W_R^0(t)=Σ_{l≥2} p_l w_{R,l}^0 P_l''(t).

All fixed finite-index conventions in the actual source are retained. Every formula involving a quotient in this note is asserted in a sufficiently large tail. The difference between any finite extension of that formula and the prescribed low modes is an explicit finite angular polynomial; it is included in the estimates. Nothing is divided by a vanishing low-index d_l or Bessel value.

Define the exact ideal coefficients, for l≥4,

    g_{a,l}=γ_a d_{l−2} χ_a^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}],
    g_{b,l}=ξ^{l+1}g_{a,l}.

Equivalently χ_b³=b³ and γ_b=ξ³γ_a give the same displayed form for g_b. These are the shifted ideal coefficients in the first-Born source, not just their large-l Stirling estimates.

## 2. A local Laplace algebra with the whole error

Call a real tail sequence z_l a member of M if there are a real constant c and a fixed real-entire function ρ(y), consistent for all finite L>0, such that

    z_l=c+∫_0^L ρ(y)e^{−ly}dy+r_{L,l},
    |r_{L,l}|≤C_L e^{−Ll}                         (2.1)

for all sufficiently large integers l. Constants and thresholds may depend on L. Finite initial assignments can always be included by enlarging C_L. In particular z_l→c. An M symbol is not being assigned a convergent full Laplace integral over [0,∞).

M is closed under addition, fixed integer shifts, products, and inversion when c≠0. For a shift l→l+j, replace ρ(y) by e^{−jy}ρ(y); its fixed tail error changes by the harmless factor e^{−Lj}. For products, the new density is cσ+dρ+ρ*σ, where convolution is over [0,y]. The part of the square [0,L]² with y+v>L is bounded in absolute value by C_L e^{−Ll}, so no part of the product integral is lost.

For inversion, solve the real entire Volterra equation

    h+c^{−1}ρ*h=−c^{−2}ρ.                       (2.2)

Its convolution series converges uniformly on every complex disk: the n-fold convolution of bounded functions on the disk has the usual |y|^n/n! bound along the segment 0 to y. Restrictions to different disks agree, proving an entire function. Uniqueness follows from the same estimate for the homogeneous equation. Multiplication of c+∫ρ by c^{−1}+∫h on [0,L] leaves only a convolution integral over y+v>L, hence an O(e^{−Ll}) residual. Since z_l→c≠0, division by the actual z_l proves that its reciprocal satisfies (2.1). This proves an exact local inverse representation and does not assume a zero-free complex-degree interpolation.

Every real rational function of l that is bounded at infinity belongs to M, after assigning its finitely many exceptional integer values. Indeed partial fractions give a real-entire density which is a finite sum of y^{m−1}e^{λy}/(m−1)!. Conjugate poles and coefficients give a real density on the real axis. For large real l its full Laplace integral is exactly the proper rational part; truncating at L leaves O(e^{−Ll}). The constant polynomial part is its limit at infinity.

Let S be the finite linear span of symbols r^l z_l with 0<r≤1 and z∈M. It is closed under addition, products and fixed shifts. It is also closed under multiplication by an M inverse whose limiting constant is nonzero. We do not claim closure under every inverse of an arbitrary S symbol; that stronger assertion is not needed.

For every z∈S and every fixed δ∈(0,1), there is a finite real signed Borel measure μ_δ on [δ,1] such that

    z_l=∫_[δ,1] x^l dμ_δ(x)+O_δ(δ^l).          (2.3)

For an M summand this is x=e^{−y} in (2.1), with the atom cδ_1 and density ρ(−log x)/x. Multiplication by r^l pushes that measure forward under x→rx. If r>δ use (2.1) at lower endpoint δ/r; if r≤δ the entire bounded summand is already O(δ^l). Thus all support remains nonnegative and no alternating factor (−1)^l is introduced.

Near x=1, μ_δ is its atom of mass lim z_l plus a real-analytic density. Other atoms lie at the finitely many fixed r<1. This follows because only r=1 summands meet a sufficiently small neighborhood of 1, and their densities are analytic there. The local density and atom are independent of how far toward zero the representation is truncated. Total variation may grow arbitrarily fast as δ decreases; no uniform assertion in δ is made.

## 3. The actual regular and singular Bessel symbols

Normalize

    J_l(R)=(2l+1)!! j_l(R)/R^l,
    U_l(R)=−R^{l+1}y_l(R)/D_l,
    A_R=R²/4.

The standard complete power series are

    J_l(R)=Σ_{m≥0}(−A_R)^m/[m!(l+3/2)_m],
    U_l(R)=Σ_{m≥0}(−A_R)^m/[m!(1/2−l)_m].        (3.1)

They follow directly by normalizing the spherical Bessel power series; the public primary check is DLMF §10.53, equations 10.53.1–2, https://dlmf.nist.gov/10.53. No complex-order asymptotic or Mellin continuation theorem is used.

For the regular symbol there is an exact finite full-interval density:

    J_l(R)=1+∫_0^1 k_R(x)x^l dx,
    k_R(x)=x^{1/2} Σ_{m≥1}(−A_R)^m(1−x)^{m−1}/[m!(m−1)!].       (3.2)

The beta identity for 1/(l+3/2)_m proves this term by term. The density series converges absolutely after taking its integral, since its absolute values are bounded by a fixed constant times x^{1/2}; hence the exchange is justified. The corresponding Laplace density

    ρ_R^j(y)=e^{−3y/2} Σ_{m≥1}(−A_R)^m(1−e^{−y})^{m−1}/[m!(m−1)!]

is entire in y and real on the real axis. The omitted interval [0,δ] in (3.2) is O(δ^l), so J(R)∈M with limiting constant 1.

For U, the actual local formula is

    U_l(R)=1+∫_δ^1 f_R(x)x^l dx+O_δ(δ^l),
    f_R(x)=Σ_{m≥1} A_R^m x^{−m−1/2}(1−x)^{m−1}/[m!(m−1)!].     (3.3)

Here is the full error argument, retained from the supplied localized proof. For 1≤m≤l the beta integral of the summand is exactly its summand in (3.1). The missing part [0,δ] is at most

    2sqrt(δ) δ^l Σ_{m≥1}(A_R/δ)^m/[m!(m−1)!].

The series portion m=l+s>l in (3.1) is bounded by

    A_R^l/[l!(1/2)_l] Σ_{s≥1}A_R^s/[s!(1/2)_s],

which is O_δ(δ^l) for every δ>0. The additional integrated density portion m>l on [δ,1] is at most

    δ^{−1/2} Σ_{m>l}(A_R/δ)^m/[m!(m−1)!],

also O_δ(δ^l) by its factorial tail. These three quantities cover the whole series, not just the initial positive beta terms. With x=e^{−y}, its fixed density is

    ρ_R^y(y)=A_R e^{y/2} Σ_{j≥0}[A_R(e^y−1)]^j/[j!(j+1)!],

which is real entire. Thus U(R)∈M with limit 1. In particular U_l(a) is nonzero for all sufficiently large l. The density can grow too fast as x→0 to give a finite full-interval measure; the proof asserts only (3.3).

## 4. Exact neighboring difference and standing factors

To avoid conflict with D_l double factorials, introduce the following normalized symbols:

    V_l=U_l(b)/U_l(a),
    E_l^*= [V_{l−2}−ξ²V_l]/E,
    B_l^*=J_l(b)−ξ^{2l+1}V_l J_l(a),
    r_l=1/[(2l−1)(2l+1)].                       (4.1)

V and E^* are in M with limit 1; therefore (E^*)^{-1}∈M. This directly resolves the adjacent-difference denominator:

    ν_l=ξ^{l+1}V_l,
    e_l^0=−E ξ^{l−1} E_l^*.                    (4.2)

There is no cancellation of the nonzero limiting constant E in this formula. Consequently e_l^0 is nonzero throughout a sufficiently large tail. Its reciprocal is a known geometric factor times an M inverse, with the whole local error retained.

The normalized difference B^* is in S and tends to 1. Exact substitution, using only the definitions, gives

    Δ_l=b^l B_l^*/D_{l+1},
    v_l=v_l^{id} v_l^*,       v_l^{id}=a(ab)^l/[D_lD_{l+1}],
    v_l^*=B_l^*/U_l(a),
    s_l^0=s_l^{id}s_l^*,      s_l^{id}=Cβ^l/D_{l−1},
    s_l^*=[B_{l−2}^*+b²r_l B_l^*]/E_l^*.       (4.3)

Both v^* and s^* belong to S and tend to 1. The terms ξ^{2l+1} have not been dropped: they are genuine positive Mellin atoms/delays in S. These terms cannot be replaced by an arbitrary O(1/l) error for a reflected-sector argument.

## 5. All six terms in the actual I_l

Define the bounded rational factors

    A_l=s_l^{id}/s_{l−2}^{id}=β²/[(2l−5)(2l−3)],
    B_l=v_l^{id}/v_{l−2}^{id}
          =(ab)²/[(2l−3)(2l−1)²(2l+1)].          (5.1)

Here A_l and B_l are rational factors, distinct from the operator names in other packets and from B_l^*. All formulas in this section are for sufficiently large l, in particular l≥4. The exact leading normalization satisfies

    g_{a,l}=−2d_{l−2}v_{l−2}^{id}s_{l−2}^{id}/[−Eξ^{l−1}].      (5.2)

Set i_l^*=I_l/g_{a,l}. Expanding the actual formula from Section 1 and dividing by (5.2) gives exactly

    i_l^*=(E_l^*)^{-1} {
      v_{l−2}^*s_{l−2}^*
      + [(1+2d_{l−2})/(2d_{l−2})] A_l v_{l−2}^*s_l^*
      + [(1+2d_l)/(2d_{l−2})] B_l A_l v_l^*s_l^*
      + [(1+d_l)/d_{l−2}] B_l A_l A_{l+2} v_l^*s_{l+2}^*
      + [ξ^{2l−4}/(4C d_{l−2}(2l−5)(2l−3))] v_{l−2}^*J_{l−2}(a)
      + [B_l A_l ξ^{2l}r_l/(4C d_{l−2})] v_l^*J_l(a)
    }.                                                       (5.3)

For example the two source terms follow from

    j_{l−2}^{id}(a)/s_{l−2}^{id}
        =ξ^{2l−4}/[C(2l−5)(2l−3)],
    j_l^{id}(a)/s_{l−2}^{id}=A_l ξ^{2l}r_l/C,

where j_l^{id}(a)=a^l/D_{l+1}. This checks the factor 1/4 in both terms. The preceding four terms retain the exact coefficients in Q_v. No inverse of the full infinite M33 matrix appears in (5.3).

Every rational coefficient displayed in (5.3) is bounded at infinity. The coefficients other than that of the first term tend to zero (the two last terms also retain their positive geometric factors). Sections 2–4 therefore prove

    i^*∈S,   lim i_l^*=1.                       (5.4)

This is a whole-symbol assertion; its proof is not inferred from the pointwise first asymptotic of I_l.

To pass to the actual first-radiation boundary coefficients, put

    R_l=g_{a,l+2}/g_{a,l}
       =χ_a^6 [d_l/d_{l−2}]
         /[(2l−5)(2l−3)²(2l−1)²(2l+1)].        (5.5)

It is a bounded rational factor tending to zero. Exact identities give

    w_{a,l}^0/g_{a,l}=i_l^*+R_l i_{l+2}^*=:h_{a,l},
    w_{b,l}^0/g_{b,l}=V_l h_{a,l}
       +[E B_l A_l/(2d_{l−2}ξ²)]v_l^*
                       [s_l^*+A_{l+2}s_{l+2}^*]=:h_{b,l}.     (5.6)

The extra rational prefactor in the second line is O(l^{−7}). Thus h_a,h_b∈S and both tend to 1.

**Actual-symbol theorem.** For each R=a,b and each δ∈(0,1), there is a finite real signed measure μ_{R,δ} on [δ,1] and a real sequence ε_{R,δ,l} such that, throughout the actual tail,

    w_{R,l}^0=g_{R,l}[∫ x^l dμ_{R,δ}(x)+ε_{R,δ,l}],
    |ε_{R,δ,l}|≤C_{R,δ}δ^l.                   (5.7)

The atom at x=1 has mass exactly 1. In a neighborhood of 1 the rest of the measure has a real-analytic density. All other atoms are at finitely many positive points strictly below 1. The same conclusion holds with I_l and g_{a,l}. This theorem includes the exact normalized j/y quotient, shifts, products, standing source term, and neighboring difference inverse; it is not an arbitrary allowed symbol model.

## 6. Exact angular kernel and reflected-sector estimate

The following complete ideal kernel identity is given in Section 6 of the first-Born source and is repeated here to specify precisely the angular dependence. Put n=l−2,

    dμ(u)=8(1−u²)^{3/2}du/(3π),  −1≤u≤1,
    B(z)=(1/3)Σ_{ω³=1}exp(3ω z^{1/3}),
    P_7(n)=n(n−1)(2n−1)(n+1)(n+2)(n+3)(n+4)/48,
    H(z)=P_7(z∂_z) E[B(zU_1U_2U_3)],            (6.1)

where the independent beta variables have parameter pairs (1/3,1/6), (2/3,5/6), (1,1/2). The sum of three exponentials is single-valued entire. Its coefficients follow from (3n)!=3^{3n}n!(1/3)_n(2/3)_n. The beta moments and

    P_{n+2}''(t)=3(5)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u)

then verify the identity by absolutely convergent series. In particular for x∈[0,1],

    K_{R,x}(t):=Σ_{l≥4}p_l g_{R,l}x^lP_l''(t)
       =−3γ_R x² ∫ H(−iχ_R³x[t+u sqrt(t²−1)]/8)dμ(u).        (6.2)

The x² factor is necessary because l=n+2. In general K_{R,x}(t) is not K_{R,1}(xt); no such false factorization is used.

Let h(z)=3 max_{w³=z}Re w. From (6.1), uniformly on the whole plane,

    |H(z)|≤C(1+|z|)^{7/3}exp(h(z)).             (6.3)

Indeed h(z)≥0, scaling its argument by U_1U_2U_3∈[0,1] cannot enlarge h, and P_7 contributes only a fixed polynomial in z^{1/3}. Also

    h(z+η)≤h(z)+3|η|^{1/3}.                     (6.4)

For any root w of z+η, the product of its three distances from the roots of z is |η|; at least one distance is ≤|η|^{1/3}. Taking real parts proves (6.4), with no branch choice.

For |t|=r>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}), so t+u sqrt(t²−1)=(1+u)t+O(r^{−1}) uniformly in u. Fix any φ_0<π/2 and write t=r exp(i(−π/2+φ)), |φ|≤φ_0. Equations (6.3)–(6.4) give, uniformly in x∈[0,1],

    |K_{R,x}(t)|≤C(1+r)^M
       exp{3(χ_R³x/4)^{1/3} r^{1/3}
                         cos[(π−|φ|)/3]+C r^{−1/3}}.        (6.5)

All constants can be chosen uniformly on this fixed closed reflected sector. At bounded r they can simply be enlarged.

Apply (5.7) coefficientwise in the entire series. On compact t sets the interchange with the finite signed measure is justified by absolute convergence. The exact result is

    W_R^0(t)=∫_[δ,1]K_{R,x}(t)dμ_{R,δ}(x)+E_{R,δ}(t)+P_R(t), (6.6)

where P_R is the fixed finite-mode polynomial. Absolute summation of the full angular expansion, including all lower Legendre terms, gives

    |E_{R,δ}(t)|≤C_δ(1+r)^M
               exp{3(χ_R³δ/4)^{1/3}r^{1/3}+o(r^{1/3})}.     (6.7)

One can obtain this directly from (6.2) with its argument replaced by the positive bound χ_R³δ(2r+1)/8: the ideal coefficients are nonnegative, and |P_l''(t)| is bounded by its complete Gegenbauer integral. Thus the arbitrary sign of the tail ε does not matter. The independent error function in (6.7) belongs to E_3 and therefore also E_2, with an arbitrarily small order-1/3 growth constant obtained from its explicit triple-factorial prefactor. This is not an inference that a generic arbitrary-small exponential-type error has lower order. Multiplication by a standing exponential-type factor and transfer of the completed product do not automatically preserve this smaller class.

Choose any fixed δ<1/8. Then the exponent in (6.7) is strictly smaller than the right side of (6.5) at x=1 throughout this reflected sector, since cos[(π−|φ|)/3]≥1/2. The finite total variation in (6.6) and (6.5) prove the unconditional uniform bound

    limsup_{r→∞} r^{−1/3} log|W_R^0(r e^{i(−π/2+φ)})|
       ≤3(χ_R³/4)^{1/3}cos[(π−|φ|)/3].          (6.8)

Uniformity means that for every η>0 a constant C_η gives the corresponding bound with η added to the coefficient of r^{1/3}, simultaneously for |φ|≤φ_0. In particular

    limsup_{T→∞}T^{−1/3}log|W_a^0(−iT)|≤(3/2)(b⁴/(4a))^{1/3},
    limsup_{T→∞}T^{−1/3}log|W_b^0(−iT)|≤(3/2)(b³/4)^{1/3}.    (6.9)

This is a result for the actual first-radiation formula. The sign-alternating O(1/l) countertest in the first-Born source does not belong to the same symbol class with the asserted positive-support representation and small geometric error, and therefore does not invalidate (6.8).

**Full-field corollary.** The complete first-Born theorem proves W_R−W_R^0∈E_7, that is, |W_R(t)−W_R^0(t)|≤C exp(A(1+|t|)^{1/7}). Its logarithm divided by r^{1/3} tends uniformly to zero. Since the bound in (6.8) has a strictly positive coefficient throughout the stated sector, the same uniform bound (6.8), including (6.9), holds for the complete actual W_R. This corollary uses the full first-Born remainder proof and its dependencies, not a verifier verdict. It does not alter the explicit-symbol proof for W_R^0.

## 7. Exact interface for an ideal one-root Watson theorem

This section is conditional, and is not needed for (5.7) or (6.8). It precisely states how the endpoint atom would pass an ideal asymptotic to the actual function.

Suppose on a fixed closed sub-sector strictly to one side of the reflected Stokes ray, the ideal K_{R,1}(t) is eventually nonzero, has a lower bound r^{−M}exp(c_0 r^{1/3}) for some c_0>0, and the completed ideal angular kernels obey, for some δ>0 and c,C>0,

    |K_{R,x}(t)/K_{R,1}(t)|
          ≤C exp[−c r^{1/3}(1−x)]  for δ≤x≤1.   (7.1)

Assume this same δ also satisfies 3(χ_R³δ/4)^{1/3}<c_0. Equivalently, an ideal theorem valid on every compact scaling interval may first supply such a δ and then (7.1) on that interval. No estimate on a smaller unassumed interval is used.

A usual uniform one-root Watson formula, including the Mellin scaling x, implies these conditions. They are stated here as conditions to be proved by the ideal-kernel analysis, not as consequences of a coefficientwise O(1/l) asymptotic.

Under (7.1), (5.7) gives

    W_R^0(t)/K_{R,1}(t)=1+O(r^{−1/3}).          (7.2)

To prove it, isolate the atom of mass 1 at x=1. On [1−η,1] the remaining density is bounded, and the integral of the right side of (7.1) is O(r^{−1/3}). All other atoms and density are separated from 1, so their finite total variation contributes an exponentially small ratio. Use the same δ specified in the hypothesis, which already satisfies 3(χ_R³δ/4)^{1/3}<c_0; the full geometric remainder in (6.7) and finite polynomial are then exponentially smaller than the assumed ideal lower bound. The same argument is uniform throughout the fixed sub-sector. The same ratio estimate holds with W_R in place of W_R^0 when the full-field E_7 remainder just stated is included, because it is exponentially small relative to the assumed ideal lower bound. No derivative estimate for (7.2) is asserted without an additional holomorphic-sector argument.

Thus the symbol analysis supplies both an unconditional reflected upper bound and a precise endpoint-preserving interface. The uniform ideal Watson theorem, its differentiated version if needed, and the actual completed two-radius/# contrast remain separate tasks. In particular (6.8) alone proves neither a nonzero leading contrast nor the full second-order obstruction.

```


# Complete accompanying file: PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md

```text
# From the complete formal range to actual second-order far-field agreement

Complete author candidate. This supplies the physical meaning of the
complete paired-block criterion; it does not assert that its remaining
coefficient condition holds. The original fixed-plane Goal is unresolved.

## 1. Precise theorem

Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.

## 2. Exact transparent boundary and its invertibility

We give the full shape-dependence argument needed below, so that a
formal exterior field is not improperly extended through a moving
boundary. Fix one base radius R in {a,b}, and an outer sphere of
radius S>b+1. Let Omega={R<r<S} and

    X={u in H^1(Omega): trace u on r=R is zero}.

Use the exact outgoing Dirichlet-to-Neumann operator T on r=S. In
orthonormal spherical harmonics its multipliers are

    lambda_l=h_l'(S)/h_l(S).

All denominators are nonzero. The exact positive spherical identity
|h_l(S)|^2=sum_(m=0)^l A_(l,m) S^(-2m-2), with A_(l,m)>0 and
A_(l,0)=1, is supplied and proved/checked in the complete dependency.
Its logarithmic derivative gives directly

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2], 0<Im lambda_l<=1.      (4)

The imaginary part follows from j_l y_l'-j_l' y_l=1/S^2. Consequently
|lambda_l|<=C(1+l), T is bounded H^(1/2)->H^(-1/2), its real quadratic
form is nonpositive, and its imaginary quadratic form is strictly
positive on every nonzero boundary trace. These statements follow by
summing the harmonic coefficients, with their usual Sobolev weights.

The exact bounded-domain form for total field u is

    A_0(u,w)=int_Omega (grad u dot grad bar(w)-u bar(w))
                             -<T trace u,trace w>.       (5)

It defines a bounded map X->X*. Adding2 int_Omega u bar(w) makes its
real quadratic form at least ||u||_(H^1)^2, by (4). The complex
Lax--Milgram theorem gives an isomorphism for that augmented form.
The subtracted mass map is compact X->X* by the compact embedding
H^1(Omega)->L^2(Omega). Hence A_0 is Fredholm of index zero.

For completeness its kernel is zero. The imaginary part of A_0(u,u)=0
and (4) force every outer trace harmonic coefficient to vanish. The
variational equation then gives both zero Dirichlet and zero Neumann
data on the outer sphere. Harmonic radial ODE uniqueness in a collar,
followed by interior analyticity/unique continuation for Delta+1 on the
connected annulus, gives u=0. Thus A_0 is a bounded isomorphism X->X*.

Given any entire Helmholtz incident v, its right side in (5) is

    F_v(w)=<partial_r v-T v,trace w> on r=S.             (6)

Indeed extending u-v outside S by the outgoing spherical Poisson
solution of its boundary trace matches the normal derivatives because
of (5),(6). This produces exactly the physical exterior solution with
Dirichlet zero at r=R. Conversely the physical solution restricts to
(5). The bounded-domain problem therefore retains the exact radiation
condition and does not replace it by an approximate absorbing boundary.

The same equivalence holds for the smooth radial perturbations below.
The outer sphere and T do not change with epsilon.

## 3. Differentiability for actual moving obstacles

Let f,g be any real C-infinity functions on S^2. Choose a smooth radial
cutoff chi that is one in a collar of R and zero in a collar of S.
Define on the closed annulus

    F_epsilon(rtheta)=[r+chi(r)(epsilon f(theta)
                                      +epsilon^2g(theta))]theta. (7)

For sufficiently small real epsilon its radial derivative is positive,
and its radius stays positive. It is therefore a smooth diffeomorphism
from the fixed annulus to the one with inner radial graph (2), equal to
the identity near S. Write J_epsilon=det DF_epsilon and

    C_epsilon=J_epsilon(DF_epsilon)^(-1)(DF_epsilon)^(-T).

For real epsilon these are real coefficients, uniformly positive
elliptic for C_epsilon and positive for J_epsilon. Each coefficient is
C-infinity in epsilon in every fixed spatial C^m norm. The pullback
u_epsilon=U_epsilon compose F_epsilon belongs to the fixed space X and
satisfies

    A_epsilon(u,w)=int_Omega
       [C_epsilon grad u dot grad bar(w)-J_epsilon u bar(w)]
                                  -<T trace u,trace w>=F_(v_epsilon)(w).

The map epsilon->A_epsilon in bounded operators X->X* is C-infinity;
this follows directly from (7), the matrix inverse, determinant and
the uniform C^0 coefficient bounds in the form. By the bounded inverse
at zero, its inverse for small epsilon is given by the convergent
operator Neumann series

    A_epsilon^(-1)
      =[I+A_0^(-1)(A_epsilon-A_0)]^(-1) A_0^(-1).

It is C-infinity in operator norm. For (3) the right side (6) is
linear in epsilon. Thus the actual pulled-back solution u_epsilon is
C-infinity in epsilon with values in H^1. In particular it has a
third-order Taylor remainder bounded by O(epsilon^3) in H^1 after
its terms of degree0,1,2 are subtracted.

We also record why the required traces and Eulerian derivatives are
smooth, rather than assuming an inward continuation of an outgoing
formal series. The recursively differentiated equations at zero have
smooth volume coefficients and data; near S the transformation is
the identity, so each coefficient glues to its outgoing continuation
plus the appropriate entire incident derivative. Dirichlet regularity
at the smooth inner sphere and interior elliptic regularity across
the fixed outer sphere then give smoothness of each coefficient up
to the inner boundary. This uses the usual local elliptic estimate
for a uniformly elliptic smooth divergence-form operator with zero
Dirichlet boundary on a smooth patch:

    ||u||_(H^(m+2)(K)) <= C_m[||L u||_(H^m(K'))+||u||_(H^1(K'))],

for nested boundary patches with the zero trace condition; the interior
version applies at S after gluing. Coefficients are uniformly elliptic
with bounded derivatives for small epsilon, so the constants can be
chosen uniformly. Applying this estimate to the remainder equation,
whose forcing after inserting the three smooth Taylor coefficients is
O(epsilon^3) in every fixed spatial Sobolev norm, upgrades the local
Taylor remainder to that order in each fixed H^m, and hence in each
fixed C^m on the closed inner collar. This argument also applies to
two derivatives and an o(epsilon^2) remainder for the C^2 paths in (iii).

Define Eulerian coefficients U_1,U_2 on the fixed closed base exterior
from these material coefficients by the chain rule. Near the inner
boundary (7) has the straight radial form, so on r=R the material
coefficients are respectively

    U_0,
    U_1+f partial_r U_0,
    U_2+f partial_r U_1+g partial_r U_0
                                   +(f^2/2)partial_r^2 U_0.     (8)

Their traces vanish because the material Dirichlet trace is zero for
every epsilon. On every compact subset of the open base exterior they
are the actual Eulerian derivatives; differentiating the physical PDE
there gives (Delta+1)U_j=0. They extend smoothly to r=R by the material
formula. Their incident coefficients are those of v_epsilon: U_1 has
incident exp(iz)-U_0 and U_2 is purely outgoing. This last assertion also
follows immediately from the exact fixed T near S, so no inward extension
of a merely smooth outgoing U_2 is used.

## 4. Smooth far-field Taylor expansion

On the outer sphere, F_epsilon is the identity. The scattered Cauchy
trace is therefore trace(u_epsilon-v_epsilon) and T applied to that
trace. The exact exterior Green formula expresses its far field as

    (1/(4pi)) int_(r=S)
       [w(y) partial_(n_y) exp(-i hat(x) dot y)
                         -(T w)(y) exp(-i hat(x) dot y)] dS_y, (9)

where w=trace(u_epsilon-v_epsilon), and the second term is interpreted
as Sobolev duality when appropriate. The orientation is outward from
the ball. This is a bounded linear map from H^(1/2) to C^m(S^2) for
every fixed m: all derivatives in hat(x) of its kernel are smooth on
the compact product of spheres, and T is bounded as in (4).
Consequently the H^1 material Taylor expansion induces a far-field
Taylor expansion with O(epsilon^3) remainder in every fixed C^m.
Its coefficients are the far fields of the outgoing parts of U_1,U_2.

The exterior uniqueness used below may also be read directly from
the outgoing harmonic expansion: a zero full far field forces every
outgoing harmonic coefficient to vanish, hence the whole field outside
S is zero, and analyticity propagates equality throughout a connected
common exterior. The full complex data, rather than moduli, are used.

## 5. Proof of the equivalence

Assume (i). The complete paired-block theorem, with its supplied full
proof and new finite/infinite certificate, constructs a common smooth
outgoing Z and real h_a,h_b solving

    Z_R+f_R partial_r W_p+kappa_R Psi h_R=0,

because its scalar l=1 compatibility is automatically satisfied for
the exact canonical W_p. For incidence (3), take

    g_R=h_R+f_R+f_R^2/R.                                (10)

These are real smooth functions. At either base sphere,
partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Equations (8),(10) therefore give
exactly the required traces for U_1=W_p-U_0 and U_2=Z.

For the actual family (2),(3), the true first derivative has the same
incident part and the same inner boundary trace as W_p-U_0. Outgoing
Dirichlet uniqueness identifies them. Its true second coefficient is
purely outgoing and has the same boundary trace as Z by (8). The same
uniqueness identifies it with Z in that obstacle's base exterior.
Thus the first outgoing coefficients for the two families are the
same V, and the second are the same Z. Their zero-order scattered
fields vanish, since U_0 is zero on both base spheres. Formula (9)
proves the O(epsilon^3) far-field difference in (ii).

For small enough real epsilon the graphs in (2) are positive, smooth,
and remain strictly ordered because b-a>0 and the fixed f_R,g_R and
their first derivatives are bounded. The domains are genuine deformed
balls with connected exteriors and full Dirichlet boundary conditions.
Their coefficient-one plane endpoint has not been reached by this
small-parameter construction. This proves (i)->(ii).

Clearly (ii)->(iii). Conversely assume (iii). Section3 gives smooth
outgoing second coefficients Z_a,Z_b. Zero second far-field difference
and exterior uniqueness imply Z_a=Z_b outside the outer base ball.
Hence Z=Z_a is a common field satisfying the Taylor boundary equation
at both a and b with the prescribed first velocities. The interpolation
term -U_0 is absorbed by the real h shift, exactly as in (10).
The central necessity in the complete paired-block theorem now gives
rapid decrease of every C_l in (1). This proves (iii)->(i).

## 6. Dependency and original-goal boundary

The complete supplied paired-block theorem proves formal sufficiency,
necessity, polar regularity and the new infinite inverse. Its complete
first-order dependency proves existence of the actual canonical W_p,
including all angular tails and the specified incident normalization.
Neither theorem is replaced by its verifier status. The present proof
adds exact moving-domain differentiability and far-field realization,
using bounded forms, the explicit transparent boundary and local smooth
elliptic regularity. No additional numerical computation is a premise.

This equivalence still leaves the actual rapid decrease of C_l open.
Even if it held, it would provide agreement to second order near an
auxiliary Herglotz base, not exact agreement at any nonzero epsilon.
The original fixed k,d, coefficient-one plane, unrestricted smooth
obstacle uniqueness problem is neither proved nor refuted here.

```


# Complete accompanying file: FAR_FIELD_TOPOLOGY_ADDENDUM.md

```text
# Smooth far-field topology from the physical shape derivative

Separate clarification appended before the first fresh submission.
The two frozen author manuscripts and their hashes remain unchanged.
This supplies the explicit topology bridge used by Theorem C's o(ε)
conclusion. It is not a repair following a native rejection.

Let Γ be either smooth base sphere and let its real C² deformation be
extended to an ambient C² vector field A that vanishes outside a fixed
ball. Choose a fixed sphere Σ enclosing that support and both all
sufficiently small perturbed obstacles. Choose the truncation sphere
in the fixed-domain variational proof still farther out, so a whole
collar of Σ is fixed by the deformation.

For the fixed base incident field, Kirsch's proof gives convergence
of the pulled-back total-field difference quotient in H¹ on the
fixed truncated exterior region. On the collar of Σ the pullback
is the identity, so the ordinary total-field quotient converges
in H¹ there to the Eulerian derivative. The extension is zero there,
so the material and Eulerian derivatives coincide there as well.
For the linear incident path v_ε=v_0+εw in this packet, linearity
adds the fixed-domain scattering response to w. The same
fixed-domain invertibility argument gives continuity of that response
under the shape perturbation. Thus the scattered-field remainder

    E_ε = (u_ε^s−u_0^s)/ε − V

converges to zero in H¹ on this fixed collar, where V is the
outgoing scattered-field derivative. These statements also follow
directly by letting the right-hand side of Kirsch's fixed-domain
variational equation vary linearly with the incident field. No
normal derivative of a moving-boundary remainder is inferred
from H¹ convergence on a moving boundary.

Trace continuity on the fixed smooth sphere gives

    φ_ε := E_ε|_Σ → 0 in H^(1/2)(Σ).

For every nonzero small ε, E_ε is a genuine outgoing Helmholtz
solution exterior to Σ. The outgoing exterior Dirichlet-to-Neumann
operator T_Σ at the fixed positive wavenumber is bounded

    T_Σ : H^(1/2)(Σ) → H^(−1/2)(Σ).

Consequently its Neumann trace is T_Σφ_ε and also tends to zero.
There is no interior-eigenvalue exception: this is the unique
outgoing exterior Dirichlet problem. On a sphere its boundedness
can alternatively be read from the exact Hankel multipliers.

In the normalization E(x)=e^(ik|x|)E∞(x/|x|)/|x|+O(|x|^−2),
the fixed-sphere Green formula reads

    E_ε∞(xhat) = (1/(4π)) ∫_Σ
       [φ_ε(y) ∂_(ν_y)e^(−ik xhat·y)
               − (T_Σφ_ε)(y)e^(−ik xhat·y)] dS_y.       (1)

The second term is interpreted by Sobolev duality. The first can
likewise be interpreted by duality or ordinary integration.
For every nonnegative integer m, all observation-direction
derivatives of the two kernels through order m are smooth in y,
with their relevant Sobolev norms bounded uniformly for
xhat∈S². Differentiating (1), using finitely many sphere charts,
and applying the dual norm bounds therefore gives

    ||E_ε∞||_(C^m(S²))
       ≤ C_(m,Σ,k) (||φ_ε||_(H^(1/2))
                         +||T_Σφ_ε||_(H^(−1/2)))
       ≤ C'_(m,Σ,k)||φ_ε||_(H^(1/2)) → 0.              (2)

Thus the physical far-field difference quotient converges to
V∞ in every C^m norm. The constants may depend on m; uniformity
over all m at once is neither asserted nor needed for the usual
C∞ topology.

Apply this argument separately to the two real shape paths in
Theorem C. Their outgoing derivatives are the same field V.
Their base scattered fields are both zero. Subtracting the two
relations (2) proves

    ||u_(D_ε)∞ − u_(H_ε)∞||_(C^m(S²)) = o(|ε|)
        for every fixed m≥0.

This is exactly the stated smooth-topology first-order equality.
It gives no equality at nonzero ε and no nonlinear continuation.

The primary proof used here is Kirsch (1993), Theorem 2.1,
printed pp. 83–87: fixed-domain H¹ convergence appears at the
end of p. 86 and start of p. 87, with the material/Eulerian
identification and far-field representation at pp. 85–87.
[Direct primary PDF](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
The C^m estimate (2) is the explicit deduction from that proof
and the smooth fixed-sphere far-field kernel, rather than a
verbatim claim about the topology in Kirsch's theorem statement.

```


# Complete accompanying file: COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md

```text
# Fixed-sphere gluing and strong Taylor remainders

Independent proof supplement for `PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md`,
SHA-256 `f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69`.
Written by the independent reviewer on 2026-09-08 UTC. This supplies details
of the fixed-domain argument in Sections 2–4; it does not assume the actual
central sequence is rapidly decreasing. All fields are complex-valued and
all domain perturbations are real. The wavenumber is one.

## 1. A bounded outgoing extension for rough traces

Fix S>0 and eta>0. Use spherical harmonics orthonormal on the unit sphere;
the fixed scaling between that convention and the sphere of radius S is
absorbed in constants. Put h_l=j_l+i y_l, D_l=(2l-1)!!, D_0=1. The positive
identity used in the complete paired-block dependency gives, for r>0,

    D_l r^(-l-1) <= |h_l(r)|
       <= D_l r^(-l-1) exp(r^2/(l+1)).                  (A1)

This includes l=0. The same identity and the real Wronskian give

    -(l+1)/r <= Re(h_l'/h_l) <= -1/r,
    0 < Im(h_l'/h_l) = 1/(r^2 |h_l(r)|^2) <= 1.        (A2)

For phi=sum phi_lm Y_lm in H^(1/2)(r=S), define finite partial sums of

    P_S phi(r,theta)=sum phi_lm h_l(r)/h_l(S) Y_lm(theta).

For S<=r<=S+eta, (A1) gives

    |h_l(r)/h_l(S)| <= exp((S+eta)^2) (S/r)^(l+1).

Combining this with (A2) gives a constant C depending on S,eta, but not l,

    |partial_r(h_l(r)/h_l(S))|
       <= C(l+1)(S/r)^(l+1).                           (A3)

The elementary integral

    integral_S^(S+eta) (S/r)^(2l+2) dr <= S/(2l+1)

and harmonic orthogonality now control all three parts of the H^1 norm.
The radial volume factor r^2 is bounded above and below on this collar;
the integrated angular-gradient square of Y_lm is l(l+1). Thus

    ||P_S phi||_(H^1(S<r<S+eta))^2
        <= C sum_(l,m) (l+1)|phi_lm|^2
        <= C' ||phi||_(H^(1/2)(r=S))^2.                (A4)

First this holds for finite sums; applying it to differences proves H^1
convergence for the complete series. Continuity of the trace map gives
trace P_S phi=phi. The limit solves (Delta+1)P_S phi=0 weakly, and its weak
normal derivative on r=S is T phi, by finite-sum integration by parts and
the bound T:H^(1/2)->H^(-1/2). The same construction on every finite
exterior collar is the outgoing spherical Poisson solution. The usual
outgoing Green representation, or its finite-sum limit, identifies its
radiation condition and far field. No initial smoothness of phi is used.

## 2. Why the weak solution is smooth across the artificial sphere

Let u be the H^1 solution on R<r<S of the manuscript's bounded-domain
variational problem with an entire incident field v. Tests supported in
the interior give (Delta+1)u=0 there. Tests with arbitrary outer trace and
zero inner trace give the weak normal identity

    partial_r u = T gamma u + partial_r v - T gamma v
                 on r=S.                             (A5)

Such tests exist by the trace lifting theorem on the annulus, or directly
by a collar lifting. Define outside S

    u_ext = v + P_S(gamma u - gamma v).

Its Dirichlet trace equals gamma u, and (A5) says its derivative in the
same increasing-r direction equals the interior derivative. By (A4),
the two H^1 pieces glue to an H^1 function through the sphere. In the weak
equation their interface terms cancel, so the glued function satisfies
(Delta+1)u=0 distributionally in an open neighborhood of r=S. Interior
elliptic regularity then makes it smooth there. This proves regularity
across the interface without invoking an elliptic boundary theorem for
a nonlocal DtN boundary condition.

Exactly the same argument applies when there is a smooth volume forcing
supported away from S: near S the homogeneous equation and (A5) remain
unchanged. It applies to the deformed-domain pullbacks because their
diffeomorphisms and coefficients equal the identity and those of the
Laplacian in a fixed collar of S.

## 3. Material Taylor coefficients and their regularity

Fix real smooth f,g and the actual radial graph R+epsilon f+epsilon^2 g.
Let F_epsilon be the real diffeomorphism with cutoff used in the main
proof. On the fixed annulus define the complex Hilbert space

    X={u in H^1: gamma_inner u=0}.

The dual in the sesquilinear form is understood as the anti-dual. The
main proof establishes the bounded inverse A_0^(-1):X*->X using (A2),
coercivity after adding twice the mass form, compactness of the mass
map, and uniqueness. The matrices C_epsilon and scalars J_epsilon are
smooth functions of epsilon in every fixed spatial C^m norm. Hence
A_epsilon is smooth in the operator norm X->X*, and, on one sufficiently
small interval where ||A_0^(-1)(A_epsilon-A_0)||<1, so is its inverse.

Write Taylor coefficients, rather than unscaled derivatives, as

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+...,
    F_inc(epsilon)=F_0+epsilon F_1,
    u_epsilon=u_0+epsilon u_1+epsilon^2 u_2+O(epsilon^3) in X.

The incident right side is linear. The coefficient equations are exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=-A_1 u_1-A_2 u_0.                         (A6)

All u_j have zero inner trace. For j>=1 the coefficient operators A_j
are local divergence and mass operators with smooth coefficients
vanishing on a fixed neighborhood of S; they have no outer boundary
term. The base solution u_0 is smooth, by Dirichlet regularity at R and
the gluing argument of Section 2. Assume previous coefficients are smooth.
The volume forcing for the next equation in (A6) is then smooth. Smooth
Dirichlet boundary regularity applies at R. In an outer collar it glues
by Section 2 to its outgoing part plus its incident coefficient, which is
v_0, v_1, or zero according as j=0,1,2. Interior regularity applies at S.
This inductively proves u_0,u_1,u_2 are smooth on the closed annulus.
It also proves their smoothness on a fixed extended collar through S.

This is not an extension of a formal outgoing field inward across the
moving boundary. It constructs derivatives of the actual pulled-back
solution on a fixed domain. The inner boundary always remains the fixed
Dirichlet sphere in (A6).

## 4. The actual remainder in every fixed spatial norm

Set p_epsilon=u_0+epsilon u_1+epsilon^2 u_2 and
e_epsilon=u_epsilon-p_epsilon. Operator Taylor expansion gives
||e_epsilon||_H^1=O(epsilon^3). Let

    L_epsilon u = -div(C_epsilon grad u)-J_epsilon u.

Both u_epsilon and all its exact coefficient equations are homogeneous
in the interior before coefficient expansion. Consequently

    L_epsilon e_epsilon = -L_epsilon p_epsilon,
    gamma_inner e_epsilon=0.                          (A7)

The right side is O(epsilon^3) in H^m of the closed fixed annulus for
every fixed m: the terms of degrees zero, one and two vanish by (A6);
the C_epsilon,J_epsilon Taylor remainders have that order in every fixed
C^(m+2) norm; and p_epsilon has smooth fixed coefficients. The right
side vanishes near S. At S the incident remainder is zero because its
path is linear. Thus e_epsilon has precisely the homogeneous outgoing
condition partial_r e_epsilon=T gamma e_epsilon there.

For nested smooth boundary patches K contained in K' at R, the local
Dirichlet estimate is

    ||e_epsilon||_(H^(m+2)(K))
       <= C_m (||L_epsilon e_epsilon||_(H^m(K'))
                                  +||e_epsilon||_(H^1(K'))).  (A8)

Uniform ellipticity and uniform bounds on the finite number of spatial
coefficient derivatives required for fixed m give a constant C_m
independent of sufficiently small epsilon. Interior patches obey the
corresponding estimate. Near S, first extend the remainder by P_S;
(A4) keeps the extension O(epsilon^3) in H^1, and its equation is
homogeneous across S by Section 2. Interior estimates then give the
same high-order bound there. A finite patch cover and, when necessary,
nested patches for the regularity bootstrap yield

    ||e_epsilon||_(H^m(closed annulus))=O(epsilon^3)

for every fixed m, and hence the same conclusion in every fixed C^m
norm by Sobolev embedding with sufficiently many derivatives. Constants
may depend on m; uniformity in m is neither asserted nor required.

For a real C^2 path in every spatial C^m norm with expansion

    R_epsilon=R+epsilon f+epsilon^2 g+o(epsilon^2),

the cutoff map and the operator coefficients have the corresponding
C^2 Taylor expansions. Their inverse gives o(epsilon^2) in H^1 after
subtracting the degree-two polynomial. The right side of (A7) is then
o(epsilon^2) in each H^m; the same estimates give that remainder in
each fixed C^m. No third parameter derivative is required for this
version. On a small common parameter interval the C^1 spatial norm
ensures the maps remain diffeomorphisms; constants in the estimates
can subsequently depend on the chosen spatial order.

## 5. Eulerian fields, the interpolation term, and far fields

For fixed compact subsets of the open base exterior, the actual field
is defined there for every sufficiently small epsilon. Inverting the
smooth coordinate map and using the preceding strong expansion defines
its Eulerian coefficients U_0,U_1,U_2. They solve (Delta+1)U_j=0 there.
The material-to-Eulerian identities extend them smoothly to r=R. Since
the cutoff equals one near R, the exact degree-two boundary identity is

    U_2 + f partial_r U_1 + g partial_r U_0
                          +(f^2/2)partial_r^2 U_0=0.  (A9)

There are no angular derivatives of f in this formula: the specified
map is a straight radial graph map, not the time flow of a vector field.
The factor 1/2 is required because U_2 denotes the epsilon^2 coefficient.

For the manuscript's linear interpolation, U_1=W_p-U_0, while U_2 is
purely outgoing: near S the coordinate map is the identity and the
incident epsilon^2 coefficient vanishes. At a zero R of j_1,

    partial_r U_0=kappa_R Psi,
    partial_r^2 U_0=-2 kappa_R Psi/R.

Thus (A9) becomes

    U_2+f partial_r W_p+kappa_R Psi(g-f-f^2/R)=0.

The formal real coefficient is h=g-f-f^2/R, or equivalently
g=h+f+f^2/R. Every term in this change is real and smooth. The complete
formal paired-block theorem therefore applies without altering either
the incidence or the full boundary condition at the poles.

Finally gamma(u_epsilon-v_epsilon) on S has the H^(1/2) Taylor expansion.
The far-field map is the bounded linear map

    w -> (1/(4pi)) integral_(|y|=S)
          [w(y) partial_(nu_y) exp(-i hat(x).y)
                        -(T w)(y) exp(-i hat(x).y)] dS_y.

The normal points out of the ball. All hat(x) derivatives of the kernels
are smooth on a compact product; T is bounded H^(1/2)->H^(-1/2).
Sobolev duality proves boundedness into every C^m(S^2). Thus the weak
H^1 Taylor remainder already gives the required far-field O(epsilon^3),
or o(epsilon^2) for C^2 paths. Strong regularity is needed separately to
justify (A9), not to upgrade the far-field topology.

These steps justify the physical realization and necessity in the
three-way equivalence. They do not prove that its coefficient condition
holds, a nonlinear equal-data family exists, or the coefficient-one
plane endpoint can be reached.

```


# Complete accompanying file: CURVED_RIGHT_HAND_SIDE_ADDENDUM.md

```text
# Polynomial incident paths in the fixed-domain proof

This independent clarification accompanies the complete new curved-incident proof and the full M39 fixed-domain/collar proof. It supplies the changes to the latter when its incident right side has degree two or three. It does not extend the small-parameter result to epsilon=1.

Fix either R=a or R=b and a fixed outer sphere S>b+1. Let X be the H1 space on R<r<S with zero inner Dirichlet trace. Use the actual smooth real radial graph map, equal to the identity near S. Denote the corresponding pulled-back Helmholtz form by A_epsilon:X->X*, including the unchanged exact outgoing DtN T at S. Its uniformly elliptic coefficients are smooth in epsilon in each fixed spatial norm. The complete M39 argument proves A_0 is invertible and, on one sufficiently small interval, A_epsilon is invertible with a smooth operator inverse. That argument does not use the incident field to establish invertibility.

Write coefficient, not derivative, expansions

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+O(epsilon^3),
    v_epsilon=v_0+epsilon v_1+epsilon^2 v_2+epsilon^3 v_3,
    L_j(w)=<partial_r v_j-T v_j, trace w> on S.

For the quadratic path v_3=0. For the endpoint-preserving path v_3=-v_2. All four v_j are entire Helmholtz fields, and hence their fixed-sphere Cauchy traces are smooth. These define bounded anti-linear functionals on X. The actual material solution is

    u_epsilon=A_epsilon^{-1}(L_0+epsilon L_1+epsilon^2 L_2+epsilon^3 L_3).

Consequently it is smooth in epsilon with values in X, and its first three coefficients satisfy exactly

    A_0u_0=L_0,
    A_0u_1=L_1-A_1u_0,
    A_0u_2=L_2-A_1u_1-A_2u_0.

The only new term compared with the linear-incident version is L_2 in the last equation. The cubic L_3 does not change these three coefficients. Smooth Dirichlet regularity at the fixed inner sphere, and gluing across S to the outgoing part plus the corresponding incident coefficient v_j, prove that all u_j are smooth on a fixed closed extended annulus. The original homogeneous-kernel, coercivity and Fredholm argument are unchanged.

Set e_epsilon=u_epsilon-u_0-epsilon u_1-epsilon^2u_2. The operator Taylor formula gives ||e_epsilon||_H1=O(epsilon^3). Its inner trace is zero. Its volume equation has a smooth forcing O(epsilon^3) in each fixed spatial Sobolev norm, by subtracting the three exact coefficient equations. Near S, all deformation coefficients are identically those of the identity map. The correct outer condition on the remainder is

    partial_r e_epsilon-T trace e_epsilon
       =epsilon^3(partial_r v_3-T v_3).

Thus the incident remainder is zero for the quadratic path, but is generally **not zero** for the endpoint-preserving cubic path. No zero-incident-remainder sentence from the linear proof is being applied to that cubic path.

For the cubic case, extend e_epsilon across S as

    epsilon^3 v_3 + P_S(trace e_epsilon-epsilon^3 trace v_3),

where P_S is the bounded outgoing Poisson extension of the full M39 collar supplement. Its H1 norm in a fixed exterior collar is O(epsilon^3), since the trace term is O(epsilon^3) in H^(1/2) and v_3 is fixed smooth. The displayed boundary condition matches both traces and weak normal derivatives. The glued field solves the homogeneous Helmholtz equation near S, so interior regularity yields O(epsilon^3) in each fixed higher norm there. At the inner boundary the zero-Dirichlet remainder and uniformly elliptic local estimates give the same bound; a finite patch cover finishes the strong Taylor expansion. The quadratic case is the special case v_3=0.

The Eulerian coefficient formulas at the inner sphere therefore hold with the same exact factors:

    U_1+f partial_r U_0=0,
    U_2+f partial_r U_1+g partial_r U_0
                           +(f^2/2)partial_r^2 U_0=0.

Here U_1=W_p-U_0 and U_2=Z have incident coefficients v_1=p-U_0 and v_2. The formal second-order solution has those same incident coefficients and smooth boundary data. Their differences from the actual coefficients are outgoing with zero inner trace, so the physical outgoing Dirichlet uniqueness theorem identifies them. This is applied separately at R=a,b to identify one common V_p and one common Z^s; it does not identify the complete nonzero-epsilon scattered fields.

Finally the scattered trace on S is gamma(u_epsilon-v_epsilon). Its degree-two Taylor remainder is

    gamma e_epsilon-epsilon^3 gamma v_3=O(epsilon^3)

in H^(1/2). The fixed smooth-kernel far-field formula, with T applied to this trace, is bounded from H^(1/2) to every fixed C^m(S^2). Therefore the scattered far fields have O(epsilon^3) remainders for both paths. Constants may depend on m and on the fixed incident correction; neither boundedness of v_2 on all real space nor an L2 Herglotz density is needed.

```


# Fresh complete verification boundary

Independently verify the entire exact standalone statement and full curved-incident proof, including BOTH polynomial incident paths and their genuine O(epsilon^3) full far-field difference in each fixed Cm norm. No previous verifier or collaborator verdict is a premise. All nine author carrying sources are appended in full with the complete M33 certificate and code, actual normalized Bessel series/tail proof, exact physical shape proof, full collar/strong Taylor supplement, and NEW curved-right-hand-side supplement. The latter explicitly handles the nonzero -epsilon^3 v2 incident remainder for the endpoint-preserving cubic path; do not apply the earlier linear-path zero-remainder statement to it. Check the actual A1 estimate for X,Y from the whole infinite inverse and its analytic tail; complete angular products and all azimuthal modes; exact weighted flux and real delta_plus; global polynomial correction and 4/5 projection at all poles; no extra shell resonance at ANY degree; full determinant lower bound; exact Cramer coefficients A geometric and B A2; global holomorphic normal convergence on ALL C3 and the entire Helmholtz equation including origin; smooth outgoing series identification through the spherical Poisson solution rather than an invalid infinity interchange; genuine moving-domain first/second coefficients with shift g=h+f+f^2/R, incident right sides, strong Taylor remainder and outgoing-to-far-field boundedness. M39 is supplied for its physical Sections2-4 and the full supplement; its paired-block sufficiency is not needed. The M45 Bessel-symbol proof is supplied for complete Section3 normalized J/U limits; its unrelated reflected-sector conditional conclusions are NOT invoked. Native statuses in preserved historical sources are not premises. This result asserts auxiliary-base second-order agreement with a globally entire incident correction, not finite-measure Herglotz or bounded real-space illumination, exact equality at nonzero epsilon, all-order convergence, control/admissibility at epsilon=1, or an original fixed coefficient-one plane counterexample. The original Goal remains UNRESOLVED. Return every genuine gap or error.

```


# Complete accompanying file: exact_counterchecks.py

```python
"""New finite Fraction transcription checks, not a tail/convergence proof."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib,json,sys
checks=[]
def check(name,a,b):
    ok=a==b
    checks.append({'name':name,'passed':ok})
    if not ok:raise AssertionError((name,a,b))
def D(l):return F(factorial(2*l),2**l*factorial(l))
def moment(n):return F(0) if n%2 else F(2,n+1)
psi_norm=moment(0)-moment(2)
psi_fourth=moment(0)-2*moment(2)+moment(4)
tpsi_norm=moment(2)-moment(4)
check('rank5_barPsi_projection',psi_fourth/psi_norm,F(4,5))
check('rank5_t_projection',tpsi_norm/moment(2),F(2,5))
check('real_rank5_diagonal_determinant',F(4,5)**2*F(2,5)**2,F(64,625))

# Exact reverse finite Hankel coefficients after removal of e^(ir).
# Each coefficient is (-i)^s times the real quantity compared below.
for l in range(41):
    for s in range(l+1):
        q=l-s
        reversed_coefficient=F(factorial(l+q),factorial(q)*factorial(l-q)*2**q)/D(l)
        product=F(1)
        for j in range(s):product*=F(2*(l-j),2*l-j)
        check(f'reverse_Hankel_l{l}_s{s}',reversed_coefficient,product/factorial(s))
        check(f'reverse_product_bound_l{l}_s{s}',F(0)<product<=1,True)
    for q in range(1,l+1):
        def A(q):
            return F(factorial(l+q),factorial(l-q))*F(factorial(2*q),4**q*factorial(q)**2)
        ratio=A(q-1)/A(q)
        check(f'positive_Hankel_backward_ratio_l{l}_q{q}',ratio,
              F(2*q,(2*q-1)*(l+q)*(l-q+1)))
        check(f'positive_Hankel_backward_bound_l{l}_q{q}',
              ratio<=F(2,(l+1)*(l-q+1)),True)

# A tiny exact symbolic ring in named commuting variables and epsilon.
def mon(*names):return tuple(sorted(names))
def add(p,q):
    out=dict(p)
    for key,a in q.items():out[key]=out.get(key,F(0))+a
    return {key:a for key,a in out.items() if a}
def mul(p,q):
    out={}
    for (e,m),a in p.items():
        for (f,n),b in q.items():
            if e+f<=3:
                key=(e+f,mon(*(m+n)))
                out[key]=out.get(key,F(0))+a*b
    return out
def scale(p,c):return {key:a*c for key,a in p.items()}
def var(name,e=0):return {(e,mon(name)):F(1)}
unit={(0,()):F(1)}
d=add(add(var('f',1),var('g',2)),var('h',3))
d2=mul(d,d);d3=mul(d2,d)
expansion={}
for term in [mul(d,var('U0_prime')),scale(mul(d2,var('U0_second')),F(1,2)),
             scale(mul(d3,var('U0_third')),F(1,6)),var('W',1),
             mul(d,var('W_prime',1)),scale(mul(d2,var('W_second',1)),F(1,2)),
             var('Z',2),mul(d,var('Z_prime',2)),var('T',3)]:
    expansion=add(expansion,term)
third={m:a for (e,m),a in expansion.items() if e==3}
expected={mon('T'):F(1),mon('f','Z_prime'):F(1),mon('g','W_prime'):F(1),
          mon('f','f','W_second'):F(1,2),mon('f','g','U0_second'):F(1),
          mon('f','f','f','U0_third'):F(1,6),mon('h','U0_prime'):F(1)}
check('whole_third_Taylor_coefficient',third,expected)

out={'result':'PASS','check_count':len(checks),'checks':checks,
     'scope':'Finite exact identities only; all-degree identities, flux, tails and finite-N realization are proved analytically.',
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'python':sys.version,'executable':sys.executable,
     'third_Taylor_terms':{' * '.join(m):str(a) for m,a in sorted(third.items())}}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='checks'},indent=2))

```


# Complete accompanying file: exact_counterchecks.json

```text
{
  "result": "PASS",
  "check_count": 3366,
  "checks": [
    {
      "name": "rank5_barPsi_projection",
      "passed": true
    },
    {
      "name": "rank5_t_projection",
      "passed": true
    },
    {
      "name": "real_rank5_diagonal_determinant",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l0_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l0_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l1_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l1_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l1_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l1_s1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l1_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l1_q1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l2_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l2_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l2_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l2_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l2_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l2_s2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l2_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l2_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l2_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l2_q2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l3_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l3_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l3_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l3_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l3_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l3_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l3_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l3_s3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l3_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l3_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l3_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l3_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l3_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l3_q3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l4_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l4_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l4_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l4_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l4_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l4_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l4_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l4_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l4_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l4_s4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l4_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l4_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l4_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l4_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l4_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l4_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l4_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l4_q4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l5_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l5_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l5_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l5_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l5_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l5_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l5_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l5_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l5_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l5_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l5_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l5_s5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l5_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l5_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l5_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l5_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l5_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l5_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l5_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l5_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l5_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l5_q5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l6_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l6_s6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l6_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l6_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l6_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l6_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l6_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l6_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l6_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l6_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l6_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l6_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l6_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l6_q6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l7_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l7_s7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l7_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l7_q7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l8_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l8_s8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l8_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l8_q8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l9_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l9_s9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l9_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l9_q9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l10_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l10_s10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l10_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l10_q10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l11_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l11_s11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l11_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l11_q11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l12_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l12_s12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l12_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l12_q12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l13_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l13_s13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l13_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l13_q13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l14_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l14_s14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l14_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l14_q14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l15_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l15_s15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l15_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l15_q15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l16_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l16_s16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l16_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l16_q16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l17_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l17_s17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l17_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l17_q17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l18_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l18_s18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l18_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l18_q18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l19_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l19_s19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l19_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l19_q19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l20_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l20_s20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l20_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l20_q20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l21_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l21_s21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l21_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l21_q21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l22_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l22_s22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l22_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l22_q22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l23_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l23_s23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l23_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l23_q23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l24_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l24_s24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l24_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l24_q24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l25_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l25_s25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l25_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l25_q25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l26_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l26_s26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l26_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l26_q26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l27_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l27_s27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l27_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l27_q27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l28_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l28_s28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l28_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l28_q28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l29_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l29_s29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l29_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l29_q29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l30_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l30_s30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l30_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l30_q30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l31_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l31_s31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l31_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l31_q31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l32_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l32_s32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l32_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l32_q32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l33_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l33_s33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l33_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l33_q33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l34_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l34_s34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l34_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l34_q34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l35_s35",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l35_s35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l35_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l35_q35",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s35",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s35",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l36_s36",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l36_s36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l36_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l36_q36",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s35",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s35",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s36",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s36",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l37_s37",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l37_s37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l37_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l37_q37",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s35",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s35",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s36",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s36",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s37",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s37",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l38_s38",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l38_s38",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l38_q38",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l38_q38",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s35",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s35",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s36",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s36",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s37",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s37",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s38",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s38",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l39_s39",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l39_s39",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q38",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q38",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l39_q39",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l39_q39",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s0",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s0",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s1",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s1",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s2",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s2",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s3",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s3",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s4",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s4",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s5",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s5",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s6",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s6",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s7",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s7",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s8",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s8",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s9",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s9",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s10",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s10",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s11",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s11",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s12",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s12",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s13",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s13",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s14",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s14",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s15",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s15",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s16",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s16",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s17",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s17",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s18",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s18",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s19",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s19",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s20",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s20",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s21",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s21",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s22",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s22",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s23",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s23",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s24",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s24",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s25",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s25",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s26",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s26",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s27",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s27",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s28",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s28",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s29",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s29",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s30",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s30",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s31",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s31",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s32",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s32",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s33",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s33",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s34",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s34",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s35",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s35",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s36",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s36",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s37",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s37",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s38",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s38",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s39",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s39",
      "passed": true
    },
    {
      "name": "reverse_Hankel_l40_s40",
      "passed": true
    },
    {
      "name": "reverse_product_bound_l40_s40",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q1",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q2",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q3",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q4",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q5",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q6",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q7",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q8",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q9",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q10",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q11",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q12",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q13",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q14",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q15",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q16",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q17",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q18",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q19",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q20",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q21",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q22",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q23",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q24",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q25",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q26",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q27",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q28",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q29",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q30",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q31",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q32",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q33",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q34",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q35",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q36",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q37",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q38",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q38",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q39",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q39",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_ratio_l40_q40",
      "passed": true
    },
    {
      "name": "positive_Hankel_backward_bound_l40_q40",
      "passed": true
    },
    {
      "name": "whole_third_Taylor_coefficient",
      "passed": true
    }
  ],
  "scope": "Finite exact identities only; all-degree identities, flux, tails and finite-N realization are proved analytically.",
  "source_sha256": "58560a51834cb38b714211a31dde9c77202cd99ecb909e135caabdf98e5c3511",
  "python": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "executable": "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
  "third_Taylor_terms": {
    "T": "1",
    "U0_prime * h": "1",
    "U0_second * f * g": "1",
    "U0_third * f * f * f": "1/6",
    "W_prime * g": "1",
    "W_second * f * f": "1/2",
    "Z_prime * f": "1"
  }
}

```


# Fresh complete verification boundary

Independently verify ALL exact submitted groups: the fixed-third-seed actual realization for EVERY FIXED FINITE N with O(epsilon^(N+1)) full far-field difference; the canonical additive-radius complex pole/open-product-domain failure, exponential-radius beyond-all-finite-growth trace and zonal fixed-X_Ap zero Taylor radius; AND the separate properly normalized linear interpolation estimates, full supergeometric-to-entire/outgoing conclusion and explicit merely analytic shell counterexample. All complete new proofs are appended, together with the COMPLETE M47 carrying proof packet (not its verdict), including canonical M33 infinite inverse, source/certificates, actual Bessel formulas and physical/collar arguments. The new exact Fraction script/output are supplied for reproducibility only; their3366 finite checks do not establish any infinite tail, all-degree identity, flux or convergence claim. Check the exact third boundary terms, real-rank-five4/5 and2/5 projection, all complex degree-one resonances including m0, moving-surface flux using ACTUAL inward collars and the first nonzero trace order, all finite Taylor compositions, precise fixed prefix and induction starting n4, genuine all-C3 normal convergence and radiation, full finite-Hankel reverse-sum dominated convergence and all-degree determinant control, and uniform actual Dirichlet error estimate on the true finite graphs. Check endpoint polynomials separately for each N; there is no N-uniform interval or common endpoint analytic path. For the nonlinear countertest check K_a,K_b nonzero from actual canonical equations, all-m A1-to-O(Q), true C* radius roots/pole multiplicities and real-latitude identity theorem, arbitrarily small outgoing monopole, entire incident noncancellation, exact log-radius double-exponential points, and norm-root divergence for every finite A,p. Do NOT upgrade failure of an open product-domain formulation to nonexistence of a correlated exact solution manifold. For the linear diagnostic check all four rescalings, finite-degree terms, full angular multiplicity, the complex-radius bound (not a real-radius bound misapplied), beta/E regular correction, and uniqueness of the entire/outgoing split in the analytic trace counterexample. A1 is sufficient but NOT necessary for global entire extension; supergeometric properly normalized data suffice. Every previous/referee/native status in preserved source text is irrelevant as a premise. Original unrestricted fixed coefficient-one-plane uniqueness and an exact original pair remain UNRESOLVED. Return every genuine error/gap; no symbolic or numerical finite agreement substitutes for these complete analytic arguments.

```


# Complete accompanying file: statement.md

```text
# Curved incident path with actual second-order far-field agreement

Dependency tag: UNCONDITIONAL_FROM_THE_SPECIFIED_CANONICAL_AUXILIARY_BASE_AND_COMPLETE_CARRYING_PROOFS.
Author-level complete construction. No native status is a premise.

At k=1 let a<b be the first two positive zeros of j_1, let
Psi(theta)=theta_x+i theta_y, U_0(x)=j_1(|x|)Psi(x/|x|), and
p(x)=exp(ix_z). Use the exact canonical first-order field W_p=p+V_p
and real analytic real velocities f_a,f_b from the complete
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, with

    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R), R=a,b.

There exist real analytic real functions g_a,g_b and an entire
Helmholtz function v_2, extending holomorphically to C^3, such that
for the actual smooth radial obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R+epsilon^2 g_R}

and common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2,

their full complex scattered far fields satisfy

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C^m(S^2))
                                                   =O(epsilon^3)

for every fixed nonnegative integer m as real epsilon tends to zero.
Scattered fields are outgoing at wavenumber one and the total fields
vanish on the entire smooth obstacle boundaries. For sufficiently
small epsilon the obstacles are bounded strictly nested deformed
balls with one-sided smooth boundaries and connected exteriors.

One exact construction is as follows. Set Q_R=f_R partial_r W_p(R),
tau=y_1(b)/y_1(a), and write

    P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi).

The actual shell flux implies delta_+ is real. Put

    h_b=0,
    h_a=delta_+/(tau kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau kappa_a),
    F_R=-Q_R-kappa_R Psi h_R,
    g_R=h_R+f_R+f_R^2/R.

For l!=1, in orthonormal spherical-harmonic coordinates define

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    B_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.

All these determinants are nonzero. At l=1 choose A_1m=0 and
B_1m=F_(a,1m)/y_1(a). The displayed real h corrects all l=1
compatibility equations, including the poles. Then

    v_2=sum_(l,m)(A_lm+i B_lm)j_l(r)Y_lm(theta),
    Z^s=sum_(l,m)(-i B_lm)h_l(r)Y_lm(theta)

have respectively global entire and smooth outgoing convergence.
The complete estimates are |A_lm|<=CH^l and
|B_lm|<=CH^l/(l!)^2. They follow from the actual forcing estimate
|F_(R,lm)|<=CB^l/l! and the all-order radial determinant bound.
No assertion of a finite-measure Herglotz representation or bounded
real-space illumination is made for v_2.

The same graphs and second coefficients also satisfy the same
O(epsilon^3) far-field conclusion for

    v_epsilon^end=(1-epsilon)U_0+epsilon p
                                  +epsilon^2(1-epsilon)v_2.

This second path is exactly p at epsilon=1. Only sufficiently small
epsilon is controlled: neither graph admissibility nor far-field
agreement at epsilon=1 is asserted.

The plane coefficient is epsilon in both paths. This construction
changes the illumination path and therefore does not contradict the
frozen nonexistence theorem for the fixed linear incident path. It
establishes second-order agreement only, not exact data equality at
nonzero epsilon, a convergent all-order scheme, or an original
coefficient-one plane counterexample. The original Goal is unchanged.


```


# Fresh complete verification boundary

Verify the ENTIRE parts A--D and complete carrying proof. No previous correct verdict is a premise. In particular verify one prefix-consistent actual canonical sequence, exact first/second/third seed, simultaneous global-entire compact-open Borel and finite-wave approximation, real whole-boundary curves and actual outgoing families on one common X, actual differentiated all-orders far-field flatness via the exact primary direct-problem theorem with its hypotheses. Check the fixed real neighborhood needed for the spectral repair, full rank-three cluster, weighted repeated-resolvent identity, flat quasimode frame, rank-five real inner controls, exact invariant double eigenspace and all preserved jets. Check genuine physical flat-dilation/nonresonance countertest and no hidden incidence-only assumption. Check Cauchy gluing, uniqueness and exact radial sign and full coefficient growth iff tests. Native third generation was interrupted operationally after writing the complete mathematical packets; assembly was later executed by controller and no original-problem verifier verdict exists. These facts impose no mathematical outcome. M50/M53/M54/M56 are not premises. Do not infer original uniqueness, exact fixed-plane pair, or global realization of the particular repaired field. No FC1--FC4 range theorem is included as a premise; all spherical coefficient facts needed are proved in the Borel/Cauchy texts.


---

# Complete supplement: empty-obstacle branch of the original fixed-plane problem

Fix k>0 and a real unit direction d. Keep the exact incident field

    p_d(x) = exp(i k d dot x)

with coefficient one. Suppose the original admissible class allows the
empty obstacle, and suppose two admissible obstacles have the same full
far field for this incident, with at least one obstacle empty. Then both
obstacles are empty, so they are equal.

Indeed, the scattering solution for the empty obstacle is the incident
itself and its scattered field and far field are zero. Let D be the
other obstacle. Its actual outgoing scattered field therefore has zero
far field. Rellich's lemma implies that this field vanishes outside a
ball containing D. Unique continuation in the connected exterior of D
then implies that it vanishes throughout that exterior.

If D is nonempty, its boundedness and openness imply that its boundary
is nonempty. Smooth exterior boundary regularity permits taking the
trace of the total field on that boundary. Since the scattered field
vanishes, the total trace equals p_d, but the sound-soft boundary
condition requires it to equal zero. This contradicts

    |p_d(x)| = 1 for every real x.

Hence D is empty as well. If the admissible class already excludes the
empty obstacle, this branch is simply absent. The argument imposes no
new condition on the original class.

This proof specifically uses the fixed coefficient-one plane, which
has no real zeros. It does not justify a nonempty-boundary argument for
an empty outer obstacle in the separate general entire-incidence
statements. For D_a=D_b=empty, all entire incidences have the same zero
far field and C_b is the zero map; this is why the explicit C/D scope
convention is necessary.

No assertion here realizes the spectrally repaired field by the fixed
plane at nonzero parameter. In particular, the exact condition
q=C_b p_d for the particular repaired q remains to be proved. The
original uniqueness problem outside this elementary empty-obstacle
branch remains unresolved.


# Fresh complete verification boundary

Verify the ENTIRE complete revised theorem and carrying proof, not merely the added clarification. The opening explicit nonempty outer obstacle/nonempty connected open shell conditions bind C/D and their general supporting lemmas; A/B and all canonical coefficients/quantifiers are unchanged. The inner obstacle may be empty; verify that both C/D proofs remain valid then. The final full Rellich/unique-continuation argument proves the original fixed-plane empty-obstacle branch without excluding that case from the original Goal. Check the single coherent canonical Borel family, actual all-orders differentiated far-field flatness, exact all-jet smooth spectral repair, physical flat-dilation countertest, exact global Cauchy iff and spherical growth examples with all complete dependencies included. Prior verdicts are not premises; there is no presumed correctness outcome. In particular do not accept an assertion of global realization or exact fixed-plane equality for the specific repaired field: neither is claimed or proved. No full original-goal result is asserted. All earlier versions are preserved; this is a new independent full revised statement/proof audit.


Use AGENTS.md to verify the above proof for the statement.