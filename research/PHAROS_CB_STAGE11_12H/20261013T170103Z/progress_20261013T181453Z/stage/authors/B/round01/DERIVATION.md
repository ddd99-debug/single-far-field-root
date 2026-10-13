# Remaining geometry after the complete simple-zero candidate

Author stage11b; PHAROS; AUTHOR_UNVERIFIED. This file contains continuing
derivations, not accepted predecessors of STATEMENT.md/PROOF.md. The latter
are the complete first scoped object saved at17:40UTC.

## 1. Reduced odd denominators: the first row fixes a germ

Keep the exposed orthogonal actual-pair entrance and un-divided operators
T_j z=tau z'+[tau'/2+(j+1)delta]z of the full proof. At a simple zero put

    delta(s0)/tau'(s0)=-P/(2Q),

where P,Q are coprime positive odd integers and Q>=3. For an actual local
origin n, accepted simple-zero arithmetic requires Q dividing n+1 and
alpha_n=[P(n+1)/Q-1]/2 in Z_{>=0}. The homogeneous exponent for the first
forced unknown at j=n+2 is

    alpha_(n+2)=alpha_n+P/Q,

which is not an integer. This matters: the complete degree n+4 forcing
does not have a local resonant scalar obstruction in this case.

Here is the complete smooth-germ inverse, so that this claim does not
discard the source. Write tau=t b(t), b(0)!=0, a_j=tau'/2+(j+1)delta,
beta=-a_j(0)/b(0), c(t)=[a_j(t)/b(t)+beta]/t, and
gauge mu_j(t)=exp(integral_0^t c). Then x=mu_j z satisfies

    t x'-beta x=g(t),  g=mu_j f/b,

for the entire smooth forcing f=-Rraw_n[A]/K_(n+2), including all wall,
frame and k^2 terms in PROOF.md sections3--4. For an integer N>=0 with
N>beta, write g=sum_(r=0)^N g_r t^r+t^(N+1)H(t). The unique smooth
solution is

    x=sum_(r=0)^N g_r t^r/(r-beta)
        +t^(N+1) integral_0^1 u^(N-beta)H(ut) du.       (1.1)

All denominators are nonzero. The integral and every derivative converge,
and integrating the u derivative proves t x'-beta x=g. A homogeneous
solution is a constant times |t|^beta on each side; no such nonzero
solution extends smoothly when beta is nonintegral. Hence both side
constants are fixed by smoothness, not retained as independent data.

At even shift j=n+2l, the exponent is alpha_n+lP/Q. The first possible
new homogeneous smooth resonance occurs at l=Q. All l=1,...,Q-1 are
nonresonant. Thus any next local obstruction must use the full row at
degree n+2Q+2, retaining the preceding forced states. For Q=3 it is the
degree n+8 row; the unknown resonant amplitude is at degree n+6, and
the intervening n+2,n+4 amplitudes are fixed smooth germs. The exact
formula n+2Q+2 gives n+8.

This is a limitation of the first-row local method, not existence of
an actual pair. Periodic matching to other zeros can still restrict the
unique locally forced germ. No full periodic consumer for Q>=3 is yet
proved here.

## 2. A full-tower obstruction when delta vanishes too slowly

For a real smooth function f near s0, ord(f) means its finite Taylor
vanishing order, or infinity if its full Taylor jet vanishes. Assume
tau(s0)=0. A candidate stronger necessary condition for an actual pair is

    ord(delta) >= ord(tau)-1                          (2.1)

when ord(tau) is finite, and delta is flat when tau is flat. This is not
inferred by declaring the leading amplitude nonflat. A leading amplitude
can be flat at an irregular singularity. The needed argument uses the
ENTIRE coupled Taylor tower and finite order of the actual whole field.

The required triangular transport statement is the following. In the
exact gauge of PROOF.md, let W_r be the homogeneous normal section of
degree r, starting with W_0=W_1=0. For each even j>=2 there is a smooth
particular section determined by lower sections and a free harmonic
amplitude z_j H_j. The following odd section contains exactly

    -j z_j(a C_(j+1)+e H_(j+1))

in addition to its lower-state part. Its degree j+2 compatibility is

    K_j T_j z_j + F_j(lower sections)=0,              (2.2)

where K_j=j(j+2)/(j+1) is nonzero, and F_j is a smooth linear expression
in finitely many s derivatives of the lower sections. In particular if
every coefficient of every lower section is flat at s0, then F_j is flat.

Here is a proof at arbitrary j, not a use of a finite truncation. Equation
(2.1) of PROOF.md has Delta_perp as its only degree-lowering term; all
other terms preserve or raise normal degree. For degree r the source for
Delta_perp W_r depends only on sections <=r-2 and their finitely many
s derivatives. A fixed linear right inverse of Delta_perp on homogeneous
polynomials gives a smooth particular solution, preserving flatness of
its coefficient functions. One such inverse follows by integrating twice
in X and correcting the remaining Y second derivative successively;
polynomial degree makes this a finite sum. The harmonic kernel is exactly
span{C_r,H_r}. The two wall ray values fix both harmonic coefficients for
odd r. For even r they leave only H_r free and impose a compatibility.
All lower wall shifts are finite polynomial combinations of lower
coefficients and wall jets, also preserving flatness. If z_j is varied,
the lower rows are unchanged, W_(j+1) changes by the printed harmonic
response, and the same projection calculation as PROOF.md (4.6)--(4.7)
gives K_j T_j z_j. This establishes (2.2) for every j.

Now suppose tau has finite order h>=2 and delta has finite order l<h-1.
The formal power series of T_j z has leading contribution
(j+1)delta_l t^l z, because tau z' and tau'z/2 have order at least
h-1 above the first nonzero coefficient of z. If z has any first nonzero
Taylor coefficient z_m, the coefficient of t^(l+m) in T_j z is
(j+1)delta_l z_m !=0. Therefore T_j z flat implies z flat. The same
conclusion holds when tau is flat and delta has any finite order: both
tau terms have zero formal series and multiplication by the nonzero
formal series of delta is injective.

Starting with W_0=W_1=0, apply (2.2) at j=2. Its lower load is flat, so
z_2 is flat. Its particular part and its next odd section are flat.
Proceeding successively through even j shows that ALL normal sections
have coefficient functions flat at s0. Hence every mixed tangential and
normal derivative of the field at s0 is zero. The real gauge unit and
smooth coordinates preserve this flatness, contradicting the accepted
finite boundary order of any nonzero real projection from
`2c98210dc59fde04(1)`. This proves (2.1) as a self-contained candidate
necessary condition, without excluding flat individual leading sections
by assumption.

## 3. Reduction at a finite-order zero

Assume tau=t^h b(t), h>=1 finite, b(0)!=0. Section2 first forces
delta=t^(h-1)d(t) with d smooth. On the punctured arc T_n A=0 may be
divided by t^(h-1); every coefficient in the resulting equation is smooth:

    t b A'+[h b/2+t b'/2+(n+1)d]A=0.

It is regular singular with exponent

    alpha_n=-h/2-(n+1)d(0)/b(0).                     (3.1)

The same two-sided smooth matching proof as for a simple zero applies
to this reduced equation: a nonzero smooth solution exists only if
alpha_n is a nonnegative integer, then is one real scalar multiple of
t^alpha_n times a smooth nonzero function. If ord(delta)>h-1, (3.1)
equals -h/2<0, which permits no such solution. A nonzero actual phase
has a finite transverse origin on this arc, so this case is excluded.
Thus an actual pair with a finite-order twist zero must satisfy

    ord(delta)=h-1,
    -2 d(0)/b(0)=(2alpha_n+h)/(n+1)>0.              (3.2)

For h=1 this is the accepted odd/odd simple-zero arithmetic. For h>1
it comes from the full-tower obstruction plus a legitimate regular
singular reduction. No condition at a flat zero with delta also flat
is concluded. Those simultaneous flat jets remain a real uncovered set.

The full two-phase local filtration still works at finite-order zeros
after (3.2): each homogeneous kernel across the zero is one-dimensional,
and every nonzero actual real projection has a finite local origin. It
again provides two distinct origins. It does not itself make either
one impossible; the leading arithmetic remains compatible with
infinitely many indices when it is compatible with one.

## 4. Candidate extension of the finite residue test

Suppose h>=1 is the finite order of tau, delta=t^(h-1)d, and

    d(0)/b(0)=-P0/2,

where P0 is a positive integer of the same parity as h. This specializes
to the completed simple-zero case when h=1 and P0 is odd. Set

    mu=delta/tau+P0/(2t), M=int_0^t mu,
    w=t^(-P0) exp(2M),
    alpha_n=[P0(n+1)-h]/2,
    h_n=t^alpha_n |b|^(-1/2) exp(-(n+1)M).            (4.1)

The apparent quotient in mu is removable. Only n with alpha_n>=0 can be
actual origins. For them h_n is a smooth leading generator,
h_n/h_(n+2)=w, and w'=2delta w/tau. The smooth un-divided row in
PROOF.md sections2--4 is unchanged. On the punctured arc it gives

    (z/h_(n+2))'=-c0*n(n+3)/(n+2)*(w/tau)F_n.

The same complete algebraic reduction (5.2) and weighted total
derivatives (7.2) therefore imply the NECESSARY condition

    J_h+2R_h/[(n+1)(n+3)]=0,
    J_h=Res [(w/tau)(d_1-d_2+B)],
    R_h=Res [(w/tau)R].                              (4.2)

B and R have poles of order at most two after delta/tau has only a
simple pole. Thus these are finite-jet scalars with pole bound
P0+h+2. Two distinct actual origins force both J_h and R_h to vanish.

Important distinction: for h>1, zero residue ALONE is not sufficient for
smooth solvability of the successor. The entire smooth forcing must first
be divisible by t^(h-1), and there can be additional negative-power
compatibilities. This extension asserts only necessity and the resulting
conditional pair exclusion; the simple-zero local sufficiency proved in
the main object is not generalized. For an actual smooth z, necessity is
valid because z/h_(n+2) is still Laurent-smooth of finite pole order and
its derivative has zero residue.

This extension is not part of an accepted fact or an independently
reviewed object. Before promoting it, the all-order flatness induction
and exact scope should receive a whole review together with the residue
consumer. It does not change the already saved simple-zero version.
