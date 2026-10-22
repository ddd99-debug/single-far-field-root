# Main check of the detector correction and first complete resonant row

2026-10-11 08:18UTC. UNVERIFIED main synthesis, not a new fact or fresh
reconstruction. Operator's notes were seen before this check. No computation
was run. Same stage and original14:21:05.888300UTC stop.

## N: the old zero-limit target is retired, not merely left unpaid

Main reopened actual round5 CONJUGATION_AND_SOURCE_AUDIT, equations10--16,
including its physical-source and conjugate-source derivations. They give

 L_v(f)=integral f dmu-M f(d), mu=c_k |F|^2 d omega,
 c_k=k/(16pi^2), M=mu(S^2)>0,
 D_L=integral(1-d.omega)dmu.

For the actual continuous nonzero far field, both mu({d}) and mu({-d}) are
zero, while every nonempty patch on which F is nonzero has positive mass.
Thus0<D_L<2M. For P_N=((1+d.omega)/2)^N, dominated convergence gives
L_v(P_N)->-M. Moreover P_N<=P_1 for N>=1 gives L_v(P_N)<=-D_L/2, and
-M<-D_L/2. Conditional positivity at d is exactly compatible with these
inequalities. There is no remaining estimate that could make THIS same
functional tend to zero without contradicting its exact representation.

The historical phrase 'desired producer L_v(P_N)->0' in round5 is retired
as a failed subplan. The original bytes remain evidence. A different
functional must pay its own definition, positivity and consumer; an added
geometric estimate must add an actual original-pair premise. Removing the
atom or transferring CPP to the conjugate field would be invalid. General N
remains active; the full cosine matrix is still useful accounting, not a
missing proof of this now-refuted scalar zero limit.

## X: genuine whole-row inverse with a fixed shift only

The exact accepted statement9186596065d1c965 was compared with the operator
note. It uses theta=kappa s, primes in s, ordinary Taylor coefficients,
T_j=kappa^2(partial_theta^2+mu(j)^2),
mu(j)^2=1/4+b(j+1)(j+2). Along a true leading resonance mu(n)=m integer,

 Lambda_(n+R,sigma m+q)/kappa^2
    =bR(2n+R+3)-2 sigma m q-q^2.

Here R is an order difference, q an angular shift, and sigma=+/-1. They
must not be conflated. If infinitely many true leading resonances exist,
sqrt(b) cannot be a/c rational in lowest terms: the exact integer product
(2cm-a(2n+3))(2cm+a(2n+3))=c^2-a^2 has only finitely many factor pairs,
unless a=c=1, when2m=2n+3 is impossible. This is the known C076 argument.

For fixed nonzero R, mu(n+R)-m -> R sqrt(b). If delta_R is the positive
distance of R sqrt(b) to the integers, then eventually EVERY integer ell
satisfies |mu(n+R)^2-ell^2| >= (delta_R/2)mu(n+R). Thus the whole row has
inverse O(1/n), on L2 and each identical diagonal Fourier-weighted norm.
The zero-shift row retains +/-m and has reduced inverse norm
1/[kappa^2(2m-1)]. Finite exceptional rows retain their actual kernels.
The constant depends on R; no bound uniform in growing R is claimed.

## X: independent cancellation check in the COMPLETE background

Set Q=(n+4)(n+5), K0=(k/kappa)^2. Substitution of the accepted
lambda=-kappa^2 b(n+1)(n+2) gives

 t1=kappa^3 b(3n^2+5n)/8,
 Z=-kappa^6 b/128 * [3bn^2+(3b+2)n-18b-6
                         +((144b-6K0)n+360b+120)/Q],
 T3=3kappa lambda n a1(3n+13)/(16Q)
   =-3kappa^3 b a1/16 * [3n^2-5n+30-(144n+600)/Q].

These divisions can be verified by multiplying by Q. For Z the resulting
numerator before its constant prefactor is
3bn^4+(30b+2)n^3+(69b+12)n^2+(42b-14-6K0)n.
For T3 it is3n^4+22n^3+45n^2+26n.

Since a1+eta a2/2=3a1/2-eta kappa^3 zeta b/16, the a1 n^2 terms in
(a1+eta a2/2)t1+T3 are +9a1 kappa^3 b/16 and its negative. The remaining
n^2 term is -3eta zeta kappa^6 b^2/128, canceled by -eta zeta Z.
The n coefficients are30a1 kappa^3 b/16 and
eta zeta kappa^6 b[(3b+2)-5b]/128. Therefore the EXACT surviving leading
coefficient of R0 is

 R0=n[-(d2-d1)+15a1 kappa^3 b/8
                    +eta zeta kappa^6 b(1-b)/64]+O(1).

In particular F0=O(n^2), rather than the termwise O(n^3) upper bound.
On the two input frequencies, T_(n+3) has eigenvalue6kappa^2 b(n+3), so
the actual diagonal B-background divided by n tends to

 4(d2-d1)/(3eta kappa^3 zeta b)-5a1/(2eta zeta)
                                      -kappa^3(1-b)/48.

This diagonal term must be added to the q=0 part of the full g forcing;
it need not be nonzero. For each fixed NONZERO q, the accepted shifted
coefficient divided by n has the nonzero factor
2(4b-2sigma q sqrt(b))/[kappa eta zeta(6b-2sigma q sqrt(b))]
times g_hat(q), when g_hat(q) is nonzero and the infinite-resonance premise
holds. No arbitrary leading channel is asserted realizable physically.

With G_j(tau)=sum exp(tau|q|)|q|^j |g_hat(q)|, j=0,1,2, weighted convolution
and ||A'||=kappa m||A|| give, for the complete row and large true resonances,

 ||B||_tau <= C n(1+G_0+G_1+G_2)||A||_tau.

This is on B in the ORIGINAL ordinary Taylor coefficient V_(n+3).
No division by n changes that physical coefficient. The estimate requires
the stated finite G_j(tau); positive tau is extra for merely smooth g.
It is neither a compactness conclusion nor a divergence lower bound.

## What the running formal construction now contributes

Main read max2 round9's full current STATEMENT_DRAFT, PROOF_DRAFT and
CONVERGENCE_BARRIER. Their complete support induction and triangular solve
give a candidate normalized formal seed, all later formal seeds, and a
Gevrey-one excess-degree bound. The arbitrary infinite seed sum can diverge;
this is a formal-data warning, not a physical counterpair. Its exact raw-row
loss cannot be iterated as an actual divergence proof because the polynomial
components are correlated. The next needed estimate concerns this complete
correlated map, not an independent-row upper bound.

These new files are still author candidates. Natural report is awaited;
max retains the sole submission turn. No separate spectral assignment or
new worker/helper was launched. The complete actual-fluid relation and the
original prescribed-source return remain unproved.
