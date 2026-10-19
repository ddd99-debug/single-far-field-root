# A complete common q-preserving geometric flow and its explicit source gap

AUTHOR_RESEARCH. This calculation uses the actual original C0!=0 target and complete source chains. It pays a common geometric/root deformation, including all seams, on the full original finite interval. It does NOT pay its source fields on that interval, is not a new carrying theorem or source domain, and is not submitted for review.

## 1. One source vector field, not separately glued formulas

Write alpha=a_s-A_t(B), beta=b_s-B_t(B), s=s_s and D=|alpha|^2+|beta|^2. On D>0 define the real-smooth complex velocity

V_a=conj(beta)[beta A_t'+alpha B_t']/D,
V_b=conj(alpha)[beta A_t'+alpha B_t']/D,
V_s=0.                                                (C1)

Equivalently this is the a-chart velocity with weight |beta|^2/D plus the b-chart velocity with weight |alpha|^2/D. The displayed expression removes the individual chart poles whenever the other coordinate is nonzero. No arbitrary per-face partition is used.

Directly, beta V_a+alpha V_b=beta A_t'+alpha B_t'. Thus along the moving target q_B=alpha beta+s^2 is exactly constant. Since s is fixed, alpha beta is also constant. The original Green root is kept numerically constant along every source trajectory; no root flip or source-coordinate square root is introduced.

The velocity is the Hermitian orthogonal projection of (A_t',B_t') onto the complex line spanned by (conj(beta),conj(alpha)). Therefore

|V_a|^2+|V_b|^2<=|A_t'|^2+|B_t'|^2,
||V||_H<=||Y'(B)||_H.                                (C2)

This bound controls finite geometric displacement. It does not assert that the displacement lies inside a holomorphic field chart.

## 2. The potential double pole is avoided for the actual initial chains

Use the original source support at B=b: both full soft walls and their shell, the left sweeps, full rim sides, C_out and its real comparison chains. The old bank-chain pieces, if retained in the representative, can also be included. Every initial q has the original strict nonzero margin and compatible original roots.

For any initial point with alpha_0 beta_0!=0, constancy of the product prevents D=0. The velocity bound (C2) prevents finite escape to infinity. Each such trajectory therefore exists throughout any finite compact target interval unless a double pole is approached; approaching it would force the nonzero constant product to vanish, a contradiction.

For the zero-product points the actual initial geometry is decisive:

* If beta_0=0 on a soft graph/sweep, then xi=0, h=theta_used, and a_0=2h is real and strictly less than 2b because 0<=theta_used<b. On real comparison chains beta_0=0 gives a_0=0. There are no beta_0=0 points in the T bank chains. Thus a_0 is real, a_0!=2b.
* If alpha_0=0 on a soft graph/sweep, then xi=0, h+theta_used=2b, so b_0=2(b-theta_used)>0 is real. On a real comparison chain alpha_0=0 gives b_0=2b>0. On the original T bank chains b_0 is their positive real h. Thus b_0 is positive real.

At B=b the target coordinates are A_t=2b and B_t=0. On the unchanged C0!=0 real ray B>b, the original branch has w(B)=Im x(B)!=0: its quartic right-hand side has imaginary part 4BC0(B^2-b^2), which is nonzero. Hence neither A_t(B) nor B_t(B) is real there.

At an initial beta_0=0 point, (C1) gives exactly

a_s(B)=a_0, b_s(B)=B_t(B), s_s(B)=s_0.                (C3)

Its remaining alpha=a_0-A_t cannot vanish by the preceding reality facts. At an initial alpha_0=0 point it gives

a_s(B)=A_t(B), b_s(B)=b_0, s_s(B)=s_0,                (C4)

whose beta=b_0-B_t cannot vanish. Thus all zero-product trajectories also exist on the full original compact interval.

For each initial point, local ODE existence and continuous dependence on a neighborhood follow from D>0. Pointwise full-interval existence, followed by a finite subcover of the compact initial support, gives a common open initial neighborhood and a continuous flow on its product with the whole interval. Its image is compact, so D has a strictly positive global minimum there. This is not an assumption of a uniform initial product gap: the zero-product sets were treated explicitly before compactness. Local uniqueness makes the maps actual smooth embeddings/diffeomorphisms onto their images; backward flow supplies the inverse.

This proof uses no favorable-root selection, finite sampling or discarded multiple set. It is limited to C0!=0 for the stated full-interval no-double-pole argument.

## 3. Every boundary and root side is common

Apply this same flow Psi_B to each actual initial chain, with its original multiplicity and orientation. Since it is defined on a single neighborhood of their union,

partial Psi_B(C)=Psi_B(partial C).

Shared faces have exactly the same source map and root label, including corners, closed components, two-wall shell boundaries and the accumulated compensation. For the actual closed Xi, its swept chain on a parameter subinterval is the common pushforward of [B_j,B_{j+1}] times Xi. Product orientation gives

partial H_j=Psi_(B_{j+1})(Xi)-Psi_(B_j)(Xi).           (C5)

For a nonclosed patch P the full formula is

partial H_j(P)=Psi_(B_{j+1})(P)-Psi_(B_j)(P)
                 -Psi_*([B_j,B_{j+1}] times partial P).

Every last term is retained. It cancels only against the identical oppositely oriented side of an adjacent initial patch. A cap replacement with its own boundary must keep that side as compensation; the flow never deletes it.

Along the moving centers q_B=q_b, so the complete original root values are retained on all these chains. Their compact initial minimum of |q_b| is positive. Compactness of the geometric swept support gives M=max||Y-v||_H<infinity. A sufficiently small fixed target radius rho with 2M rho+rho^2<min|q_b|/2 gives actual nonzero-root windows at the frozen endpoints and, after taking a sufficiently fine finite parameter mesh, on every needed overlap sweep. The near-one root ratio multiplies each actual original root. It does not identify the two original phase labels.

These are geometric and root-cover statements. Applying the physical two-term Green Stokes identity additionally requires that every swept source lie in the actual matching field atlas. That condition is not proved here and is not replaced by the finite radius rho.

## 4. Exact source cost on the index-carrying set

The flow (C1) retains each original beta_0=0 source point as the explicit path (C3). For the right soft-cap points this is precisely the negative-b path tested in REQUIRED_B_FACE_FULL_ATLAS_TEST.md. Its entire A0 disk, T condition, original G/A1/leaf tests and new boundary-leaf tests have been computed there. In particular Re b_s=Re B_t, so the required negative depth is present in the common flow rather than hidden in uncomputed patch sides.

The new whole-boundary atlas pays the compact reference set (a_0,i Im B_t,s_0), and its actual collar gives a sufficient local-in-depth extension. It has not been shown to pay the whole depth |Re B_t|. The A0 test can fail under the explicit local D-wall inequalities in that file. No failure of one sufficient collar or disk test proves failure of the full atlas, and no theorem here forces all other possible flows to use the same particular trajectories (C3).

The index -1 result forces every complete equivalent cycle to have some beta=0 source. Alternative q-preserving flows can move those intersections among source parameters and can change s; they must pay their full field histories and all associated sides. The present fixed-s flow makes the unavoidable issue explicit while solving its geometric gluing and root-label problem.

## First unpaid implication and reproducibility

For this fully specified common flow, the first unpaid implication is

Psi_B(K_initial) is contained in the complete actual matching source-field atlas for all b<=B<=b+2R_g.

The beta_0=0 restriction (C3) is an explicit necessary subtest for this particular flow. Its sufficient rho_bd estimate is not necessary for other charts or other mechanisms. If membership holds on an actual shorter interval, (C5), the full original Green form and the original same-Q open overlap give a carrying history on that interval; no longer interval is claimed without this membership proof.

All formulas can be reproduced by substitution into alpha beta+s^2 and the Hermitian projection identity. Only elementary ODE local existence/continuous dependence and compactness are used, with the zero-product cases resolved explicitly. The old initial chains and root margins are the exact C149 ones, not newly invented boundaries. This is not an additional review request.
