# Independent supporting cross-check of proof sections 5–8

Run: `20260909T072120Z_1d2715097039`  
Role: bounded supporting mathematical auditor; no claim-promotion authority.  
`RH_MODE = AUDIT_RH`  
Allowed mathematical history: only this run's complete `prompt.md` and the supplied `AGENTS.md` contract.  
Required model policy: `gpt-6-astra` / `ultra`; inherited configuration is not an independent backend attestation. No model fallback was selected.  
Output scope: this file only. No canonical state, Git, goals, other workspaces, installations, downloads, native verifier, or additional agents were used.

## Conclusion and scope

I independently reconstructed the deductions in sections 5–8. I found **no critical error and no gap in those deductions**, conditional on the explicitly identified construction and standard PDE dependencies listed below. In particular, the claimed distributional difference-kernel injection, complex eigenspace simplicity, phase/antipodal convention, compressed momentum identity, two-atom countertest, and obstruction to an entire extension of a coefficient-one physical total field are valid.

This is a supporting section audit, not a full verification verdict. The parent verifier is independently checking sections 0–4 and the primary-source scope. I did not use the author's prior verification or provenance claims as mathematical evidence and did not conduct a duplicate source search.

No first unsupported implication was identified **within the assigned sections under their stated dependencies**. Dependencies awaiting the parent's full-run audit are not reported as newly discovered gaps or false statements.

## Dependency boundary

The local checks use the following exact inputs, which must remain visible in any full-run conclusion:

1. `k > 0`; complex-linear angular distributions on the real unit sphere; the entire Helmholtz wave `W_h(x) = h(exp(i k x·omega))`; injectivity of `h -> W_h` by Fourier uniqueness for compactly supported distributions.
2. Sections 1–4 supply the specific real entire wave `W_N`, the two smooth nested bounded radial domains `O_1`, `O_2` with connected exteriors, and the connected smooth annulus `E = O_2 \ closure(O_1)`. They supply `W_N = 0` on both boundaries, `W_N < 0` in `E`, nonzero boundary radial derivatives, and the fact that `g_N` is nonzero and is not a finite complex measure.
3. The outgoing exterior Dirichlet problem for each smooth bounded obstacle with connected exterior has a unique solution for smooth boundary data. Its solution and far-field maps are linear and continuous in the smooth-data topologies, and solutions are smooth to the boundary.
4. Outgoing scattered solutions have the applicable far-field expansion; zero far field implies zero solution by Rellich and continuation. A globally regular entire Helmholtz solution that is outgoing outside a ball is zero.
5. Helmholtz unique continuation, smooth Dirichlet eigenfunction regularity on a smooth bounded domain, the divergence theorem, and self-adjointness of the Dirichlet Laplacian on its usual operator domain.

These hypotheses are sufficient for every specialization below. No support theorem for hemispherical spectra, distribution regularity upgrade, positivity of restricted momentum, or original inverse-scattering uniqueness theorem is imported.

## Section 5, in textual order

### 5.1 Physical incidence and distributional far-field extension

For `h in D'(S^2)`, compactness of the sphere makes `h` finite order. Pairing `h` against the smooth plane-wave kernel and its spatial derivatives gives an entire smooth incident field `v_h`. Hence `-v_h|boundary(O_j)` is smooth admissible exterior Dirichlet data. Polynomial growth of the incidence does not invalidate this step: the radiation condition is imposed on the scattered field, whereas the incident trace is simply prescribed on a compact boundary.

Here is a precise reconstruction of the extension used in the proof. Let `S_j` be the continuous exterior solution map from boundary data to outgoing scattered solutions, and let `A_j` be its continuous far-field map. For direction `d`, write `p_d(x)=exp(i k x·d)` and

`K_j(xhat,d) = A_j(-p_d|boundary(O_j))(xhat)`.

The map `d -> -p_d|boundary(O_j)` is smooth as a map into smooth boundary functions. Continuous linearity implies that angular derivatives commute with `A_j`; thus `K_j` is a smooth kernel in its angular variables. Its canonical extension is

`(F_j h)(xhat) = h_d(K_j(xhat,d))`.

Since distributional pairing against the smooth incident kernel also commutes with the continuous linear maps, this equals `A_j(-v_h|boundary(O_j))`. One may justify the interchange using smooth angular approximants to `h`: their incident traces converge in every smooth seminorm on the compact obstacle boundary, and both sides converge by continuity. Thus the extension is indeed the physical scattered far field for incidence `v_h`; it is not an assumed unrelated operator on distributions.

The proof does not need `k^2` to avoid the obstacle's interior Dirichlet spectrum. Outgoing exterior Dirichlet uniqueness and solvability remain the relevant inputs.

### 5.2 Equality of far fields yields an annular Dirichlet eigenfunction

If `(F_1-F_2)h=0`, the outgoing field `u_1^{s,h}-u_2^{s,h}` has zero far field on the exterior of `O_2`. Rellich and continuation give equality of the scattered fields there. The incident field is the same for both problems, so `U_1^h=U_2^h` on that connected exterior.

The function `U_1^h` solves Helmholtz throughout `E`. Its trace on the inner boundary is zero by the `O_1` sound-soft condition. At the outer boundary, `U_1^h` is smooth across that surface because the surface is separated from `O_1`. Equality with `U_2^h` on the outer side and smooth boundary trace of `U_2^h` force the trace of `U_1^h` there to be zero as well. Therefore `U_1^h|E` is in the complex `k^2` Dirichlet eigenspace, including the possible zero vector.

There is no replacement of a complete boundary by a local patch in this step.

### 5.3 Injection of the restriction map

Suppose the restriction just constructed is zero. The open annulus is contained in the connected exterior of `O_1`, so unique continuation gives `U_1^h=0` on that whole exterior. It follows that `v_h=-u_1^{s,h}` outside `O_1`.

In particular, `v_h` is outgoing outside a ball containing `O_1`. It is also entire and globally solves Helmholtz. Entire-outgoing uniqueness therefore gives `v_h=0` everywhere; Fourier injectivity then gives `h=0`.

Thus `h -> U_1^h|E` is a complex-linear injection from the distributional difference kernel into the annular eigenspace. No false claim that `U_1^h` is entire is used: it is the already-entire incident field `v_h` that becomes outgoing in the zero-restriction case.

### 5.4 Simplicity over the complex numbers

Set `w=-W_N`. The construction provides `w>0` in `E`, `w=0` on `boundary(E)`, and `Lw=0`. Nonzero radial derivative implies nonzero full gradient on both boundary components. Thus `w` is a valid local boundary coordinate, positive on the domain side.

For any complex Dirichlet eigenfunction `phi` at `k^2`, regularity gives smoothness to the boundary and zero trace. In a local chart `(y,t)` with `t=w`, division is justified explicitly by

`phi(y,t)/t = integral_0^1 partial_t phi(y,r t) dr`.

Consequently `eta=phi/w` is smooth up to both boundary components, as well as in the interior. Smoothness up to the boundary is all that the subsequent integration needs; extension across the boundary can be achieved in the usual smooth charts if desired.

Expanding `L(w eta)=0` and using `Lw=0` yields

`w Delta eta + 2 grad w·grad eta = 0`,

and multiplication by `w` gives

`div(w^2 grad eta)=0`.

Multiply by `conjugate(eta)` and integrate. The boundary term is `conjugate(eta) w^2 partial_nu eta`, which vanishes because `eta` and its derivative are bounded and `w=0`. Therefore

`integral_E w^2 |grad eta|^2 = 0`.

The formula is valid for complex `eta`: `grad(conjugate(eta))·grad eta=|grad eta|^2`. Since `w>0` in the interior, smoothness implies `grad eta=0` throughout `E`; connectedness makes `eta` one complex constant. Thus the eigenspace is precisely `span_C{W_N|E}`. This argument proves simplicity directly and does not presume a ground-state theorem or impose a real-eigenfunction restriction.

### 5.5 Exact kernel and measure intersection

The injection and the preceding simplicity show that the distributional difference kernel has complex dimension at most one. The vector `g_N` lies in the kernel because its entire incident wave already has zero trace on both obstacle boundaries; the scattered solution for the homogeneous boundary data is zero by exterior uniqueness. Its mass-one property makes it nonzero. Therefore the kernel is exactly `span_C{g_N}`.

If a nonzero scalar multiple of `g_N` were a finite complex measure, division by that scalar would make `g_N` a finite complex measure, contradicting section 4. The kernel's intersection with finite complex measures is consequently `{0}`. Each `delta_d` is a nonzero finite measure, so it is excluded for every direction `d` for these particular obstacles.

This proves the local implication asserted in T2, conditional on the construction inputs; it does not give an equal-data plane-wave counterpair or a statement about all obstacle pairs.

## Section 6, in textual order

### 6.1 Real phase from a simple Dirichlet eigenspace

The argument uses the standing nonzero-incidence assumption `g != 0`. If the restriction of `W_g` to the nonempty domain were zero, continuation and Fourier injectivity would contradict that assumption. The real Dirichlet Laplacian preserves complex conjugation. A one-dimensional nonzero complex eigenspace therefore has a nonzero real generator: the real or imaginary part of any nonzero member supplies one. Thus `W_g=c phi` on the domain for a nonzero complex number `c` and a real eigenfunction `phi`.

The real-analytic function `Im(W_g/c)` vanishes on a nonempty open set and hence everywhere on connected real space. Equivalently, `W_g/c` is a globally real entire Helmholtz field. The constant-phase assertion does not require that this real field have one sign.

### 6.2 Complex-linear distribution and antipodal conventions

For a complex-linear distribution, the proposed formula

`(J_ang g)(psi)=conjugate(g(conjugate(psi(-omega))))`

defines a distribution complex-linear in `psi` and an antilinear involution in `g`. For the real-space plane-wave test `psi_x(omega)=exp(i k x·omega)`, one has

`conjugate(psi_x(-omega))=psi_x(omega)`.

Therefore `W_(J_ang g)(x)=conjugate(W_g(x))` exactly, with no missing sign or phase. Applying this to `g/c` and using Fourier injectivity yields `J_ang(g/c)=g/c`. In unscaled form this is `J_ang g=(conjugate(c)/c)g`.

Conjugation of a distribution preserves its support, and pullback by the antipodal diffeomorphism negates that support. The preceding relation therefore implies `supp(g)=-supp(g)`. Since a nonzero distribution has nonempty support, this is incompatible with support in `omega·v >= a > 0`.

### 6.3 Closed-hemisphere finite measures

Under the same simple-eigenspace assumption, antipodal symmetry and closed-hemisphere support force support in `omega·v=0`. For a finite measure, the integrands for `W_g(y+t v)` and `W_g(y)` agree on the measure's support, so the fields are equal. This step is justified for complex measures as well as positive measures.

For any interior point `x`, the component containing zero of `{t: x+t v in Omega}` is a bounded open interval. Its endpoints lie on the boundary. Translation invariance of the field along that line and the zero boundary condition imply `W_g(x)=0`. Repeating for every interior point, then applying continuation and injectivity, contradicts `g != 0`.

This correctly excludes closed-hemisphere **finite measures at simple eigenspaces**. It does not exclude arbitrary closed-hemisphere distributions: a function's pointwise vanishing on the support does not force a positive-order distribution to annihilate it. Transverse jets can distinguish the two exponential tests, exactly as the construction shows.

## Section 7, in textual order

### 7.1 Zero compressed momentum

For a smooth bounded domain and a Dirichlet eigenfunction `w`, the product `x_v w` is in the domain of the Dirichlet Laplacian: it is smooth up to the boundary and still has zero trace. Writing `A=-Delta`, one has

`A(x_v w)=k^2 x_v w - 2 partial_v w`.

For `u,w` in the same eigenspace, self-adjointness gives

`<u,A(x_v w)>=<Au,x_v w>=k^2 <u,x_v w>`.

Substitution cancels the `k^2` terms and yields `integral conjugate(u) partial_v w=0`. Thus every matrix element of the compression of `-i partial_v` to this eigenspace is zero, without a simplicity assumption.

This does not assume that the first-order Dirichlet momentum operator is itself self-adjoint. Only self-adjointness of the Dirichlet Laplacian is used. The quadratic current integral also vanishes for such an eigenfunction, since it is the imaginary part of the displayed integral.

### 7.2 Two-atom current, including constants

Put `A=exp(i k omega_1·x)` and `B=exp(i k omega_2·x)`. For `W=A-(3/2)B`, the directional derivative is `partial_3 W=i k(A-(3/4)B)`. Direct multiplication gives

`conjugate(W) partial_3 W = i k [17/8 -(3/4) conjugate(A)B -(3/2) conjugate(B)A]`.

Taking its imaginary part therefore yields

`J_v=k[17/8-(9/4)cos(theta)]`, where `theta=k(omega_1-omega_2)·x`.

The direction difference is `(-sqrt(3)/2,0,1/2)`, of norm one. In the stated ball, `|theta|<=1/4`, so `cos(theta)>=31/32`. Exact rational simplification gives

`17/8-(9/4)(31/32)=-7/128`.

Hence the current is strictly negative at every point in that ball, and so is its integral over the ball's positive volume. Both spectral directions nevertheless satisfy `omega·v>=1/2`.

For the positive-measure variant, `W=A+(3/2)B` gives the sign `+9/4` before the cosine. Taking `x_0` with `k(omega_1-omega_2)·x_0=pi` changes that cosine to `-cos(k(omega_1-omega_2)·(x-x_0))`. Thus exactly the same negative-current estimate holds in the translated ball. Such an `x_0` exists because the direction difference is nonzero.

The test disproves general positivity of this quadratic expression after spatial restriction. It does not refute positivity under an additional full Dirichlet-boundary hypothesis, since the ball here is not a zero domain of the field.

### 7.3 Local zero planes

With `b=sqrt(1-a^2)>0`, the field is

`[exp(i k (b x+a z))-exp(i k (-b x+a z))]/(2i)`.

The two unit directions `(b,0,a)` and `(-b,0,a)` lie in the strict hemisphere specified by `a>0`. Its zero set is exactly the displayed collection of planes because its exponential factor never vanishes. The modulus is invariant along `z` lines. If a bounded domain had its complete boundary in this zero set, the line-endpoint argument applied to the modulus would force the field to vanish at every interior point, a contradiction. The local-patch example and its stated limitation are both valid.

## Section 8, in textual order

The packet explicitly leaves the strict-hemisphere whole-boundary question at arbitrary multiplicity unresolved. Neither the preceding annular example nor the current calculation settles it. That limit is consistent with the claims actually made and is not an omitted proof of a claimed theorem.

For the original coefficient-one setting, let `p_d=exp(i k x·d)` and `U_D=p_d+u_D^s` on the connected exterior of a nonempty smooth sound-soft obstacle. If an entire Helmholtz field `T` agreed with `U_D` on the whole exterior, then `T-p_d` would be entire and would agree with the outgoing scattered field there. It would therefore be outgoing outside a ball. Entire-outgoing uniqueness yields `T-p_d=0` everywhere.

The exterior equality would now give `U_D=p_d`, contradicting the zero boundary trace of `U_D`: the coefficient-one plane wave has modulus one on real space and never vanishes. If the agreement were assumed initially on a nonempty exterior open set, unique continuation for `T-U_D` on the connected exterior first gives agreement throughout that exterior, so the same contradiction follows.

The statement therefore correctly identifies an actual obstruction to this entire-extension route for coefficient-one incidence. It does not merely note absence of a proof, and it does not incorrectly apply that obstruction to `g_N`: its incident wave already vanishes on both boundaries and its scattered field is zero.

## Potential objections examined and resolved

- Distributional incidence is not assumed to be outgoing. The exterior solver radiates only the scattered part, and outgoingness of the incidence is deduced only in the zero-restriction injection argument.
- Equality outside `O_2` legitimately yields the inner-side trace on its boundary because `U_1` is smooth across that surface.
- The quotient argument needs no spectral variational theorem and works for complex eigenfunctions; the conjugated energy identity has the correct sign.
- No missing factor of `c`, complex conjugation, or antipodal sign occurs in section 6.
- The momentum calculation uses the Laplacian's self-adjointness, so the possible non-self-adjointness of a first-order Dirichlet momentum operator causes no defect.
- The positive-measure variant changes the cosine sign before translating the ball, and the stated translation gives exactly the original bound.
- The local-plane example uses invariance of the modulus, whereas the equatorial-measure argument uses invariance of the field itself; both are sufficient for their respective line-endpoint arguments.

These were investigated as possible failure points and did not produce an error. No failed computation, retrieval, or source access was used or suppressed in this supporting cross-check. All calculations here were symbolic deductions written explicitly above.

## Reproducibility and remaining handoff

Read this run's `prompt.md` in its supplied order. Reconstruct sections 5–8 using the dependency list above; expand the exterior far-field kernel, the weighted quotient identity, the antipodal conjugation on the exponential test, the Laplacian commutator, and the two-atom product exactly as displayed. No executable numerical certificate is needed or claimed by this audit.

First open arrow outside this bounded supporting audit: independent verification of the construction in sections 0–4 and the exact standard-PDE/source dependencies, together with this local deduction audit, **to the parent's full-run verification verdict**. This is an audit handoff, not a newly detected mathematical gap.

Terminal supporting-lane status: `CHECKPOINT`.
