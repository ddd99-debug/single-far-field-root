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
