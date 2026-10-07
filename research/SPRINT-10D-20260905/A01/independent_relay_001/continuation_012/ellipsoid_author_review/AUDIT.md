# Independent complete review of the ellipsoidal extension candidate

Role: bounded author-side independent mathematical review, Astra / ultra, A only. This is not a native fresh verdict. No native request, Git mutation, publication, B action, installation, additional worker or numerical certificate was run.

## Inputs and conclusion

The entire eight-section author PROOF was read and then retained as an exact local snapshot. Its SHA256 is `fb400eaf7e4b8c1a3e49df189a312c9f150b32814ef7252ea5da2a0734431b64`; the author's eventual frozen proof has the same bytes. STATEMENT did not yet exist at the first snapshot; it was later read in full and bound at SHA256 `2689d55a8e51bfc5e787eb09d6e688d9edcfd26d9b98d15029a2761affbb9fe7`. This chronology is preserved, not relabeled as an initial simultaneous freeze.

I found no load-bearing mathematical gap in the complete extension theorem or its explicitly restricted physical corollary. The detailed checks below derive the key identities independently. The conclusion is global regularity on real R^3, not a proved holomorphic continuation throughout C^3, a Herglotz representation or an exponential-type estimate. The author explicitly separates the earlier lecture announcement from the proof.

The proof does not extend merely by replacing ellipsoids with arbitrary strictly convex analytic domains. The companion statement and complete proof in this directory give an exact exterior-pole perturbation countertest, arbitrarily close to a sphere in every fixed C^m norm. It is auxiliary and does not resolve the original physical problem.

## 1. Weak eigenspace, resonance and actual collar

The weak identity tested against u gives the exact energy equality `||grad u||_2^2=k^2||u||_2^2` for complex u as well. An infinite L^2 orthonormal set in the eigenspace would consequently be H_0^1 bounded, contradicting Rellich compactness. This is a proof for the full eigenspace; no simple-eigenvalue or complete separation premise is needed.

Smooth Dirichlet regularity upgrades each weak eigenfunction first to H^2 and then to smoothness up to the analytic ellipsoid boundary. The analytic boundary theorem applies to `-Delta-k^2` with order-zero trace and zero data: its principal symbol is positive elliptic and its half-space decaying scalar mode cannot have zero trace unless it is zero. A lower-order spectral parameter does not change that complementing condition. A priori regularity, unlike invertibility, does not require avoiding eigenvalues.

I independently read the complete Costabel–Dauge–Nicaise Theorem 2.7.1 and its proof (printed pp. 104–107), plus the analytic-class definitions (1.16)–(1.19), pp. 26–27, from the actually present primary text. The theorem gives the factorial bounds for H^2 solutions, and the definitions explicitly connect them to uniformly convergent Taylor expansions through the boundary. The complete Numdam Theorem 4.2 and following explanation on p. 217 were also read as a corroborating statement; its cited Morrey–Nirenberg proof was not claimed as independently read here.

There is a particularly direct collar argument on the convex ellipsoid. The bound on derivatives of order n+2 and a fixed H^2-to-C^0 embedding gives `sup |partial^alpha u| <= C B^(|alpha|+1)|alpha|!`, absorbing the fixed polynomial factor into B. Taylor's remainder along a segment from a boundary centre into the ellipsoid tends to zero when B times the segment's l1 length is small. Convexity keeps the segment inside the closed domain. Each resulting analytic sum solves L=0 since that equation holds on a nonempty interior part of its ball. Choose smaller normal boxes whose overlapping pieces meet the interior; analytic identity patches the sums. A finite cover yields one collar of the compact boundary. Thus this step supplies an actual exterior solution, not just formal jets.

The simultaneous eigen-equation for K propagates into that collar by the same identity principle, since K has analytic polynomial coefficients. No extra boundary data for K are imposed.

## 2. K preserves the complete Dirichlet eigenspace

Expansion of the rotation squares gives

    sum_(i<j)(x_i partial_j-x_j partial_i)^2
        =r^2 Delta - sum_ij x_i x_j partial_ij -2 x dot grad.

Hence `K=div(C grad)`, with `C=A+r^2 I-xx^T` and `div C=-2x`, and every summand commutes with Delta. On the ellipsoid, set `m=|A^-1 x|`, `nu=A^-1 x/m`, `M=A-xx^T`. Then `M nu=0` and `x dot nu=1/m`. For outward second fundamental form `II(v,w)=v dot D_w nu`, differentiating the zero boundary trace twice yields `Hess u(v,w)=q II(v,w)`, with the positive sign used by the author. The sphere test u_r/r confirms the sign.

Since Delta u=0 at a zero boundary point, the `r^2 Delta u` part of K vanishes. Symmetry and `M nu=0` eliminate both normal and mixed Hessian contractions. On tangent vectors `II=A^-1/m`; therefore

    Ku = q (tr(M A^-1)/m - 2/m)
       = q ((3-x^T A^-1 x)/m -2/m)=0.

For the ambient trace formula one can insert the tangential projection: M equals its product with that projection on both sides, so no hidden normal term remains. This calculation does not divide by q; critical boundary points are included. Commutation and smoothness then give Ku in V_k, including H_0^1 membership. Integration by parts is symmetric because both traces vanish. Finite-dimensional Hermitian diagonalization is consequently legitimate on all of V_k, including repeated axes and arbitrary multiplicities.

## 3. Hyperbolic reduction and all finite times

Under `x=A^(1/2)y`, the Hessian coefficient of `P=K-r^2 L` becomes `I-yy^T`, the drift becomes `-2y dot grad_y`, and the zero-order term is `-k^2 y^T A y`. With `y=rho omega`, direct polar differentiation gives

    P=(1-rho^2)(partial_rhorho+2 rho^-1 partial_rho)
          +rho^-2 Delta_S-k^2 rho^2 a(omega).

Dividing `(P-mu)u=0` by `1-rho^2` has the author's signs: the angular term is `-c Delta_S`, `c=1/[rho^2(rho^2-1)]>0`, and the potential is `(k^2 rho^2 a+mu)/(rho^2-1)`. Thus every slice rho>1 is a valid spacelike Cauchy slice. Choosing rho_0 strictly within the genuine collar avoids the degeneracy at rho=1. No focal coordinate singularity is introduced by this linear change and ordinary polar product.

The Galerkin argument actually proves existence on every compact time interval, without a smallness condition on its length. Projection commutes with the spectral Sobolev weights. In the derivative of the energy, the projected principal Laplacian exactly cancels the gradient-energy derivative. The remaining potential term obeys

    |<Lambda^m w_N', Lambda^m Pi_N(V w_N)>|
       <= C_m ||w_N'||_(H^m)||w_N||_(H^m).

The extra L^2 term in the energy controls either sign of V, while the minimum of c on each fixed finite strip controls the H^(m+1) norm. The constants may deteriorate with the outer endpoint, which is allowed. The estimate for the absolute derivative of energy provides both forward and backward control.

Higher time derivatives are uniformly controlled as claimed: the equation bounds w_N'' in H^m using the already available energy one Sobolev index higher; successive time differentiation only produces finite sums of smooth coefficient derivatives and already bounded w_N derivatives. All angular Sobolev indices are available because the data are smooth. Compactness and a diagonal subsequence give convergence in every finite C^r topology on the closed strip. The projected potential converges by splitting its difference into the projection of V(w_N-w) and the projection tail of the smooth limiting Vw. Initial traces pass to the limit. Energy uniqueness glues the solutions of increasing strips, producing every finite rho; it does not assert a norm bound at infinity.

The common solution agrees with the original collar by this uniqueness, so the gluing is smooth on a full open overlap. The original interior already solves P-mu, including the coordinate origin. No exterior hyperbolic existence theorem is being misapplied at the characteristic boundary.

## 4. The Helmholtz residual is propagated, not assumed

Using `[L,K]=0` and `[L,r^2]=4x dot grad+6` gives

    [L,P]=-(4x dot grad+6)L.

Application to `(P-mu)u=0`, with v=Lu, yields exactly

    (P-mu-4x dot grad-6)v=0.

The author's plus signs after division by the negative `1-rho^2` are correct:

    v_rhorho + (2/rho+4rho/(rho^2-1))v_rho
      -c Delta_S v + (k^2rho^2 a+mu+6)/(rho^2-1) v=0.

Both Cauchy traces of v vanish, because v is identically zero on an open collar, not merely because u and u_rho agree at one slice. This equation has the same strictly hyperbolic principal part and permissible smooth lower-order coefficients on finite strips. The proved energy uniqueness makes v zero everywhere outside. Finite summation over the K eigenbasis then extends every original eigenfunction; there is no infinite spectral-series interchange here.

Analyticity of the resulting smooth Helmholtz solution follows from the harmonic lift exp(kt)u(x). Analytic unique continuation on connected R^3 proves uniqueness of the global extension.

## 5. Physical consequence and exact containment restriction

If the entire closed solid ellipsoid lies in the original connected physical exterior G, then U is analytic on a neighborhood of its closure and the whole zero boundary gives a true H_0^1 eigenfunction on its interior. It cannot be identically zero there, by continuation to infinity. The extension theorem produces E globally regular; equality on the open ellipsoid propagates throughout G. Thus E-p is a globally regular Helmholtz solution outgoing outside a large ball. Imaginary Green flux on a ball, the outgoing expansion and ordinary Rellich uniqueness force E-p=0. Since p has no real zero, this contradicts the asserted ellipsoidal zero boundary.

Every use of connectedness here is either connected G or connected R^3; no pairwise common-exterior connectivity is assumed. The closed-solid containment is indispensable to this argument: a surface alone could surround part of D, where the initial U is unavailable or singular. The conclusion excludes the specified compact interior ellipsoidal solids only, not every zero surface, hidden component or original equal-data pair. The statement accurately retains this limit.

## 6. General geometry and provenance boundary

The companion `GENERAL_GEOMETRY_COUNTERTEST_STATEMENT.md` and `GENERAL_GEOMETRY_COUNTERTEST_PROOF.md` provide a complete strict-convexity countertest. They show that generic analytic boundary regularity cannot replace the exact identity `M nu=0` and the trace cancellation that preserve the eigenspace. The exterior source is excluded from the eigenfunction domain but blocks global regular continuation, even under arbitrarily small fixed-order smooth perturbations of a sphere. This does not contradict the author's ellipsoid theorem or become a source-free physical scattering field.

Before writing that test, I searched only the allowed complete C006 catalog and the present full proof, then read the catalog in full. Neither contains this explicit construction; the present proof already acknowledges the qualitative danger of later singularities. The conclusion is a bounded local comparison, not an exhaustive literature novelty claim.

The primary source URLs were attempted independently: the CDN PDF browser open succeeded; Numdam open and the browser's subsequent CDN text-find calls returned tool errors. Reading continued from the author's actual existing primary PDF/text files. The full relevant theorem/proof/classification sections described above were read; no source failure is presented as successful browsing and no original 1957 proof was claimed read. Primary file hashes and exact read locations are recorded separately. Full PDFs and extracted paper text were not copied into this review's exportable snapshots.

No required author repair was found. The original full fixed-plane uniqueness/exact-counterpair alternative remains open; the proposed new geometric countertest has its own independent complete statement/proof and is not a native verification of the author candidate.
