# C103 author B early checkpoint

Terminal verdict for this checkpoint: CHECKPOINT. Contribution: AUTHOR_RESEARCH.
RH_MODE=RETHLAS_ONLY; history-aware author; requested gpt-6-astra/ultra;
backend UNKNOWN. Same topology Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.
No descendants, reviewer requests, verifier requests or numerical solves.

## Attained object and exact calculation

The attained object used here is the complete exact t=0 seed, not a
positive-t sphere: A=B_a, B=B_b, z=c1=c2=0,
U=e^(i chi)(phi0+(u+i/10)phi3 P3), with the radii and functions of T008.
The outgoing remainder is the full two-mode Hankel field given in C095
an:seed-fields, valid on the whole exterior of A. Both materials are centered,
strictly nested SC balls and their entire walls are zero. All plane-response
angular orders are kept in the high-row inverse.

Write C(u) for C095's COMPLETE two-by-two compatibility matrix, obtained
only after solving every shifted high row. Let e=(cos chi,sin chi) and
e_perp=(-sin chi,cos chi). Directly from its two loads f and -i f,

    r=C(u)e,        r_i=-C(u)e_perp,
    m=0,           m_i=0,
    a_u=a_chi=a_v=0,
    Delta=det(r,r_i)=-det C(u).

The zero columns follow from M J0=M J3=0 on these two spheres. They are
actual complete source identities, and not the false complex-linearity
claim r_i=i r. The source-center column has zero remaining core but has
the complete high-row solution -tau_A; centering still imposes its genuine
constraint. It is not an additional free core column.

At u=.08 the preserved complete certificate gives det C in (53365,53367);
at u=.09 it gives det C in (-41184,-41181). Thus r is nonzero at every chi
on these two seed circles and [r,a_u,a_chi] has rank exactly ONE, with ALL
three minors zero. At any compatible seed C(u*)e(chi*)=0 the same full
matrix has rank ZERO. In particular even Delta!=0 at the two endpoint
circles cannot supply rank two when t=0. The supplied positive-t
reparameterization formulas cannot be used there.

The optional v column also vanishes at every exact seed, because the seed
walls remain exactly zero for all complex mixtures of the resonant 0 and 3
modes. This pointwise fact does not extend the fixed-v high-row certificate
to any v interval, and supplies no rank rescue at this attained degeneracy.

## Source dependence and next substantive test

The seed source and both full normal multipliers genuinely change with u
and v. To test a compatible seed root, differentiating the entire inverse
B(u)h=b(u) gives h_u=B^-1(b_u-B_u h), and differentiating the LOW residual
retains A_u h+A h_u-e_u. No frozen finite determinant is substituted.
I am checking these complete parameter derivatives, their attainable
rank information, and what the actual second boundary variation can
determine at the known seed. No positive-t attained fold point has been
identified by this checkpoint.

## Dependencies and evidence boundary

Read complete C095 central and infinite_inverse proofs, certificate
specification, literal original seed certificate source and CERT.json;
no historical certificate rerun. Read complete C102 author B source,
lambda, center/flux and core proofs. Old reports are navigation, not premises.
The corrected analytic foundations are being read in full before using
their nonlinear/regularity conclusions. A seed determinant sign certifies
neither a simple root nor a derivative lower bound nor an enlarged state tube.

Exactly one first unsupported arrow: obtain the complete source-specific
rank and nonlinear remainder bounds at an attained positive-t zero-control
state where an actual crossing beyond old local coverage can be tested.

CB and SC remain unresolved; original-plane endpoint not attained.
Verification status NOT_SUBMITTED. This is an early checkpoint, not role closeout.
