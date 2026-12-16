# N264. Where an affine identity can hide on a one-sheet first-inward surface

Assume $A$ meets the axis, and the first-inward surface is one-to-one. Use $D,L,K,W,H$ of N260 and NRS-8 in signed coordinates $x,t$ of type $a,c$. Let $\phi(s)=\alpha s+b$ with $\alpha=\pm1$. Suppose two local **unweighted** determinations of the genuine field satisfy
\[
       (H+\epsilon' W)(\phi(x),\phi(t))=\kappa (H+\epsilon W)(x,t)        \tag{1}
\]
as a product germ, with local choices of signs and a nonzero constant $\kappa$. This includes the conclusion of N262 on that surface for ordinary branches, after dividing out the square roots. Radial exchange does not change the unweighted germs as a family. No conjugation or exchange of the two vector entries is used in (1).

Put $D_1=D,D_2=\phi^{-1}D$, $K_1=K,K_2=\phi^{-1}K$, $L_i=\mathbb C\setminus D_i$. For each coordinate use the component $C$ of $D_1\cap D_2$ containing it. Either
* $\phi$ is the identity, $\kappa=1$, and the chosen germs agree, or
* **both** components are bounded (possibly the same), and for each of them and each pair $i\ne j$,
\[
   \varnothing\ne\partial C\cap D_j\ \subset\ \partial K_i\cap L_i .     \tag{2}
\]
More precisely at every point of this relative boundary a small neighborhood has $C$ precisely on the material side of the smooth arc $\partial K_i$, and the whole intervening open arc belongs to $L_i$. The unweighted profile from the material side extends across that arc for a remote opposite test, though the exterior one does not. In particular the second alternative requires an open interval of the true wall with **no analytic point**. A component of the comparison reaching the open exterior of $K_i$ just next to one of these relative boundary points is impossible.

## A comparison circuit and the actual pure wave

If one of the two components is unbounded, it contains the whole outside of a sufficiently large disk. Move that coordinate to this end within the component, make a large positive circuit there, and return with the other coordinate fixed. The unweighted product allows even the diagonal by NRS-8. Both cosine signs change, by NRS-9 and the orientation preserving complex affine map. Adding the returned equation to (1) separates the entire identity
\[
                     H(\phi(x),\phi(t))=\kappa H(x,t).
\]
The first entry is $e^{ikz}$ plus a Herglotz wave with continuous nonzero density $h(\omega)$, with signed radius $\rho=(x-t)/2$ and $z=(x+t)/(2i)$. Indeed represent the actual scattered field by an outgoing compact source. Its sine part is the angular average of $e^{ik\omega\cdot X}$ times $ik/(4\pi)$ and the source Fourier transform at $k\omega$, using normalized area. The latter transform is the far field, up to the fixed convention of the source. It cannot vanish identically by exterior uniqueness and the nonvanishing value of the incident plane on the complete wall. The complex translation in (1) is valid for this entire integral.

For fixed real $z$ and $\rho\to+\infty$, the two angular integrals tend to zero, also with the fixed complex height shift. This follows by integration in the angular coordinate along the radial direction and the one-dimensional Riemann–Lebesgue lemma. Therefore $e^{ik\alpha z+kb}=\kappa e^{ikz}$ for every $z$, forcing $\alpha=1,\ \kappa=e^{kb}$. Axial symmetry extends the remaining equality to all real space. By injectivity of Fourier transform on finite measures,
\[
                      (e^{kb\omega_z}-e^{kb}) h(\omega)=0.
\]
The support includes an open set. Hence $b=0$. The two cosine branches now agree by (1) itself.

This step uses the specified plane. The inference about $\alpha=-1$ cannot be made from independent local Cauchy data alone. For an added smooth angular density the pure atom would persist but cancellation of the total continuous density would need to be checked anew. In particular the argument does not infer a pure incident wave from high angular orders.

## Maximality at a discrepancy

Suppose a coordinate component $C$ is bounded. Its relative boundary within $D_j$ is nonempty by connectedness of $D_j$, and lies in $L_i$. At any such point $p$ choose a small disk in $D_j$. From a comparison point in $C$ near $p$, the $j$ determination gives a continuation of the $i$ field across the disk with a fixed opposite argument in the other open component or the same one, chosen different from $p$. This is valid for whichever local piece of $C$ is used, by continuation of (1) from the original pair and the product theorem. Use coordinates pulled back by $\phi$ if necessary.

The continuation gives an extension of the same $i$ profile at $p$ for a remote opposite chart. Here is the transport detail. In $D_i$ choose a compact opposite path from the fixed argument to a remote value, missing $p$, and take a small disk at $p$ separated from this path. At any first coordinate of $C$ sufficiently close to $p$ the full opposite continuation exists along that path. Solve the weighted mixed equation on the little disk times a thin simply connected tube about a simple version of the path, using the just extended horizontal datum and the known vertical datum. The square root has no zero there. The Volterra solution is unique and agrees with the original branch on its local open piece. This can be done independently on any such piece by choosing the branch there. A fixed opposite exterior test plus its chart gives the full inward profile on disks inside the material by NRS-4.

If $p\in K_i^\circ$, take the whole terminal disk inside. Concatenate the final continuation with an actual first-inward path reaching its starting point. Maximality of that analytic-element surface contradicts $p\notin D_i$. This proves (2).

Now use a small smooth wall chart contained in $D_j$ at $p$. By (2) its open material half and open exterior half each lie wholly in $C$ or wholly outside $C$ by connectedness. If the exterior half belongs to $C$, the fixed-neighbor extension just proved extends a physical exterior profile, up to the entire half-sum and sign. It then extends the real physical meridian across a smaller wall arc by the two-trace corner argument of NRS-6. More explicitly, transport the test to an opposite exterior location near the reflected point, uniformly on a small off-axis wall chart where the mixed denominator stays away from zero. Conjugation and coordinate exchange give the other extended trace. The mixed equation on the two full disks gives the physical real extension. The original regular wall is analytic there by N251 and its points belong to $D_i$. At a pole, the off-axis subarcs are enough here: in the relative boundary all points of a smaller chart must belong to $L_i$ if one open half lies in $C$ and the other does not. If both halves lie in $C$, the exterior germ extends across the pole itself as well. For that case the following argument avoids using a mixed rectangle at a diagonal pole.

Use a single opposite argument and the $j$ disk to extend the **unweighted** field on the exterior half through the pole as above. For all nearby points of the arc except the pole we have true analytic entrances by the preceding argument. On the punctured disk the extension at the chosen argument therefore agrees up to signs with the original $i$ profile by connectedness and analytic uniqueness. The only missing point locally could be the pole itself. By N260 the missing set is connected, so it would then be precisely that singleton. Its small loop changes the cosine sign by NRS-9. This contradicts single-valued extension from the exterior across the disk of a nonzero cosine profile. Take an open chart of opposite arguments to avoid an identically zero isolated test. The same argument applies if only the exterior half was assumed to lie in $C$ and the analytic entrances then put a smaller piece of the material in $C$.

Thus the exterior half cannot belong to $C$. The material half belongs to $C$ since $p$ is a boundary point of an open set with boundary locally contained in the smooth arc. No point of the intervening arc can be in $D_i$ as such a point would connect the two halves. This proves the more precise assertion, including the analyticity of the inward determination with remote opposite test. Failure of exterior extension at any off-axis point follows from the same physical corner argument. At a pole an extension on the exterior side would extend across nearby off-axis points as well.

The second alternative is a restriction on the location of a possible nontrivial affine comparison. It has not been excluded for a general smooth wall. Connectedness of the two individual complements does not imply connectedness of their intersection domains. Nor is (1) inferred for every pair of nonextendible germs. In particular a meridian projection with multiple inward elements needs a different global comparison.
