# H: exact source adaptation and the incoming-profile gap

RUN_ID=20261013T041641Z. RH_MODE=RETHLAS_ONLY. AUTHOR_UNVERIFIED.
Object: J-U001, original CB, fixed k>0 and unit incident p=exp(ik d.x).
This is an author research checkpoint, not a general uniqueness proof.

## 1. Actual shell restriction

Assume the actual J-U001 pair is strictly nested: cl(D1) is contained in D2.
Write Omega=D2\cl(D1). The complete shell eigenspace is the real kernel of
the Dirichlet operator -Delta-k^2 on Omega. Rellich in the connected G2 gives
U1=U2 there, so U1 vanishes on both shell walls. Re U1 and Im U1 are two
real shell eigenfunctions.

They are linearly independent. Otherwise a Re U1+b Im U1=0 on the shell
for real a,b not both zero. This real Helmholtz solution continues as zero
throughout the connected actual G1. For each t in R choose e perpendicular
to d and x=t d+R e. The actual outgoing asymptotic gives, as R tends to
infinity, a cos(kt)+b sin(kt)=0. This for all t implies a=b=0.

Consequently the complete shell eigenvalue has multiplicity at least two.
In particular a nonresonant or simple-eigenvalue shell cannot be the actual
double-zero shell. No hypothesis of simple spectrum has been imposed on CB.
This is not asserted as a new theorem: Ikehata's discussion of Gintides on
page 3 describes the same conjugate-field independence mechanism. The proof
above is independent of that attribution and uses only actual fluid G1.

Dependencies: Rellich, real interior unique continuation, smooth trace
regularity, and the given uniform O(1/|x|) outgoing asymptotic. No hidden-fluid
equality, material extension, mode truncation or mathematical test incidence
is inserted into the physical hypothesis.

## 2. A precise extra-hypothesis exclusion

For this section only, suppose there is an open set O containing cl(Omega)
and a real C^2 function v>0 on O with Delta v+k0^2 v<=0 and k<=k0.
Set u=U1|Omega and w=u/v. Because the compact cl(Omega) is inside O, v has
a strictly positive lower bound there; w belongs to H_0^1(Omega). Directly,

    div(v^2 grad w)+(Delta v+k^2 v)v w=0.

Multiply by conjugate(w), integrate, and use zero trace:

    integral_Omega v^2 |grad w|^2
      - integral_Omega (Delta v+k^2 v)v |w|^2 = 0.

Both integrands have the required nonnegative signs. Thus grad w=0; the
zero trace gives w=0 on each component, hence u=0. Unique continuation in
G1 contradicts the original unit incident plane wave. This is a complete
conditional exclusion with a retained extra hypothesis.

Primary source I2012: Masaru Ikehata, "On uniqueness in the inverse obstacle
problem via the positive supersolutions of the Helmholtz equation", Inverse
Problems 28 (2012), 035007; DOI 10.1088/0266-5611/28/3/035007;
arXiv:1912.05139v1. Theorem 1.2, Lemma 2.1, Proposition 2.1 and their proof
on pp. 3,5-6. Full precise source statement and reading boundary are in
SOURCE_NOTES.md. The displayed proof here is specialized to the actual smooth
shell and does not rely on the source's general discrepancy-cell reduction.

Why this cannot discharge general N: choosing v on the shell alone is not
enough if it vanishes at the walls; the lower-bound and w in H_0^1 step then
fails. Existence of v on a neighborhood of the closed shell is an additional
spectral/geometry restriction, not a consequence of finite eigenspace
dimension. The theorem does not regularize an incoming angular profile.

## 3. What angular smoothing really proves

Let F_D be the whole angular far-field operator of a smooth obstacle,

    (F_D g)(omega)=integral_S2 F_D(omega,theta) g(theta) ds(theta).

In this equation F_D(omega,theta) has the FF4 normalization of J-U001.
The dependence on both angles is smooth: incident boundary data vary smoothly
in theta, the fixed exterior Dirichlet solution map is continuous in smooth
boundary norms, and the far field is a surface integral against a smooth
angular kernel. Thus F_D acts from distributions on S2 to C^infinity(S2).
This is smoothing in output, not a converse regularity theorem for its kernel.

Use the unitary angular scattering operator S_D=I+i c F_D, where c>0 is the
consistent normalization constant. AG2020 section 2 prints c=2k|C_3|^2
with C_3=1/(4pi); this report needs only c nonzero and uses no phase-sign
conclusion that depends on its value. Relating this convention to an
independently normalized radiation-channel S requires retaining that choice.

For a distribution g satisfying S_D g=z g with z!=1,

    g=(z-1)^(-1) i c F_D g

is smooth. At z=1 this becomes F_D g=0 and gives no regularity information.
For two obstacles, R=S_D2^* S_D1 is also I plus a smoothing operator. The
identity S_D2^* S_D2=I extends from smooth functions to distributions because
the kernels are smooth. The fixed-plane same-data condition is precisely

    (F_D1-F_D2) delta_d=0,
    S_D1 delta_d=S_D2 delta_d,
    R delta_d=delta_d.

It is therefore a generalized eigenvector at the exceptional value 1 of a
relative operator, not an L^2 eigenvector away from 1 of either obstacle.
In particular, no inequality or orthogonal projection stated only in L^2
can be evaluated at delta_d without an additional distributional extension.

## 4. Exact minimal operator test: positivity and finite dimension do not fix it

This section tests only an inference about operators. It is not an obstacle,
not a scattering pair, not a construction search, and not evidence against CB.

Let M=S2 with its usual measure and real spherical Laplacian Delta_M. Put
T=exp(Delta_M), so T Y_lm=exp(-l(l+1))Y_lm. T is self-adjoint on L^2,
smoothing on distributions, and injective on distributions: every multiplier
is nonzero, so vanishing output forces every spherical harmonic coefficient
of the input to vanish. Fix d in M and let h=T delta_d, a nonzero smooth
real function. Let P be the L^2-orthogonal projection onto span{h}. Choose
epsilon>0 with epsilon ||T(I-P)T||<1 and define

    A=epsilon T(I-P)T.

A is self-adjoint, positive and smoothing. Its distributional kernel is
exactly span{delta_d}. Indeed A f=0 implies, by injectivity of T,
(I-P)T f=0, hence T f=c h=c T delta_d, hence f=c delta_d.
Conversely A delta_d=0 by definition of P.

For any nonzero L^2 function f,

    <Af,f>=epsilon ||(I-P)T f||_2^2>0.

Equality would force f=c delta_d as a distribution, incompatible with a
nonzero L^2 function. This is strict form positivity, with no uniform positive
lower bound (A is compact).

Define the unitary path S(t)=exp(i t A), 0<=t<=1. Its phase generator is

    -i S(t)^* S'(t)=A.

Thus the generator has a strictly positive quadratic form on every nonzero
L^2 vector. All eigenphases lie in [0,1), so the path cannot make a 2pi turn.
Nevertheless S(t) delta_d=delta_d for every t. For t>0 its distributional
fixed space is exactly span{delta_d}, not merely a space containing delta_d.

To verify the last assertion without dividing by a compact operator, write

    exp(i t A)-I=A B_t(A),
    B_t(z)=(exp(i t z)-1)/z, B_t(0)=i t.

B_t(A)=i t I plus a smoothing operator, and it is invertible on L^2 because
the spectrum of A is in [0,1) and B_t has no zero there. It is also injective
on distributions: B_t(A)f=0 first forces f smooth, then L^2 invertibility
gives f=0. The power series defines its action on distributions and commutes
with A. Therefore (S(t)-I)f=0 implies B_t(A)Af=0, hence Af=0, hence
f=c delta_d. The reverse implication has already been proved.

Finally S(t)-I is smoothing. The power series converges as a map H^-s to
H^r for every fixed r,s: in the terms of degree n>=2, use one factor A on
each side and the bounded L^2 middle powers. This also justifies all
distributional operations above. The harmonic expansions and elementary
operator algebra provide reproducibility without numerical truncation.

This disproves the candidate implication

    unitary + smoothing perturbation of I + finite-dimensional distributional
    fixed space + strictly positive compact phase generator
        => all fixed profiles are L^2 (or smooth).

It does not claim an actual nested obstacle path has these operators. The
physical boundary realization is exactly the missing constraint. Even a
no-winding estimate alone would not repair this regularity argument.

## 5. Applying the audited monotonicity mechanism to the actual nested pair

AG2020 is Annalena Albicker and Roland Griesmaier, "Monotonicity in inverse
obstacle scattering on unbounded domains", Inverse Problems 36 (2020),
085014, DOI 10.1088/1361-6420/ab98a3. Its Theorem 5.3 has two different
geometric antecedents: cl(B) subset D for the positive inclusion direction;
B not subset D for the converse. They must not be merged into an unqualified
equivalence in a contact case. Its test densities are all in L^2(S2).

For the actual strict shell select a small smooth ball B with cl(B) subset
Omega. For D2 the inclusion clause applies; for D1 the exclusion clause
applies. Thus the two complete operators F_D1 and F_D2 are distinguished by
the finite-negative-eigenvalue order after addition of the same probing
operator. This gives a full-operator uniqueness argument, not a contradiction
to equality at the single delta_d column. Source proof reconstruction and
the exact missing quantifier are recorded in SOURCE_NOTES.md.

To see the quantifier directly, let K=F_D1-F_D2. Same data gives K delta_d=0.
The localized-wave proof chooses a sequence psi_n in the orthogonal
complement of an arbitrary finite-dimensional exceptional space. It would
need control of <K psi_n,psi_n> for those densities. K delta_d=0 supplies
none. Multiplying the known column by test functions gives pairings against
K delta_d, not the missing diagonal quadratic form. Reciprocity, when used,
adds the corresponding reciprocal row; it does not furnish all columns.

Approximating delta_d by smooth densities g_epsilon does not change this.
The mollified fields and K g_epsilon converge on compact spatial sets/in
smooth output norms. Their L^2 norms diverge, and they are not known to lie
in the finite-codimensional subspace on which an inequality holds.
Projecting away the exceptional space changes the incident profile. Even an
L^2 kernel-regularity statement would not be applicable to delta_d without
precisely the extension that section 4 shows is nonautomatic.

## 6. Domain spectral flow: legitimate content and boundary

The Dirichlet variational principle does compare ordered eigenvalues under
domain inclusion. It constrains eigenvalue locations, not the incoming
profiles of shell eigenfunctions. Shape variation also changes the physical
scattering operator, shell eigenvectors and their source traces. Equality of
the two endpoint responses for the one fixed incident direction does not
assert equality along a deformation or equality of endpoint spectra.

This report imports no blanket theorem of monotone scattering phase under
arbitrary obstacle deformation. The inspected AG2020 theorem is finite-order
operator monotonicity, not such a theorem. If a future route proves a smooth
monotone family of actual scattering matrices, it must still show how its
L^2 spectral information constrains the fixed singular profile at eigenvalue
1. Section 4 is an exact countertest to doing that using only compactness,
strict form positivity, finite dimension, or a bound preventing phase turns.

## First open arrow

Derive from actual smooth nested sound-soft boundary realization, with both
complete Cauchy datasets and the original unit plane source retained, a
regularity or incompatibility condition excluding delta_d in the relative
fixed space. Neither audited source supplies that arrow without additional
hypotheses.

## Verification and scope

No full N, X, CB or SC proof was assembled. No physical counterexample was
sought. No verifier was called: FRESH_NOT_SUBMITTED. No cold-review acceptance
is claimed. The independent operator calculation is AUTHOR_UNVERIFIED and
may be reviewed as a bounded logical-inference test. Raw source bytes and
the extraction/script/request records are LOCAL_ONLY with SHA-256 inventory.
