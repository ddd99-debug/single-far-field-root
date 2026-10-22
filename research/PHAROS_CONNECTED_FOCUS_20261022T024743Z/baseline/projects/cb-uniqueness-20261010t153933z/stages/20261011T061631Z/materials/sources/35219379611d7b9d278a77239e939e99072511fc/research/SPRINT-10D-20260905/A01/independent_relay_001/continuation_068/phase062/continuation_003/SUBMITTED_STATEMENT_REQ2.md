# Exact positive mass with vanishing normal residual but a nonzero complete second-wall trace

First fix the ORIGINAL k>0,d∈S² and coefficient-one incident p_d=exp(ik x·d). Set

    a=1/k, b=a+π/(2k), h=a+π/k, L>h,
    A=B_a(0), B=B_b(0), Ω={a<|x|<b}.

The FULL Dirichlet k² eigenspace E of Ω is zero, so the old shell projection Q is the identity. A,B and Ω remain FIXED throughout; they are not scaled with a parameter. Fix ANY M₀>0.

## F1. Actual fixed-mass finite geometries

There are ε₀>0 and, for each0<ε<ε₀, a bounded connected one-sided C∞ common obstacle Cε, with closure separated from cl B and contained in B_L(0), such that Cε, A∪Cε and B∪Cε have connected exteriors. Their fields Uε^X=p_d+sε^X, X=A,B, are the ACTUAL whole-boundary sound-soft solutions, with outgoing scattered parts and all interactions retained. They satisfy EXACTLY

    ∫Ω |Uε^A|²=M₀.

One may take Cε=Oε Tσε(Ĉε), where

    Ĉε={h<r<L:(r-h)(L-r)(1-x₃/r)>ε²},

Oε is a rotation, σε→0, and Tσ=id+σV is one fixed smooth radial diffeomorphism family. V vanishes on a neighborhood of cl B and near/outside S_L, and V=(h-a)x/r near S_h. Thus Tσ fixes BOTH A and B exactly and leaves the original radiation region unchanged. The choice of Oε preserves the specified d by rotating the entire geometry, never by rescaling or replacing its incident field.

## F2. Complete actual limits, including the nonzero second-wall trace

Let

    φ(x)=[sqrt(k)/(sqrt(2)π)] sin(k(r-a))/r for a<r<h,
    φ=0 elsewhere,

so φ is a real positive L²-normalized cavity ground mode. Let U_* be zero on B_L and equal to the actual unit-plane total field of B_L outside cl B_L. After zero extension of the actual fields through their respective solids, there are complex numbers αε with |αε|→sqrt(2M₀) such that for every fixed T>L,

    ||Uε^A-αεφ-U_*||_(H¹(B_T))→0,
    ||Uε^B-U_*||_(H¹(B_T))→0.

Both complete far fields converge to that of B_L in every C^m(S²) norm. On the whole fixed B wall,

    ∂ν_B Uε^B→0 in every C^m(∂B),
    J(Cε):=||∂ν_B Uε^B||²/2→0,
    ∫∂B |Uε^A|²→(4k/π)M₀>0.

In particular these are uniformly bounded actual H¹ fields on each fixed ball, with EXACT nonzero shell mass, small complete projected normal residual, and a whole second-wall trace that does not approach zero. The actual A/B data are unequal at every positive ε. More generally J(C)>0 for EVERY allowed common C for these fixed A,B, since E=0. Thus the infimum of J on this exact mass level is zero and is not attained, already with one connected common component in a fixed bounded container.

## F3. The retained source and admissibility failure

The common closures converge in Hausdorff distance to {h≤r≤L}. This annular limit disconnects the exterior; filling its bounded fluid cavities yields the same ball B_L for either full obstacle. It is not an original-admissible counterpair. No whole zero boundary on B is produced at a finite parameter or for the A cavity mode in the limit.

Let L_k=Δ+k² and T_*= (∂r U_(B_L))δ_(S_L). The full signed wall-source distributions obey, on fixed compact sets,

    L_k Uε^B→T_* in H^{-1},
    L_k Uε^A-αε[φ_r(a)δ_(S_a)-φ_r(h)δ_(S_h)]→T_* in H^{-1}.

All actual old and shield sources are included. Along any subsequence αε→α*, the surviving cavity source is nonzero, with |α*|=sqrt(2M₀). No source is erased by a moment identity. The full outgoing variational inverse norms for the A problems diverge along this selected family, despite boundedness of these particular actual plane responses.

## Contribution boundary

This is the dependent physical endpoint test of exact-M control. Old039 supplies the variational simple-mode/plane-coupling method, but its theorem scales both inner walls and selects divergent mass. Here both walls are fixed, only the common shield is tuned, a finite actual mass is imposed EXACTLY, and the separate B response is nonresonant. The new comparison gives a concrete failure of uniform control of the actual second-wall trace by the projected normal residual, even under fixed positive mass, bounded support, one common component and bounded actual fields. It is NOT a full-class uniqueness result, not a physical exact pair, and not a theorem that every controlled continuation fails. Original alternative UNRESOLVED; formalization NOT_COVERED.
