# A005 — three actual rotated copies, complete trace independence and real exits

Bounded follow-up requested by M004. AUTHOR research, old complete-chamber/continuation tools applied to the SAME A003 cup. No new radius, aperture angle, target material or source. No independent acceptance is claimed.

## 1. Exact fields, sources and availability

Keep the precise D,k,R,p in STATEMENT.md. Let Q_j be rotation through 2*pi*j/3 about e3, for j=0,1,2, let a_j=Q_j e1, D_j=Q_j D, and

    U_j(x)=U(Q_j^-1 x), defined ONLY on G_(D_j).

These are the actual coefficient-one p solutions: p(Q_j^-1 x)=p(x), the Laplacian and outgoing condition are invariant, and the complete FF4 outputs are F_j(theta)=F_0(Q_j^-1 theta). No equality of those outputs is assumed. All three fields are available on H=B_R. On its complete sphere define the actual inner trace f_j(omega)=U_j(R omega).

The precise material gives f_j=0 where omega.a_j<=1/2. Its possibly nonzero part lies in

    C_j={omega: omega.a_j>1/2}.

The three OPEN caps are pairwise disjoint: if both omega.a_i and omega.a_j exceeded1/2, then omega.(a_i+a_j)>1 while |a_i+a_j|=1, impossible for |omega|=1. At cap boundaries the traces are zero, not arbitrary cut-off densities.

## 2. Actual f_j is nonzero; exact complex independence

If f_0 vanished on the whole sphere, the ACTUAL U on H would have a complete Dirichlet sphere. PROOF.md Sections4–5 show with EVERY resonant l,m retained that its germ has a finite entire O(1/r) continuation, conflicting with the actual p through the connected own exterior. Thus f_0 is not zero; covariance gives the same for every f_j.

If sum_j c_j f_j=0 on the whole sphere, restriction to C_i leaves c_i f_i=0, so c_i=0. Therefore f_0,f_1,f_2 are exactly complex-linearly independent as full traces. No finite-mode projection was used. A constant combination sum c_j U_j vanishing on any nonempty open subset of H vanishes throughout connected H and has zero full sphere trace; hence all c_j=0.

On C_i, f_i is real analytic because the sphere patch lies strictly in the actual G_(D_i). C_i is connected and f_i is not identically zero, so f_i cannot vanish on any nonempty open subpatch of C_i. This observation will pay the value part of an actual handoff, not just a vector-space count.

## 3. The actual inner-wall availability is ONE survivor

At a point of C_i on r=R, eta(omega.a_i)>0, so D_i is absent in a sufficiently small two-sided radial collar. The two other projections are strictly less than1/2; both other materials occupy a full shell immediately outside the sphere. Thus a radial passage from H into previously covered shell at this opening has exactly ONE available field, U_i, on its material side. Two formally surviving fields are not physically available there.

There is no open inner-wall patch with two survivors: it would require two of the disjoint C_i at once. Isolated cap-edge contacts do not provide an open fluid passage. This explicitly checks the orbit-access pattern; it is not inferred from connected own exteriors.

## 4. Both actual traces reject two disappearing source normals

Let J be any nonempty open patch of the inner sphere in C_i. On the H side use the full row sum_j c_j U_j; on the newly exposed side only gamma U_i is legal. The two disappearing actual materials have outward normals n=-e_r on J. Denote q_j=partial_n U_j there for j!=i. Complete source-free matching gives

    (c_i-gamma) f_i=0,
    (c_i-gamma) partial_n U_i + sum_(j!=i) c_j q_j=0.

By Section2, the first equality on an open J forces c_i=gamma. The second becomes sum_(j!=i)c_j q_j=0. Each disappearing U_j has zero value on J. Hence the sum of those TWO ACTUAL fields has zero Cauchy data on J. It vanishes throughout H, and exact trace independence implies both remaining c_j vanish.

Therefore a genuine handoff through opening i requires the inner row to be exactly gamma e_i. This is stronger than declaring the full-sphere f_j independent: it explicitly tests whether the two source-normal traces can cancel on a local real opening. They cannot cancel with nonzero constant coefficients. Neither source normal was independently assigned.

## 5. Complete chamber and multiple exits

If the proposed target retains all of H as connected fluid and uses finitely many constant-row cells there with source-free seams, its physical V solves Helmholtz on H. Starting from any cell, its row combination is an actual Helmholtz field defined on ALL H. Connected-domain continuation makes V equal that same combination throughout H. Section2 makes this row UNIQUE. This restricted propagation is justified by paid availability on H and actual independence; it is not a claim of global orbit propagation through material.

If such a target opens passages through two different caps C_i,C_j, Section4 forces the same H row to lie in span(e_i) and span(e_j), hence to be zero. Then V vanishes in an open part of its connected own exterior; continuation contradicts its coefficient-one p at infinity. Thus this specified three-copy representation cannot supply a source-free target retaining H and opening two distinct orbit channels.

The same statement holds for a connected retained subregion of H joining the two tested seam patches when the finite rows and source-free joins are paid there. It does not identify disconnected retained subregions with one another.

The cap seam ends at a real smooth lip circle. As in PROOF.md Section6, an invalid full-Cauchy relation on its OPEN interior cannot be repaired by an edge term. No indicator multiplication of a weak density, cusp trace assumption, or exact smooth target has been inserted.

## 6. What this does NOT prove

- It does not establish complex linear independence of the complete EXTERIOR farfields F_j. Equality in H cannot be inferred from equality in the unbounded common fluid.
- It does not rule out a one-channel assignment gamma U_i to H. That assignment is only a representation possibility; all exit traces and target walls are still payable.
- It does not rule out all three-copy handoffs elsewhere. Where a different availability pattern really leaves two fields, one must test those actual Cauchy traces. The two-copy argument cannot be promoted to that setting.
- It does not classify a new physical wall inside H, disconnected target-fluid pieces, nonseparable hidden chambers, or arbitrary finite Euclidean orbits.
- It does not produce a matched pair or general CB/SC uniqueness.

For a one-channel trial with exterior output U_0, an eventual exit adjoining a common unbounded component requires the ACTUAL complete Cauchy match to U_0. A pure gamma U_i channel reaching that exit requires gamma=1 and F_i=F_0 in the complete FF4 output. This is precisely the unpaid fixed-p output condition; a rotation of the output argument does not pay it.

## 7. Strongest executable input and remaining arrow

Executable input: explicit smooth cup geometry, actual orbit availability, nonzero disjoint-supported COMPLETE chamber traces, and actual source-normal independence at the aperture handoffs. Every piece is derived without solving a float scattering system or omitting tails.

This is an old-method/application failure certificate, not a novel mechanism or terminal theorem. It leaves exactly the original substantive arrow: construct a full source-correlated Cauchy passage and exit that preserves the fixed-p complete output on a lawful distinct target. No such passage is supplied by the surviving one-channel algebra, and the nonseparable placeholder supplies none either.
