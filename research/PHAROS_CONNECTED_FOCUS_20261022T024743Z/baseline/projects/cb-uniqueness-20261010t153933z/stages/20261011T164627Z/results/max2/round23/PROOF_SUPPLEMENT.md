# Independent completion of the whole off-solution proof

This supplement is part of the proof, not advice to a later author. All
five predecessors are accepted facts: 3a277d1db76a1842 supplies the exact
two-branch Goursat identity, derivative and delayed indicial calculation;
652aba28e912217b supplies the complete first-wall operator and full forced
Schur equivalence; 11da2d95328e9c19 supplies the fixed joint map and its
complete covariance; d4f96bc7e23da36d supplies ordered differential right
division, uniqueness, forcing, and the stated symbolic scalar rows;
c3b12ad171482057 supplies each existing formal cone column and separation
of its later true kernels. The manuscript below is carried in full, with
only the three integer-gap-index typos corrected. Its author-status and
reading-history remarks describe its round22 snapshot, not an additional
premise or a verdict on the present submission. No exposed advice or
unverified prior probe is used as a mathematical premise. The proofs
here strengthen the explicit justification of its nonlinear clauses.

## A. Formal domain, source, and the original branch pair

All linear constructions take place in the ring of formal transverse
series with trigonometric-polynomial coefficient functions. Products of
angular differential operators always include differentiation of these
functions. Fact3a277d1db76a1842 identifies G as the unique formal solution
for its prescribed two pure axes. The definition M_a h=-S h|_(x=0)
therefore gives G h-G M_a h=S h for every supplied h. The branches have
the same ordered A,B, and their finite-q equations follow from inserting
Yplus=F x^q exp(q chi_plus), respectively Yminus=F y^q exp(q chi_minus),
in 4Y_xy+(A+B L)Y=0. In this substitution
F^(-1)L F=kappa^2[partial_theta^2+2i sigma m partial_theta+1/4-m^2]
and 1/4-m^2=-b(q+1)(q+2); these are exactly all the terms printed
in Q_q. Thus the branch formulas in the statement include every finite-q
angular and mixed term, without needing a transposition when a is nonzero.

The leading wall quotient is exp(2i q alpha)=1 because q is divisible
by3 for each of the two stated angles. Removing that constant before
formal logarithms makes the logarithmic quotient identity unambiguous.
In differentiating it, delta h=q h varphi, delta C_f=qS(h varphi)|wall,
and delta Y_f=qZminus. Hence

    delta v_f=q[S(h varphi)|wall-v_f Zminus]/Y_f,
    delta Bcal=(1/q)delta v_f/(1+v_f).

This proves the full off-zero derivative, not only its zero-residual
specialization. Every quotient used here has a specified invertible
formal unit after its leading monomial is removed.

The forced equivalence in fact652aba28e912217b is
h=HPh+UEh and Gamma Eh=Sigma Ph. Conjugating in the exact order of
fact11da2d95328e9c19 and applying the full right factorization of
factd4f96bc7e23da36d yields the claimed equations for rho_f'. All
forcing characters remain in U' and Gamma'; N is applied only after
the low compatibility equations have been retained. This also proves
the three-degree final-cutoff delay. Applying the same linear identities
to h0' and subtracting proves the three inherited-state equations.
There is no compatibility hypothesis on h0' besides its permitted
axis domain. Finally Dcal e=0 at the existing origin, so its entire
residual is -R'e. This proves the sign and presence of R'e, including
all its rows, in the equation for w.

For later degree d=q+s on this one column, the physical frequency is
sigma m+nu. Since |nu|<=rs/3,

    mu(q+s)-|sigma m+nu|
       >=mu(q+s)-m-rs/3>=delta s,
    mu(q+s)+|sigma m+nu|>=mu(q+s)>=sqrt(b)(q+s+1).

Their product proves the lower bound in the statement and legitimate
inversion on the cone. An independent periodic kernel at that later
degree lies outside this earlier cone, by factc3b12ad171482057. Thus
the construction neither removes nor divides those other seed inputs.

## B. The off-zero delayed diagonal, proved before averaging

Let x be any positive resonant log, and solve Q0 Bcal[f]=0 with P0 f=x.
The unshifted coefficient diagonal is 2i sin(s alpha), from the
leading two wall rotations. This is nonzero on each nonresonant
character and independent of all coefficient values. Induction in
degree therefore defines f(x) uniquely, with each coefficient a
finite differential polynomial in earlier resonant coefficients and
fixed model data. Differentiating this triangular construction defines
the derivative of f(x) on any positive resonant variation.

For a resonant monomial v(theta)z^p, fact652aba28e912217b's indicial
calculation gives

    [E(vz^p)]_(p+1)=[E(vz^p)]_(p+2)=0,
    [E(vz^p)]_(p+3)=-gind_p T_p v.

These are identities for an arbitrary coefficient v, not equations
which assume T_pv=0. A direct reason for the gap-two vanishing is
that its integrated trace is proportional to
omega(1-omega^p)(k^2+L)v/[4(p+1)]; omega^p=1 on this character.
There is no gap-one wall or integral term. The quartic wall and the
linear term kappa(x+y)L in the potential give the displayed gap-three
coefficient; the cosine wall first enters the next gap.

For the leading p=q,F input this shows that the degree-one and
degree-two inhomogeneous terms of Bcal vanish. The Q0 equations
then force f1=f2=0. The coefficient f3 is resonant and has zero
unshifted wall character. The remaining degree-three term is the
indicial residual of the leading Fz^q, which vanishes because
T_qF=0. The degree-four and degree-five residuals vanish by the Q0
equations themselves. Consequently

    Bcal[f(x)]=O(z^6), v_f=exp(q Bcal[f(x)])-1=O(z^6)

for every x, with no assumption that its degree-six or higher
residuals vanish. In particular [Glog(x)]_3=0 identically.

Vary a resonant coefficient x_s by varphi_s, with s>0 divisible
by3, keeping its earlier resonant values fixed, and write p=q+s.
The full induced variation of f begins at s. Its degree-s axis
variation is qF varphi_s z^p. Since f1=f2=0, background multiplication
exp(qf) changes this leading variation first at degree p+3.
The intervening nonresonant variation coefficients are determined by
their retained Q0 equations. The displayed gap-one and gap-two
identities imply that these induced coefficients vanish at s+1,s+2.
Any extra background contribution at p+3 is itself resonant; its
unshifted trace vanishes because omega^(p+3)=1. Thus none of these
background terms changes the first delayed coefficient at s+3.

In the exact off-zero derivative, the term v_f Zminus/Y_f starts
at s+6, and (1+v_f)^(-1)-1 starts at6. Both are absent at s+3.
A positive-degree coefficient of the remaining quotient unit or
of the wall reparametrization can affect this row only by acting
on an earlier output coefficient. The outputs before s+3 are zero
after the two Q0 rows are imposed, including the unshifted resonant
row. This establishes the absence of such corrections directly
off the zero. No tangent-at-a-solution premise has entered.

It remains to track constants. Pulling the E-row back to the t wall
multiplies its leading coefficient by exp(i(p+3)alpha). Division
by F exp(-i q alpha)t^q gives the factor exp(i(s+3)alpha)
because exp(2iqalpha)=1. Since

    F^(-1)T_pF=A_(q,s),
    -exp(i(s+3)alpha)gind_p
        =-i exp(i s alpha)kappa zeta p/[4(p+1)(p+2)],

the unphased delayed coefficient is exactly the one in
fact3a277d1db76a1842. The phase Theta at output s+3 is exp(-i s alpha).
It therefore leaves c_(q,s)A_(q,s) at every formal x. At s=3
this determines the coefficient x3 through row6, while the row3
origin compatibility is already zero. This proves the claimed
diagonal including the first positive resonant index.

The same argument and triangular grading show that R(x) has no
entry of degree gap zero or negative and that its first possible
gap is3. Each of its entries is a finite angular differential
operator. It follows that Psi(R(x)) and its ordered derivative
are well-defined coefficientwise even off zero.

## C. Exact nonlinear averaged forcing and right uniqueness

At each transverse cutoff, each coefficient of Glog(x0+t v0)
is a polynomial in t: formal logarithms, exponentials, and the
nonresonant triangular inverse use only finitely many positive
degree factors. Polynomial integration gives the exact identity

    Glog(x0+v0)-Glog(x0)
                   =[integral_0^1 DGlog(x0+t v0)dt]v0.

Both x0 and v0 have only positive resonant degrees. Section B proves
that the normalized matrix on the right has diagonal Dlog for every
t, hence also after integration. Its coefficients retain their full
x0,v0 dependence. Dropping the first output row is equivalent to
the original equation only after the bottom condition
[y-Glog(x0)]_3=0 is kept. No inverse is defined on a failed bottom
condition. Since Glog(x0)_3=0, it is equivalently y3=0 here.

For compatible y the full equation at the current x=x0+v0 is

    Psi(R(x))[Glog(x0+v0)-Glog(x0)]
                           =Psi(R(x))[y-Glog(x0)].

Equivalently, Psi(R(x))Glog(x)=Psi(R(x))y. In particular y=0
gives exactly the zero equation for the nonlinear preprocessed map.
This statement does not set the transformed right side to a fixed y
when y is nonzero. After J,Nlog, its matrix and source are precisely
M(x)Eav and M(x)Fav. Replacing the inherited source factor by the
one at x0 would change the source by

    [Psi(R(x))-Psi(R(x0))][y-Glog(x0)]

before normalization. In particular its old-residual contribution is
minus [Psi(R(x))-Psi(R(x0))]Glog(x0), which must be retained.

Right division by A_(q,s) is algebraic differential division. Its
leading angular coefficient kappa^2 is a nonzero scalar, so a
finite differential operator admits a unique quotient and a
remainder of angular order at most one. Descending earlier columns
as in factd4f96bc7e23da36d gives the full lower-matrix factorization
of Eav and of each other normalized matrix used in the statement.

For completeness, uniqueness does not require invertibility of an
angular pencil. If E=U1(Dlog-R1)=U2(Dlog-R2), where U1,U2 are unit
lower differential matrices and the R entries have order at most
one, write W=U2^(-1)U1. At the first differing lower gap of
W(Dlog-R1)=Dlog-R2, all shorter-gap differences have vanished.
Its entry says an order-at-most-one remainder difference equals
W_(s,t) A_(q,t). A nonzero differential W_(s,t) has product order
ord(W_(s,t))+2, since the top coefficient of A_(q,t) is kappa^2.
This is impossible. Induction proves W=I and R1=R2.

If M is unit lower differential, M E=(M U1)(Dlog-R1), already
in such a factorization. Thus its right remainder is unchanged and
its reduced source is (M U1)^(-1)M F=U1^(-1)F. This argument
applies pointwise to the coefficient ring containing x0,v0 and their
angular derivatives. It proves the nonlinear averaged invariance
with the complete Fav, including Glog(x0), not a linearization
surrogate. Since Psi(R)-I starts six degrees above its input, it
preserves the compatible output range, and its conjugates by J,Nlog
are indeed unit lower differential matrices. The last old output
required for a normalized cutoff is still three degrees higher.

The derivative of a noncommuting power R^j has the ordered sum
sum_(l=0)^(j-1)R^l(delta R)R^(j-1-l). Applying this term by term
to Psi proves the extra derivative term in the statement. It
vanishes at a zero only because it multiplies Glog(x), not because
Psi is a constant function of the state.

## D. Fixed-gap estimate and scalar coefficient checks

The full S integration of x^A y^B has denominator
4(A+1)(B+1) and total degree gain2. At a fixed input excess s
and fixed output gap d, all A+B are at least q+s, whence
(A+1)(B+1)>=q+s+1. All angular frequencies encountered from a
fixed finite input-offset set lie in another fixed finite set:
each wall or coefficient factor contributing at this cutoff has
bounded degree and bounded Fourier support. Each angular
derivative is therefore bounded independently of s on that set.
There are only finitely many integration paths at fixed d. An
l-fold integration costs O(s^(-l)); subsequent wall displacement
has at most floor((d-2l)/3) powers of s. This justifies the
integration bound in the manuscript, including nonsymmetric a
and every cosine and angular term.

In the unintegrated part, the only degree-three displacement units
are 1+iDt^3 on xi and 1-iDt^3 on ups. A coefficient at gap3j
can have j powers of s only by taking j of these quartic-wall
displacements. A background term of positive degree, a higher
wall term, or an integration reduces that highest power. This
gives the printed principal coefficient. A full Q0 Schur path
that leaves and returns to the resonant character has positive
gaps d_i whose residues modulo3 sum to a positive multiple of3;
therefore sum floor(d_i/3)<=j-1. Its inverse character diagonals
have fixed nonzero modulus. This bounds all such terms one power
lower, retaining both characters. On fixed finite offset sets the
leading coefficient is scalar times identity. Shifted input powers
(s+c)^j have the same top coefficient as s^j. The leading-symbol
composition rule and the formal inverse identity for sinh/arsinh
therefore prove the all-fixed-gap cancellation; no uniformity in
j or in a growing frequency set is gained.

For the scalar changed-state diagnostic, factd4f96bc7e23da36d
assertion3 gives for symbolic p and K=(k/kappa)^2
c3(p)=b/4+O(1/p) and c6(p)=-P3(b)p/9216+O(1).
Its assertion2 gives R1'(p)=O(p) and the complete cubic R3'.
These right remainders are scalar and independent of the input
frequency in this epsilon=a=0 subfamily. In the dimensionless
symbolic-origin row at degree p+6 the same exact reduced system
therefore gives

    b[(p+7)(p+8)-(p+1)(p+2)]c6(p)
                          =R1'(p+3)c3(p)+R2'(p).

The bracket is 12p+54. The first term on the right is O(p),
so R2'(p)=-bP3(b)p^2/768+O(p). A gap-d row gains kappa^(d+2)
on returning to physical variables, as in that fact's proof
section12. Hence c2=-kappa^8 bP3(b)/768 and
c3=-9kappa^11 b^3(b-1)/64 in the manuscript are the full row
coefficients for arbitrary fixed k,kappa, not a new root assumption.

At fixed actual q, all coefficients of exp(+/-q ell) at a fixed
background degree are finite and independent of the large input
excess s. In the derivative of the full changed residual, R1 terms
are O(s), R2 terms O(s^2), and R3 terms O(s^3). At gap6 only the
unshifted R2 term can contribute its quadratic leading part; at
gap9 only the unshifted R3 term can contribute its cubic part.
The local radial cross term is O(s), and in this scalar subfamily
there is no angular cross term. The multiplication term from
Rhat Eell is independent of s at fixed gap. The diagonal of the
current output row is exactly kappa^2 b(s+d)(2q+s+d+3).
Moving the lower input term to the other side gives precisely
c2/(kappa^2b)+O_q(1/s) at gap6 and
c3 s/(kappa^2b)+O_q(1) at gap9, with the signs in the statement.
For s>d, two copies of the selected unknown would have degree
2s>s+d; the row is therefore affine in it. This explains why
its derivative equals its actual affine coefficient while all
other inherited values stay fixed. It is not a statement of
independence of those physical values.

The complete manuscript follows and carries the exact current-state
equations, both source maps, every kernel and cutoff condition,
the scalar compensation and the all-degree formal invariance.
No external theorem is imported by this proof. All new arguments
are coefficientwise finite algebra and the stated large-excess
estimates from explicit finite formulas; no mathematical computation
was required for this submission.
