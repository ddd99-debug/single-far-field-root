# R003/A: deterministic extent and cluster restriction for actual negative corner arcs

RH_MODE=RETHLAS_ONLY. This addendum preserves the bytes of `CORNER_NEGATIVE_CORRESPONDENCE_005.md`. It is a deterministic source-arc calculation, not M's separate harmonic-defect or sheet-tail analysis. No probability average or first absolute sheet moment is used.

## Statement and scope

Consider any GENUINE continuous piecewise C1 arc of actual source-corner arrivals of the same S. It must already be given as an arc; a closed contact set is not promoted to one. Assume its source parameters have continuous unwrapped lifts t(s),u(s), with t increasing and u decreasing on its regular pieces, and that it carries the continuous actual R and both complete phase equations. Such arcs are the possible continuations of M's proposed negative tangent correspondence.

Then:

1. Its total source-parameter variation is bounded in terms of the oscillation of Im R and a fixed geometric constant of the source wall.
2. If max(|H|,|H#|) stays uniformly positive on the arc, its total source-parameter variation and its Euclidean base-pair length are bounded. At an open end both source parameters and the actual finite R have limits.
3. If the arc continues with unbounded total source-parameter variation, then Im R tends to positive infinity in the chosen orientation, and H,H# both tend to zero. Every finite base cluster pair belongs to the simultaneous entire-source zero set {H=H#=0}.

This is a genuine restriction on every such actual continued arc. It does not prove that any given contact set contains an arc, or that exceptional joint-zero cluster points can be removed.

## Exact argument and variation bound

Let gamma have perimeter L and be positively oriented. Choose a continuous argument lift theta on R of gamma(t)-a0. Since Gamma is a Jordan curve enclosing a0,

    theta(t+L)=theta(t)+2pi.

Thus

    theta(t)=2pi t/L+b(t),

where b is a bounded smooth L-periodic real function. No pointwise monotonicity of theta is assumed; the wall need not be star-shaped or convex. Put osc b=sup b-inf b.

Along the actual arc, exp R=(gamma(t)-a0)(conj(gamma(u))-conj(a0)). Continuity makes

    Im R=theta(t)-theta(u)+2pi j                         (A.1)

for one constant integer j relative to the chosen unwrapped parameter lifts. This j is fixed by the actual sheet.

For two ordered points s0<s1, define

    V_src=[t(s1)-t(s0)]+[u(s0)-u(s1)]>=0.

Subtracting (A.1) at the endpoints gives the exact formula

    (2pi/L)V_src=Im R(s1)-Im R(s0)
       -[b(t(s1))-b(t(s0))]+[b(u(s1))-b(u(s0))].        (A.2)

In particular,

    V_src <= (L/(2pi)) [osc_arc(Im R)+2 osc b].          (A.3)

Because gamma is unit speed, the Euclidean length of the ordered base-pair arc is

    integral sqrt((t')^2+(u')^2) ds
       <= integral (t'-u') ds=V_src.                   (A.4)

This is a base-pair length estimate. No intrinsic metric bound on a global normalization or proper coordinate projection is asserted.

## The bound supplied by the actual source equations

The full source functions V,V# have continuous one-sided traces on the compact source torus Gamma x Gamma*. Set

    C_V=4pi max( sup_{Gamma x Gamma*}|V|,
                  sup_{Gamma x Gamma*}|V#| ) < infinity.

The SAME actual equations give at every point of the arc

    H R=4pi V, H# R=4pi V#.

If max(|H|,|H#|)>=delta>0 along it, then

    |R|<=C_V/delta.                                    (A.5)

Consequently (A.3) bounds its entire source-parameter variation by

    V_src <= (L/(2pi)) [2 C_V/delta+2 osc b].           (A.6)

At an open end, increasing t and decreasing u with finite total variation have finite real limits. Their source points therefore converge. Formula (A.1) gives a finite limit of Im R, while Re R is the continuous logarithm of the product of their distances to a0, which stay bounded away from zero. Thus the full actual R has a finite limit, and continuity passes both source equations to that limit.

This endpoint statement does not imply continuation of the CORNER correspondence beyond the limit. Even if the implicit graph remains regular, the contact set can end into a mixed boundary face. If its defining derivative degenerates, further graph continuation is also unpaid.

## Unbounded walks force a joint-source-zero cluster set

If V_src tends to infinity along a continued negatively oriented corner arc, formula (A.2) and the bounded periodic terms show

    Im R -> +infinity.

Since the base pair stays on the compact source torus, V,V# remain bounded. The full two equations then imply

    |H| <= C_V/|R| ->0,
    |H#| <= C_V/|R| ->0.                               (A.7)

Every sequence of such base pairs has a convergent subsequence on the compact source torus. By continuity, every cluster pair lies in {H=H#=0}. This conclusion uses BOTH actual source equations, not merely exp R=P or a formal determinant.

M's angular genericity says that actual arrival mass on either nontrivial entire zero set is zero. That does not remove a zero-mass cluster set of an infinitely continued source correspondence. An arc can approach exceptional endpoints without assigning them positive arrival mass. No recurrence, compact boundary completion, or removability theorem has been proved here.

## Consequence for the attempted global closure

The new orientation therefore gives a more precise list of possible obstructions to closing a genuine corner arc:

- It can leave the corner contact set into a mixed source face.
- It can end at a finite source point where the implicit-graph data needed for continuation degenerate.
- If its unwrapped source variation is infinite, its base cluster set must lie in the simultaneous entire-source zero set, with unbounded actual Im R.

Where the source functions stay uniformly away from simultaneous zero and the graph remains regular, uncontrolled infinite source travel has been excluded by (A.6). This does not supply the missing contact-set continuation or glue the remaining endpoints into a circuit.

The conditional circuit exclusion of the preceding note remains valid. Its first unpaid global arrow is now sharper: **close the actual negative corner correspondence across mixed exits, finite degeneracies, and the simultaneous-source-zero cluster alternatives**. Those exceptional alternatives are not eliminated by their zero angular mass.

## Dependencies and reproduction

Only the already read M004 actual logarithm, full actual source identities and continuous one-sided traces, plus the explicitly assumed negative orientation, are used. The winding basis is the same precisely targeted native query saved in runtime/A/search_009_*. No external result is imported. Reproduce the argument lift theta, retain its bounded periodic error for an arbitrary Jordan wall, derive (A.2), and use both source equations before asserting the joint-zero cluster restriction.

Author claim pending fresh review. Original N2, X2 and full target remain UNRESOLVED/NOT_COVERED. Terminal verdict: CHECKPOINT.
