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
