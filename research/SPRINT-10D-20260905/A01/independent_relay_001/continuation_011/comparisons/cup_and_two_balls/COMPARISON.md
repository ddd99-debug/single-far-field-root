# Retained cup backflow versus proposed two disjoint balls

The retained complete C006 theorem already proves exact backflow for the original coefficient-one plane wave at every fixed k,d. Its existence construction is an explicit smooth cup, and its zero-free refinement uses scaled rotated copies of that cup. It does **not** prove backflow for two disjoint balls. Thus the proposed two-ball construction has a genuinely different geometric scope relative to the targeted retained proof; backflow itself is not a new physical phenomenon within this relay.

## Complete retained inputs

All of the following were read completely. For the assembled proof, its already-read complete cup block was additionally compared after line-ending normalization, and all remaining blocks were read. No old verifier verdict is a premise and no live native transcript or new two-ball proof was inspected.

| Relay-relative source | Bytes | SHA256 |
|---|---:|---|
| `continuation_006/verification/N_bridge_tests_v2/statement.md` | 4340 | `79aa0d30a28dbfd11acfa22b10ad4e4b525431f8659da6cbaf21f0b8b82fd653` |
| `continuation_006/verification/N_bridge_tests_v2/proof.md` | 60588 | `89d1934e5f0660ff421a7b972b2092160942febc0f7f123bd9d6a3fe6ec664d2` |
| `continuation_006/research/native/current_helper/CUP_BACKFLOW_COMPLETE_PROOF.md` | 9989 | `acb39efe1804ffe16a009e54112507a9d4ada15bb221b07e84c87c7c3f2ef2e0` |

The full source bytes and paths are in `INPUT_BINDING.json` and `snapshots/`. The earlier parent comparison packet remains frozen and unchanged; this is a separate supplement.

## Exactly what the old proof establishes

Part (B) and the complete cup theorem use

    b(t)=0 (t<=0), exp(-1/t) (t>0),
    eta(s)=b(4-s)/(b(4-s)+b(s-1)),
    B(r)=sqrt(16-r^2),
    D_cup={r<4, -B(r)<z<B(r)-6 eta(r^2)}.

The geometry checks a bounded one-sided C-infinity obstacle with connected exterior. The cylinder `r<2,-3<z<t` has side and bottom entirely in material, while `r<1,0<z<1` is fluid connected to the exterior. The zero-extended physical current is continuous and distributionally divergence-free; therefore its flux through each aperture disk is zero. If its incident component had only one sign on any open mouth slab, that component would vanish there. Analytic continuation in the connected physical exterior would then contradict `J·d -> k` at infinity.

Accordingly, the actual physical field has **both strict signs in every fluid mouth slab**, for every k>0. Rotation takes the prescribed direction to any unit d without changing its coefficient-one incidence. By continuity each strict sign occurs on an exterior open subset. The unscaled cup geometry is independent of k. This is already a complete exact original-incidence counterexample to universal current positivity; it uses neither truncated fields nor numerical residuals.

This cup is not a union of two disjoint balls. Its vertical sections above the connected radial disk are nonempty intervals; their smooth middle graph and vertical paths show that the material itself is connected. Its upper boundary differs from the original spherical cap precisely through the smooth cutoff. Near r=2, the difference from the analytic graph B(r) is zero to all orders, is zero for r>=2, and is nonzero for r<2 arbitrarily close to 2. Hence the graph is not real analytic there. An analytic embedded boundary transverse to the vertical direction would have an analytic graph by the analytic implicit-function theorem, so this defect cannot be removed merely by changing boundary coordinates. Rotation and scaling preserve this distinction.

Part (C)'s complete low-frequency argument has two separate quantifiers:

1. For **every fixed smooth D** with connected exterior there is a geometry-dependent small-frequency threshold, uniform in d, below which its actual field is nowhere zero in the whole exterior and has a global smooth real phase. This does apply to a fixed union of disjoint balls. The proof uses a static layer inverse, a uniform low-frequency perturbation and far bound, a negative-part positivity argument in a containing ball, and a global phase patch. It proves no current sign in this general geometry.
2. To obtain **backflow together with** those properties at any originally fixed k,d, the proof then specifically selects the cup, chooses a small auxiliary frequency kappa, and sets the physical scale a=kappa/k. Only the previously established cup aperture-flux argument supplies the negative current. Thus arbitrary D in the first step cannot be substituted into the final backflow assertion.

In the resulting small cup the entire exterior is the sole unbounded nonzero component and all phase periods vanish. The older theorem therefore already proves that physical backflow implies neither a field zero, a trapped nonzero component, nor a nonzero phase period. Part (A), the exact phase trial form on an assumed bounded nonzero component, does not construct any obstacle or supply another backflow geometry.

## Precise comparison to the proposed new statement

The new statement communicated by root requires an actual obstacle of the form

    D=B_a(0) union B_epsilon(a(e+d)),    |e|=|d|=1, e·d=0,

with the two closed spherical boundaries separated, and an exterior open set where `J·d<0`, at any original fixed k,d. In this placement, strict disjointness is ensured by `epsilon<(sqrt(2)-1)a`; the new proof must establish its own parameter choice. Each boundary component is a real-analytic strictly convex sphere; the total obstacle is disconnected. The retained cup proof establishes none of these two-sphere geometric restrictions. Its material enclosure of the side and bottom of a mouth cylinder is a particular mechanism, not a theorem transferable to a pair of balls.

The appropriate new claim, subject to the new complete proof's independent verification, is therefore **physical backflow can occur for the union of two disjoint balls**. It is not a first proof that exact physical backflow exists, not an equal-far-field pair, and not a construction of a bounded complex nodal cell. From the presently communicated new statement one also cannot add the older cup's stronger zero-free/global-phase or every-slab assertions; those would require their own proof for the chosen two-ball parameters.

This is a targeted coverage comparison, not a proof audit or acceptance of the unseen new two-ball candidate, and not an exhaustive novelty search. No native call, Git action, B work, external retrieval or new numerical calculation occurred. The original uniqueness/counterexample Goal remains unresolved.
