# Executed finite geometric repair and its physical test

AUTHOR_RESEARCH pending fresh review. This replaces neither earlier failed formula nor its correct old-scope exclusion. It responds to HOSTILE_SECOND_CONTACT.md and also avoids manufacturing exposed nonanalytic cutoff walls, which would trigger the old analytic-root obstruction.

Use the same Phi coordinates, R,b, theta=s/R, tau=1/R. Put
f1_mu=X^2+Y^2+2bX-2b mu Y^3, f2=X^2+Y^2+2bY.
There is NO cutoff in these defining functions. For sufficiently small |mu|b^2 let t_mu be the unique root near b of
t[(1+mu t^2)^2+1]=2b.
Set p_mu=(x_mu,y_mu)=(-t_mu-mu t_mu^3,-t_mu), r_mu^2=x_mu^2+y_mu^2, and w_mu=(X^2+Y^2)^2/r_mu^4.

At p_mu define q_j=grad_(X,Y) f_j and j_j=-y_mu(q_j)_X+x_mu(q_j)_Y. Let a_mu(s)=1+[cos(theta)x_mu-sin(theta)y_mu]/R and
beta_mu(s)=[q1 dot q2+tau^2 j1 j2/a_mu(s)^2]/[|q2|^2+tau^2 j2^2/a_mu(s)^2].

The repaired first solid is
D1_mu=Phi({X^2+Y^2<9b^2, f1_mu-beta_mu(s) w_mu f2<0});
D2=Phi({X^2+Y^2<9b^2, f2<0}).
For sufficiently small positive b/R and sufficiently small |mu|b^2, these are genuine finite analytic solid tori. The artificial tube rim is not part of either boundary because both defining functions are strictly positive there. Their complements are connected. The proof uses uniform C1 convergence, in scaled coordinates, to the two transverse circles and an explicit radial graph about each old circle center; no field convergence or root is inferred from this geometric fact.

Their intersection is exactly two curves: Phi(s,0,0) and Phi(s,p_mu). On f2=0 the first repaired defining function is exactly f1_mu, so no intersection has been silently removed. At the second curve its physical gradient is grad f1_mu-beta_mu grad f2 and is perpendicular to grad f2 by the displayed exact formula. At the first curve w_mu f2 has order at least five, so the first three jets are unchanged: X=-Y^2/(2b)+mu Y^3+O(Y^4), Y=-X^2/(2b)+O(X^4). The normals there are also perpendicular. Both curves remain exposed to the unbounded common exterior, using the positive diagonal ray at the first and a short negative diagonal ray from p_mu at the second, followed by the obstacle-free outer tube. These paths are uniformly positive for a sufficiently small fixed parameter neighborhood.

Thus the old nonconstant-angle test no longer excludes this family; there are no parallel contacts or shared wall patches. This does NOT establish compatibility with every older or unknown theorem. The new proposed closed-contact cubic balance still excludes every nonzero mu. It is an actual same-plane physical exclusion for a finite analytic family that passes the particular old contact-angle conditions.

At mu=0 the original quarter-rotation covariance is LOST by the orthogonalizing correction of D1 alone. Do not apply that old covariance proof to the repaired family. No zero or nonzero physical residual is claimed at this balanced parameter. At any fixed nonzero mu_* in the legal interval the new balance, if proved, supplies a nonzero full physical far-field difference. The whole outgoing operator gives a genuine quadratic perturbation bound and normal-source derivative there, but its existence is not a proof that the one real parameter contracts that residual. Exact cancellation at the remaining balanced parameter requires a separate whole-field test.

The geometry is finite and separated from the outer artificial sphere, its fluid escape paths have positive width after leaving the actual contact curves, and all individual obstacles are original-admissible. The compared obstacles intersect: this is a nonnested direct-data construction test, not a shell or a two-disjoint-component approximation. The target observable is the full complex far-field difference because neither actual field is defined inside its own torus solid.
