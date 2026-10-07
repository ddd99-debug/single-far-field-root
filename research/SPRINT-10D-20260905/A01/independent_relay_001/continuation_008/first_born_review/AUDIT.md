# Independent full audit: actual first-radiation reduction

Reviewer: final_scope_audit, A-only GPT-6 Astra/ultra under
`A_INDEPENDENT_RELAY_V1_20260908`.

Final author proof SHA256:
`e4a4996bea7b595e845a96c51c01cba68f75a4adfc72a257c09ec5eb595d076c`.
Final statement SHA256:
`b7a0a807a060b963dd86518518a75cf046d80825b0de71bd92381292d2d3ee86`.
Author manifest SHA256:
`ccd43390f32ca32bd5527acc0ce6854e25edd4efee3eb508c8ae05e54a668886`.

## Verdict and actual review scope

No mathematical error or missing load-bearing argument was found in the
frozen statement. No author repair is required by this review. In particular
the A5/A7 improvement is an exact bootstrap on the actual equation; the
shifted triple-factorial scale and forward growth constants are correct;
the actual even-load remainder retains all standing-times-E7 products;
and the reflected-ray countertest includes the entire shifted angular
kernel. It does not assume the actual reflected asymptotic that remains
unproved.

I read the entire initial 473-line draft, preserved its exact bytes under
SHA `79d04e96eece7a7416ba83ad8be684e0a48fc5c9df6825dc817ca64f14f112cf`,
and then examined the final difference and the entire frozen statement.
The final change adds the complete forward proof for (G_R^0)# in Section 5;
it does not turn the ensuing suggestion of outer dominance into a theorem.
Both versions are retained in the snapshots, with separate bindings.

The complete carrying mathematical texts are those bound in the author
manifest: the M33 infinite first-order construction and full tail note,
the M35 actual/standing decomposition, M37 output transfer, M40 completed
channel reduction, and the frozen localized Mellin--Gegenbauer theorem.
I had just read all of those complete main proofs during the immediately
preceding localized-transfer audit; their exact unchanged bytes have now
been checked and separately copied into this review's dependency snapshots.
Their conclusions are used as proved mathematical lemmas, not as prior
verifier verdicts. The full M34 range text and endpoint-boundary note are
also preserved as scope dependencies; no new range theorem is derived here.
This new audit independently derives all the Born-specific steps below.

No native verifier, Git operation, publication, B action, install or new
model was used. The only new computation was a small independent Fraction
program written in this review directory, described in Section 8.

## 1. Normalization and the complete real/imaginary system

All quantities are the fixed M33 ones: k=1, d=e_z and the first two
positive j_1 roots a<b. No radius or first-order load is retuned. The
standing convention nu and the actual bounded solution S remain fixed.

Starting with the undivided M33 row,

    [e_l+d_l delta_l+d_(l-2)delta_(l-2)]S_l
      -d_(l-2)delta_(l-2)S_(l-2)
      -(1+d_l)delta_l S_(l+2) = r_(l-2)-r_l,

put p_l=(-i)^l and S_l=p_l s_l. Since p_(l-2)=p_(l+2)=-p_l,
both off-diagonal terms indeed change to positive signs. Also
r_l=p_l R_l, so the right side becomes -(R_(l-2)+R_l).
This checks every sign of (1.3), rather than importing a guessed
first-order perturbation of H inverse.

With tau_l=nu_l+eta_l+i t_l, one has exactly

    e_l=e_l^0+eta_l-eta_(l-2)+i(t_l+t_(l-2)),
    R_l=Delta_l/2-eta_l j_l(a)/2+i t_l j_l(a)/2.

The imaginary diagonal coefficient is consequently
[(1+2d_l)t_l+(1+2d_(l-2))t_(l-2)]. Together with the two shifted
coefficients this is precisely Q_t in (1.5). Writing s=x+i z gives
the displayed real part (e^0+eta-eta_prev)x-Q_t z and imaginary part
(e^0+eta-eta_prev)z+Q_t x, with the stated source signs.

These identities are required only in a sufficiently large tail where
the comparison denominators are defined and have the proved geometric
lower bound. Finite extensions change only finite sequences, which
belong to every A_r. They are not changes to the actual solution or nu.

## 2. Exact A5/A7 bootstrap

The radial difference is

    tau_l-nu_l=Delta_l/[j_l(a)+i y_l(a)].

Therefore

    eta_l=Delta_l j_l(a)/|h_l(a)|^2 in A4,
    t_l=-Delta_l y_l(a)/|h_l(a)|^2
       =v_l/[1+(j_l(a)/y_l(a))^2].

Here v is A2 and j/y is A2. Since the latter is real on the physical
tail, its squared denominator is at least one, and

    t_l-v_l=-v_l (j_l(a)/y_l(a))^2
                       /[1+(j_l(a)/y_l(a))^2] in A6.

In particular t-v is A6, not merely A4. This sharper estimate is the
reason the imaginary residual after I is A7.

M35 gives s-s^0 in A3 with real s^0. Thus x is A1 and z is A3.
Subtracting e^0 s^0=-(Delta_prev+Delta)/2 from the real equation gives

    e^0(x-s^0)
      =(eta_prev j_prev+eta j)/2
        -(eta-eta_prev)x+Q_t z.

The three terms are A4*A1, A4*A1 and A2*A3, respectively. Fixed
shifts and division by e^0 preserve these classes. Hence x-s^0 is A5.

Define I by the exact formula in the candidate. It is A3. Subtract its
equation from the imaginary row to get exactly

    z-I = -Q_t(x-s^0)/e^0 -Q_(t-v)s^0/e^0
          -[(t-v)_prev j_prev+(t-v)j]/(2e^0)
          -(eta-eta_prev)z/e^0.

The four classes are A2*A5, A6*A1, A6*A1 and A4*A3. Each is A7.
There is no inverse-operator remainder omitted here: this is a direct
identity in the exact infinite solution, whose needed initial bounds
were already proved. It covers both parities simultaneously.

The shifts in Y are also correct:
Y_l=S_l-S_(l+2)=p_l(s_l+s_(l+2)). If f_a and w_a are its normalized
real and imaginary sequences, then at the outer sphere

    f_b=(nu+eta)f_a-t w_a,
    w_b=(nu+eta)w_a+t f_a.

Inserting f_a=f^0+A5 and w_a=w_a^0+A7 gives all four statements of
(2.6). In particular the imaginary outer error consists of nu*A7,
eta*A3, t*A5 and (t-v)*A1, all A7. The real errors are A5.
The identity w_b-nu w_a=v f^0+A7 follows from the same exact product.

## 3. Dominant shifted term, constants and true forward growth

The real standing equation and the elementary large-degree Bessel
series give

    s_l^0 = C beta^l/(2l-3)!! [1+O(1/l)],
    C=xi/[2b^2(1-xi^2)]>0,
    v_l = a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)],
    e_l^0=-(1-xi^2)xi^(l-1)[1+O(1/l)].

All of these statements concern fixed radii, and their tails have fixed
nonzero signs. In Q_v s^0 the dominant term is the *shifted* one
2d_(l-2)v_(l-2)s_(l-2)^0. It is not v_l s_l^0. The ratios are

    s_l^0/s_(l-2)^0=O(l^-2),
    v_l/v_(l-2)=O(l^-4).

Thus the other diagonal v_(l-2)s_l^0 term is relatively O(l^-2),
and the unshifted-v terms are at least O(l^-4) smaller. The source
v_(l-2)j_(l-2)(a), after division by the dominant term, is a polynomial
factor times (a/beta)^l=xi^(2l); the unshifted source is smaller.
There are only the explicitly displayed finitely many summands in I,
so this accounts for its complete formula.

The prefactor calculation is

    (ab)^(l-2) beta^(l-2) = b^(3(l-2)),
    xi^(-l+1)=xi^-1 xi^(-(l-2)),
    2aC xi^-1/(1-xi^2)=2bC/(1-xi^2)=gamma_a.

Consequently chi_a^3=b^3/xi=b^4/a and (3.3) has exactly the stated
coefficient gamma_a d_(l-2) and the three denominators
(2l-7)!!(2l-5)!!(2l-3)!!. The two-step ratio of this expression is
O(l^-6), so I_(l+2) does not alter the leading coefficient.
An A7 error divided by this A3-scale nonzero main term is bounded by
a fixed geometric factor and a polynomial divided by (l!)^4, hence
is smaller than any inverse power. Thus this is an actual w_a
asymptotic, not merely an asymptotic for its chosen comparison.

For the outer correction, the ratio of v_l f_l^0 to nu_l I_l contains
the six odd factors

    [(2l-1)!!/(2l-7)!!] * [(2l+1)!!/(2l-5)!!]

in its denominator, and also d_(l-2), giving O(l^-7). This verifies
(3.4). The outer exponential base is xi chi_a^3=b^3.

For an independent check of the leading angular coefficient put n=l-2.
The exact leading coefficient of P_(n+2)'' is
3*2^n(5/2)_n/n!. Multiplying by d_n and the three shifted double
factorials simplifies to

    4^-n n(n-1)(2n-1)(2n+3)
           /[2 n!(1/2)_n(3/2)_n],

exactly (3.6). For n>=2 this is positive and differs from
4^-n/(n!)^3 only by a factor bounded above and below by fixed
powers of n+1. The integral degree is n, so no missing T^-2 factor
changes the exponential scale in this shifted formula.

At iT all terms of p_l P_l''(iT) have negative real phase. The full
finite Legendre lower powers multiply the leading one by a factor
between 1 and exp((n+2)/(2T^2)). With x=chi_a^3 T/4, a single term
n=floor(x^(1/3)) gives logarithmic lower bound
3x^(1/3)-O(log(x+1)), by the factorial estimate. For the upper bound,
absorb polynomial weights into exp(epsilon n), use
sum x^n/(n!)^3<=exp(3x^(1/3)), and then let epsilon decrease to zero.
The angular upper factor changes x to x exp(1/(2T^2)) and has no
effect on the normalized limit.

The actual relative coefficient error tends uniformly to zero on a
sufficiently high tail, and that tail has a common sign after evaluation
at iT. Its positive comparison dominates all finite polynomial terms.
This proves eventual nonvanishing and exactly the constants
3(b^4/(4a))^(1/3) and 3(b^3/4)^(1/3). No step evaluates W_R(-iT).

## 4. Exact phase decomposition and a complete remainder list

The involution Jf=f#(-t) fixes a series with coefficients p_l times
real numbers in the P_l'' basis. Thus the real/imaginary coefficient
split gives K=F+iW with JF=F, JW=W, F-K^0 in E5 and W-W^0 in E7.
The real radial transforms commute with this involution and reflection;
the triangular B map and multiplication by 1-t^2 preserve parity.

The radial errors can be checked without symbolic shorthand:

    C-mu=-j/(R^2 y |h|^2) in A4,
    Jrad-Jrad^0=-j^2/(R^2 y^2 |h|^2) in A6.

The notation Jrad here distinguishes the radial imaginary DtN symbol
from the phase involution J. It has A2 coefficients. Similarly

    -i/h=(-y-i j)/|h|^2

shows that the plane-residual phase-preserving error has coefficients
(2l+1)i^l j^2/(R^2 y |h|^2) in A5, while the imaginary-part error has
coefficients (2l+1)i^l j^3/(R^2 y^2 |h|^2) in A7. This verifies
(4.3)--(4.5), including their signs and orders. Finite extensions
are harmless polynomials; they are retained in the appropriate errors.

The complete actual identity is

    H=D K# + i Q K# + G,
    H_F=D F# + Q W# + F^p,
    H_W=-D W# + Q F# + W^p.

It follows directly from P=(C+iJrad)^(0)((1-t^2)K#)+G and
L#=(C-iJrad)^(2)K#. For J-fixed Z, Im_# Z is odd and
Im_#(iZ)=Ev Z. Expanding KH with these components gives the six terms
in (4.7), with exactly the displayed signs. In particular the two
commutator terms do not have the same sign.

Here is an explicit expansion that checks all retained error types in
Theorem 4.1. At one radius write

    A=K^0, B=W^0, e=F-A (E5), w=W-B (E7),
    g=G^0, u=F^p-g (E5), h=W^(p,0), v=W^p-h (E7).

The A_s bounds also hold in their respective displayed angular bases.
The differences D-D^0 and Q-Q^0 gain A4 and A6 on the coefficient
they act on; Q itself gains A2. D and D^0 preserve the input class.
These facts follow from the radial symbols and the full B parity-tail
closure, not from pointwise multiplication of angular coefficients.

Before the common -Ev/kappa, the entire difference from (4.8) has
the following potentially large terms:

    -A D(w#),
    -A (D-D^0)(B#),
     w D(A#),
     A Q(e#),
     A (Q-Q^0)(A#),
     A v,
     w g.

Each has one explicit standing E1 factor or its real radial transform,
times an E7 function. For example (D-D^0)B# is A4*A3=A7, Qe# is
A2*A5=A7, and (Q-Q^0)A# is A6*A1=A7. The other terms of the finite
expansion are E3. More explicitly they are composed of

    -e D(B#), -e D(w#), B D(e#), w D(e#),
     B(D-D^0)(A#), e Q(A#), e Q(e#),
     W Q(W#), e h, e v, B u, w u.

For instance B(D-D^0)A# is E3*E5, W Q W# is E3*E5, and eQe# is
E5*E7. Each lies in E3 by the ordinary product growth bound. This
list accounts for every term and includes the actual plane residual.
Applying # or reflection keeps all sequence classes; expanding Ev of
each product produces at most its reflected partner, with the same
explicit standing family and its conjugate/reflected radial transforms.

This also explains why arbitrary fixed low comparison modes cause no
gap: their polynomial errors are E7, but their products with standing
functions are retained, rather than incorrectly put in E3 alone.

The real output V preserves E3. Since (T-V)q_a is E5 by the complete
M35 output estimate, applying Pi and the two-radius contrast gives (4.9)
with V still acting on each *completed product*. All such products are
entire of exponential type, so the localized transfer theorem applies.
No factorization V(UV)=V(U)V(V), nor a sector bound for the retained
standing-times-E7 terms, follows or is used.

## 5. Added frozen plane-residual asymptotic

The final version's new claim is also correct. After # the large-degree
coefficients of G^0 are

    -(2l+1)(-i)^l/[R^2 y_l(R)].

Use -1/y_l=R^(l+1)/(2l-1)!![1+O(1/l)], and the exact identity between
the leading Legendre coefficient c_l and the denominator,
c_l/(2l-1)!!=1/l!. At iT their main phases are positive and their
sum is

    R^-1 sum (2l+1)(RT)^l/l! = (2T+1/R)e^(RT).

The all-index angular upper factor exp(l/(2T^2)) changes the weighted
Poisson sum by a relative O(1/T); this can be seen by differentiating
exp(mu(e^s-1)) with mu=RT and s=1/(2T^2). The O(1/l) coefficient
error gives O(1/T) relatively on [mu/2,2mu], while exponential Markov
bounds control both complementary tails with the same angular weight.
Fixed exceptional modes contribute only a polynomial. Thus

    (G_R^0)#(iT)=2T e^(RT)[1+O(1/T)]

with all tails included. This is one factor's asymptotic; it does not
settle W_R^0 in the reflected sector or establish the suggested dominance
of its product with that plane factor.

## 6. Exact shifted-kernel reflected countertest

The test starts at l=4, so n=l-2>=2 and all shifted double factorials
and d_n are positive. Its angular identity is the lambda=5/2 version,
not the lambda=3/2 output identity:

    P_(n+2)''(t)=3(5)_n/n! E[t+u sqrt(t^2-1)]^n,
    dmu(u)=8/(3pi)(1-u^2)^(3/2)du,
    E u^(2r)=(1/2)_r/(3)_r.

The normalization integrates to one. The generating series follows
from the same beta expansion, using
(5)_(2r)(1/2)_r/[(2r)!(3)_r]=(5/2)_r/r!, so the identity holds for
every n and all complex t, independently of the square-root choice.

Put B_*(z)=sum z^n/[n!(1/3)_n(2/3)_n]. The exact triplication identity

    (3n)!=3^(3n)n!(1/3)_n(2/3)_n

shows B_* is the average of the three exponentials
exp(3 omega z^(1/3)), omega^3=1. The sum is single-valued. The three
positive beta distributions in the proof have moments

    (1/3)_n/(1/2)_n,
    (2/3)_n/(3/2)_n,
    (1)_n/(3/2)_n,

respectively. Thus applying P_7(theta), theta=z d/dz, to their averaged
B_* gives H's coefficient

    P_7(n)(1)_n/[n!(1/2)_n(3/2)_n^2].

Independently, the coefficient needed after the angular integral is

    d_n(5)_n/[n!(2n-3)!!(2n-1)!!(2n+1)!!].

The exact identities

    (2n-3)!!(2n-1)!!(2n+1)!!
       =8^n (1/2)_n^2(3/2)_n/(2n-1),
    d_n(2n-1)(5)_n/(1/2)_n
       =P_7(n)(1)_n/(3/2)_n

make these coefficients equal after the argument is divided by 8.
Here

    P_7(n)=n(n-1)(2n-1)(n+1)(n+2)(n+3)(n+4)/48.

It has zeros at n=0,1, so extending H's sum to all n>=0 creates no
extra low mode. The phase p_(n+2)=-(-i)^n supplies the sign -3 gamma.
This proves the whole integral formula (6.6), including its factor 8,
all angular lower powers, and the extra third beta variable. Compact
integration and polynomial differentiation commute with the locally
uniform entire series.

For z=-r, r>=0, the cubic roots have arguments pi/3, pi and 5pi/3.
Their maximum real part is r^(1/3)/2. Polynomial differentiation of
the exponential changes only a fixed degree-seven polynomial in
r^(1/3); the beta product lies in [0,1]. Therefore

    |H(-r)|<=C(1+r)^(7/3)exp((3/2)r^(1/3)).

There is no division by a beta variable near zero in this estimate.
For positive arguments the corresponding bound has 3 in the exponent.
At t=-iT, choosing sqrt(t^2-1)=-i sqrt(T^2+1) gives precisely the real
interval in the author's proof: its negative endpoint has modulus
chi^3 T/4[1+O(T^-2)] and its positive endpoint is O(1/T). The compact
angular integral consequently has reflected limsup at most
(3/2)(chi^3/4)^(1/3).

For W_1-W_0 at -iT, p_l P_l'' has phase -(-1)^l, so the new
factor (-1)^l/l makes *every* summand negative real. The positive
comparison from Section 3 has only the additional polynomial divisor l.
Its full-tail logarithmic limit is still 3(chi^3/4)^(1/3). This is
strictly larger than the bound for W_0, so W_0 cannot cancel the
difference for large T. The second limit in (6.2) follows. At iT both
original sequences still have their common forward logarithmic limit.

This is an exact counterexample to inference from the relative O(1/l)
coefficient asymptotic alone. It is deliberately *not* an A7 perturbation
of the actual explicit I. It does not disprove the possibility of using
the full actual formula together with its A7 error to prove a reflected
estimate. The author correctly preserves that stronger available input.

## 7. Exact unresolved point

The actual I is now an explicit expression in real Bessel quotient
symbols with a rigorously smaller A7 imaginary error. That is real new
information about the same fixed physical first-order solution.
It is stronger than replacing the actual radiation by freely selected
coefficients with an O(1/l) relative error.

However, the actual reflected-sector expansion of this full I and its
real DtN transforms has not been proved. Nor has it been shown uniform
under the completed-product transfer integrals, or that the final
two-radius and # contrast is nonzero. The seven retained error types
above include products with positive exponential type. No proof here
makes them small merely because their other factor is E7.

Consequently the result is a complete scoped reduction and exact
countertest, not an actual N nonrange proof, nonlinear equal-data family,
physical same-plane-wave obstacle counterexample or unrestricted
uniqueness theorem. The original Goal remains open.

## 8. Independent computation and artifact provenance

I independently wrote `exact_shifted_kernel_checks.py` in this review
directory, without importing the author's checker, and ran it once using
the existing Rethlas interpreter with `-B -X utf8`. It exited zero.
Its Fraction checks compare every coefficient of the complete
P_(n+2)'' polynomial with the angular moment identity for n=0,...,40;
check the factor-8 H kernel and the leading coefficient for n=2,...,40;
and check the cubic root-filter coefficients for n=0,...,40. All 160
finite checks passed. The source SHA is
`e50b53f665b735d8c423d0da886b095a69c0e384a018005051f20e45bcd45d4b`.

Separately, I read the author's complete checker source and its recorded
184-check output (47 leading weights, 47 P_7 identities, 41 Gegenbauer
normalizations and 49 triplication identities), whose hashes agree with
the author freeze manifest. I did not rerun that second program. The two
programs and outputs are distinct; neither finite computation is used as
a substitute for the all-index identities, infinite-tail estimates or
growth proofs supplied above. No old Arb computation was repeated.

`FROZEN_SOURCE_BINDING.json` binds the exact author packet and complete
dependency snapshots. `INITIAL_SOURCE_BINDING.json` preserves the earlier
draft separately. `DRAFT_TO_FROZEN.diff` records the final author change.
`REVIEW_MANIFEST.json` binds this review's final artifacts. This is an
independent review only; it does not claim that a fresh native check has
been run or completed.
