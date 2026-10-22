# Actual analytic source lifting by fixed Weierstrass division

Main synthesis, 2026-10-11T09:18UTC. UNVERIFIED; not a fact or novelty claim.
This resumes the derivation begun before the08:51 transport interruption.
The operator primitive-divisor and all-jet notes have now been fully read;
the overlap is explicit. No independent-review credit is claimed.

## 1. Scope and exact inputs

Use the original strictly nested matching CB pair and the complete source
map V of accepted fact ccec61f8b1a236b2. All its fixed k,d, coefficient-one
plane, real controls, original walls, critical zeros and full kernels remain.
The outer wall is analytic by historical C055(B), whose carrying proof
S and P sections1--12 were read by main. This is an inherited theorem to
reproduce or source precisely in a candidate, not an additional assumption
on arbitrary CB geometry or an invented native fact. It only applies here
because U is analytic in a FULL neighborhood of the strictly interior
outer wall and vanishes there. Do not transfer it to general X contact.

Write r=a+ib, w_h=Vh=c_h+ie_h. At every outer point the real analytic germ
a is nonzero: otherwise Re U has zero Cauchy data on a wall patch and is
zero throughout the connected inner exterior, contradicting its prescribed
cosine at infinity. This uses the actual plane and continuation, not just
density of {r!=0}. The weaker assertion that a nonzero phase component
exists locally also suffices for the following argument.

Positive separation and the complete Green representation give a fixed
analytic neighborhood in each of finitely many analytic wall charts, on
which the complexifications of c_h,e_h have sup norms <=C||h||_L2 for
real h. One must justify this UNIFORM radius by interior analytic estimates
for the separated Helmholtz kernel, not merely assert each w_h analytic.
All constants below depend on the fixed geometry and chosen finite cover.

## 2. A bounded division operator defined on every actual source

At each chart center choose a real linear coordinate t making a regular.
Weierstrass preparation gives a=uP with u an analytic unit and P(z,t)
monic of degree m in t, all its roots small on a sufficiently small complex
z polydisc. Put F_h=c_h/u. Choose a FIXED circle |xi|=b enclosing those
roots and a strictly smaller |t|<b'. Then analytic division is explicitly

 Q_h(z,t)=(1/(2pi i)) integral_|xi|=b
                F_h(z,xi)/[P(z,xi)(xi-t)] dxi,

 R_h(z,t)=(1/(2pi i)) integral_|xi|=b
     F_h(z,xi)[P(z,xi)-P(z,t)]/[P(z,xi)(xi-t)] dxi.

Cauchy's formula gives F_h=P Q_h+R_h. The second integrand is polynomial
in t of degree<m, so this is the unique analytic Weierstrass division.
The denominator is uniformly separated from zero on the fixed contour.
Consequently Q_h is real analytic on the real chart, real linear in h,
with every C^j norm <=C_j||h||_L2 on a fixed smaller chart. The m=0 case
is ordinary division by a nonzero unit. This construction has no division
by the pointwise value of r and no assumption that its zeros are simple.

If w_h=r c for a real SMOOTH quotient c on this chart, then F_h=P c.
Taking Taylor series and using uniqueness of FORMAL Weierstrass division
forces the analytic remainder R_h to have zero Taylor series, hence to
vanish on a smaller connected chart. Thus c=Q_h on {a!=0}, and everywhere
by continuity. In particular every smooth actual matching quotient is
automatically analytic. This step uses analytic/formal division, not the
more powerful all-points smooth ideal theorem of Malgrange VI1.1'.

Choose a fixed smooth partition chi_i subordinate to the smaller charts
and define G h=sum chi_i Q_(i,h) on the whole outer wall. For arbitrary h,
G is smooth and real (it need not be analytic across the partition), with
||Gh||_Cj<=C_j||h||_L2. If w_h=r c for smooth real c, every local quotient
equals c, so Gh=c. Hence the EXACT extended smooth-lift domain is

 M={h in L2_R(Gamma_-): Vh in r C-infinity_R(Gamma_+)}
  =ker(V-rG).

It is closed in L2, and its unique outer matching speed is -Gh. On M the
quotient is analytic locally and the local analytic bounds are uniform
on each of the finite fixed smaller charts. The map M->C^j is bounded for
every j, hence compact into any fixed finite-order lower topology by the
usual finite-chart compact embeddings. No assertion is made that every
L2 matching pair has a smooth outer component: an L2 quotient at analytic
zeros can fail smoothness. M is not silently replaced by ker A or by the
projection of the entire L2 ker B. This is a closed compatible domain,
not a right inverse on arbitrary data, finite codimension or Fredholmness.

## 3. Primitive factor and genuine physical remainder

The operator's full note supplies the sharper algebraic location of the
remaining phase-compatible tests. In the factorial real analytic germ ring,
factor r=d(a0+i b0) with gcd(a0,b0)=1. Coprimality is NOT a Bezout identity.
For h in ker A, a0 e_h=b0 c_h implies uniquely
w_h=(a0+i b0)t_h with t_h real analytic. Smooth matching is equivalent to
d|t_h analytically, by the SAME analytic/formal division argument. Common
factors, their multiplicities, isolated real zeros and singular strata are
all retained. If d is a unit, even nontransverse primitive zeros lift;
no physical primitivity assumption is earned. For nonunit d the complete
Weierstrass remainder of t_h is still unpaid. A finite list of remainder
FUNCTIONS generally means infinitely many scalar source moments.

The all-jet note writes these actual complete-inner-source functionals as
ell(J^N_p Vh)=-integral h(y) ell(J^N_(p,x)[q(y)P(x,y)])dS_y,
with ell real linear and q INSIDE it. It pays compatible truncations.
This note adds a direct analytic contour route to bounded lifting and
explicitly separates uniform fixed-geometry estimates from formal divisibility.

## 4. What would actually move N

Neither this domain description nor acceptance of it excludes a fixed pair.
The next useful physical question is whether the actual phase-compatible
source subspace forces every retained common-divisor remainder to vanish,
or whether the full source identities give an additional global necessary
condition on the original pair. Even a positive local answer leaves the
full adjoint radiation pairing of ccec61f8b1a236b2 and a fixed-plane consumer.
Translations and axial rotations must remain in the compatible domain.
The earlier scalar detector tends to-M and cannot be required to tend to0.

## 5. Source/reading and overlap

Malgrange, Ideals of Differentiable Functions (1966), Chapter III section3,
Corollaries3.6/3.7, Theorem3.9 and Lemma3.10: analytic/formal division,
preparation, factoriality. Main previously read these complete proofs and
the end of the preparation proof in the original local text; no whole-book
reading claimed. Primary original and local PDF:
https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf
stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf.
MAIN_09 and operator all-jet/primitive notes are exposed UNVERIFIED work.
Native fact_search(analytic division smooth source multiplier) returned
ccec,9186,2abf,f240,e134 and no equivalent accepted division proposition.
GM search located ff73f8902bfc0e03 and13f781d81e558246 as overlapping exposed
drafts. This is overlap evidence, not a novelty certificate.
