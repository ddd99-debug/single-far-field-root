# C006 — the hidden seam kink has the actual normal as its coefficient

AUTHOR_RESEARCH. Same B001 geometry and the actual original-p fields. This answers M's regularity steering independently of C005's exposed parity contradiction. No H^2 property of V or H^{3/2} property of h_j is assumed. The local formulas hold even without same-data equality; compact support of V requires equality separately.

## 1. Exact local spaces and true sides

Take a point y0 on either transverse intersection circle of the B001 walls. Let rho_- be the smooth signed distance to Gamma_- in a small tubular chart, positive in G_- and negative in D_-. Smooth own-side Dirichlet regularity gives

    U_-(x)=rho_-(x) A_-(x) on the G_- side,
    A_-|Gamma_-=q_-[p].                                 (6.1)

A smooth extension of A_- can be used to express Taylor coefficients; it is not a source-free physical extension of U_- into D_-. The ACTUAL mathematical zero extension has the exact local form

    W_-(x)=(rho_-(x))_+ A_-(x),                         (6.2)

where only its value on rho_->0 uses the extension. On rho_-<0 the product is zero irrespective of that choice.

Transversality means rho_- restricted to Gamma_+ has nonzero surface gradient at the circle. Choose smooth coordinates (s,z) on Gamma_+ with s=rho_- and z along the circle. Since gamma_+W_+=0,

    h_+(s,z)=gamma_+V=-s_+ A_-(gamma_+(s,z)),
    A_-(gamma_+(0,z))=q_-(y(z)).                         (6.3)

The derivative from s>0 minus the derivative from s<0 is therefore

    [partial_s h_+]_(s=0)=-q_-(y(z)).                   (6.4)

Let tau_+ be the UNIT conormal to the circle within Gamma_+, pointing toward G_-. If beta is the angle between the actual material-to-fluid normals, then |grad_Gamma+ rho_-|=sin beta. Thus the geometric form is

    [partial_tau+ h_+]=-sin(beta) q_-[p].               (6.5)

Likewise for h_-=gamma_-V=gamma_-W_+, oriented into G_+,

    [partial_tau- h_-]=+sin(beta) q_+[p].               (6.6)

Signs follow from V=W_+-W_-. These are actual-source relations at an entire transverse seam, not independently selectable edge data.

## 2. Exact regularity consequence

Because (6.3) is a smooth coefficient times s_+, h_+ is locally Lipschitz, hence locally H^1 and H^{1/2}. It belongs locally to H^{3/2-epsilon} for every epsilon>0. If q_-[p] is nonzero at a seam point, continuity gives a smaller open arc with a nonzero derivative jump, and h_+ is NOT H^{3/2} on a neighborhood of that arc.

Proof of the endpoint failure: an H^{3/2} function has its first weak tangential derivatives in H^{1/2}. But partial_s h_+ is a piecewise smooth function with the nonzero step(6.4). Choose a fixed complex phase so a real component of the jump stays separated from zero on a smaller arc. The cross-edge Slobodeckij integral is bounded below by a positive multiple of integral_0^epsilon integral_0^epsilon(s+r)^(-2) ds dr, which diverges. This is the exact mechanism proved for masks in C003, now with the coefficient fixed by the actual physical source. It does not require q to have a uniform lower bound on the entire wall.

Conversely, if q_-[p] vanishes along the seam in the chart, the smooth coefficient in(6.3) is s times a smooth function. Then h_+=-s_+^2 B(s,z). Its first derivative is continuous and piecewise smooth, and its second derivatives are bounded piecewise functions, so h_+ is locally H^2, in particular H^{3/2}. Thus for these smooth true fields in a transverse chart,

    h_+ locally H^{3/2} across the whole chart's seam
      iff q_-[p] vanishes along that seam.              (6.7)

The analogous condition for h_- uses q_+. This is a localized equivalence; no global statement is inferred from one chart.

## 3. Exposed and hidden circles behave differently

Conditionally under original same-data equality, at C_out the own gradients have common limiting jets from E. Each is normal to its own zero wall:

    grad U_+=q_+ nu_+,    grad U_-=q_- nu_-.

At a transverse point equality of these vectors forces q_+=q_-=0 there. Hence the leading trace kink at C_out vanishes under the same-data premise. Higher finite jets still matter there; C005 uses precisely the source-induced parity of the first NONZERO jet, not a nonzero first derivative.

At C_in the two actual fields need not agree in H, so their gradients need not coincide. Nothing above forces q_+ or q_- to vanish on that circle. Claiming global H^{3/2} for the defect wall traces there would silently add the actual source conditions q_+=q_-=0 on C_in. Boundary connectedness and own-side smoothness do not establish those conditions.

In B001 sin(beta)>0 at both circles. The coefficients(6.5)-(6.6) use the exact angles already recorded in B001, without assigning a normal value or scanning a parameter. No evaluation of U_- through D_- or U_+ through D_+ occurs.

## 4. Why V itself cannot be assumed globally H^2

On a nonshared open original-wall patch away from the other wall,

    L V=q_+ delta_Gamma+  or  L V=-q_- delta_Gamma-.

If V were H^2 across a neighborhood of such a patch, L V would be L^2 there. A nonzero smooth surface measure density is not an L^2 volume function. Actual q_j cannot vanish identically on any open patch, by zero-Cauchy continuation in its connected own exterior and the coefficient-one plane at infinity. Therefore a global H^2 hypothesis across all these sources is incompatible with the actual fields. This argument concerns mathematical zero extensions and does not infer physical continuation.

C002's compact zero extensions and norm estimate require only H^1. C003's original-wall traces require only H^{1/2}. Neither uses the stronger false regularity. The exact smooth-port observation in C002 is local to one chosen patch disjoint from the intersection seam, where ordinary smooth boundary regularity applies.

## 5. Source-specific content and remaining scope

The new explicit source restriction supplied by this calculation is the edge coefficient(6.5)-(6.7): eliminating the hidden kink requires the ACTUAL opposite normal to vanish on the hidden seam. A free supported H^{1/2} trace does not pay that restriction. This by itself does not force that normal to vanish or prove hidden equality.

For the exact B001 pair, C005 separately obtains a contradiction at the exposed circle using a forced nonzero reflection-even field. Its proof is unaffected by the possible hidden kink because it takes smooth jets of legal own-exterior combinations, never jets of V across the other wall.

Reproduction: use signed distance and the factorization of a smooth zero-Dirichlet field on its true side; restrict to the transverse original wall; compute the one-sided tangential derivatives; apply the explicit fractional cross-edge integral. No outside theorem beyond smooth traces/fractional norm characterization, no computational claim, and no verifier are invoked.
