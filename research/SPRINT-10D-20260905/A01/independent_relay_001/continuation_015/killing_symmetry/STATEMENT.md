# C015: exact Euclidean Killing stabilizer of one plane-wave far field

Author-side complete proof candidate, 2026-09-09. No native verification or Lean run is claimed. This is an auxiliary symmetry theorem, not a solution of the unrestricted inverse-obstacle problem.

Fix k>0 and d in S^2. Let D be a nonempty bounded open subset of R^3 with C^infinity boundary in the usual one-sided-domain sense, and connected exterior G=R^3\closure D. D and its boundary need not be connected. Let

    U(x)=p(x)+s(x),  p(x)=exp(ik x dot d),

be its physical sound-soft field, with coefficient one, and let F be its full complex far field in the normalization s(r eta)=exp(ikr)F(eta)/r+O(r^-2).

For real omega,b in R^3 satisfying omega cross d=0, define

    X(x)=omega cross x+b,
    L_omega=(omega cross eta) dot grad_{S^2},
    beta=b dot d,
    T_X F=L_omega F+ik(b dot eta-beta)F.

Let A x=omega cross x, R_t=exp(tA), a_t=integral_0^t R_s b ds, and phi_t(x)=R_t x+a_t, t in R. This is the complete flow of X.

**Theorem.** The following are equivalent:

1. T_X F=0 on all of S^2.
2. (X dot grad-ik beta)U=0 throughout G.
3. X dot nu=0 everywhere on partial D, with nu directed into G.
4. phi_t(D)=D for every real t.

The key forward field W=(X dot grad-ik beta)U is genuinely outgoing, solves Helmholtz in G, and has far field exactly T_X F. The proof handles the linear growth of the rotational coefficient, zeros of the complex normal derivative, disconnected boundary components, and full flow preservation.

For arbitrary t, whether or not D is invariant, the transformed obstacle has the exact fixed-incidence far field

    F_{phi_tD}(eta)=exp(ik[t beta-a_t dot eta]) F_D(R_{-t}eta).

Its derivative at t=0 is -T_X F. This formula fixes both phase signs and does not assume inverse uniqueness.

**Classification for bounded nonempty D.** If the equivalent conditions hold, then either X=0, or omega!=0 and omega dot b=0. In the latter case

    c=(omega cross b)/|omega|^2,
    X(x)=omega cross (x-c),

so D is invariant under all rotations about the line c+R omega, parallel to d. A nonzero translation and a nonzero screw pitch are impossible. A transverse nonzero b is allowed: it specifies the displacement of the rotation axis. For this centered rotation the equivalent data condition is

    L_omega [exp(ik c dot (eta-d)) F_D(eta)]=0.

The real vector space of all such data-annihilating Killing fields has dimension at most one; when nonzero, it determines the unique continuous rotation axis parallel to d.

**Scope.** Equal far fields transfer these continuous geometric stabilizers between admissible obstacles. They cannot create a nonconstant equal-data family by the corresponding Euclidean flow. The theorem does not prove uniqueness from absence of a continuous stabilizer, and does not settle arbitrary finite/discrete rotational invariance or equality at only isolated parameter values. It says nothing terminal about nonrigid shape families. The original full problem remains unresolved.
