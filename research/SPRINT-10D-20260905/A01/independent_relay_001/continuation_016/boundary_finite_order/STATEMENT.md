# Boundary finite order for a one-sided smooth Helmholtz solution

Let k be real and let p belong to a relatively open C-infinity hypersurface
patch Gamma in R^3. In a neighborhood of p, let D lie on exactly one side
of Gamma, with Gamma as its boundary there. Let u be complex valued,
C-infinity up to Gamma from that side, and satisfy

    (Delta + k^2) u = 0 in D,       u = 0 on Gamma.

Assume the germ of u on the D side at p is nonzero: u is not identically
zero on D intersected with any sufficiently small neighborhood of p.
Then some finite-order one-sided Cartesian derivative of u at p is nonzero.
Equivalently, u cannot have all its boundary jets equal to zero at p.

The nonzero-germ assumption follows if u is nontrivial on the connected
component of D incident to this boundary patch. It does not follow from
nontriviality on an unrelated component of a disconnected set. No
connectedness of an obstacle is added or required; the condition concerns
the solution component adjoining the chosen boundary point.

A quantitative intermediate statement is proved. Choose a nonzero real
component a of u, lift it to the harmonic function exp(k t) a(x) in four
dimensions, use boundary normal coordinates, and reflect the transformed
function oddly across the coordinate boundary. Denote the real reflected
function by V and its reflected divergence-form coefficient matrix by A,
normalized so A(0)=I. With m=4, define

    mu(z) = z dot A(z) z / |z|^2,
    H(r) = integral over |z|=r of mu V^2,
    D(r) = integral over |z|<r of grad V dot A grad V,
    N(r) = r D(r) / H(r).

For a sufficiently small fixed R, these quantities are finite, H(r)>0,
and N(r)>0 for 0<r<=R. There is a finite coefficient-dependent constant C
such that, putting M=exp(C R)N(R),

    H(r) >= exp(-C R) H(R) (r/R)^(m-1+2M),   0<r<=R.

The constant C can be enlarged between its appearances. The finite M
depends on this particular solution and patch. No uniform vanishing-order
bound over a varying family of solutions or boundaries is asserted.

PROOF.md gives the coordinate map, coefficient regularity, weak reflection,
complete Euclidean Rellich/frequency argument, and the contradiction with
flat jets. It also identifies the exact standard source interface:
Kenig--Zhao, arXiv:2102.07281v1, Section 3, Proposition 3.10 and Corollary
3.28. The needed special-case frequency argument is proved here, rather
than imported through an unexamined interior-SUCP theorem.

This statement does not assert that the first normal derivative is
nonzero at every boundary point. It provides neither two-domain jet
matching, a crossing-angle restriction, obstacle uniqueness, nor a new
native verifier or Lean result. The original fixed-plane-wave inverse
problem is unchanged.
