# Actual halving follow-through of frozen A2 V1

AUTHOR FOLLOW-THROUGH ONLY. The frozen STATEMENT.md and PROOF.md bytes are unchanged. This note is not a fresh acceptance or a new theorem claim; it applies their established family to clarify the terminal boundary.

Fix any one integer n≥3. Keep the REAL analytic h_n, exact α_n>0 and positive t_n from frozen PROOF.md. For every 0<t≤t_n define the actual pair (D_{t h_n},D0), residual R(t), and r(t)=||R(t)||. Put χ(t)=H0 t B_n/α_n. The exact same safe full-response estimates give

tα_n[1-χ(t)/2] ≤ r(t) ≤ tα_n[1+χ(t)/2],
0≤χ(t)≤χ(t_n)≤1/64.

These are all-mode actual solutions under the original coefficient-one plane. At t/2 the ratio χ halves. Therefore

r(t/2)/r(t)
 ≤ (1/2)[1+χ(t)/4]/[1-χ(t)/2]
 ≤ 257/508 < 51/100.                                            (F1)

The upper rational endpoint is exact: (1/2)(1+1/256)/(1-1/128)=257/508, and 25700<25908. Hence repeated ACTUAL halving t_j=2^-j t_n gives a fixed relative residual contraction without a numerical solve or a gradient lower bound. The complete response derivative estimate also gives
Re<R(t),A_{th_n}h_n>≥(1/2)t α_n²>0,
so E(t) is strictly increasing on (0,t_n]; each halving is true descent along an entirely safe segment.

The reference increment is Δg_j=-(t_j/2)h_n. For every finite m,

sum_{j≥0} ||Δg_j||C^m
 = ||h_n||C^m sum_{j≥0} t_n 2^-(j+1)
 = t_n||h_n||C^m.                                               (F2)

Thus cumulative cost is finite in every smooth norm, geometry remains in the fixed safe neighborhood, and the exact C∞ endpoint is g=0. This endpoint is D0 itself, so the pair becomes (D0,D0). Because h_n has positive and negative lobes, every positive-time pair is mutually noncontained; the Hausdorff distance of the closed solids is exactly t||h_n||∞ and tends to zero. The inequality ≤ follows by radial pairing; equality follows at a positive global maximum of h_n, whose outer point has distance t||h_n||∞ from the ball, since max h_n=||h_n||∞. No uniformly positive exclusive-ball or Hausdorff margin survives.

This contraction does not contradict the actual efficiency/cost obstruction. For L²-normalized h_n, the per-step cost-to-residual ratio is

||Δg_j||L²/r(t_j)
 ≥ 1/[2α_n(1+χ(t_j)/2)]
 ≥ 64/(129 α_n).

The same sphere outgoing bound used in the frozen proof gives α_n≤C0/(2n-1)!!, because q0h_n retains azimuthal order ±n and ||h_n||L²=1. Hence the relative cost is at least 64(2n-1)!!/(129 C0). For each fixed n it is finite; across n it is not bounded. The halving direction is a known return along the constructed physical shape ray, not an affordable inverse for arbitrary current residuals and not the heat-gradient direction.

What this executed follow-through settles: very small η does not prohibit a usable finite direction when its exact geometry is known; a family can have actual uniform contraction and summable C∞ cost yet end only in coalescence. Therefore even those additional facts do not establish a distinct same-data pair. The first remaining physical arrow is the preserved positive distinctness margin during sufficient actual residual correction, not a missing contraction calculation for this diagonal-return family.

