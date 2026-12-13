# At most one complete spherical phase wall for a single prescribed plane

## Statement

Fix any \(k>0\) and \(d\in S^2\). Let \(U=e^{ikd\cdot x}+s\) be the outgoing sound-soft scattering total of any smooth compact solid \(C\) of the original three-dimensional CB class, with connected material, complete boundary and own exterior, and arbitrary allowed topology. Call a sphere a phase wall if, for some constant \(|\zeta|=1\), the real solution \(\Re(\zeta U)\) continues from infinity to the exterior of its ball as a Helmholtz solution with zero trace on the entire sphere. Then \(U\) has at most one such geometric sphere, even if a different \(\zeta\) is chosen for each sphere. If two linearly independent real phases vanish on the same such sphere, \(C\) is that ball.

This is a result about a genuine field and exact complete spherical phase traces. General smooth sound-soft pairs in the original uniqueness question need not present their phases on any spheres.

## Proof

Write \(p=e^{ikd\cdot x}\) and \(F\) for the complete FF4 far field. The mixed-incidence identity for real phase walls, native receipt 20261203T130834Z_60a485149aa5, converts each real phase into the total for the tested ball illuminated by
\[
 \alpha_\zeta=\tfrac12(\zeta\delta_d+\bar\zeta\delta_{-d})
                    -i b_0\bar\zeta\,JF\,d\omega,\qquad
 b_0=k/(16\pi^2),\qquad JF(\omega)=\overline{F(-\omega)}.
\]
The scattered pattern for that incidence is \((\zeta F+\bar\zeta JF)/2\). Equal phases modulo \(\pi\) on two spheres therefore give identical scattered data for the same mixed illumination, up to the common choice of sign. The two atoms survive. The ellipsoid separation theorem for singular angular measures, receipt 20261203T125711Z_9d81d58d7415, forces the two balls to coincide.

For independent phases, two concentric spheres have a common axis oblique to \(d\). The verified coaxial two-phase theorem, receipt 20261203T133350Z_98a3223d561b, then gives \(C=D_1=D_2\). For nonconcentric spheres the same theorem either precludes such a pair (axis oblique to \(d\)) or forces \(C\) and its centered \(F\) to be axially symmetric about the center line parallel to \(d\). Hereafter use the latter coordinates, with \(d\) the positive \(z\) axis, centers at real coordinates \(a\ne b\), and \(\rho\) the signed meridian transverse coordinate. A translation can shift the common phase of \(U\); the origin may also be chosen on the line at \(d\cdot x=0\), so \(p=e^{ikz}\).

We use two conclusions of the companion proof *Two spherical phase walls with distinct centers exclude every algebraic patch of the physical source*, in the same directory, file two-distinct-spherical-phase-centers-exclude-every-algebraic-physical-wall-patch.md. In \(\xi=z+i\rho,\ \eta=z-i\rho\), the complexification of some physical meridian arc with \(\rho>0\) lies on a closed irreducible analytic curve \(Y\subset\mathbb C^2\). On the complement of the marked coordinate lines \(\xi,\eta\in\{a,b\}\) (that is, where neither coordinate is marked), at each point of \(Y\) each of the two sphere phase fields vanishes for at least one determination of its own radius. The companion proof also shows that the physical meridian has no algebraic germ. For clarity, the passage to a closed curve uses the separate point cores: near a singly marked line the other field has a holomorphic norm, and its local analytic branches are tested against an exponential singularity of the marked field. Remmert–Stein then fills the finite grid. At finite diagonal marks the two meridian coordinates take the same value with equal multiplicity. On an algebraic normalization simultaneous poles follow by testing the two nonzero plane atoms at an unpaired pole. The cross ratio of the two coordinates at \(a,b\) must then equal one, contradicting \(\rho>0\). We will force the algebraicity of \(Y\).

Let \(q=a,b\) and write \(V_q=H_{\alpha_q}+S_q\) for the continued real phase of that sphere, \(S_q\) its outgoing scattered field. Its complex radius and polar cosine are
\[
 R_q^2=(\xi-q)(\eta-q),\qquad Z_q=(\xi+\eta-2q)/(2R_q).
\]
On this double cover \(S_q=e^{ikR_q}G_q(1/R_q,Z_q)/R_q\), where \(G_q\) is holomorphic also at \(1/R_q=0\) for bounded \(Z_q\). Indeed, in the zonal expansion (1) of the companion proof the normalized Hankel functions are polynomials in \(1/R_q\). The absolute majorant used for its bound (2) is uniform for \(1/R_q\) in a closed disk and \(Z_q\) in a compact set, and therefore gives holomorphy at \(1/R_q=0\). The resulting entire function \(G_q(0,\cdot)\) is the centered far amplitude up to a fixed nonzero normalization. It is not identically zero. Otherwise the outgoing field would vanish and the entire incidence would be zero on this sphere. All its spherical harmonics of degree \(n\) would then satisfy \(j_n(kA_q)(\alpha_q)_{nm}=0\), where \(A_q\) is the positive ball radius and the angular measure is centered at \(q\). At fixed positive argument \(j_n\) is nonzero for all sufficiently large \(n\). A measure having only finitely many harmonic degrees is smooth, contradicting its two nonzero atoms.

For functions on the double cover let \(\sharp\) denote conjugation under its real structure \((\xi,\eta,R_q)\mapsto(\bar\eta,\bar\xi,\bar R_q)\). The incoming field \(S_q^\sharp\) equals \(e^{-ikR_q}\overline{G_q(1/\bar R_q,\bar Z_q)}/R_q\). Since \(V_q\) is real on the physical meridian with \(R_q>0\), it satisfies \(V_q^\sharp=V_q\) on the whole connected double cover over \((\mathbb C\setminus\{q\})^2\). This follows by uniqueness on an open subset of the totally real meridian and analytic continuation. The two determinations are connected by a loop winding once in a single coordinate around \(q\).

There are constants \(l_a,l_b\ne0\) such that \(l_a\zeta_a+l_b\zeta_b=2\) and \(l_a\bar\zeta_a+l_b\bar\zeta_b=0\), since the phases are independent. The mixed input formula gives \(l_aH_{\alpha_a}+l_bH_{\alpha_b}=p\) identically. At any point of \(Y\) off the marks, take root signs for which \(V_a=V_b=0\). The sharp identities on those very determinations yield both equations
\[
 0=e^{ikz}+l_a S_a+l_b S_b,\qquad
 0=e^{-ikz}+\bar l_a S_a^\sharp+\bar l_b S_b^\sharp.                 \tag{1}
\]
No assertion about terminal sheets along a prescribed path in \(Y\) is required.

Take \(t=\eta/\xi\) near a finite \(t_0\ne0\), choose a holomorphic square root, and set
\[
 r=\xi\sqrt t,\qquad \mu(t)=(1+t)/(2\sqrt t),\qquad z=\mu(t)r .
\]
Choose \(t_0\) such that \(\Im\mu(t_0)\ne0\) and \(G_q(0,\pm\mu(t_0))\) as well as \(\overline{G_q(0,\pm\overline{\mu(t_0)})}\) are nonzero for each \(q\). This is possible since \(\mu\) is nonconstant and the finitely many nonzero entire functions exclude discrete sets. On a sufficiently small closed disk about \(t_0\) the corresponding moduli are bounded below, \(|\Im\mu|\) is bounded below and \(|\mu|\) bounded above. As \(|r|\to\infty\), uniformly there, the two radius determinations give
\[
 R_q=\sigma_q(r-q\mu+O(r^{-1})),\qquad Z_q=\sigma_q\mu+O(r^{-1}),
 \qquad \sigma_q=\pm1.
\]
Consequently (1) takes the form
\[
  e^{ik\mu r}=\frac{1}{r}\sum_{q=a,b} e^{ik\sigma_q r} A_q,\qquad
  e^{-ik\mu r}=\frac{1}{r}\sum_{q=a,b} e^{-ik\sigma_q r} B_q,        \tag{2}
\]
where the individual coefficients, for every sign choice, obey
\(c\le |A_q|,|B_q|\le C_0\) with constants \(c>0,C_0<\infty\). For instance \(A_q=-l_q(r/R_q)e^{ik(R_q-\sigma_qr)}G_q(1/R_q,Z_q)\). The analogous sharp coefficient has \(-ik\) in its exponential. The nonzero limits and compact disk give both bounds.

No sequence in \(Y\) with \(|r|\to\infty\) can remain in this disk of \(t\)'s. If the two signs coincide, the product of the moduli of the right sides of (2) is at most \(4C_0^2/|r|^2\), while the product on the left is one. For opposite signs the product is at most \(4C_0^2 e^{2k|\Im r|}/|r|^2\). A sequence of zeros would have \(k|\Im r|\ge\log|r|-O(1)\). Each sum in (2) then has a unique exponentially dominant term: the triangle inequality and its reverse bound the modulus of each right side between \(c e^{k|\Im r|}/(2|r|)\) and \(2C_0e^{k|\Im r|}/|r|\). The product equality implies
\[
 k|\Im r|=\log|r|+O(1),\qquad |\Im(\mu r)|=O(1).
\]
Since \(|\Re r|\sim |r|\), the identity \(\Im(\mu r)=(\Im\mu)\Re r+(\Re\mu)\Im r\) contradicts the lower bound on \(|\Im\mu|\). This excludes the entire indicated projective neighborhood outside a Euclidean compact set in the base plane, independent of the root signs.

Set \(h=\eta-t_0\xi\). The excluded neighborhood implies, on all of \(Y\),
\[
                   |\xi|+|\eta|\le C_1(1+|h|).
\]
Indeed, along a sequence violating the inequality, the normalized direction has a subsequence tending to \([1:t_0]\), so \(t\to t_0\) and \(|r|\to\infty\). Closedness of \(Y\) makes \(h:Y\to\mathbb C\) proper. It is nonconstant since a positive-dimensional compact analytic subset of \(\mathbb C^2\) cannot exist. For the same reason its compact analytic fibers are finite. The normalization of a reduced complex analytic plane curve is finite and proper over that curve. On its connected normalization \(h\) is thus a nonconstant proper holomorphic map onto \(\mathbb C\) of finite degree \(m\). For each regular value \(w\) form the monic polynomial in \(X\) whose roots, counted with preimage multiplicity, are the \(\xi\)-coordinates of the \(m\) points above \(w\). Its coefficients are holomorphic in \(w\) away from the locally discrete critical values. Local boundedness removes those singularities. The coefficient of \(X^{m-j}\) grows at most as \(O((1+|w|)^j)\), so Cauchy's inequalities make it a polynomial in \(w\). The resulting monic polynomial \(Q(w,X)\) is nonzero and vanishes for \((w,X)=(\eta-t_0\xi,\xi)\) on \(Y\). This invertible linear change gives a nonzero polynomial relation on the original meridian arc. It contradicts the companion theorem. The case of distinct axes-parallel centers is excluded, completing the assertion about distinct spheres.

Finally, two independent phases on the very same sphere reconstruct a zero trace for a physical complex total there. Combining the two ball representations gives an outgoing solution for the unit plane in the exterior of that ball, with the original far field, by exterior uniqueness. The single-prescribed-plane ball theorem in archived C139, theorem B_all (native receipt 20261015T093527Z_1fc153a9c375), gives \(C\) equal to that ball. No assumption about the connectedness of the joint exterior of two obstacles entered any reduction.
