# A single new seam strictly inside an analytic exposed cap

HM author application of (S11)–(S13). This construction does not alter either crossing circle of the chosen body (G) in geometry.md. The only new nonanalytic surface points are on one circle in projection, well away from the true intersections. The reference surface need not be a paraboloid or a local surface of revolution.

Use (G) in physical coordinates and let $x=g(u)$ be the upper graph. Take a small closed round disk $|u|\le r_0$ strictly inside the projection of the hidden disk. The upper sheet there lies strictly above the lower sheet and its reflection has positive clearance from the whole material. It is exposed to infinity by increasing $x$. The reference surface is this analytic upper sheet. Take its analytic seam $|u|=r_0$, and signed geodesic distance $s$ on the surface, positive towards the center. Let $\phi$ be arclength carried along the surface-normal geodesics. Choose the normal coordinate $n$ to point to the own fluid.

We describe an analytic scalar $S(u)$ on a neighborhood of the closed disk, positive on its interior, with
$$
                  S=s+O(s^3)
$$
near the boundary. Put $t=r_0^2-|u|^2$. The analytic function $s$ defined in an annulus about the circle has an expansion $s=t a_1(\theta)+t^2 a_2(\theta)+O(t^3)$ in projected polar angle $\theta$, with $a_1>0$. First extend $a_1$ harmonically into the disk, giving $B_1$. This extension is analytic on a neighborhood of the closed disk, since the circular Fourier coefficients decay exponentially and the basis extends by harmonic polynomials in the disk. Next extend the boundary value of $(s-t B_1)/t^2$ the same way to get $B_2$. Set
$$
             S=tB_1+t^2 B_2+C t^3.
$$
A large positive $C$ ensures positivity everywhere inside, by positivity of the first coefficient near the circle and compactness of the remaining interior. All these operations preserve $J$ symmetry.

Fix $0<\alpha<1$, for example $1/3$. On the upper disk shift the reference points in the Euclidean normal direction by
$$
      -d=-\varepsilon \exp(-1/S)
                     \left(1+ S^\alpha(1+z/(2r_0))\right),
                        \qquad \varepsilon>0,                      \tag{S18}
$$
where $z$ is the physical $z$ coordinate of the reference point. Extend the shift by zero off the disk. The change is smooth and flat at the seam, analytic on the open disk including its center. By the choice of $S$, $1/S-1/s=O(s)$ near the seam. Thus (S11) holds with $p=c=1$, $D_0=\varepsilon$, $D_1(\phi)=\varepsilon(1+z_{\rm seam}(\phi)/(2r_0))$, and uniform relative remainder $o(s^\alpha)$. The ratio is nonconstant on each open arc. In particular the comparison field is not required to avoid a zero on the reference sheet.

Take a sufficiently small fixed $\varepsilon$ after the geometry above has been chosen. This is a smooth compactly supported wall change realized by an ambient diffeomorphism in a tubular chart, by multiplying the shift by a normal cutoff equal to one at the reference wall. Since the support is separated from the lower sheet and fold, both graphs retain their order and the upper graph stays positive and strictly above the magnitude of the lower graph. To see the graph property, the projection of the shifted points onto the disk is a small $C^1$ perturbation of identity, equal to identity to all orders at the boundary, hence a diffeomorphism extended by identity off the disk. All legal connectivity conditions persist. The crossing contours and the hidden common fluid are unchanged. The true reflection of the modified patch remains strictly in the own fluid. Thus (S13) applies at the modified body to its **actual** plane pressure, for every real smooth full-wall control.

There is no new patch tangent to a nonzero rigid rotation. Such tangency on the inside analytic component would propagate to its whole boundary with all derivatives. The smooth flat join then gives the same formal identity on the analytic reference surface at the seam. This propagates to an open part of (G), excluded in geometry.md. The unaffected pieces use the original check there. The new seam points are genuinely nonanalytic, since analyticity at any would force agreement with the original sheet on both sides by identity from the unchanged side. The construction is local to a strictly exposed analytic face. It provides no evidence for an exact match on a wholly analytic remaining body.

