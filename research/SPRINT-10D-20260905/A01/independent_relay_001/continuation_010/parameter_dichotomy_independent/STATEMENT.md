# Positive-measure propagation of supergeometric holomorphic coefficients

Let D be a connected open subset of C. For every integer l>=1 let I_l
be a nonempty finite set and let a_(l,j):D->C be holomorphic, j in I_l.
Write

    M_l(K)=sup_{z in K} max_{j in I_l}|a_(l,j)(z)|.

Assume that for every compact K contained in D there are finite constants
C_K>0, A_K>0 and p_K in R such that

    M_l(K) <= C_K A_K^l (1+l)^p_K       for all l>=1.        (G)

Let E be a Lebesgue-measurable subset of D intersect R with positive
one-dimensional measure. Assume, for every t in E,

    limsup_{l->infinity} (max_j |a_(l,j)(t)|)^(1/l)=0.       (P)

Then for every compact K contained in D,

    lim_{l->infinity} M_l(K)^(1/l)=0.                      (U)

Equivalently, for every such K and every eta>0 there is C_(K,eta)<infinity
such that M_l(K)<=C_(K,eta) eta^l for all l>=1. The same conclusion holds
for every fixed complex parameter derivative of the coefficients.
In particular the original choice I_l={-l,...,l} is included, without a
factor depending on |I_l| in the proof.

Consequently the set of real parameters satisfying (P) is either the
whole of D intersect R or has one-dimensional Lebesgue measure zero.
The conclusion is stronger than the requested disc version. It says
nothing by itself about distribution-Herglotz polynomial coefficient
bounds, global continuation of a specified physical field, prescribed
fixed-plane incidence, or uniqueness of obstacles.

This is an independently derived complete candidate. No native verifier
or Lean build has been run for it in this task.
