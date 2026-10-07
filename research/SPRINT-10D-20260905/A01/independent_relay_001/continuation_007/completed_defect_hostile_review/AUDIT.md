# Independent hostile review: completed channels and endpoint contrast

Review date: 2026-09-08 UTC. The exact final timestamp, input hashes and
unchanged-source checks are recorded in `FREEZE_MANIFEST.json`.

**Conclusion:** no material mathematical defect found in the new
six-channel reduction, even-part four-channel reduction, conditional
endpoint criterion, or the stated load-level countermodel. The endpoint
factorization and nonzero contrast for the actual physical defect remain
explicitly unproved. This review is not a native-verifier verdict.

## 1. Scope and disclosed prior involvement

The complete new proof `COMPLETED_CHANNEL_REDUCTION.md` was read, not
sampled. Its initial and final reviewed hash is
`8402d28a8d1bb9892581d666d10016d5b555d1540eacbcb6763c5b974998ff6a`.
The complete accompanying statement and source/scope record were also
read. Source snapshots and their hashes accompany this audit.
The author's final statement is bound to SHA-256
`446129579039f2e6da64313f3ab90c6e4a3e367f58b0918edee4923697f47457`,
and the author's freeze manifest to
`f8ce9276d626344ad8f8c3c3e845e8441efb9fe67b87d1282c30b64609847878`.
The author confirmed that the final proof has the exact bytes reviewed.

The reviewer did not participate in this new channel/endpoint proof.
The reviewer did previously contribute the M33 first-order construction,
M35 radiation decomposition, and actual-N finite-tail work, and exchanged
radial identities with the output-transfer author. This is independent
review of the new conclusions, not a claim of being unaware of their
dependency history or an independent re-certification of all prior work.

The complete M35 and M37 source texts were read against the formulas
actually used here. The complete M33 and central-range proofs were
previously read and their relevant exact statements are bound in the
manifest. No correct/PASS label is used as a mathematical premise. No
new numerical replay or native request was made for this audit.

## 2. Function classes and the exact six/four-channel identities

The class E_s is the stated finite-type growth class, not an arbitrary
entire-function order bound. The equivalence with A_s derivative-Legendre
coefficients for positive integer s is valid: Cauchy's bound on circles
of radius proportional to n^s controls Taylor coefficients by a
factorial bound; subtracting the Taylor polynomial before orthogonal
projection removes all smaller degrees. The norm and supremum of P_l'
introduce only polynomial losses. Fixed shifts and polynomial factors
can be absorbed into geometric constants. Conversely, the finite
Legendre coefficient formula bounds the complete series by the stated
exponential of (1+|t|)^(1/s).

One harmless prose enumeration lists s=1,3,5 although the text also uses
E_2. The class was already defined for every s>0, and the relevant
equivalence is proved for every integer s>=1, so there is no missing
definition or mathematical premise. No frozen-source change is requested.

Ordinary products of E_3 functions remain E_3 by their growth bounds.
This does not assert coefficientwise multiplication or an A_6 gain.
The proof correctly retains E_1 times E_3 terms. Real geometrically
bounded output multipliers preserve each A_s and therefore E_s; finite
conventions at low degrees affect none of these conclusions. Real
coefficients and the parity of P_l' justify commutation of T,V with #,
reflection, even projection and removal of the l=1 constant. The kappas
are nonzero real numbers, so the real/imaginary projections also commute
with division by them.

I expanded the new definition H=P-(1-t^2)L# directly:

    KH-K#H# = KP+(1-t^2)K#L-K#P#-(1-t^2)KL#.

Thus q=-Im_#(KH)/kappa has exactly the original load's signs. In
particular replacing L# by L would be incorrect; the proof does not do
so. The definition of P retains its entire physical G, C and J content.

Expanding K=K^0+E and H=H^0+h gives precisely the four products at
each radius. E h is E_3, and the output replacement (T-V)q_a is E_5
because its real multiplier difference is A_4 and the completed load
coefficients are A_1. Therefore the displayed R_N is exactly E_3.
Applying V only after these products and then applying Pi and Im_#
gives (3.5), including both radii and both kappa normalizations. Closure
of E_2 under addition/subtraction proves its stated iff test; the sign
in front of Im_# is irrelevant to membership but was also checked.

The standing parity from M35 includes P^0, not only K^0: the real
radial multipliers and the parity-preserving B coefficients preserve
the i^l/(-i)^l phase relations. It implies
(H^0)#(t)=H^0(-t), hence (K^0H^0)#(t)=(K^0H^0)(-t).
Its imaginary-entire part is odd. The real parity-preserving output
keeps that property. Taking the even part thus removes exactly the
two pure standing products and leaves the four mixed products in
(3.6). The pure radiation products remain in the explicitly written
small remainder. No sign is inferred for the four mixed products.

The actual phase-normalized l=77 and l=79 coefficients belong to this
even part because P_l' has even degree l-1 there. Their opposite signs
are consistent with, and do not refute, the reduction.

## 3. Complete output kernel and contour interchange

Each of the six products is entire of exponential type, so its ordinary
Borel transform has a finite exterior convergence circle. The complete
M37 derivative-Legendre projection gives the displayed entire kernel
E_nu. Its local uniform convergence follows from the geometric bound
on nu and the factorial denominator, with the 0F1 factor bounded on
compact w sets. On one circle outside all six Borel radii, coefficient
extraction and locally uniform convergence justify both projection
under the integral and summation of the kernel. This gives (4.1) and
(4.2) for the completed functions.

The proof does not factor V(XY), deform the Borel contour across an
unexamined singularity, or identify a reflected-ray endpoint using only
a high-degree asymptotic. The common circle is a representation on which
all series converge, not an asserted endpoint contour. The later
endpoint theorem is explicitly conditional on a stronger representation
that has not been obtained for these actual channels.

## 4. Slit-plane lemma and the final complex-conjugation contrast

Lemma 5.1 is valid at the strict threshold sigma<1/2. If the asserted
limsup were negative, the entire function would be bounded on the ray
and would decay there. Rotate that ray to the negative real axis and
choose sigma<s<1/2. On the cut plane with arg z in (-pi,pi),

    Re(z^s)>=cos(pi s)|z|^s>0.

This controls the entire outer circular boundary of the cut annulus,
including points approaching the slit. For fixed positive epsilon the
outer bound for F exp(-epsilon z^s) tends uniformly to zero. On the two
slit sides the damping has modulus at most one. The shrinking inner
circle tends to |F(0)|, bounded by the ray supremum. Taking the outer
radius to infinity, the inner radius to zero, and finally epsilon to
zero gives a globally bounded entire function. Cauchy's derivative
estimate makes it constant; decay on the ray makes it zero, contrary to
the hypothesis. The global growth bound supplies the opposite limsup
inequality. There is no uniform lower bound on a ray or assertion about
the liminf; zeros on that ray cause no difficulty.

For Theorem 5.2, # exchanges exp(-ibt) and exp(+ibt). Therefore

    Z-Z# = exp(-ibt)(F-G#)-exp(+ibt)(F#-G)
                                      +(Z_0-Z_0#).

The large contrast is exactly A=F-G#, rather than F, F-G or F-G(-t).
If A vanishes, only E_2 terms remain. Otherwise the ray lemma supplies
arbitrarily large T with |A(iT)|>=exp(-epsilon T). On that sequence
the first carrier is at least exp((b-epsilon)T), whereas its paired
term is exp(-bT+O(T^sigma)), and both remainder rays are at most
exp(O(sqrt(T))). They cannot cancel the first term for large T. The
global upper bound and epsilon tending to zero give exactly the
limsup b. Pi changes only a constant and has no bearing on this growth
argument. The conclusion is correctly a limsup, not a pointwise lower
asymptotic for all large T.

The weaker-remainder variant requires control of Z_0 at both iT and
-iT because of #. Its stated bound gives that control. Choosing epsilon
smaller than the gap delta proves the same positive limsup when A is
nonzero. When A vanishes, only the stated smaller exponential type
follows; the proof does not silently restore E_2 in that setting.

Even projection changes the contrast to

    A_ev(t)=[A(t)-A#(-t)]/2.

Indeed its two endpoint factors are [F(t)+G(-t)]/2 and
[G(t)+F(-t)]/2. Subtracting the conjugate of the latter gives exactly
the formula above. Thus the coefficient test
a_n-(-1)^n conjugate(a_n)!=0 at one index is correct. No eventual sign
pattern is needed. The kappa-weighted sum in (5.6) must be formed using
already transferred inner products; the proof maintains that order.

## 5. The complete load countermodel and the real-entire transfer

The algebraic construction works for every fixed finite J and every
prescribed real prefix A_l,B_l. The polynomial correction makes the
first J coefficients of q_a^* equal A_l. Applying the actual real T
and subtracting P then gives B_l at the outer radius. The completed
defect is exactly Pi P. Large but finite prescribed coefficients impose
no obstruction to entire exponential type or eventual rapid decrease
of the later defect coefficients. Constants need not be uniform as
the chosen prefix varies.

The claimed carrier growth is a nontrivial extra assertion; it cannot
be obtained by taking the numerical real part of (V F)(iT). I checked
the full Re_# argument independently as follows. M37's exact complete
projection, after bounding its alternating tail, gives

    F_n^G=-i(-i)^n L_n^(-1)c_n(1+e_n), e_n->0,
    c_n>0, C(x)=sum c_n x^n=exp(beta x)A(x),
    (n+1)c_(n+1)<=K c_n,
    nu_(n+1)=xi^(n+2)(1+s_n), s_n real and O(1/n).

At iT write C_n^(3/2)(iT)=i^n L_n T^n E_n(T), with the full-index
bound 1<=E_n(T)<=exp(n/(4T^2)). Set x=xi T and discard only a
fixed finite polynomial. For odd n the factor -i(-i)^n is real, so
Re_# keeps its leading coefficient. For even n it is purely imaginary,
so Re_# retains only the imaginary part of e_n. Consequently the exact
tail has the form

    (V q_*)(iT)/xi^2 =
      -i sum_(n odd)c_n x^n(1+s_n)(1+Re e_n)E_n(T)
      + sum_(n even)c_n x^n(1+s_n)Im e_n E_n(T),

up to that fixed polynomial. This makes both the leading phase and the
entire error explicit. In particular arbitrary complex epsilon_l in
the radiation asymptotic are allowed; their errors do not create an
uncontrolled second carrier.

The leading odd sum without E_n is

    [C(x)-C(-x)]/2.

Since A is E_3 and A(x) has positive Taylor coefficients,
C(-x)/C(x) tends exponentially to zero. The angular correction for
the whole sum is bounded by

    C(x exp(1/(4T^2)))-C(x)=O(C(x)/T),

using C'<=K C. For errors e_n,s_n, first make their supremum beyond
a fixed index arbitrarily small, and bound the entire remaining sum
by C(x exp(1/(4T^2))). The initial terms are polynomials and are
negligible compared with C(x). Thus both the odd relative error and
the complete even contribution are o(C(x)). This proves

    (V q_*)(iT) ~ -i xi^2 C(xi T)/2.

The estimate is not a truncation-window assertion. It controls every
angular index and both parity sectors. The M37 positive Taylor
construction proves R(is)/[-i A(s)]->1 and the stated logarithmic
order-1/3 growth. Replacing V by T adds an E_5 function because this
completed q_* is E_1. All polynomial corrections are negligible.
Since beta xi=b, the second formula in (6.3) follows, including its
xi^(1/3) subleading coefficient. At the inner radius, F#(iT) is
exponentially smaller than F(iT), so Re_#F and the finite correction
give the first formula. Both loads are eventually nonzero on that ray,
as needed to take logarithms.

## 6. Optional central range and the physical boundary of the result

For l>=2 the actual Im tau_l is nonzero by the full annular range
argument. Let p_l be the finitely supported coefficient sequence of P.
Then

    c_l^*=p_l/Im tau_l-i q_(a,l)^*

is rapidly decreasing: its real part has finite support and the other
part decreases factorially. Direct multiplication gives

    Im c_l^*=-q_(a,l)^*,
    Im(tau_l c_l^*)=p_l-Re tau_l q_(a,l)^*=-q_(b,l)^*.

At l=1 the actual tau_1 is real and B_1=tau_1 A_1 is exactly the
required compatibility. The normalized outgoing radial expansion with
these smooth inner coefficients gives the stated isolated m=1 field.
This is the full infinite isolated-central trace condition, not merely
the necessary E_2 growth test. It does not establish any other load
sector or physical first-order identity.

Taking the exact first 84 coefficients of the actual loads is a valid
mathematical choice of finite data, defined by their weighted integrals.
It requires neither using interval centers as exact values nor
certifying those integrals again. It matches any valid enclosures of
that prefix, while the constructed later defect coefficients vanish.
The actual Green compatibility supplies the optional l=1 condition.

The missing condition is expressly q_R^*=Q(K_R,L_R,P_R) for the fixed
physical first-order fields, including their prescribed plane residual.
Choosing q_b^* by output completion does not prove that condition. The
countermodel therefore refutes only the proposed inference from finite
data, large carriers and the output multiplier alone. It is not an
obstacle pair, physical first-order continuation, or proof that the
actual N has polynomial growth.

The earlier actual-load sign evidence is motivational and is not a
premise of the universal load-countermodel theorem. The separate old
Mellin Rayleigh-sign issue and its preserved repair do not enter any
step reviewed here. No Mellin ratio representation is assumed.

The actual remaining task is to establish an appropriate paired-endpoint
representation for the six completed products (four for the even part)
and a nonzero combined contrast, or use another method to settle the
actual infinite sequence. The present results do not establish either
fact. The original unrestricted coefficient-one plane-wave obstacle
uniqueness problem remains unresolved.

All review writing is confined to `completed_defect_hostile_review/`.
Author sources and earlier frozen artifacts were not changed. No native,
Git/GitHub, Goal, B, installation, account or publication action occurred.
