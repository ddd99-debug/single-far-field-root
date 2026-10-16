# Global characteristic product domain and exact source-growth boundary

RH_MODE=RETHLAS_ONLY. Lane I author derivation. This pays the analytic domain and source correction for arbitrary original smooth Jordan geometry; it is not merely a formal log determinant. It still does not provide the zero-curve endpoint exclusion needed for N2.

## 1. Physical geometry and globally available characteristic domain

Identify the physical plane with the complex z-plane. Let D be any original material, Gamma its smooth Jordan boundary, G=C\cl(D), and choose a0 in D. Write G*= {conjugate(z): z in G}. The two complex characteristic variables are independent:

    z=x+iy, w=x-iy,
    Omega=G x G*.

No Schwarz function of Gamma is used. The own exterior G has fundamental group Z; its generator winds once around every a in cl(D). The source point a lies on Gamma and is never in G.

For each a in Gamma, the nonvanishing holomorphic function (z-a)/(z-a0) on G has winding zero around every loop. It therefore has a single-valued holomorphic logarithm l_a(z), uniquely normalized by l_a(infinity)=0. Explicitly its derivative is

    l_a'(z)=1/(z-a)-1/(z-a0).

The normalization and path-integral construction show that l_a depends smoothly on the source parameter a, uniformly on compact subsets of G. Define l_a*(w) analogously with conjugate(a),conjugate(a0).

On the universal cover of Omega, put

    L(z,w)=log(z-a0)+log(w-conjugate(a0)).

The branch is chosen to satisfy L(z,conjugate(z))=log|z-a0|² on a physical starting neighborhood. The deck group is Z². A deck (n_z,n_w) changes L by 2pi i(n_z+n_w).

## 2. Entire kernel decomposition and actual-source continuation

Put t_a=(z-a)(w-conjugate(a)) and

    R(t)=sum_{j>=0}(-k²t/4)^j/(j!)².

The exact integer Hankel expansion gives

    Phi_k(t)=E_k(t)-(1/(4pi))R(t) log t,                 (G.1)

where

    E_k(t)=[i/4-(log(k/2)+gamma)/(2pi)]R(t)
             -(1/(2pi))sum_{j>=1}(-1)^(j+1)H_j(k²t/4)^j/(j!)²,

H_j=1+1/2+...+1/j. Both R and E_k are entire in t. This follows directly from the Y_0 power series, and the sign corresponds to Phi=(i/4)H_0^(1), L_k Phi=-delta.

For t_a, choose

    log t_a=L+l_a(z)+l_a*(w).

For real physical points this equals log|x-y|² because l_a(z)+l_a*(conjugate(z)) is the real logarithm of |(z-a)/(z-a0)|². Thus the resulting germ agrees with the actual physical kernel, rather than an arbitrarily chosen incoming kernel.

For the actual q=partial_nu U, define the entire function

    H(z,w)=-integral_Gamma R(t_a)q(a)ds_a.

On the physical slice this is exactly H_F, the full far-field plane-wave average. Define the single-valued holomorphic function on Omega

    V(z,w)=p(z,w)-integral_Gamma E_k(t_a)q(a)ds_a
            +(1/(4pi))integral_Gamma R(t_a)
                                      [l_a(z)+l_a*(w)]q(a)ds_a,

with the EXACT original incident exponential

    p(z,w)=exp[(ik/2)(exp(-i alpha)z+exp(i alpha)w)].

All integrals and their compact-subset derivatives converge uniformly because Gamma is compact and is separated from each compact subset of G or G*. Consequently the actual total-field germ has the global continuation

    U(z,w)=V(z,w)-(H(z,w)/(4pi))L(z,w).                 (G.2)

This includes the full source correction, its fixed p term, and the complete logarithmic covering. Its deck action is

    U -> U-(i/2)(n_z+n_w)H.                            (G.3)

The old large radial loop has (n_z,n_w)=(1,1), giving -iH. A physical loop has (n,-n), giving zero. This is valid globally on the stated source-separated product, including arbitrary smooth nonanalytic Gamma.

The companion physical phase U#=conjugate(U) on real points has the same logarithmic coefficient convention and its own H#; it is obtained by conjugating the actual q and exchanging characteristic variables. Formula (G.2) is applied to both phases, not only one. No outgoing property of U# is assumed.

## 3. What strict nesting adds

For a hypothetical nested original pair, take D=D_-. The entire physical annulus A=D_+\cl(D_-) lies in G. Its complex characteristic product A x A* is a subdomain of Omega. The actual outer wall Gamma_+ lies strictly inside this domain on the physical slice and is analytic by the independently reconstructed interface.

Therefore its common two-phase zero-curve germ is a legitimate complex analytic germ INSIDE Omega. It is not defined only by an arbitrary wall model. The full inner source gives (G.2) throughout the universal cover of Omega, so the zero germ can be tracked until it meets an actual zero-set singularity, the characteristic source boundary, or an end at infinity.

However, Omega has source boundaries

    (Gamma_- x G_-*) union (G_- x Gamma_-*).

An endpoint may reach one such boundary while the other characteristic coordinate remains a different, external complex point. This is not a physical point on Gamma_-; no given wall condition identifies it. Two-wall real topology therefore does not remove these off-physical endpoints.

## 4. A genuinely source-specific growth bound

Fix a compact K contained in G*. On any fixed logarithmic sheet at sufficiently large |z|, the actual outgoing source term s=U-p obeys, uniformly for w in K,

    |s(z,w)| <= C_K (1+|z|)^N (1+|log(z-a0)|)
                          exp(C_K sqrt(1+|z|)).        (G.4)

The same bound holds for s#=U#-p#. Here N can be chosen as a fixed small integer; its value does not matter for the order statement. The sheet index must remain fixed, or its contribution must be added explicitly to the logarithm factor. This is not a bound uniform over arbitrarily many deck turns.

Proof: t_a is O_K(1+|z|) uniformly in a. The Bessel power series is bounded by exp(k sqrt(|t_a|)); the harmonic-number correction is bounded by a polynomial in |t_a| times the same exponential, since H_j<=j+1 and the differentiated majorant series has that bound. The normalized l_a(z)=O(1/|z|), while l_a*(w) is uniformly bounded on K. Inserting these estimates into the ACTUAL layer integral proves (G.4). The conjugated kernel has the same majorants. The analogous bound holds with z,w exchanged.

Thus the prescribed plane wave is of linear exponential order in either characteristic variable, while its compact-source correction has at most square-root exponential order when the other variable remains in a fixed source-separated compact set. This is extra input absent from an arbitrary angular operator model.

At a common two-phase zero on the same legal sheet,

    s=-p, s#=-p#,  p#=p^(-1).

Let lambda=(ik/2)exp(-i alpha), mu=(ik/2)exp(i alpha). If |z| tends to infinity while w stays in K, (G.4) for both phases implies

    |Re(lambda z+mu w)|
           <= C_K sqrt(|z|)+O(log|z|).                 (G.5)

Both exponential inequalities are needed. A single phase would give only one side. The source amplitude one is retained in p p#=1.

## 5. Attempted global exclusion and the exact endpoint obstruction

The intended strategy was to continue the outer common zero curve to characteristic infinity, then use (G.5) and its w version to contradict the geometry of a full Jordan oval.

The first unsupported implication is:

    the actual outer common zero-curve component has a controlled
    characteristic end at infinity rather than terminating on the
    off-physical inner-source boundary.

There is no topological proof of that implication. Even the geometric circle model shows why a source-separated product can trap a complexified outer oval at finite characteristic coordinates. If D_- is the disk |z|<a and the outer model curve is |z|=R>a, its complexification zw=R² lies in Omega only for

    a<|z|<R²/a.

Its two ends meet |z|=a or |w|=a; neither reaches infinity in Omega. This is a geometric domain model, not an actual same-data obstacle construction. It isolates precisely the continuation debt, rather than suggesting that the source growth estimate itself fails.

Moreover, (G.5) is an allowed asymptotic restriction rather than a contradiction by itself. A further analytic-curve theorem would be needed even after an end is found. The argument does NOT replace the full source relation by its necessary determinant V H#-V#H=0 and does NOT claim that determinant makes U=U#=0.

## 6. Reproducibility, source records and dependencies

The only special-function import is the exact Y_0 expansion DLMF 10.8.E2 and H_0^(1)=J_0+iY_0. The relevant primary page lines 32-69 and continuation identities 10.11.E6-E7 were read; raw returns are in logs/web_0003.json. Formula (G.1) and its sign are rederived above. The logarithm existence uses zero winding, proved by the Jordan exterior topology and the ratio derivative; no conformal mapping theorem is required. Native theorem search returned no applicable stronger theorem and is preserved in logs/search_0005.json.

Reproduce (G.1), substitute log t_a=L+l_a+l_a*, verify physical branch equality, integrate with the actual q, and derive the elementary series majorants. No numerical computation or changed illumination is used.

