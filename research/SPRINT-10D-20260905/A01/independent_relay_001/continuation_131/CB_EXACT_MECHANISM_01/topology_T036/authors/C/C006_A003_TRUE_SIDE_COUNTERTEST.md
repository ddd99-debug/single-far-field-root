# C006 — independent author reconstruction of A003's flat departure

Bounded followup after ROOT_STEER_001; ROOT's note is an author countertest, not an independent verdict. A003 is preserved unchanged. Read HIDDEN_CUP_REFINEMENT_003.md and HIDDEN_CUP_OBJECT_002.md in full. The actual field is that of A003's changed D; no A002 response is transferred.

## Actual local geometry and own fluid

A003 defines eta(s)=2 sigma(4s-2), T(s)=2R+(R/8)s, m=(R+T)/2, h=(T-R)/2 and

    D={r>0: ((r-m(s))/h(s))^2+eta(s)<1}, s=x1/r.

Here h>0 for -1<=s<=1. For s<5/8, the lower wall is

    r_-(s)=m(s)-h(s)sqrt(1-eta(s))
          =R+h(s)[1-sqrt(1-eta(s))].

For s<=1/2 it is exactly R. For 1/2<s<5/8 it is strictly greater than R. Its difference from R is smooth and flat at 1/2 because eta has that property and the square root is smooth near eta=0. In particular the old wall and the sphere r=R have the same tangent plane there. No assumption of finite contact order is made.

At this lower wall the material lies on the side r>r_-(s), while the true inward fluid lies on r<r_-(s). Thus the sphere patch r=R, s>1/2 sufficiently close to 1/2, is in U's OWN open fluid, not an evaluation through its solid. For s>=5/8 the cup is absent. The full material is smooth: at radial faces the radial derivative of its defining function is nonzero; at r=m, eta=1, the tangential derivative eta'(5/8) is nonzero. The angular material base s<5/8 is a disk, radial fibers are intervals, and the inward and outward exterior regions join through the open cap s>5/8. This directly supplies the needed own-exterior connectivity and smooth one-sided local wall. The two radial faces join at the rim, giving a connected full boundary.

## From actual hidden proportionality to the offending zero patch

Assume the proposed U_S=lambda U on H=B_R, lambda nonzero. For every sphere direction, at least one of eta(s),eta(-s) is zero. If eta(s)=0 the sphere point is on D's actual lower wall and U has zero trace. Otherwise eta(-s)=0 and U_S has zero trace there; taking limits of the assumed equality from H gives U=0 there too. All such limits exist: the relevant field is either smooth up to its own wall or smooth in its open fluid. Therefore U is zero on the entire sphere, in precisely this sense. On the departure patch s>1/2 just identified, this is the value of U inside its actual open fluid.

Choose any point q with s=1/2. In a small Cartesian boundary chart with z increasing into the inward fluid, write the old wall as z=f(y) and the spherical sheet as z=g(y). They have equal value and tangent at q. The projection of the departure sphere patch gives an open set A accumulating at q with g>f and U(y,g(y))=0. The nontrivial real component u=Re U is smooth on the true side and zero on the old wall. It is nontrivial on every local interior open set: a zero would continue through connected G_D, contradicting the original coefficient-one p at infinity.

## Complete local tangent-sheet contradiction (old C033)

Extend u smoothly through its old smooth wall for jets only, not as a PDE solution. Define

    F(y)=integral_0^1 partial_z u_tilde(y,f(y)+t(g(y)-f(y))) dt.

On A the entire segment is true fluid and the fundamental theorem of calculus gives F=0. Every derivative of this smooth F therefore vanishes on A and at its accumulation point q. The complete finite-boundary-order lemma in PROOF.md, read from the exact C033 appendices, gives a nonzero leading homogeneous jet P_m of u at q. The actual PDE gives Delta P_m=0; old zero trace gives P_m(y,0)=0. Since f,g have zero first-order graph terms, the degree m-1 term of F is partial_z P_m(y,0), which flatness forces to vanish. Expanding P_m=sum_a z^a p_a(y), the harmonic recursion (a+2)(a+1)p_(a+2)=-Delta_y p_a and p_0=p_1=0 force P_m=0. Contradiction.

This argument uses no analytic wall, spectral simplicity, finite angular truncation or newly constructed sphere continuation. It needs only the actual inward zero patch and tangency; full flatness is stronger than necessary. Hence the actual hidden proportionality required by this A003 cup is impossible. Classification: OLD_APPLICATION of C033, not a new main carrying result, not exclusion of other hidden geometries, and not a final reviewer verdict.

First unsupported extension: deducing the same for a general hidden chamber whose completed zero sheets do not have this tangent-secondary-sheet geometry. No such extension is made.
