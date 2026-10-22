# Main09 — full scattered-response rank in the shell dimension count

AUTHOR_UNVERIFIED personal main derivation, recorded 2026-10-13T18:40:10.491495+00:00. This is a candidate source-sensitive strengthening of the existing finite symmetry-orbit count b94bf5a4f5a56f58. It is not an accepted fact or a general nested-pair exclusion. No mathematical computation is used. The accepted b94 statement was freshly retrieved and compared in scope; its full proof is not claimed freshly reread. All new linear algebra and source steps are printed below for author scrutiny.

## 1. Same original pair and an exact finite comparison space

Fix the actual strictly nested CB pair D_- compactly contained in D_+, the fixed k,d and unit p. Suppose its complete far fields for p agree. Let E be the ENTIRE complex Dirichlet eigenspace of the shell Omega, with complex dimension m. No eigenspace or parity sector is deleted.

Let W be a finite complex span of distinct real-direction plane waves, of dimension r, such that EVERY a in W has matching outgoing responses U_-[a]=U_+[a] on the unbounded common exterior. This is an additional mathematical property of W, not extra measured data. For example the original plane has this property, and actual common Euclidean symmetries supply its finite orbit by exact covariance. A general plane direction is not added without proof.

Write C W={conjugate(a):a in W}, another complex vector space of dimension r. The matching property and continuation in the connected inner exterior imply U_-[a]=0 on the entire outer wall. Thus U_-[a]|Omega belongs to E. Real coefficients of Helmholtz and both walls imply its conjugate also belongs to E, without claiming that this conjugate is outgoing for the bare conjugate incident wave.

Define the COMPLEX-LINEAR map

    L:W direct-sum C W -> E,
    L(a,b)=U_-[a]+conjugate(U_-[conjugate(b)]) on Omega.       (1)

Both conjugations in the second argument make it complex-linear. The actual source of the second response includes the entire time-reversal correction from MAIN06 when written in outgoing form; no correction is discarded by(1).

## 2. Its complete kernel, including every non-scattering input

Set

    Z={a in W intersect C W : a|Gamma_-=0}.                  (2)

Then the proposed exact identity is

    ker L={(a,-a):a in Z}.                                 (3)

For proof, if L(a,b)=0 on the shell, unique continuation of the actual inner-exterior Helmholtz fields gives that equality on all G_-. Write U_-[a]=a+s[a], where s[a] is outgoing O(1/R). The conjugate scattered field is incoming O(1/R). Hence a+b=O(1/R) uniformly outside a ball. A finite sum of distinct real plane waves with this decay is zero: its mean squared modulus over B_R converges to the sum of squared coefficients, since every distinct-frequency cross integral divided by |B_R| tends to zero; the decay makes the same mean tend to zero. The interior fixed ball contributes O(R^-3). Thus b=-a and a is in W intersect C W.

The remaining equation is

    s[a]=conjugate(s[conjugate(a)]).                        (4)

Its left side is outgoing and its right side incoming. Thus the common field satisfies both radiation conditions; subtracting them gives vanishing outgoing far field, and Rellich/own-exterior continuation gives s[a]=0. Its full boundary datum is -a, so a|Gamma_-=0. Conversely such an a has zero scattered response; conjugate(a) also vanishes on the same real wall and has zero scattered response. Then (1) with b=-a vanishes identically. This proves(3) with the WHOLE non-scattering kernel retained.

Matching also shows that a in Z vanishes on Gamma_+: the zero scattered inner response is also the common outer response. No material continuation or resonance inverse is used.

It follows exactly that

    dim_C image L=2r-dim_C Z <= m.                         (5)

Let F_W:W->C-infinity(S2) be the actual complete scattered far-field map of the inner obstacle. Its kernel is exactly the inputs a in W vanishing on Gamma_-, by outgoing uniqueness. Since Z is contained in that kernel,

    m >= r+rank_C F_W.                                    (6)

If W=C W, equality dimZ=dimkerF_W gives the same exact lower bound in(5). The right side includes the ORIGINAL source: because p belongs to W and a unit plane cannot vanish on a nonempty real wall, F_W p is nonzero. Thus rank F_W>=1 and m>=r+1. Formula(6) is stronger than the old bare r<=m count whenever the stated finite comparison space exists. For W=span{p}, it only recovers the known m>=2, not new general-N progress.

## 3. The opposite pair and an explicit scope gain

If an actual common symmetry produces the opposite plane as well, take W=span{p_d,p_-d}, r=2, W=C W. No nonzero member a p_d+b p_-d can vanish on a whole connected compact original boundary. If one coefficient is zero it has no real zero. Otherwise its zero set is empty unless the coefficients have equal modulus, and in the remaining case d dot x belongs to a discrete arithmetic set. By connectedness of Gamma_- that continuous function must be a single constant. A nonempty bounded open material cannot have its entire boundary in a single plane: the maximum and minimum of the linear function on its closure occur on the boundary and would be equal. Hence Z=0 and

    m>=4.                                                (7)

In particular a common inversion and m<=3 would exclude the original matching unit plane. Old b94 only required nonzero even and odd shell sectors under inversion, so it permitted one-dimensional sectors; the full scattered-response count improves this conditional restriction if verified.

For inversion about o, center the two real entire inputs as cos(k d dot(x-o)) and sin(k d dot(x-o)). They have even and odd parity. The obstacle responses respect this parity. For either input a, Re U[a] and Im U[a] are real-linearly independent: if A Re U[a]+B Im U[a]=0, the finite-plane behavior at infinity first forces A=0; if B!=0 then U[a] is real, its scattered response is real and outgoing, hence zero. That would make a vanish on the whole boundary, already excluded. Thus each REAL parity eigenspace of the shell must have dimension at least2. This retains all multiplicities and does not assume a symmetry for general CB.

## 4. What this does not resolve

For larger finite plane-wave spans, the non-scattering subspace Z must NOT be silently set to zero: a general finite Helmholtz superposition can have a smooth closed nodal sheet. Equation(5) retains that entire space. A symmetry orbit supplies W without new observations, but general nonsymmetric geometry supplies only the original one-dimensional W. The latter yields precisely the already known two real phases and no contradiction. To affect general N this mechanism still needs an additional actual common input, a source-dependent upper bound on the complete shell image, or another independent restriction. It is not permission to construct a physical counterpair or vary the original walls.

This note is a bounded candidate source comparison for the active N line and an interface with A's all-common-field dimension theorem. It is not a replacement of general N by symmetric obstacles, not a reason to stop the stage, and not a request for another native call while B owns the sole slot.
