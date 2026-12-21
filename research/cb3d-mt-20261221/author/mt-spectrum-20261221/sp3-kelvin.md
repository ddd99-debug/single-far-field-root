# Kelvin pairing of the two contact projections

We apply **sp3-cross.md** and **sp3-inverse.md** to the reflection geometry of the companion author files **../mt-edge-20261221/edge-ray-geometry.md**, **../mt-edge-20261221/edge-ray-reflection.md**, denoting their formulas by (R1)–(R9). In particular the genuine reflection is (R7) including its radial integral. This note treats the spatial operators and all high-order regularity needed for the local inverse. It preserves the scalar integral cancellation (R9).

## 1. Separating the *controls* on the shared platforms

Use \(R=1\) in numerical examples. Denote the physical exterior solution by \(u_a\) and the meridian variables of an exterior point \(X\) by \(U,\tau\), those of its inverse \(Y\) by \(V,\tau\). Thus
\[
                  V=qU,\qquad q=R^2/|X-O|^2<1 .
\]
Take \(s\) to be arclength on the projected boundary \(\partial D\) in \((\rho,t)\), and integrate in the physical azimuth of the target point on that boundary. An active slot is a compactly cut off subarc of a genuine quadratic contact. There are two kinds:

* At a high slot use the exterior point \(X\) itself for the designated sheet, with \((U,\tau)\in\partial D\). Throughout its controlling collar require \(V\) strictly between the horizontal endpoints of the platform.
* At a low slot use the inverse of the target \(Y\), with \((V,\tau)\in\partial D\), as the designated physical sheet \(X\). Require \(U\) strictly between the horizontal endpoints of the platform throughout this collar.

Use disjoint active collars. This may require distinct \(q\) bands for the two kinds, even for slots contributing to different parts of \(\partial D\). There is no restriction on whether \(q_i(s)\) is constant, provided it is smooth and the angular chart is regular. Choose \(z=\phi-\phi_i(s)\) in the designated target's azimuth. The angular derivative of \(q\) at fixed target meridian coordinates must be nonzero in the slots. This holds in (R3), since at an exterior target \(q^{-1}\) is affine in the transverse coordinate along \(O\) with nonzero coefficient; at an interior target \(q=|Y-O|^2/R^2\) is so affine. The azimuthal derivative of that transverse coordinate is nonzero when the other transverse coordinate stays away from zero. The same argument applies after a rotation about \(L\) using the transverse coordinates relative to the rotated center.

In the first numerical example of the geometry note one can use high slots for \(U\ge1\) and low slots for \(V\le1.5\), with \(q_i\in(.49,.51)\). In the second one can use \(U\ge1.55\) and \(V\le1.65\), with \(q_i\in(.39,.41)\). Indeed the high images in the latter case are between \(.39\cdot1.55>.58\) and \(.41\cdot4.8<4.5\), while the low precursors are between \(.56/.41>.58\) and \(1.65/.39<4.5\). The strict margins allow slightly larger open intervals and small collars, so that smooth cutoffs can cover the whole meridian. Distinct bands can be chosen for the two coverings. Formulas (R3)–(R4) give genuine quadratic separation in the physical normal-coordinate charts. For example near a low contact the other cutoff \(E\) is zero and the wall equation is
\[
             C(V)+J(\tau)-1 + ((q-q_i)/\epsilon_i)^2=0 .
\]
The first three terms define the designated sheet with nonzero normal derivative, positive in the direction pointing out of the projected body. The derivative in the \(z\) direction of \(q-q_i\) is nonzero. The implicit function theorem in physical normal length therefore gives \(y=-z^2A_i\) with \(A_i>0\) as required. The high case uses \(E(U)\) in place of \(C(V)\). The same local hypotheses may be imposed on a separately built smooth slot. In particular the controlling arc need not be an entire component of the contact set.

Small real controls (F2) on these disjoint collars preserve the two projected containments. In the designated coordinates the graph stays on the inside of its own sheet by positivity of the perturbed quadratic coefficient. For the other projection the horizontal variable is in the strict interior of the platform range, and \(\tau\) is identical to the designated one. Thus that projection is also allowed. For (R2)–(R5) the strict interior containment of all open image segments persists: the bounds in (R5) use only the two closed projected containments and the strict numerical bounds for \(q\) on the changing collars. The unchanged connecting tubes have their own strict margins. More generally use only slots preserving those containments and the radial transversality in §3.

## 2. The overlapping endpoint term is transverse

Use (R8) for the leading inverse endpoint. On a shared platform of the two sheets the *spatial* surface is the same: it is the level set \(\tau=\pm\tau_0\) in the physical source variables. However the two angular fibers are different. At a high designated contact, on the other angular fiber \(V\) is fixed and
\[
                   \left.\frac{dU}{dq}\right|_V=-V/q^2\ne0.
\]
At a low designated contact, on the other angular fiber \(U\) is fixed and
\[
                   \left.\frac{dV}{dq}\right|_U=U\ne0 .
\]
At contact \(s\) has nonzero derivative with respect to the designated horizontal parameter on its platform, including the join to the rounded part. On the shared platform these are precisely derivatives of the physical collar coordinate \(s\), since there \(y=0\). Along the other angle \(dq/d\phi\ne0\). Consequently the change from that angle to the designated \(s\) variable in (C1) is a local diffeomorphism. This also holds in open neighborhoods of the contacts. The other sheet in the changing collar is the whole platform \(\tau=\pm\tau_0\) since its own horizontal coordinate is strictly interior. At a curved join that sheet is on the outward side of the designated sheet, so its signed normal height \(g\) is nonnegative, even if separation is flat at the join. This verifies all of (C1). The same argument works for a variable \(q_i(s)\); differentiating a locus \(V=q_i(U)U\) along a contact is a different operation.

The secondary endpoint therefore enters \(C\) of (C2) and is \(C^2\) into \(C^{2m-2}\), with (C4) at high levels. At a smooth seed the crossed endpoint derivative actually gains arbitrarily many derivatives. To see this insert (S5) in the secondary observation, after changing its angle to \(s\). Its carrier is \(e^{i\kappa s}\). The amplitudes involve \(Z=\sqrt{|\kappa|}z(s,v)\) and \(T=|\kappa|(g+z^2 A)\) with \(g+z^2 A\ge0\). Derivatives of order \(h\) in \(s,v\) of the exponential-polynomial amplitudes cost \(O(|\kappa|^{h/2})\) on a fixed compact patch after decreasing the decay constant: first derivatives of a smooth nonnegative function are bounded by a constant times its square root, and higher derivatives of that function are bounded. Integrate by parts arbitrarily often in \(s\) against the carrier. This gives faster than any inverse power in each specified output norm, using (S5)'s global remainder at sufficiently high order. This linear observation alone would not prove the nonlinear estimate of **sp3-cross.md**.

For the designated high slot the direct weight is \(\cos\phi\) and \(p_i=1\) in (C3). For the designated low slot use
\[
              w=-q^{-1/2}\cos\phi,\qquad p_i=q .
\]
Indeed the exterior sheet is obtained by inversion of the target, with length factor \(1/q\). A shift of azimuth by \(\phi_i(s)\) does not change the inverse-metric \(ss\) entry before inversion, since \(s\) is still the target arclength coordinate. These formulas use the actual normal derivative on the physical wall and the gap measured in physical length on the exterior sheet. If using \(q\) instead of angle as integration variable the corresponding Jacobian must be included.

In particular there is no need for a large derivative of \(q_i\), or any expansion of a map between one-dimensional contact curves. The scalar relation (R9) for the paired component remains true: an integral can be preserved by an arbitrarily smoothing operator. The claim about regularity allows finite obstructions and does not rule out that or any other scalar cancellation.

## 3. Which parts of the Volterra term can meet a changed collar?

For an interior target \(Y\) with \(\sigma=\log(R/|Y-O|)>0\), set
\[
 X=O+R e^\sigma\omega,\quad
 X_\lambda=O+e^{-\lambda}(X-O),\qquad 0\le\lambda\le\sigma .
\]
The Volterra part of (R7) evaluated at \(Y\) is exactly
\[
   -\int_0^\sigma e^{\sigma-\lambda/2}
           K(\sigma,\sigma-\lambda)\,u_a(X_\lambda)\,d\lambda .    \tag{K1}
\]
All weights here are smooth up to the endpoints on the compact target region, which avoids \(O\). If \(0<\lambda<\sigma\) and \(X_\lambda\) belonged to the closed material, \(Y\) would lie on the *open* inward radial segment from the inverse of \(X_\lambda\) to \(O\). By strict segment containment its projection would belong to \(D\), contradicting the target \(\partial D\). Thus the open path is entirely in the exterior. At its spherical end \(X_\sigma\) the same argument excludes a point in the closure of a nonspherical attachment when its image has the strict segment property up to the attachment. The central sphere itself is unchanged and has zero Dirichlet trace. For the tube geometries in the companion notes the entire attachment region near \(q=1\) has strict margins. At an endpoint \(X\) on an active arc, \(q\) stays below one with a fixed margin, so \(\sigma\) stays strictly positive.

Localize (K1) on the compact target by smooth cutoffs. The only parts that can meet the active sets \(S_i\) are at \(\lambda=0\), by the preceding argument. Away from these parts take the changing supports small, as in **sp3-cross.md** §1. The true solution along the remaining paths has all derivatives locally bounded in the fixed geometry, up to unchanged smooth wall patches, including fixed spherical patches. This follows from local boundary estimates for the pulled-back solution, which agrees with the physical one there, also after differentiation in controls. Where targets move across the central sphere in clear fixed patches the two formulas for the whole continued field fit smoothly by (R7) and local interior regularity across the sphere. One takes the whole field there, without claiming separate smoothness of a term abruptly cut off at \(r=R\). The fixed-patch bounds can also be obtained from this local Helmholtz equation and the uniform sup bound from (K1) and (R8). The contribution of these pieces is \(C^2\) into every fixed finite output norm. It remains to treat small \(\lambda\ge0\) near the active arcs.

The requisite transversality is that \(X_\lambda\) moves toward the outward side of the designated sheet at a positive normal speed. At a low slot consider its inverse \(Y_\lambda=O+e^\lambda(Y-O)\). Formula (R5) gives, at zero,
\[
           \dot V=V-1+q,\qquad
           \dot{|\tau|}= |t(Y)|(1-q)/V^2,                        \tag{K2}
\]
where \(R=1\). The second formula is also valid as a radial derivative when \(t(Y)=0\). On the low cap where \(C'(V)<0\), \(V-1+q<0\) in both numerical ranges. Wherever \(J'\) in the outward \(|\tau|\) variable is positive, \(\dot{|\tau|}>0\). At least one of the defining-function terms thus has strictly positive derivative and the other is nonnegative. Inversion is a smooth diffeomorphism here, giving the required positive physical normal speed. At a high slot seen by a secondary inverse endpoint, the crossing is on the shared platform with \(|\tau|>0\). The second formula of (K2) again gives strict outward speed for the high sheet, because \(\tau\) is unchanged by inversion. All these speed bounds persist in smaller neighborhoods of the compact active sets. For other numerical choices these sign and margin tests suffice; for instance the same low-cap test applies with \(V\le .58,\ q\in(.395,.405)\).

Near a high slot the cross change of variables from the target angle to \(s\) is still regular for small \(\lambda\). In the physical chart the height of \(X_\lambda\) is nonnegative by the preceding speed and the endpoint nonnegativity. The estimates (C5)–(C9) apply uniformly with \(\lambda\) as an extra compact parameter. One can first take the small interval in \(\lambda\) of fixed length below the lower bound for \(\sigma\), then integrate with cutoffs. This part of (K1) therefore obeys the same nonlinear cross bound as the secondary endpoint.

## 4. The designated inverse Volterra term gains a full derivative

Let \(r=m+\alpha,\ b=r+3/2\) as in **sp3-cross.md**. We claim that each localized term in (K1) near a designated low slot is \(C^2\) from the small control ball in \(\mathcal X\) into \(h^{b+1}\), and for real inputs of order \(M+\alpha\), \(M\ge m\), small only at the low level, the value belongs to \(h^{M+\alpha+5/2}\).

In the old physical chart write
\[
 X_\lambda=\mathcal X_i(s_1,z_1,g),\qquad
 s_1=s+O(\lambda),\quad z_1=z+O(\lambda),\quad
 g\asymp\lambda,\qquad d=z^2+\lambda .
\]
These are smooth functions of \(s,z,\lambda\) with fixed bounds, by (K2). Solve \(\eta+H(s_1,z_1,\eta)=g\), with \(H\) the lift in (F5), for the pulled-back normal coordinate. Then \(\eta\asymp g\ge0\) and \(z_1^2+\eta\asymp d\). Use \(V_a= u_a\circ\Psi_a\) here in the original unflattened chart. The physical integrand before its smooth weight is \(V_a(s_1,z_1,\eta)\).

For unit smooth control directions, \(0\le p\le3,\ 0\le j\le m+3\), we show
\[
       \left|\partial_s^j\partial_a^p V_a(s_1,z_1,\eta)\right|
                  \le C(1+d^{m+1+\alpha-j}) .                     \tag{K3}
\]
The notation includes differentiation of the evaluation point. Work first with smooth real controls and set \(a_0=m+1+\alpha\). The uncomposed spatial derivatives of \(H,V_a\) of order \(l\), with up to three control derivatives, are bounded by \(C(1+d^{a_0-l})\) by (F6), (F7), (C5) at \(h=0\) and the fixed chart. In particular the relevant points for (C5) are indeed interior with \(t=\eta+z_1^2 A\asymp d\). For \(H\) and its first control derivative there is the additional value bound \(O(\eta)\) from the factor \(y\) in (F5).

Implicit differentiation first gives \(\partial_a^p\eta=O(d)\) for \(0\le p\le3\), because \(1+H_y\) is uniformly positive and \(H_a=O(\eta)\). For \(j\ge1\) it gives the bound \(C(1+d^{a_0-j})\) for \(\partial_s^j\partial_a^p\eta\). Here is the product count justifying the latter claim and (K3). In the formula for \(\eta\) move its highest derivative times \(H_y\) to the left and induct in total order. A partial derivative of \(H\) with \(h\) differentiations in \(s_1,z_1\) and \(\ell\) in \(y\) costs exponent \((h+\ell-a_0)_+\) in inverse powers of \(d\). Its \(\ell\) differentiated \(\eta\)'s carry \(s\)-orders \(j_i\) with \(h+\sum j_i\le j\). Those with \(j_i=0\) contribute a factor \(d\) each. If \(N\) have \(j_i>0\), the total loss is at most
\[
        (h+N-a_0)_+ +\sum_{j_i>0}(j_i-a_0)_+
                     \le (j-a_0)_+ .
\]
Indeed begin with \(h+N\) and add \(j_i-1\) for each positive \(j_i\). Whenever \(j_i>a_0\), adding \(j_i-1\) increases the positive part by at least \(j_i-a_0\), since the current argument before subtracting \(a_0\) is at least one. This proves the implicit estimate; the same composition count with \(V_a\) in place of \(H\) proves (K3).

Differentiate \(m+2\) times in \(s\) under the integrals in \(z,\lambda\). This costs at most \(C d^{\alpha-1}\) near the endpoint. The measure of \(\{z^2+\lambda\le u,\ \lambda\ge0\}\) is \(4u^{3/2}/3\); its derivative is \(2\sqrt u\). For an \(s\)-difference of length \(t_0\ll1\), use (K3) at order \(m+2\) on \(d\le t_0\) and at order \(m+3\) elsewhere, also allowing smooth weights. The difference is at most
\[
   C\int_0^{t_0} u^{\alpha-1}\sqrt u\,du
     +Ct_0\int_{t_0}^{1} u^{\alpha-2}\sqrt u\,du+O(t_0)
                 \le C' t_0^{\alpha+1/2}.
\]
This is exactly the \(C^{b+1}\) bound. The argument applies to each of the indicated control derivatives. Segment integration and smooth density as in (C8)–(C9) give the claimed \(C^2\) map into little Hölder space. Replacing \(m\) by \(M\) and using the high estimates of **sp3-cross.md** gives the high-level assertion without high-norm smallness.

## 5. Inversion consequence and real controls

Collect only the designated high direct and designated low inverse endpoint integrals in \(D\), with smooth cutoffs covering their active support as in (C2). Use \(C\) for everything else, including (K1). We have proved the properties used in **sp3-inverse.md**, with (C4) for \(C\) replaced by
\[
           C(a)\in h^{M+\alpha+5/2}\quad
             \text{for }a\in h^{M+\alpha}\text{ small at the low level}.
\]
Indeed the stronger \(C^{2M-2}\) cross bound embeds into this space. The only use of (C4) in (I6) was the membership in precisely this space, since \(b+M-m+1=M+\alpha+5/2\). Compactness of the derivative at the low level follows from the extra derivative. All estimates therefore give (I1) for the whole continued first mode, with the rank test (C3) using the two weights of §2 and the finite defect computed for the **whole** derivative.

One may also take fixed smooth real linear combinations of controls belonging to the same designated output circle and use the resulting principal columns, when the corresponding rank test holds. More explicitly, replace \(a\) by \(E(s)a'\) for a fixed smooth matrix \(E\) before applying the heat operators. The conjugation (I3) shifts \(E\) smoothly, and its commutator with \(\Lambda^{-3/2}\) is compact at the required order by (I2). For a mirror-symmetric base with incident plane even in \(x\), the reflected angular partner of a slot has the same genuine pressure by exterior uniqueness, the same metric and gap factors, and the opposite cosine weight. With matching cutoffs an antisymmetric pair of real variations therefore doubles the corresponding single-slot principal column. Full real rank two still requires genuinely different pressure phases. Under a small rigid rotation of the entire configuration about \(L\), pulling back by that rotation gives a smoothly varying plane at infinity and a smoothly shifted cosine weight; geometry and transversality are unchanged. This introduces a smooth finite parameter in these arguments. There is no inference that a particular finite perturbation preserves a zero mode, unless the actual finite-dimensional equations in (I1) have also been solved.

These results assess a conditional local inverse. They do not establish the pressure rank on a proposed physical body, eliminate a full cokernel, or demonstrate an exact nonsymmetric physical solution.
