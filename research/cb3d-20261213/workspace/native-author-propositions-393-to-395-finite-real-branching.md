# Proposition 393. The real curve and its curvature at a singular contact

## statement

Use Proposition 391. There is a **countable** set \(E_0\subset E_1\) with the following property for almost every center. At a real failure \(y\notin E_0\), if at least one singular direction has the contact of Proposition 391, all singular directions having such a contact give the same local real analytic curve \(Y\) through \(y\). This curve has tangent perpendicular to \(n,v\). In real arclength \(s\), with \(Y(0)=y\),
\[
                      n\cdot Y''(0)\le -1/R,\qquad R=\mathcal R(c).   \tag{393.1}
\]
In particular at most two directions, opposite to one another, can have such contacts at this \(y\). Their characteristic surfaces are the complex normal null rulings of this same curve.

The exception at a countable set of locations is important. Centers having their real failure at a single location can occupy positive volume.

## proof

Use all the countably many parameter charts from Proposition 391, adding both physical signs to the enumeration. Include in \(E_0\) all point contributions there, including every real critical image of the ruled surfaces. The remaining real loci are covered by countably many small embedded real analytic curves. Add the points of distinct curve intersections where their germs differ. For each pair these points are isolated locally by real analytic identity on a regular curve and are countable. Also discard all isolated points on each curve of the intersection with the compact set \(K\) of Proposition 389. These additions are countable.

At a remaining point the real curve in the characteristic surface has tangent perpendicular to the real and imaginary parts of the conormal \(m=n+i v\). In particular \(n\cdot Y'(0)=0\). There are nonzero \(s_j\to0\) with \(Y(s_j)\in K\). Substitution in (389.3) at this very normal gives (393.1) by Taylor expansion. Uniqueness of the curve germ and the fixed \(n\) leave only opposite choices of \(v\).

For the last assertion, in a regular ruled chart \(C(u)+b m(u)\) through the real point, project the real arc to \(u\). Its derivative is nonzero, since otherwise the nonzero real tangent would be a complex multiple of a null vector. On the arc the projective direction is one of the two null directions perpendicular to its tangent. Extend the arc by real analyticity in complex arclength. The projection is then locally holomorphically invertible, and by identity the ruled surface is obtained by taking that same normal null family over the complexified real arc, also in a neighborhood of the original complex contact.

Explicitly, choose parallel real orthonormal normals \(N,V\) to \(Y\), \(N(0)=n,\ V(0)=v\), by solving \(N'=-(N\cdot Y'')Y'\) and likewise for \(V\). They are real analytic by the equation and retain their orthonormality. Extend them holomorphically and write
\[
       m_\pm=N\pm iV,\qquad m_\pm'=\alpha_\pm Y' .
\]
The surface of this contact is \(a=0\) in the local coordinates
\[
        X=Y(s)+\tfrac12(a m_-(s)+b m_+(s)),\qquad
        h=1+\tfrac12(a\alpha_-+b\alpha_+).                           \tag{393.2}
\]
The metric is \(da\,db+h^2 ds^2\). On \(a=s=0\) the factor \(h\) never vanishes for \(|R+b|>R\), since
\(\Re\alpha_+(0)=-n\cdot Y''(0)\ge1/R\) gives \(|R-2/\alpha_+(0)|\le R\). Thus these coordinates are locally available along the full exterior part of the line as well as at the real point itself. A global one-to-one normal chart is unnecessary.

# Proposition 394. Transport of the fractional terms all the way to the real curve

## statement

Under Proposition 393, at a contact for a singular direction \(v\), take the coordinates (393.2). There exists a nonzero local Helmholtz solution at \(y\) on a cover \(a=t^q\), holomorphic in \(t,b,s\), of the form
\[
        W_v=h^{-1/2}\sum_{j=1}^{q-1} a^{j/q} A_{v,j}(a,b,s),        \tag{394.1}
\]
with the \(A_{v,j}\) holomorphic. Use the branch towards positive real \(a\). For every sufficiently small real \(b_0>0\), at \((a,b,s)=(0,b_0,0)\) the difference \(U-W_v\) on the exterior determination reached from the nearby real exterior extends holomorphically, without branching. If \(p\) is the smallest positive power index of \(t\) in \(\sqrt h W_v\) with nonzero coefficient as a germ, that coefficient is a function of \(s\) alone.

There is one such fractional germ for this determination at the real curve, independent of which contact along the singular direction was used. The two labels \(v,-v\) use interchanged normal coordinates. No claim that the entire field is regular in these coordinates at \(y\) is needed.

## proof

In (393.2) the field \(F=\sqrt h\,U\) satisfies
\[
                 4F_{ab}=D(a,b,s,\partial_s)F ,                     \tag{394.2}
\]
where \(D\) has analytic coefficients of order at most two and only differentiates in \(s\). Indeed the unscaled Laplacian is
\[
 4\partial_a\partial_b+2(h_b/h)\partial_a+2(h_a/h)\partial_b
                          + h^{-1}\partial_s(h^{-1}\partial_s).
\]
Conjugation cancels both first normal derivatives. At the contact the branch coordinate of Proposition 390 and \(a\) define the same regular characteristic hypersurface, so they differ by a nonvanishing analytic factor. Taking a local \(q\)-th root of that factor transfers the conclusion of Proposition 390 to the new coordinates.

At this end write \(F=F_{\rm int}+G\) by averaging over \(t\mapsto\omega t,\ \omega^q=1\), to get the integral-power part \(F_{\rm int}\), and subtracting. Both solve (394.2) on their covers, and \(G\ne0\) by singularity. In particular \(G(0,b,s)=0\) and
\[
                4G_{tb}=q t^{q-1}D(t^q,b,s,\partial_s)G .           \tag{394.3}
\]
For the first index present on the left the right side contributes zero at the corresponding differentiated degree, so that coefficient is independent of \(b\).

Choose a finite smooth or polygonal path in the \(b\)-plane from the contact to a small positive value and then to zero. Up to the last real endpoint take it in \(|R+b|>R\). Choose its lift so that the original exterior determination near the positive end agrees with the one obtained from the contact. This is possible by the connected double cover in Proposition 387. Take a continuous local choice of \(\sqrt h\) along the path, possible by (393.1)–(393.2). The \(a\) coordinate itself is fixed on this whole chain. At \(a=s=0\) on any compact exterior subpath the old side contains a common wedge (386.1) with \(s\) replacing \(z\), since \(m_+\cdot dX=da\) at \(s=0,a=0\) in the notation of the minimum-distance differential. Here \(m_+=n+i v\) at \(s=0\). Thus positive \(a\) gives a consistent choice for the root coordinate in following the old field.

The fractional terms can be carried to \(b=0\) independently of the old field's size there. In fact give (394.3) the data \(G(t,b_*,s)\) at the original contact parameter \(b_*\) and zero data at \(t=0\). Iterate
\[
  G(t,b,s)=G(t,b_*,s)
      +\tfrac14\int_{b_*}^b\int_0^t
              q u^{q-1}D(u^q,\beta,s,\partial_s)G(u,\beta,s)
                                                    \,du\,d\beta .
\]
Here integrals in \(b\) follow the chosen path, with local open neighborhoods to give analytic continuations. On a fixed thin chain along it all coefficients are bounded holomorphic for \(|s|<r\) and small \(t\), shrinking \(r\) to fit the initial datum too. For the \(l\)-th iterate pass from radius \(r\) to \(r/2\) in \(l\) equal losses. Each application of \(D\) costs at most \(C l^2/r^2\) by Cauchy estimates, taking \(r\le1\). Ordered path integration costs \(L^l/l!\) for a fixed length bound \(L\), including short local terminal variations, and the ordered \(t\)-integration costs \(|t|^{ql}/l!\). The product is geometrically summable for sufficiently small \(|t|\), since \(l^{2l}/(l!)^2\le e^{2l}\). The solution agrees with the initial one by local integration or the power series recurrence. It continues along the path, including at \(b=0\). No integral powers of \(a\) have been created since each operation preserves the nonzero residue classes of the exponents modulo \(q\). The first nonzero coefficient survives at every \(b\) as a germ in \(s\).

Subtract \(G/\sqrt h\) from the old field in the common wedges along any compact exterior subpath. This solves Helmholtz and has ambient continuation at the starting contact by the integral part. Propagate that continuation to each exterior point of the subpath by the fixed Cartesian Goursat argument of Proposition 387. Its use is legitimate on the difference: at the line the new \(a\) and the original linear characteristic coordinate have the same differential and coincide there, so in a smaller Cartesian wedge the root is well defined with the transported choice. More explicitly their difference is bounded by \(C(|a_{\rm lin}|+|z_{\rm lin}|)^2\) uniformly on the compact subpath, by Taylor expansion in those two variables. The resulting \(G/\sqrt h\) at the real endpoint gives (394.1), with the sign fixed by the transported square root. Any two such fractional parts agree at small positive \(b_0\): their difference there is an ordinary holomorphic germ as well as a sum of nonintegral powers on a common multiple cover. It must vanish. Identity continues this equality to \(b=0\).

# Proposition 395. Real branching forced by coverage of the singular directions

## statement

At a point of Proposition 393 suppose **every singular direction** of \(U\) in Proposition 388 admits an analytic zero contact as in Proposition 391. No contacts are required of the other directions. Then on a real exterior sector at \(y\), the actual measured total has the convergent representation
\[
                     U=U_0+\sum_{v\ {\rm singular}} W_v,             \tag{395.1}
\]
where \(U_0\) is a holomorphic Helmholtz germ through \(y\) and the one or two \(W_v\)'s are as in Proposition 394 in opposite normal coordinates. Thus the germ admits continuation around the real analytic curve in a punctured real neighborhood, with finite nontrivial change of branch. The continued values are bounded near the edge. The continuation cannot agree with a \(C^\infty\) function through \(y\) even on any open cone of directions pointing strictly outwards.

In particular, an original realizer having its entire closed material in this limiting ball is impossible under the coverage hypothesis at this point. More locally, any single-valued realization of the germ on an exterior sector must fail to be available along a complete small normal circle about the curve reached from that sector. This last implication requires an actual path of agreement, including when testing a compact source inside an unknown material.

## proof

Use the common analytic frame from Proposition 393. For the direction \(v\) denote the normal coordinate \(a\) of (393.2) by \(a_v\), so \(a_{-v}=b\). On real space the normal coordinates are conjugates. On the complex disk of (387.2) write the points in vector notation as \(Z=y+\lambda n+i\lambda w\), \(w\perp n,\ |w|\le1\). For sufficiently small \(\lambda>0\),
\[
              \Re a_v(Z)\ \ge\ \tfrac12\lambda(1-v\cdot w).        \tag{395.2}
\]
Indeed at the rim point corresponding to \(v\), \(a_v=0\) and its differential is \(m_+(0)\cdot dZ\), since the \(s\)-derivative of \(X\) there is parallel to \(Y'(0)\). The error from the linear expression \(\lambda(1-v\cdot w)\) is \(O(\lambda^2 |w-v|^2)\), and \(|w-v|^2\le2(1-v\cdot w)\). At a small outward shift of the entire disk by \(\delta n\) the lower bound gains at least \(\delta/2\) by continuity of the normal derivative. The same reasoning applies to the opposite sign.

Consequently all fractional solutions of Proposition 394, with the powers taken from the positive half-plane, are available over the interior disk and on those shifted closed disks. At a singular rim direction the matching term makes the difference holomorphic through the rim by Proposition 394. Any term of the opposite direction is already holomorphic there by (395.2). At every other rim direction the old field itself extends there, by the propagation in Proposition 387 and the definition of the singular directions. Thus the remainder has holomorphic germs on the entire closed disk with agreement from the exterior. Use (387.2) on that remainder to extend it through \(y\). In applying the wave formula, the intermediate disks have the same estimates with \(0\le\lambda-t\le\lambda\) and a strict positive shift, so the wave cone is available. Real starting points in a small open cone about the outward direction also work, shrinking the angular aperture to preserve the strict bound from the shift. This gives \(U_0\) and proves (395.1).

For a real normal circle around the arc the two normal coordinates wind oppositely. The finite power series classes therefore acquire their corresponding roots of unity. A cancellation of the full branch change as a germ is impossible: after complexification the two normal coordinates are independent, and a nonzero term in a fractional class in one of them has only integer powers of the other. The same argument after a common finite root substitution in both normal variables shows that the sum of the fractional terms cannot be an ordinary holomorphic germ. The representation is bounded on the finite cover since the exponents are positive.

For the smooth assertion, order the terms in the convergent expansions in \(a_v,a_{-v},s\) by total degree, counting fractional powers with their actual positive exponents. The least degree of a nonzero fractional part is nonintegral. Its homogeneous sum is nonzero on some ray of every open real cone on the branch in question. Otherwise analytic identity on an open totally real subset away from the arc and independence of the power classes would make that homogeneous sum identically zero. The analytic frame coordinates are a real analytic diffeomorphism on real space, so one may test on straight rays in these coordinates with the corresponding initial directions in the given cone. Subtraction of the ordinary analytic part leaves a leading nonzero noninteger power on such a ray, impossible for a smooth extension by Taylor's theorem.

For a material inside the limiting ball the exterior determination agrees with the actual physical solution on the entire real sphere exterior. At \(y\) it would be smooth from that side by the smooth sound-soft boundary problem or ordinary interior regularity of its own fluid. This gives the contradiction. Finally a single-valued analytic realization along a complete small normal circuit starting with the germ would preserve the germ at return by uniqueness of analytic continuation. This contradicts the nontrivial branch change above. The argument does not continue a solution across an unknown barrier merely because a circuit can be drawn geometrically.
