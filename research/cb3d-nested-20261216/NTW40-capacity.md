# NTW40. Capacity on bounded ordinary bands, and the high-end gluing problem

Take a compact ordinary $q$ band $K$ separated from $u,v,\infty$, for one fixed cusp at $e$. For the capacity assertion require that $x(q)$ have a single-valued logarithm on a slightly larger band. This holds on every ordinary simply connected chart, and in particular on a full annulus $R\le|q|\le R'$ for $R$ large and $R'$ fixed. The band may meet simultaneous zeros of the regular short vector. We claim that the end $b=c-e\to0$ while staying there has zero relative two-capacity on the normalization, in the following precise sense. On the inverse image of such a bounded ordinary band, intersected with $0<|b|<\rho$, there is a continuous function tending uniformly to infinity as $b\to0$ with finite Dirichlet integral. There is no zero boundary condition on the lateral edges. In particular the family of curves staying there and tending to this end from a fixed compact subset has conformal modulus zero, and one obtains arbitrarily small Dirichlet tests separating the compact subset from a sufficiently late end.

## 1. A count with the price capped, independent of the short zero set

Use the fixed test systems of NTW40-price §1 with small path enlargements and a large exterior annulus, all over $\lvert b\rvert<\rho$. We may anchor the normalized homogeneous derivative price $T$ of an actual root by paths from its position in $K$, even if $D$ vanishes there. When $x$ has a logarithm on the ordinary band, take the actual normalized homogeneous profile transported back to one fixed exterior test point along paths with the lifting of this logarithm fixed throughout. The result is well-defined as a profile germ for the point of the normalization. A change of paths preserving that lifting makes zero net turns of the cusp ratio in the small $b$ range; the common scale sign does not change the normalized profile. In finitely many ordinary comparison disks choose the fixed paths realizing this lifting. This involves only bounded extra turns on a finite compact cover. For the count alone there is no need for a global log of $x$; a finite list of local disks with bounded additional turns suffices.
First, at fixed $b$, the number of points of the whole band whose local actual prices $T_i$ are at most $T_*$ satisfies
\[
                    N_{\le T_*}(b)\le C(1+\log T_*).                \tag{1}
\]
Take any finite list satisfying the cap, as in NTW40-price. At the initial common anchor the difference $\chi D$ between any two transported normalized combinations has both derivatives bounded by $C\exp(K T_*+C)$. By NTW40-unwrapped (5), some short derivative is bounded below at the fixed anchor uniformly for small $b$. Thus $\log(1+|\chi|)\le C(1+T_*)$. This replaces (2) there without any short lower bound at a moving ordinary root. The rest of §§1–3 of that file applies with $S=\max(T_*,S_*)$ and with the finite list of initial comparison disks. This proves (1), including for local prices on any one member of the finite cover.

## 2. Price exhaustion on an ordinary band carrying a logarithm

For the given ordinary band carrying the chosen logarithm, and its fixed $L=\log(e_{\rm num}+T)$ use a floor so large that its whole ordinary range is in the anchor plateau. There $|d L|\le C|db|$ by NTW40-barrier §2 directly on the normalization, including at a ramified point by the local parameter. Indeed the tests concern the homogeneous profile at fixed test positions and the only local parameter for its changes is $b$; the actual root is used for its value bound only. The estimate can equally be interpreted for weak derivatives in a local parameter.

Set $v=\log(1/|b|)>2$, and
\[
                   Q_i=\max\{\log L,\,(\log v)^{1/3}\}.
\]
For the first term (1) gives
\[
                \sum_{\text{points over }b}(1+L)^{-2}\le C
\]
by summation over dyadic $L$, so its Dirichlet contribution is finite. Where the second term is active, $L\le\exp((\log v)^{1/3})$, so the multiplicity there is at most $C(1+\exp((\log v)^{1/3}))$ by (1). Its Dirichlet integral is bounded by
\[
             C\int_2^\infty (1+\exp((\log v)^{1/3}))
                           \frac{dv}{v^2(\log v)^{4/3}}<\infty .
\]
These estimates follow from the area formula on the normalization and are uniform over the finitely many fixed charts. Thus the whole specified band has a finite-energy exhaustion to the deleted end.


Explicitly, on a fixed compact subset let $Q_i\le C_*$, and use the truncations
\[
            \min(1,\max(0,Q_i-C_*)/N).
\]
They are one for all sufficiently small $|b|$, and their Dirichlet integrals are $O(N^{-2})$. The normalized absolute differential of $Q_i$ divided by $N$, truncated to this transition range, gives the analogous curve modulus estimate. Local Lipschitz representatives follow from the active tests, or one may take the same displays using the local Lipschitz upper bounds for the two active gradients. No integration of characteristic-coordinate area over infinitely many unweighted inverse points is required.

## 3. Nonextensions and counterchecks

1. If the ordinary band winds about one of the two foci with nonzero net winding of $x$, the derivative price in a fixed comparison chart changes by addition of a short multiple at a reset. The above proof does not automatically give a single-valued continuous test on the entire annular inverse in this case. A smooth partition in $q$ would introduce terms involving the $q$ derivative of the partition. Finite energy of a weighted pullback of $b$ area does not bound such terms; the $q$ projection itself has infinite ordinary multiplicity in NPH-2.
2. Nor has the bound been extended to a band including the full height end $|q|\to\infty$. At a controlled high point of price much below the height the plateau derivative argument does not bound $|d\log T|$ by $C|db|$. N272 bounds the projected multiplicity of this high part by one; the pullback of a finite $b$-area test there is therefore harmless. This alone does not bound the energy needed to match to the actual price test across its edge. Passing first to an arbitrary fixed exterior annulus and then increasing its outer radius has no uniform justification here.
3. Even when bounded ordinary ends have small capacity, the many projected preimages over a given ordinary $x$ in NPH-2 need not be multiple points over a single $b$. The prescribed plane is used through NTW40-shear and the common strip argument of NTW40-price. Nothing in the scalar logarithmic exhaustion argument supplies an exact incident correction for a mixed wave.

**INCOMPLETE — OPEN** for the general strict nesting problem. The count and the capacity statement are conditional deductions in the isolated toroidal alternative only.
