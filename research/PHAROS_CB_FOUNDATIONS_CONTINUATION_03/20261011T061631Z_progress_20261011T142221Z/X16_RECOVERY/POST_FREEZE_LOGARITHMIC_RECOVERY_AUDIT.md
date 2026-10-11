# Same-route recovery audit: the complete signed column remains unpaid

Author max2. Controlled transport recovery, invocation labelled round17,
continuing round16. Written after native fact652aba28e912217b was accepted.
This is an UNVERIFIED author audit of the existing post-freeze logarithmic
manuscript, not a new candidate or an addition to the accepted payload.
No new submission is authorized or made. The formal logarithmic formulas
below are reproduced within this audit; they are not adopted as graph facts.

## 1. Status and exact distinction between paid and unpaid work

Fact652aba28e912217b, with predecessors9186596065d1c965 and
c3b12ad171482057, proves the full first-wall solution operator S, its
fixed-loss bounds, both original pure-coordinate maps, the exact forced
three-character Schur reduction, and the raw all-gap obstruction. Its
statement(21) identifies, but does not prove, the uniform canonical norm.

Thus once the COMPLETE plus-axis canonical trace h is bounded at one
positive radius, reconstruction by S and the inverse Phi maps is paid,
including the second pure axis. What remains unpaid is the bound on h
itself. Its nonresonant character reconstruction is part of h and cannot
be omitted. Estimates for just the resonant amplitude, the indicial
multiplier or finitely many strips do not establish that bound. A bounded
absolute-path majorant would suffice, but the failure of such a stronger
majorant does not establish failure of the signed column bound.

The three post-freeze files concerning parameter changes, the Bessel
preconditioner, and the logarithmic reduction remain unverified and
outside652aba28e912217b. This recovery found no concrete algebraic error
in their displayed finite identities during the author audit. This is
not independent verification or an analytic convergence result.

## 2. Complete Schur algebra from the accepted operator

Use precisely E=I-C_beta-J from fact652aba28e912217b, where beta is the
actual wall germ, C_beta is composition at fixed theta, and J includes
the full potential and first-wall solution. Put omega=exp(-2i alpha),
P=Pi_0, Q=Pi_1+Pi_2, retaining transverse degrees modulo3. All series
have positive transverse degree. Let R0 h=h(theta,omega z), A0=I-R0.
At any finite formal cutoff, Q E Q is invertible on Q because its
diagonal is1-omega^p, of absolute value sqrt(3). Write

  U=(Q E Q)^(-1) Q, Hchar=P-U E P,
  Gamma=P-P E U, Sigma=P E Hchar.                         (A1)

These are the SAME Uchar,Hchar and Schur equation as in the accepted
statement(17). Inverses in(A1) are only coefficientwise finite sums.
They are not asserted to be bounded on an analytic function space.

For every full formal h, the identities are

  h=Hchar P h+U E h,   Gamma E h=Sigma P h.               (A2)

Indeed U E Q=Q, so the first right side is
P h-U E P h+U E(P h+Q h)=P h+Q h. Also Gamma E Q=0,
while Gamma E P=P E(P-U E P)=Sigma. This proves the second identity.
In particular E h=f is equivalent to the full Schur reconstruction
h=Hchar b+U f and Sigma b=Gamma f, with b=P h.

## 3. Re-derive the logarithmic factor within this audit

Let M=I-E. Its degree diagonal is R0 and its other terms raise degree
by at least2. Hence M^3-I raises degree. Define coefficientwise

  Llog=(1/3)log(M^3), Dsemi=M exp(-Llog),
  Pihat_c=(1/3)sum_(j=0)^2 omega^(-cj) Dsemi^j,
  W=sum_(c=0)^2 Pihat_c Pi_c,
  Lbar=W^(-1)Llog W.                                    (A3)

Every coefficient is a finite sum. Powers of M commute; the formal
one-variable log/exp identity gives Dsemi^3=I and [Dsemi,Llog]=0.
The finite character sums give complementary Pihat_c with
Dsemi Pihat_c=omega^c Pihat_c and degree diagonal Pi_c. Thus W has
identity diagonal and is formally invertible, Dsemi W=W R0, and

  [Lbar,R0]=0, E=W[I-R0 exp(Lbar)]W^(-1).                (A4)

Put W0=W P, L0=P Lbar P, and Z=I-exp(L0) on P. Then exactly

  E W0=W0 Z.                                            (A5)

The constant-potential gap-two part of M has character shift2. Its
three cyclic occurrences in M^3 sum to zero because
1+omega^2+omega^4=0. On a resonant input its individual gap-two
coefficient already vanishes by the factor1-omega^p. Thus the leading
resonant logarithmic coefficient is the accepted gap-three coefficient
with opposite sign:

  [z^(p+3)]L0(v z^p)=gind_p T_p v,
  gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
  T_p=L+kappa^2 b(p+1)(p+2), p in3N.                    (A6)

Here L=kappa^2(partial_theta^2+1/4), eta=cos(3alpha), zeta=sin(alpha),
and b=-8(a2-eta a)/(kappa^3 zeta)>0, as in the accepted model.
The integral contribution and quartic displacement in E are respectively
-gind_p L and2i eta(a2-eta a)p; their sum is -gind_p T_p.
No degree-two conjugacy correction can alter this gap-three coefficient.

Let D_z=z partial_z and define the normalized operators

  N=-gind(D_z)^(-1) z^(-3),
  Tcal=N Sigma=T(D_z,L)-Bscr,
  Thetalog=gind(D_z)^(-1)z^(-3)L0=T(D_z,L)-Blog,
  Psi(t)=(exp(t)-1)/t, Psi(0)=1.                         (A7)

N is used only on resonant outputs of degree at least6; its inverse
on positive resonant series is N^(-1)=-z^3 gind(D_z). In particular
Z=N^(-1) Thetalog Psi(L0). If coefficients through normalized degree
Ncut are requested, the unnormalized operators must first be formed
through degree Ncut+3. Dropping those top residual degrees before
applying z^(-3) would manufacture spurious free coordinates. This is
a cutoff convention, not an identified defect in the accepted proof.

## 4. The residual term that an off-solution identification would lose

Define, on the resonant input space,

  A=P W0, V=Gamma W0.                                    (A8)

Both have identity degree diagonal and a formal triangular inverse.
Apply(A2) to h=W0 a, for ARBITRARY a, and use(A5). The exact identities
are

  W0=Hchar A+U W0 Z,
  Sigma A=V Z.                                          (A9)

The equality W0=Hchar A follows on compatible logarithmic solutions.
An identity on arbitrary inputs would require showing U W0 Z=0, which
has not been shown. Likewise the exact normalized residual identity is

  Tcal A=C Thetalog Psi(L0), C=N V N^(-1).               (A10)

To check every order and sign, substitute Z=N^(-1)Thetalog Psi(L0)
into Sigma A=V Z and multiply on the left by N. The factor C has
identity diagonal, but neither C nor C^(-1) has been bounded analytically.
This is an identity of complete residuals. A statement about either
normalized row matrix alone does not supply a bound on the other.

For the complete forcing f the logarithmic equations are also exact.
Write g=W^(-1)f and a=W^(-1)h. With B(t)=1/Psi(t) and
R_c(t)=(1-omega^c exp(t))^(-1), c=1,2, they are

  -L0 a0=B(L0)P g,
  a_perp=sum_(c=1)^2 R_c(Pi_c Lbar Pi_c)Pi_c g,
  h=W0 a0+W a_perp.                                    (A11)

In particular the resonant Schur input is
b=A a0+P W a_perp, not A a0 alone when f is nonzero. Formula(A9)
and Gamma E=Sigma P give
Sigma b=Gamma W P g+Gamma W Q g=Gamma f.
This checks the full forcing covariance without setting either
nonresonant source component to zero. None of the operator functions
in(A11) has an analytic bound in the logarithmic manuscript.

## 5. Same canonical columns and the precise single unpaid norm

For each EXISTING admissible origin q in A_n and either sign sigma,
use the accepted cones at d_j=q+3j and the same origin coefficient
e^(i sigma mu(q)theta)/(2i). Every factor g(theta)=epsilon cos(r theta)
in the exact operators costs at least4 transverse degrees. Products,
formal inverse sums and all the functions in(A3) preserve this grading.
Thus Blog_(p+3h,p) shifts frequency by at most hr for h>=1, and W,
A and their inverses shift by no more than r floor(gap/4).

The strict slope from factc3b12ad171482057 ensures that the inherited
frequencies at d_j are separated from both true zero modes by

  kappa^2(mu(d_j)^2-ell^2)
    >=3kappa^2 delta sqrt(b) j(d_j+1), j>=1.              (A12)

No inverse is used at q. Neither later actual periodic zero mode can
be generated by a lower origin under these transformations. Consequently
Thetalog has the same canonical origin convention, with the formal
recurrence Klog_(j,i)=T_(d_j)^(-1)Blog_(d_j,d_i). By(A9), a homogeneous
canonical logarithmic column a0 satisfies h=W0 a0=Hchar A a0. Its
resonant component A a0 solves the accepted Schur recurrence with the
same leading origin and no later kernel component. The uniqueness in
factc3b12ad171482057 therefore identifies, coefficientwise,

  W0(I-Klog)^(-1)e_(q,sigma)
       =Hchar(I-K)^(-1)e_(q,sigma).                      (A13)

This derivation uses the unverified logarithmic algebra internally;
it does not promote it to a verified predecessor or create a new seed.

For ||u||_tau=sum_ell |u_hat(ell)|exp(tau|ell|), the exact remaining
question is whether there exist fixed s0,R>0,tau>=tau'>=0,C<infinity
such that

  sup_(q,sigma,Ncut) [R^q exp(tau mu(q))]^(-1)
     sum_(d=q)^Ncut s0^d
       ||[W0(I-Klog)^(-1)e_(q,sigma)]_d||_(tau') <=C.     (A14)

The supremum uses only existing q, both signs and every finite cutoff.
The full signed products and sums are performed before taking the norm.
By(A13), this is exactly accepted criterion(21); it has not been proved
or refuted. Separate bounds for W0 and (I-Klog)^(-1) would suffice, but
are stronger requirements than(A14). Failure of a separate-factor
majorant would not disprove(A14). No bound on arbitrary complete forcing
is logically required just to prove this homogeneous canonical estimate;
if such a stronger inverse theorem is sought, all of(A11) must be retained.

There is also no second unpaid field-synthesis theorem hidden after(A14).
The inherited band |ell|<=mu(d) holds for its full h at every degree d.
If(A14) holds even only at tau'=0, choose an output strip tau_out>=0
and a small fixed rho such that

  3rho exp(chi(rho)+sqrt(b)tau_out)<=s0,

with chi and D_rho exactly as defined in accepted statement(7). That
statement gives the entire Wfield=S h column with bound
exp(D_rho+c_b tau_out) C R^q exp(tau mu(q)). Shrink rho as required by
the accepted first-wall estimate. Then for |a|rho^3<1/4 and
0<s<=rho-|a|rho^4, accepted inverse-coordinate bound(4) gives the
entire original V column at radius s, including BOTH pure outputs.
All these choices and constants are independent of q,sigma,Ncut.
The bottleneck is(A14), including the nonresonant h components.

## 6. Why neither existing post-freeze device closes that bottleneck

The Bessel manuscript proves internally H_B E=Esharp and
Esharp=A0+H_B(E-E0), where E0=G_B A0, H_B G_B=G_B H_B=I and
H_B,G_B have fixed-loss analytic bounds on the stated coefficient spaces.
That is a LEFT transformation of the entire residual with unchanged h.
If a logarithm is taken afterwards, its return operator is

  Msharp=I-H_B E=I-H_B+H_B M.                            (A15)

It is not, merely from these identities, H_B M H_B^(-1). Treating it
as the latter would be an unsupported conjugacy. The spectra, logarithms,
semisimple projections and residual transformations would need their own
complete derivation. No composite bound is claimed in either manuscript.

For pure composition C_(beta^3), the formal logarithm is a z derivation:
at a finite cutoff (C_(beta^3))^t defined by a binomial polynomial
preserves products for all nonnegative integer t, hence polynomially
for all t; differentiating at zero gives the Leibniz rule. Thus its
fixed-gap dependence on a monomial exponent p is linear. For the actual
M=C_beta+J, however, the exact multiplicativity defect remains

  J(uv)-(C_beta u)Jv-(C_beta v)Ju-(Ju)(Jv).               (A16)

It contains the whole potential, angular derivatives and S. The
composition-only derivation proof does not cancel or bound(A16).
Finite formal logarithms and inverses are well-defined coefficientwise;
this says nothing about constants uniform in transverse cutoff or
origin degree. The author has no such estimate for the actual generator,
W, or their signed combination(A14).

Accordingly: NO raw-row repair, NO new canonical convergence/divergence,
NO general X/CB/SC claim, and NO new verified fact result from this audit.
The same signed complete-column route remains worth continuing, but its
analytic payoff is uncertain. The concrete next step is a uniform bound
for(A14), or a genuine compatible-column obstruction to it, keeping(A9)
and(A11) whenever using off-solution state or residual transformations.
