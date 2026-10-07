# Complete cyclic coupling and global prescribed-plane incompatibility
## Physical scope and notation

Fix the ORIGINAL k>0 and d in S² first, and p(x)=exp(ik x·d), coefficient ONE. An admissible obstacle is bounded open, one-sided C-infinity, with connected exterior; its components and topology are not otherwise restricted. Its actual total field U=p+s solves Helmholtz on its whole exterior, is zero on EVERY boundary component, and only s is outgoing. No auxiliary incidence or physical source is introduced.

Let D1,D2 be admissible, with equal complete complex far fields at these same k,d,p. Let E be their unbounded common exterior, so U1=U2 only there initially. Choose o, an oriented orthonormal frame (e_x,e_y,a), R>0, κ=1/R, and
 γ(θ)=o+R(cosθ e_x+sinθ e_y),
 Φ(θ,X,Y)=γ(θ)-X(cosθ e_x+sinθ e_y)+Ya.
Let Q be rotation by 2π/3 about o+R a (the line through o parallel to a); equivalently QΦ(θ,X,Y)=Φ(θ+2π/3,X,Y). Here Q acts as a rigid rotation ABOUT o, not as a linear map fixing the world origin if o≠0.

Assume a whole exposed circular contact collar: the two local sheets are
 (X,Y)=t v_i+f_i(t,θ)w_i,
 v1=(1,0), w1=(0,1), v2=(cosα,sinα), w2=(-sinα,cosα),
 α=π/3 or 2π/3.
Both real C-infinity functions and their actual one-sided germs are 2π/3-periodic in θ. They need NOT be independent of θ. At least one may depend genuinely on θ at higher orders. The common fluid sector between the positive tangent rays belongs to E for the entire circle; no other wall meets this small collar. Write f_i,j(θ)=∂_t^j f_i(0,θ)/j!, at the level of smooth jets only. Require
 f_i(0,θ)=∂_t f_i(0,θ)=f_i,2(θ)=f_i,3(θ)=0,
 f_2,4(θ)-cos(3α)f_1,4(θ)=D4=-7κ³sinα/128.        (H)
The individual quartic coefficients and every higher profile may vary with θ subject to this exact finite symmetry and H. No small perturbation hypothesis is imposed on the whole global geometry.

## A. Complete character exclusion, with the mean permitted

On the actual local sides, let ω=exp(2πi/3) and
 P_l U_j(x)=(1/3)Σ_(h=0)^2 ω^(-lh) U_j(Q^h x), l=0,1,2.
These are defined only where all three actual points belong to that local side. Then
 P_1 U_j=P_2 U_j=0 on those local sides, j=1,2.       (A)
Consequently U_j(Qx)=U_j(x) there. This is an identity of the COMPLETE local field, not a finite jet truncation.

All angular frequencies divisible by3 remain permitted by A, including frequency0. Neither a missing mean nor the old sparse Fourier subspace is asserted. Exact finite symmetry makes the full coupled boundary/PDE system preserve the three residue classes; no subsequent resonance in the surviving class can create the two excluded classes. A does not construct or classify the surviving local solutions, or assert their Taylor convergence.

## B. Global physical exclusion with checked finite-orbit access

Put H1=∩_(h=0)^2 Q^(-h)G_D1 and let H1,∞ be its unbounded component. Suppose a nonempty open part of the collar's actual common fluid lies in H1,∞. If d is not parallel to a, the assumed same-data pair is impossible.

In particular this holds when D1 is globally invariant under Q, since then H1=G_D1 is connected. More generally the rest of D1 may be arbitrary if the stated access condition is checked. It is NOT inferred merely from connected G_D1.

The global input is the exact all-mode sphere relation
 (∂r-Λ_out)U1=(∂r-Λ_out)p
on a sphere about o enclosing all relevant obstacles. The nontrivial C3 character of its right side has a nonzero degree1 coefficient for nonaxial d. The mean of U1 is not set to zero. No original full-class reduction or arbitrary nonrotational-contact theorem is claimed.

## C. A finite common aperture cannot evade A in the following actual geometry

Let K1,K2 be admissible inner obstacles contained in {|x-o|<r0}, with r0<L-w, w>0, L=10w. Assume K1 is Q-invariant. Put
 C0={x=o+rn: ((r-L)/w)² < (3/4-n·e_x)/2}, r>0,n∈S²,
 D_j=K_j ∪ C0.
Assume these actual D_j have the exposed collar H, inside the inner region. Their complete complex far fields cannot agree, for ANY d∈S², including axial d.

C0 is a finite positive-thickness, positive-aperture smooth one-sided common component, separated from both inner obstacles, and each D_j has connected exterior. The three rotated C0 contain the whole sphere r=L, so the inner component of H1 does not reach infinity: B's access hypothesis really fails. Nevertheless A propagates through the actual inner component to two tied inner faces of C0 and Q^(-1)C0. Their common finite jets force a rational constant tangent-plane angle, whereas the exact face angle is nonconstant. This is a restriction on the COMPLETE actual updated response, with all common-wall interaction retained.

C excludes this specified finite aperture and inner symmetry condition, not all orbit-blocking shapes or all common components. No fabricated field inside C0, free boundary load, altered incidence, or vanishing oriented source is used.

## D. Geometric nonemptiness and the coupling distinction

The collar hypotheses are compatible with finite admissible genuinely nonrotational geometries (not asserted same-data or local PDE realizations). One explicit construction, fully given in the proof, revolves two smooth oval cross-sections around the circle, then applies a nonzero real θ-dependent fiber displacement ε cos(3θ)t^5 to the second one. Their complete local profiles obey H; both exteriors are connected, and a full-orbit fluid corridor connects the contact sector to infinity. This supplies geometric examples in B's scope for nonaxial d.

The old fifth-order cosθ perturbation of the old m=1 auxiliary field mixes residues and is NOT covered. By contrast a leading m=3 coefficient with the present defect, varied by cos(3θ)t^5, has the required leading boundary forcing
 (3ε/2)(1+exp(6iθ))t^7.
Thus the current residue restriction permits regeneration of the mean. This equality is a leading variation diagnostic, not a physical correction or a conclusion that the higher forced equations are solvable.

## Status boundary

This is a complete scoped candidate A-D, not original full-class uniqueness or an admissible counterpair. C033 and the exact circular first-resonance algebra are carried in full in the proof. F040 is NOT a dependency. The sparse-restriction theorem of phase070 is method provenance only and is not applied to 3Z. Formal jets, complete local PDE solutions, and prescribed-plane global realization remain separate. Original UNRESOLVED; formalization NOT_COVERED; configured mathematical roles Astra/ultra, hidden backend UNVERIFIED.
