# Original physical field, full pairing, and six axes

Author derivation for the entire stated parameter domain once its nonzero
trace has been established by the carried theorems or completed new
certificates. This checks and strengthens the supplied author-side
PHYSICAL_CLOSURE_006.md. It adds no numerical cell by itself.

## Precise definitions and dependencies

K={sum_(j=1)^3(x_j^4+x_j^2)<1}, D=rho K, 0<rho<1, k>0.
The total fields are U_D=p+u_D^s and U_K=p+u_K^s for the SAME
p=exp(ik d.x), with zero obstacle Dirichlet values and outgoing scattered
parts. Normals on both material boundaries point into the fluid. Far fields
are normalized by u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2).
Let Sigma=boundary K, Omega=K\closure(D), f=U_D|Sigma,
g=partial_nu U_K|Sigma, and DeltaF=F_D-F_K.

The applied classical uniqueness statement is: on the connected exterior
of a bounded smooth obstacle in three dimensions, an outgoing Helmholtz
solution with zero Dirichlet trace is zero, for every real k>0. The applied
Rellich statement is: an outgoing Helmholtz solution in the exterior of a
ball with zero far field is zero there; unique continuation extends the
identity across any connected smooth obstacle exterior. These are the
complete uniqueness/trace foundations carried in the fully read C155 and
C157 proofs. They make no exclusion of interior or shell eigenfrequencies.
The surfaces here are smooth: the gradient of sum(x_j^4+x_j^2) cannot vanish
on level1; their strictly convex defining function makes their exteriors
connected. Standard smooth-boundary elliptic regularity supplies the
classical traces used below. The exact finite source approximants have all
sources strictly inside K, so their exterior fields satisfy the same
regularity and radiation hypotheses.

## Trace equivalence and scaling

w=U_D-U_K is outgoing outside K because the incident terms cancel. If
DeltaF=0, Rellich and unique continuation give w=0 there. Since U_K=0 on
Sigma, f=0. Conversely f=0 makes U_D an exterior sound-soft solution for K
with precisely the incident p; uniqueness gives w=0 and DeltaF=0. Thus

    f != 0 if and only if F_D != F_K.

Any proved nonzero value of f at an actual point of Sigma is sufficient.
For the new certificates x0=r_*e2 is such a point because r_*^4+r_*^2=1.
This is a proof witness for the full field, not a change to the observed
data or to the target far-field comparison.

For d=e1, the function V(x)=U_K(x/rho;rho*k,e1) solves the equation outside
D, vanishes on its entire boundary, has incident exp(ik x1), and has an
outgoing scattered part. Therefore uniqueness gives V=U_D. There is no
total-field amplitude prefactor. Consequently a rectangle certificate
Re U_K(x0/rho;kappa)>=epsilon>0 at kappa=rho*k proves the required original
outer trace. The restriction k<=20 is maintained when these rectangles are
pulled back; the fitted bands do not change the physical target.

## Full correlated pairing, including all shell resonances

Green's first identity for U_D on the bounded shell gives

    Im int_Sigma conjugate(f) partial_nu U_D =0.

The inner boundary term has its zero Dirichlet factor and vanishes at every
k, irrespective of any shell eigenspace. Apply the same identity to w on
the exterior of K truncated at a large sphere. The inner normal of this
domain is -nu. Its outgoing expansion and its differentiated form give

    Im int_Sigma conjugate(f) partial_nu w
         = k int_(S2) |DeltaF|^2.

Since partial_nu w=partial_nu U_D-g, subtraction yields exactly

    Im int_Sigma conjugate(f) g = -k ||DeltaF||_2^2.

In particular a nonzero trace makes this strictly negative. The sign,
coefficient k, absence of a4pi factor, and use of the full far-field norm
follow from the fixed exp(ikr)/r normalization. No conjugation of a spatial
reflection or alteration of the incident wave has been used.

Let E=ker(-Delta_Omega^D-k^2) be the COMPLETE shell eigenspace, possibly
zero, and let N(E)={partial_nu e|Sigma:e in E}. Each e vanishes on both
walls. Green's second identity between U_D and conjugate(e) gives

    int_Sigma f conjugate(partial_nu e)=0,

because all other boundary Dirichlet factors vanish. Conjugating proves
int_Sigma conjugate(f)v=0 for every v in N(E), simultaneously and without
any simplicity or dimension assumption on a selected eigenmode. Therefore

    ||g-v||_(L2(Sigma)) >= k ||DeltaF||_2^2 / ||f||_(L2(Sigma)) >0
        for every v in N(E),
    dist_(L2(Sigma))(g,N(E)) >= k ||DeltaF||_2^2 / ||f||_2 >0.

The denominator is positive whenever the trace is nonzero; smoothness and
continuity of f ensure that a nonzero point value has positive L2 norm.
This supplies the full trace-image exclusion and an explicit actual
pointwise distance bound. It is not uniform on the open parameter domain.
Alternatively, matching zero outer values and normal derivatives would
glue e to U_K outside K and contradict exterior uniqueness for D, so the
trace-image claim also follows without a quantitative distance calculation.

## Signed coordinate covariance

For any real orthogonal signed coordinate permutation S, S K=K and S D=D.
The function x -> U_B(S^-1 x;k,d), B=K or D, has the original zero
Dirichlet values, equation, outgoing condition and incident exp(ik(Sd).x).
Uniqueness proves

    U_B(Sx;k,Sd)=U_B(x;k,d),
    F_B(Stheta;k,Sd)=F_B(theta;k,d).

For each d in{+e1,-e1,+e2,-e2,+e3,-e3}, choose S with S e1=d.
Equality of the two far fields for that d would give equality for e1 after
the change of observation direction. Thus the fully covered e1 result
proves exactly the six-axis target. These real spatial transformations
preserve exp(ikr); complex conjugation is never needed. The pairing and
distance conclusions apply to each of the six original experiments.

## Scope and reproducibility

This is an analytic implication from the physical nonzero trace. It does
not assume or prove a new numerical margin. Its only remaining numerical
premise is that each newly assigned closed leaf is actually paid by the
complete surface, observation and arithmetic certificate cited in the final
coverage ledger. Reproduce it by the displayed Green identities and the
fixed normal/far-field conventions, with the carried uniqueness theorems
in their stated smooth-exterior setting. Independent acceptance remains a
separate root-managed step.
