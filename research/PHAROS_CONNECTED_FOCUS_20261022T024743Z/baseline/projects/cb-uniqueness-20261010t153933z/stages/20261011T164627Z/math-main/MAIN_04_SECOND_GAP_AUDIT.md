# Exact second-gap bookkeeping and the all-gap question

Main derivation, 2026-10-11T17:46UTC. UNVERIFIED advice, not a fact or
a second review. This checks the exposed OPS_HEARTBEAT_1721_RELAY against
the now accepted normalization theorem11da2d95328e9c19. It does not alter
that theorem's frozen bytes. No novelty or analytic all-gap estimate claimed.

Write T for the actual analytic substitution, D=diag(T_p), and
C=N T_P N^{-1}. The exact accepted equation is L' T_P=C L, where
L=D-B and L'=D-B'. Coefficients act on the left and derivatives act on
all coefficients to their right in products. Cubic gap one and two of T are

    X_p=p u+v partial_theta,
    Y_p=p(p-1)u^2/2+p u v partial_theta+(v^2/2)partial_theta^2.

Taylor expansion of h(theta+v z^3,z+u z^4) gives these formulas directly;
u',v' do not occur in Y because it is one substitution, not two composed
first-order operators. They DO occur in X_(p+3)X_p. The inverse gap-two
block is X_(p+3)X_p-Y_p, by the degree p+6 block of T^{-1}T=I.

N^{-1} first sends input degree p to p+3 with multiplier -gind_p.
After substitution, N shifts back by three with multiplier
-1/gind_(p+3h). Consequently C has blocks

    C1_p=(gind_p/gind_(p+3))X_(p+3),
    C2_p=(gind_p/gind_(p+6))Y_(p+3).

In particular Y_p in C2 would be wrong: the residual normalization acts
before substitution. This shift is not removed by T's preservation of
the three degree characters.

The (p+6,p) block of L'T_P=C L reads exactly

    -B'_(p+6,p)-B'_(p+6,p+3)X_p+T_(p+6)Y_p
       =-B_(p+6,p)-C1_(p+3)B_(p+3,p)+C2_p T_p.

Thus the heartbeat's equation(A) is correct as a formal finite block
identity, with every angular product left ordered. No kernel substitution
or compatible-state estimate entered this check.

For reduction write B'_(p+3,p)=Q1_p T_p+R1_p. In row p+6 the coefficient
B'_(p+6,p+3) first divides as Q1_(p+3)T_(p+3)+R1_(p+3).
Replacing T_(p+3)a_(p+3) by its ENTIRE earlier equation adds
Q1_(p+3)B'_(p+3,p) to the coefficient of a_p, and adds its full forcing
to the new forcing. Right division by T_p therefore leaves

    R2_p=Rem_p[B'_(p+6,p)+Q1_(p+3)R1_p].

Replacing R1_p by B'_(p+3,p) changes the bracket by
Q1_(p+3)Q1_p T_p. It changes the quotient, although not the remainder.
Discarding that change would corrupt the later source transform. This
verifies(B) without commuting Q1 with T or using two origin frequencies
in place of the full earlier state.

For every finite cutoff the complete recursion is

    C_(d,p)=B'_(d,p)+sum_(p<t<d) Z_(d,t) Bred_(t,p),
    C_(d,p)=Z_(d,p)T_p+Bred_(d,p),
    L'=(I-Z)(D-Bred),  f_red=(I-Z)^{-1}f_norm.

Descending p within each fixed d makes the definition triangular and
finite. This is a formal elimination identity, not a uniform bound for Z.
Accepted first-gap linear cone growth supplies only R1. The complete R2
requires the actual raw gap-two block AND the noncommuting quotient term;
a bound for B' alone or for R1 alone does not supply it. At every later
gap the same full lower-column feedback remains. Even a successful row
majorant must still bound the full H' reconstructed signed columns, or
prove that bound directly with the sources and all later kernels retained.

Decision: keep the existing X19 all-gap task. Feed this checked finite
identity as exposed advice only; no extra assignment, helper or submission.
