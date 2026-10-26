# Actual collar, its differential, and the fixed moment region

Author derivation for the one W7 candidate. No review or fact is claimed. All lengths in this file are physical lengths unless marked dimensionless. The input is the original torus of major radius (32/k), minor radius (8/k), fixed positive δ<1/(2k), original finite real Fourier profile f, and original a>0 with a||f||_∞<δ/256. The complete original material at source parameter 1 is denoted E1. On the collar leg use E_λ=Ξ_λ(E1); E_0=E1 in this notation.

## 1. Prefix and exact global flow

The prefix is the actual retained source family, rebased by Θ_t=Φ_src(t)Φ_src(3/5)^{-1}, 3/5≤t≤1. The physical reference is B_a throughout. Its historical safety and costs are the scoped W4 result bd62f7fad5a34b2f, consumed as the supplied historical source, not as a new W7 node. Rebasing does not alter the Eulerian source velocity.

Let Σ=∂B0, N=ν0, and X(y,r)=y+rN(y). Take the specified fixed smooth χ with support compactly contained in (-3δ/2,-δ/2), equal to 1 on |r+δ|≤δ/8. Every general flow bound below retains its actual derivative norms. Set W(X(y,r))=χ(r)f(y)N(y), zero elsewhere.

The normal coordinates are nonsingular on this support. Along a trajectory y is constant and

    Ξ_λ(X(y,r))=X(y,R_λ(y,r)),
    ∂_λ R_λ=χ(R_λ)f(y),   R_0=r.

This scalar ODE is an exact formula for the ambient flow, not a wave model. Compact support and smooth bounded derivatives give a global smooth flow for positive and negative time, with inverse Ξ_-λ. Differentiating the ODE gives

    c_λ:=∂_r R_λ
       =exp(∫_0^λ χ'(R_u)f(y)du)>0,
    ∂_λ D_yR_λ=χ'(R_λ)f D_yR_λ+χ(R_λ)D_y f.

The exposed housing wall r=-δ stays in the plateau: its candidate trajectory -δ+λ f(y) remains within δ/256 of -δ, solves the ODE there, and uniqueness identifies it. Thus that wall is exactly the graph -δ+λ f. The entire rounded mouths and channel walls are transported by the ODE, including portions off the plateau; no estimate below replaces a rounded mouth by a graph on r=-δ. A claim that *all* rounding lies in the plateau would need its own offset comparison, and is not used.

The support is strictly inside B_a: its outer edge has r<-δ/2 while the current boundary graph satisfies af(y)>-δ/256. It lies inside |x|<40/k and therefore misses the observation spheres. The flow fixes B_a and its neighborhood as sets and fixes the incident-load boundary at radius 45/k. The cumulative map relative to D_in is exactly Ξ_λΘ_1.

## 2. Actual cavity and physical moment support

AFFC defines the reference cavity K0=B_(z1/k)(x0), with x0 on the core circle and z1 the first positive zero of j1(z)=(sin z-z cos z)/z^2. The numerator has derivative z sin z. It is positive on (0,π], decreases from π to -1 on [π,3π/2], and has exactly one zero there. Hence π<z1<3π/2.

The original root map T_u fixes x0 and has ||DT_u-I||<1/2 on its retained range, as specified in BE009 §3. Integrating its derivative along the segment from x0 gives

    |T_u x-x0|≤3|x-x0|/2<3z1/(2k)<9π/(4k)<29/(4k)

for x in K0. The last strict inequality follows, for example, from π<22/7<29/9. Distance to the torus core circle is at most distance to x0. In contrast every point in supp W has core-circle distance

    8/k+r>8/k-3δ/2>29/(4k).

Thus Ξ_λ is identically the identity on a neighborhood of T_u(K0). This includes the actual deformed cavity and the support of the physical moment densities σ_j=(φ_j/det DT_u)∘T_u^{-1}. The moments may consequently be kept fixed on the collar pullback.

This argument does not locate the entire ambient radial cutoff of T_u. Its extension support need not commute with W. Any later compensation must retain the pushforward in its velocity. The support conclusion also does not establish the moment-complement inverse along the collar.

## 3. Exact transported metric; terminal channels are not radius-only

Use a principal orthonormal frame e1,e2 at y and let K=DN|_(TΣ), with eigenvalues

    κ1=k/8,
    κ2=cosθ/(32/k+(8/k)cosθ).

At X(y,r), define

    A_λ=diag((1+R_λκ_i)/(1+rκ_i)),
    g_{λ,i}=(D_iR_λ)/(1+rκ_i),  c_λ=∂_rR_λ.

In the frame (e1,e2,N), direct differentiation of X gives

    DΞ_λ = [[A_λ,0],[g_λ^T,c_λ]],
    j_λ=det DΞ_λ=det(A_λ)c_λ,
    C_λ=j_λ(DΞ_λ)^(-1)(DΞ_λ)^(-T)
      =j_λ [[A_λ^(-2),-A_λ^(-2)g_λ/c_λ],
                [-g_λ^T A_λ^(-2)/c_λ,
                 (1+g_λ^TA_λ^(-2)g_λ)/c_λ^2]].

Equivalently, the exact pulled gradient energy is

    j_λ ( |A_λ^(-1)(∇_Tu-g_λ u_r/c_λ)|^2
                  +|u_r/c_λ|^2 ).

This includes longitudinal stretch c, transverse curvature stretch A, shear g, and volume density j. It applies on every portion of a channel or mouth meeting the support, without assuming that all of the support lies in a straight terminal segment. The old routes are merely straight and normal on some fixed end segments; their stated lengths are not compared with δ.

On a straight normal centerline within such an end segment, its length element is multiplied exactly by c_λ. A subsegment whose endpoints have reference coordinates r0,r1 has new length R_λ(y,r1)-R_λ(y,r0). If its inner endpoint is fixed and its outer endpoint is on the housing, the length change is λ f(y). This last special formula is used only when the segment actually spans the corresponding support. Transverse vectors are simultaneously stretched by A and sheared by g. Hence replacing the physical propagation by its old length, old circular section and fixed e^{-μ_ch/h} normalization is not justified by kinematics.

No scalar action integral is asserted to equal the actual multimode transmission. Determining that transmission requires the full forced tube/receiver problem in PAIRED_RESPONSE_PROOF.md.

## 4. First variation, with every term retained

Set K_r=K(I+rK)^(-1), H_r=tr K_r and ∇_r f=(I+rK)^(-1)∇_Σ f. At λ=0,

    j'_0=fχ'+fχ H_r,
    C'_0=[[ (fχ'+fχ H_r)I_2-2fχ K_r,-χ∇_r f],
          [-χ(∇_r f)^T,fχ H_r-fχ']].

For bilinear fields u,v the coefficient derivative is therefore the integral of

    fχ'(∇_Tu·∇_Tv-u_rv_r-k^2uv)
    +fχ[H_r(∇u·∇v-k^2uv)-2∇_Tu·K_r∇_Tv]
    -χ[u_r∇_r f·∇_Tv+v_r∇_r f·∇_Tu].

This is an exact full-operator strain formula. The χ' term cannot be interpreted as a physical reflection coefficient in isolation: for locally axial tangential transport, its volume contribution can cancel other terms after integration by parts. The boundary form derived in PAIRED_RESPONSE_PROOF.md performs that cancellation without dropping mouths or channel walls.
