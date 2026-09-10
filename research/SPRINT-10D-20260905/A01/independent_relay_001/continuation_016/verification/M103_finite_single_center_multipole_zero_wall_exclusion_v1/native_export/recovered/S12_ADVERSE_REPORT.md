# Independent attacks and outcome

This report records exact proof checks, not a verifier verdict.

1. Arbitrary complex coefficients survive conjugation. The operation #
conjugates polynomial COEFFICIENTS while leaving the real variables
unchanged. BB# is fixed by #, hence has real coefficients. Neither
individual harmonics nor outgoing coefficients are assumed real.

2. An identically unit-modulus rational amplitude is a genuine risk
in a more general argument. For example (x_1-i)/(x_1+i) has modulus
one on real x_1. Here the finite outgoing amplitude decays uniformly
as 1/r, so the modulus polynomial cannot vanish identically on the
physical sheet. This is a necessary step of the proposed proof,
not an automatic property of arbitrary algebraic amplitudes.

3. The negative-radius sheet cannot make the eliminated polynomial
zero. The nonzero element U+rV is in a quadratic field because
q=x_1^2+x_2^2+x_3^2 is nonsquare over R(x). Its norm U^2-qV^2 is
nonzero. Evaluating only r>0 before this argument would not by
itself establish that fact; the proof supplies both parts.

4. Square-free reduction is indispensable. P=z^2 contains a whole
regular plane in its apparent gradient-zero locus. The proof uses
the square-free part, then a generic transverse direction and a
polynomial Bezout identity. The argument applies to a smooth
surface not known to be semialgebraic. I found no hidden appeal
to a singular-dimension theorem.

5. Coefficient-field localization is legitimate. Every irreducible
factor has positive t-degree after the generic direction is chosen.
It remains primitive, and a common rational-function-field factor
would clear to a common real polynomial factor. The final identity
has a nonzero polynomial right side and makes no division on M.

6. The regular patch is genuinely open in the implicit graph.
Equal tangent dimensions plus the local inverse function theorem
prove this. A thin real subset would not suffice for the later
two-variable holomorphic identity, but it is not what is used.

7. Specializing t=t_0 preserves a nonzero algebraic equation.
The nonzero z derivative prevents the specialized polynomial
from becoming identically zero. The radius stays a nonzero local
square root. No global algebraic curve or global square-root
branch is assumed.

8. Exponential/algebraic transcendence is fully local at the input.
Eliminating the parameter yields a nonzero polynomial Q(F,G),
then the entire function Q(w,exp(cw)). Its largest exponential
coefficient contradicts the identity along w=T/c. This does not
continue the original algebraic germs through singularities.

9. Constants cannot jump through the singular set because the
continuous DIFFERENTIAL vanishes on a dense set and hence
everywhere. Local constancy follows after that step. Merely
saying 'constant on dense pieces' would be insufficient.

10. Multiple components are handled separately. Each connected
component of an embedded manifold is open, closed, a smooth
boundaryless manifold and compact here. It can have its own
constant phase. A single component already contradicts the
paraboloid projection argument.

11. The paraboloid projection has no fold. The containing phase
level is a global graph. The embedded two-dimensional surface
has the same tangent plane, so the projection derivative is
invertible. Its image is open AND compact, which is impossible.
The zero phase level is a ray and is separately excluded.

12. Compact curves do occur. With d=e_3, r=R, z=z_0 and
a=-i kR exp(ik(z_0-R)), the monopole value a h_0^(1)(kR)
equals -exp(ikz_0), since (-i)^2=-1. Thus the source's circle
example is exact. It is one-dimensional and does not weaken
the surface argument.

13. Changing the incident wave is outside the theorem. With regular
spherical incident j_0 and coefficient -j_0(kR)/h_0^(1)(kR),
the sphere r=R is a nodal surface. The plane-wave hypothesis
is therefore substantive. The given theorem does not silently
permit that substitution.

14. The finite external-series interpretation needs care. The
theorem directly defines u on all x!=0; its boundary consequence
is immediate. If only a far-out expansion were known, equality
near a physical boundary would additionally use connected-domain
continuation. This is an interpretation qualification, not a
gap in the stated all-x formula or the original connected-exterior
application.

Outcome: no counterexample or precise mathematical gap was found
in this bounded independent reconstruction. No numerical experiment
was needed. No AUTHOR conclusion from the source was used as a
premise. The scope remains exactly the finite single-center ansatz,
not the original full inverse-obstacle problem.

