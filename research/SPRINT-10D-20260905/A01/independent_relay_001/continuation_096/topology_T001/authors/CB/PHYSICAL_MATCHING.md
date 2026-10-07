# Full physical matching and its failed retuning in the explicit collar family

Use the finite materials, sphere and fluid port from `GEOMETRY.md`. The present author records the exact necessary system and applies the local obstruction; the lead separately owns the general H¹ gluing theorem.

Let `B=B_3((-4,0,0))`, `Ω_j=B\closure(D_j)`, and let `E` be the common exterior fluid outside `B`. Write `W_j=∂D_j∩B` and `W_e=∂D_j\closure(B)`, including all seam and tube pieces. In each internal energy space

`V_j={u∈H¹(Ω_j): trace_(W_j) u=0}`,

the admissible port space is the range of `trace_S` with the quotient H¹ norm. The two ranges identify through the identical collar of the fluid port. This uses a fluid port with edge; no multiplication of whole-sphere harmonic data by a discontinuous cap indicator is used. Smooth traces supported away from the edge are dense in the appropriate zero-wall trace space; its edge behavior is retained by the quotient definition.

The complete interior Cauchy relation is

`C_j(k)={(v,η): u∈V_j, (Δ+k²)u=0, trace_S u=v, conormal_(n_j,S)u=η}`.

Conormals are weak functionals on the trace space, with the normal outward from `Ω_j`. This relation remains meaningful at every interior resonance. Define the entire finite-dimensional real kernel

`K_j=ker(-Δ^D_(Ω_j)-k²)⊂H¹_0(Ω_j)`.

If `ψ∈K_j`, Green's identity imposes the compatibility condition

`<v,∂_(n_j)ψ>_S=0`.

There is one such condition for every kernel vector, not merely one selected eigenfunction. Whenever an internal solution `u_j^0(v)` exists, all internal solutions are

`u_j^0(v)+Σ_(α=1)^(dim K_j) a_(jα)ψ_(jα)`, `a_(jα)∈C`,

and their conormals differ by the full sum `Σ a_(jα)∂_(n_j)ψ_(jα)`. Possible linear dependence of port conormals must be retained, rather than replacing this relation by a single-valued inverse. The self-adjoint Fredholm compatibility conditions arise directly by testing every kernel element; no nonresonance is stipulated here.

On the exterior side let `U_e^0=p+s_e^0` solve the actual exterior Dirichlet problem with zero trace on `S∪W_e`, for the original `p=exp(ik d·x)`. The scattered part alone is outgoing. Its conormal on `S`, pointing out of `E` into `B`, is `η_p`. Let `Λ_e^+v` be the conormal of the outgoing homogeneous correction with trace `v` on `S` and zero on `W_e`. Thus the real exterior relation is

`η_e=Λ_e^+v+η_p`.

The nonzero affine forcing term is not dropped or replaced by freely assigned local illumination. The exact common-port matching requirements are

`(v,-Λ_e^+v-η_p)∈C_1(k)∩C_2(k)`.

If all traces and opposite conormals match, the weak Green formulas across `S` have cancelling interface terms and no surface source. The assembled fields solve the Helmholtz equation on each own exterior, vanish on every actual material wall, have the original incidence and outgoing scattered parts, and share the exterior field. Conversely any physical equal-field pair gives precisely these traces and conormals.

For the finite collar family in `GEOMETRY.md` this affine intersection is empty. Indeed any point in it would give the physical pair contradicted by `PROOF.md`. This conclusion is independent of the dimensions of `K_1,K_2`, of spectral retuning, and of the values of all the coefficients `a_(jα)`.

In particular, tuning a comparison-domain eigenvalue back to `k²` does not solve the physical system. The field so obtained would still have to vanish on the explicit new flat seam. The theorem proves that no choice of the full field can do that in this family. All azimuthal modes are included in the weak spaces and in the proof; there is no axial averaging or finite modal endpoint.

## What remains open outside this collar family

The later proof in `SMOOTH_SEAM_SUCP.md` also excludes co-designed nonanalytic collars whenever a regular one-sided detachment strip remains. An escaping construction must leave that class, for example by avoiding a shared collar or using a contact set not covered by the full-sided-strip hypothesis. It must then establish the entire affine Cauchy intersection above. Restoring a multidimensional comparison-domain resonance is necessary but does not by itself prove any port compatibility or the original-plane forcing equation.
