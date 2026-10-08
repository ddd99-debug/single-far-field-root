# J036/A002 — explicit hidden-component realization test

Shared with M as an author proposal, before claiming any result. Supersedes the proposed sphere-interior continuation follow-up in FIRST_CHECK_001; that follow-up is NOT being executed. Bounded-cell row normalization is lifted in accordance with M002.

## Substantive new input

Use two actual smooth finite-thickness cups with opposite openings. Their union is a complete spherical annulus, so their actual common fluid has both an unbounded component and a genuinely inaccessible bounded component. This is a change in physical source geometry within the SAME J036 two-copy reflection mechanism, not a new prescribed wave, port or inverse. The old off-centre sphere is retained only as a failed calibration. No spherical-obstacle interior-zero scan or radius optimization is performed.

## Proposed exact geometry

Fix d=e3, S(x1,x2,x3)=(-x1,x2,x3), k>0, and radii R<T. A smooth cup D is contained in the annulus A={R<|x|<T}, equals that annulus outside a small cap around +e1, and has a smooth rounded through-opening in that cap. All rounding stays in the +e1 cap. Its reflection SD has its only opening and rounding in the disjoint -e1 cap. Arrange D union SD=A exactly. Then

    G_D intersection G_SD = B_R(0) union { |x|>T }.

Each own exterior connects the inner ball to infinity through its own opening. Each material and its full boundary is connected (indeed each cup is ball-like). Their intersection D2=D intersection SD is a smooth finite-thickness toroidal material with two openings and connected full boundary and exterior; detailed defining functions and topology checks will follow.

The candidate is to retain exterior output V=U in |x|>T, route the actual U through one opening, switch to a signed/scaled copy of the ACTUAL U_S in the inner chamber H=B_R, and route through the other opening. All intermediate coefficients are allowed complex; only actual exterior source/output is fixed. No source is assigned independently.

## Exact first handoff equation

If a nonzero coefficient of U is lost across an image-material boundary adjoining H, M002 requires actual proportionality U_S=lambda U throughout H, with lambda a nonzero constant, obtained from both value and same-normal derivative traces. H is invariant under S, hence lambda^2=1. This parity test is necessary only after the full Cauchy handoff, not inferred from the symmetry of H alone.

If this proportionality held, original and reflected Dirichlet wall pieces together cover the whole sphere bounding H, so U|H would be a Dirichlet eigenfunction. The next nonautomatic check is whether that ACTUAL resonant chamber germ can be compatible with coefficient-one p on the connected own exterior of one cup. All eigenspace multiplicities will be retained; no assumption of a simple resonance.

## Current first gap

Supply or exclude the actual proportionality U_S=lambda U on this realized hidden fluid component, using the full source-correlated U rather than an arbitrary chamber eigenfunction. Geometry and this precise field check are in progress. No mature carrying theorem or new matching state is claimed.
