# Actual Abel fold: the completed principal reset is not an ambient holomorphic germ

AUTHOR_RESEARCH, outside frozen reviews001/002. This closes the cancellation question for the PARTICULAR principal-reset expression (G16), not the main transport arrow. It reuses the exact current of C145019/020 and (G17); it does not rename that current as new. The added calculation is its actual Abel limit, including the possibility that the physical density vanishes to infinite order at the original support point.

## Statement and exact scope

Let Y_*=A+B_*(n+i t) be the actual paid support endpoint, and let G be its paid full-field ball, with the two original physical/sharp labels. In EVERY full ambient neighborhood of Y_* contained in G there is a smaller open set on which the distributional antiholomorphic derivative of

\[
 \widehat U_\sigma=p_\sigma-S_{D,pr}^\sigma q_D^\sigma
\]

is represented by a nonzero continuous function in at least one fixed real direction, for BOTH original phases. In particular no ambient neighborhood of Y_* makes this principal reset a holomorphic continuation of the original full germ. This statement concerns the complete construction (G16), which already includes the real slit, rim, outer-wall edge and D caps. It does not require a field in the solid. It does not assert nonvanishing at every target, or nonvanishing at a specified new Q point.

The true full U_sigma on G remains holomorphic and zero on its original Q component. The result distinguishes that known field from the principal reset and gives no new zero-Q arrival or far correction budget.

## 1. Actual nearby contact family, without analytic or convex D

Write B=B_*>0. At the original point the material lies in the supporting half-space and the real source chart is

\[
 v=A-f(\eta,\xi)n+\eta t+\xi l,
 \quad f(0)=0,\quad df(0)=0,
 \quad d_0=1+B f_{\xi\xi}(0)>0.
\]

The accepted actual A0 calculation gives a uniform complementary-source cut gap, a unique constrained source minimum and its positive xi Hessian. These are assertions about all actual source points after a fixed source-patch shrink, not just the support-plane approximation.

Choose A' in a sufficiently small real wall patch around A. Use the actual smooth outward unit normal n'=n(A'), and take t' to be the normalized tangent projection of the old t; this is smooth and nonzero near A. Complete it by l'=n' cross t' with a fixed consistent orientation. The same wall has a smooth family of graph charts

\[
 v(\eta,\xi)=A'-f_{A'}(\eta,\xi)n'+\eta t'+\xi l',
 \quad f_{A'}(0)=0,\quad df_{A'}(0)=0.                 \tag{A6}
\]

These charts and their derivatives are uniform on a smaller compact parameter/source neighborhood. Put

\[
 Y_c(A')=A'+B(n'+it'),\qquad
 Y_s(A')=A'+(B-s)n'+iBt',\quad s\ge0.                \tag{A7}
\]

At s=0 the SOURCE A' is exactly null. In these coordinates, not merely to first order,

\[
 q_{v(\eta,\xi)}(Y_s)
  =(B-s+f_{A'}(\eta,\xi))^2+\eta^2+\xi^2-B^2-2iB\eta.
                                                               \tag{A8}
\]

Hence Im q=0 is exactly eta=0 and its source Jacobian is |partial_eta Im q|=2B. The remaining real function is

\[
 F_{A',s}(\xi)=(B-s+f_{A'}(0,\xi))^2-B^2+\xi^2,
 \quad F_{A',s}(0)=m_s=-2Bs+s^2,
 \quad F'_{A',s}(0)=0,
 \quad \tfrac12F''_{A',s}(0)=d_{A',s}=1+(B-s)f_{A',\xi\xi}(0).
                                                               \tag{A9}
\]

By continuity, d_{A',s} has a uniform positive lower bound. Shrink the fixed local interval so F'' has a uniform positive lower bound on it for all these parameters. Thus its unique local minimum is exactly xi=0, with value m_s. The old positive patch-edge bound and the complementary-source distance from the negative real q axis persist uniformly for A' near A and s small: both target parameters converge to Y_*, and the excluded original source set is compact. Use the overlap of the moving charts with the fixed original patch; the leftover compact annulus has the same positive gap. This checks all source points, not just the graph center.

The real center A'+(B-s)n' stays in the exterior of D, since at (A,0) it has distance at least B from D by the original support half-space. Consequently Y_c(A') is an ACTUAL boundary point m=0 of A0, and Y_s with small s>0 has exactly the single active cut interval described by(A9). No global support property of n(A'), and no convexity or analyticity of D, has been assumed. The targets in(A7) lie in G after shrinking; they need not lie on Q.

## 2. Full-source Abel limit, with the actual surface Jacobian

Let

\[
 J_{A'}(\eta,\xi)=\sqrt{1+|\nabla f_{A'}(\eta,\xi)|^2},\qquad J_{A'}(0,0)=1.
\]

On the active patch and for s>0, the exact full-target current of the principal layer is

\[
 D_{j,\sigma}(Y_s):=\partial_{\bar Y_j}S_{D,pr}^\sigma q_D^\sigma(Y_s)
 =\frac1{4\pi B}\int_{F_{A',s}<0}
 \frac{q_D^\sigma(v(0,\xi))\,\overline{(Y_s-v(0,\xi))_j}
       J_{A'}(0,\xi)\cosh(\kappa\sqrt{-F_{A',s}(\xi)})}
      {\sqrt{-F_{A',s}(\xi)}}\,d\xi.                  \tag{A10}
\]

The factor is 2/(4 pi times 2B): the target derivative of q is 2(Y-v), the kernel jump weight is 1/(4 pi sqrt(-F)), and the eliminated source Jacobian is 2B. Surface area is J d eta d xi. Source orientation does not insert a sign in this single-layer density/coarea integral; the orientation of q_D is its original material-to-fluid normal. All other source patches contribute ZERO to this cut current by their actual cut gap. This is the old exact current evaluated on actual data, not a surrogate amplitude.

For completeness the limiting integral is regularized by an explicit exact change of variable. Taylor's formula and F'(0)=0 give

\[
 F_{A',s}(\xi)=m_s+\xi^2 h_{A',s}(\xi),\qquad
 h_{A',s}(\xi)=\int_0^1(1-r)F''_{A',s}(r\xi)\,dr>0.
\]

The signed coordinate u=xi sqrt(h_{A',s}(xi)) is a smooth local diffeomorphism, uniformly in the parameters, and F=m_s+u^2. Its inverse has derivative 1/sqrt(d_{A',s}) at zero. Put a_s=sqrt(-m_s). Then u=a_s sin(theta), -pi/2<theta<pi/2, removes the endpoint weight exactly:

\[
 \frac{du}{\sqrt{a_s^2-u^2}}=d\theta.
\]

The remaining amplitude converges uniformly as s decreases to zero. Therefore(A10), including all Jacobians, gives

\[
 \boxed{\displaystyle
 \lim_{s\downarrow0}D_{j,\sigma}(Y_s(A'))
 =\frac{q_D^\sigma(A')\,\overline{(Y_c(A')-A')_j}}
          {4B\sqrt{d_{A',0}}}
 =\frac{q_D^\sigma(A')\,\overline{(Y_c(A')-A')_j}}
          {2a_0\sqrt{d_{A',0}}},\quad a_0=2B.}        \tag{A11}
\]

Uniform C1 amplitude bounds on the chosen compact source/parameter patch give an error at most C sqrt(s). The cosh factor contributes only O(s); its limiting value is one. This proves the proposed Abel constant, rather than assuming a delta pullback at the fold itself. Formula(A10) is evaluated at s>0, where the two cut endpoints have nonzero F' and hence real rank-two source incidence. No pointwise delta evaluation at s=0 is used.

Taking the real direction n' simplifies the limit:

\[
 \lim_{s\downarrow0}\sum_j n'_j D_{j,\sigma}(Y_s(A'))
            =\frac{q_D^\sigma(A')}{4\sqrt{d_{A',0}}}.  \tag{A12}
\]

For each small fixed s>0 the same source elimination and parameter-dependent Morse coordinate apply on a full target neighborhood with m<0. The theta integral then has a continuous (indeed smooth) amplitude on a fixed finite interval. The current is a continuous function there. Thus a nonzero value detected by(A12) is a nonzero distribution on an open full-target neighborhood, not an isolated assignment to a singular integral.

## 3. Density zeros, including infinite-order flatness at A

The actual q_D^+ cannot vanish identically on a nonempty open wall patch. If it did, the exterior U_+ would have both zero Dirichlet and zero normal trace there. Extend it by zero through that local smooth wall into the material. Two integrations by parts show that the extension satisfies (Delta+kappa^2)U=0 distributionally on a full local real ball: neither the value-jump nor the normal-jump term remains. Interior constant-coefficient elliptic regularity makes it a real analytic solution. It vanishes on an open material side, hence throughout that ball. Unique continuation in the connected physical exterior then gives U_+=0 everywhere outside D, contradicting the original unit incident plane plus its outgoing scattered field. These are the same physical analyticity/uniqueness foundations already used in the entry; no analytic boundary or eigenvalue restriction is introduced.

Therefore EVERY wall neighborhood of A contains A' with q_D^+(A')!=0, regardless of the order of its zero at A. On the real wall the full sharp satisfies q_D^-(A')=overline(q_D^+(A')), so the same A' works for both original phases. This is an assertion about the original real traces, not conjugation at a complex target.

Given any ambient neighborhood N of Y_* inside G, take A' sufficiently close to A that Y_c(A') lies in N and q_D^+(A')!=0. Then take s>0 so small that Y_s(A') lies in N and the uniform error in(A12) is less than half the modulus of its nonzero limit, for both phases. Thus

\[
 \left|\sum_j n'_j D_{j,\sigma}(Y_s(A'))\right|
       \ge\frac{|q_D^\sigma(A')|}{8\sqrt{d_{A',0}}}>0. \tag{A13}
\]

No uniform lower bound as A' approaches a flat zero is required; s is chosen after A'. Continuity supplies a smaller full-target open set of nonvanishing. Since the plane is holomorphic, the derivative of U_hat is the NEGATIVE of this current. This proves the stated failure of ambient holomorphy in every endpoint neighborhood for the actual reset expression.

## 4. Meaning for the same main task

The actual field U_sigma is already holomorphic on G. Its difference from the reset reference there, R_pr,sigma=U_sigma-U_hat_sigma, has antiholomorphic derivative D_sigma and cancels the computed defect. This is a comparison of two independently specified LOCAL objects. It does not define an arriving correction at any unpaid target from a desired zero value. R_pr here is also distinct from the holomorphic contact-loop correction relative to the TRANSPORTED partial-root allocation in C145 review003. That latter comparison still has the required nonzero -C_E q_D and is not replaced by(A11).

The proposed complete real-shell reset is now actually excluded as a matched ambient holomorphic entrance, not just left with a formally possible current. A different fully compensated finite-history representation is not excluded. Neither the nearby Y_c(A') nor the m<0 points are new zero-Q arrivals: they lie in the old paid ambient ball, and the contact family was deliberately allowed off Q. No correction budget, original-pair exclusion or new T_QN claim follows.

## Dependencies, first gap and reproducibility

Use the actual support endpoint/source-gap and full G supplied by C145 review002, the actual source minimum/second jet now narrowly accepted in C146 review001, the full physical source/plane/sharp foundations in C143 packet002 and C048 Appendix F section2, and the exact current of C145019/020 as independently checked in(G10)/(G17). Complete019 was reread at C145_COMPLETE_PROOF.md lines3174-3308, and complete020 was reread. Neither old author file receives an inherited correct. Coordinator input009 is a proposal whose hypotheses and constants are checked above.

Reproduce(A8) in the moving orthonormal source frame, check every source outside the active patch against the original fixed cut gap, differentiate(A9), and use the displayed signed Morse change and theta substitution in(A10). The density argument is a local zero-extension calculation followed by the original exterior uniqueness/radiation contradiction. All calculations are exact; no source-density scan, new model role or service call is used.

The first main open arrow remains the construction of a matched original same-Q full-germ continuation through a specified middle portion beyond all old zero domains, with complete source data and compensation. This local route-closing calculation does not shorten that arrow.
