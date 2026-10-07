# M87: complete one-incidence symmetry theorem and finite rigid-orbit fibre

This is a complete combined supporting theorem for fresh independent checking,
not the original all-obstacle uniqueness theorem. Parts A and B below are
supplied in full, including every hypothesis and limitation. The theorem in
Part A is proved here; it is NOT an added assumption about the obstacle in
Part B. Author-status text inside the byte-preserved source statements records
their provenance, not a claim of current verification.

One additional explicit consequence of Part B's Section 5: if the physical
stabilizer H_F is infinite, it equals the ENTIRE group O(2) of orthogonal
motions preserving d and fixing c_k(F), not merely an abstract SO(2) subgroup.
Indeed full axial symmetry preserves every reflected point on the same
rotation orbit, and direct covariance makes each such reflection stabilize F.
The generic closed-subgroup classification listed in Part B remains true;
the strictly SO(2) alternative is thereby excluded for this physical H_F.
This strengthened wording was suggested by an independent preliminary attack
and follows from the complete supplied proof without an extra hypothesis.



# PART A — complete author statement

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


# PART B — complete author statement

# A data-defined reference point and finite rigid-orbit ambiguity

Status: root candidate, not independently verified. This is a supporting result;
the complete original fixed-plane uniqueness problem remains unresolved.

Fix k>0 and d in S². D is any NONEMPTY original admissible obstacle: bounded
open in R³, C∞ boundary, connected exterior. Neither D nor its boundary needs
to be connected. Let F=U_D^∞(η;d,k) be its complete complex scattered far field
in the normalization u^s(rη)=e^{ikr}F(η)/r+O(r⁻²).

For a nonzero C¹ complex function F on S², define the real matrix and vector

    A(F)=∫S² |F(η)|² (I−ηηᵀ) dS(η),
    v(F)=Im ∫S² conjugate(F(η)) ∇S²F(η) dS(η),
    c_k(F)=−(1/k) A(F)⁻¹ v(F).

The tangential gradient is an ambient R³-valued vector. No phase branch or
division by F is used, including at its zeros. A is positive definite, so c_k
is well defined, real, and unchanged by multiplying F by a nonzero complex
constant. For R in O(3) with Rd=d and a in R³, put g(x)=Rx+a and

    (T_g F)(η)=exp(ik(a·d−a·η)) F(R⁻¹η).

Then F_{gD}=T_gF_D, A(T_gF)=R A(F) Rᵀ,
v(T_gF)=R v(F)−k A(T_gF)a, and c_k(T_gF)=R c_k(F)+a.
These identities also hold for reflections; no additional incidence is used.

Assume the companion COMPLETE Killing-symmetry theorem, with full proof
supplied separately: for X(x)=ω×x+b, ω×d=0, the identity
L_ωF+ik(b·η−b·d)F=0 is equivalent to invariance of D under the complete flow
of X. This hypothesis is a proved-dependency candidate to be checked jointly,
not an extra geometric assumption on D.

Define H_F={g=(R,a):R∈O(3),Rd=d,T_gF=F} and
H_D={g=(R,a):R∈O(3),Rd=d,gD=D}. Then H_D⊆H_F; each element of H_F fixes
c=c_k(F). Under g↦R, H_F is isomorphic to a closed subgroup of O(2), acting
on d⊥ about the line c+Rd. It is either finite, or SO(2), or O(2), up to
the just specified identification. If H_F is infinite, H_D=H_F.

Consequently the set of DISTINCT obstacles

    {gD : R∈O(3), Rd=d, F_{gD}=F_D}

is always finite. If H_F is infinite it has one member. If H_F is finite,
its size is the finite index [H_F:H_D]. In particular a nonidentity translation,
a nonzero-pitch screw motion, or a rotation with irrational angle divided by
2π cannot yield a distinct obstacle with these same fixed-plane data. Any
orientation-preserving rigid-motion counterpair within this orbit would have
to be related by a finite-order rotation about c+Rd. No such counterpair is
constructed or ruled out here. Reflections are included only in the finite
group alternative unless already forced by full axial symmetry.

LIMIT: this does not bound or classify noncongruent members of the full
inverse-scattering fibre, motions with Rd≠d, or the finite-order alternatives.
It does not prove the original uniqueness theorem. The empty obstacle, if
allowed, has F=0 and is uniquely distinguished from every nonempty sound-soft
obstacle by Rellich and the nonvanishing incident plane; c_k is not defined
for its zero data.
