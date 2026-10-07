# Adverse checks and exact limits

Status: author checks of the complete argument, not a fresh verifier verdict.

1. **Could the modulus equation be identically zero?** In a general algebraic
   amplitude it could be: (x_1-i)/(x_1+i) has unit modulus at real points.
   Here the exact finite Hankel expression gives uniform A=O(1/r), so
   A A#-1 is nonzero on the physical positive-radius sheet. The field norm
   is nonzero because q=x_1^2+x_2^2+x_3^2 is nonsquare. This explicitly checks
   both issues before any algebraic zero-set assertion is used.

2. **Could all of the boundary lie in the singular locus?** A repeated-factor
   polynomial such as x_3^2 would make that false argument possible. The proof
   first takes the square-free part. Lemma 1 then proves by Euclidean
   elimination that no relatively open surface patch can be singular. It
   applies to an arbitrary smooth embedded surface, without assuming it is
   semialgebraic. There is no appeal to an unproved dimension bound.

3. **Could polynomial factors independent of the graph direction spoil the
   elimination?** The direction is chosen transverse to the given surface
   and outside the finitely many linear spaces D_v P_j=0. This ensures
   gcd(P,D_v P)=1 before passage to R(y_1,y_2)[t]. The cleared-denominator
   polynomial D in (7) is nonzero; no leading coefficient is divided by on
   the surface, since the final identity is polynomial everywhere.

4. **Could an algebraic implicit graph contain only a thin part of the smooth
   boundary?** At grad P!=0 the surface tangent plane equals ker dP and its
   projection to graph coordinates is a local diffeomorphism. Uniqueness of
   the implicit solution gives an entire open graph patch. This is why the
   two real parameters form a valid uniqueness set for complexification.

5. **Does exponentiating a multivalued algebraic function require an unsafe
   global branch?** No. Lemma 2 eliminates the parameter algebraically from
   two single-valued local germs. The resulting entire function
   Q(w,exp(cw)) is globally single valued without continuing either germ.
   Its highest exponential term gives the contradiction along w=T/c. A
   compact-curve pole proof was explored but is not required by the final
   proof; no imported curve-normalization theorem remains a premise.

6. **Could restriction to a parameter line destroy the algebraic equation?**
   The specialized implicit polynomial P(s,t_0,z) is nonzero because its
   z derivative at the selected point is nonzero. The line is chosen in a
   parameter direction where the derivative of the phase is nonzero. The
   radius is a nonzero local root of its quadratic, so all rational formulas
   remain legitimate on that germ. One such line suffices to contradict a
   nonzero tangential phase differential.

7. **Can constants jump through singular strata?** Merely saying 'constant on
   dense pieces' would be inadequate for an arbitrary continuous function.
   Instead the proof has a continuous tangential differential that vanishes
   on a dense set, and hence vanishes everywhere. This establishes local
   constancy and constancy on each smooth connected component. No finite
   stratification or matching between different components is needed.

8. **Can a compact surface wrap inside a paraboloid with a singular
   projection?** The whole positive phase level is the explicit graph (10).
   A two-dimensional embedded surface inside it has the same tangent space,
   so the transverse-plane projection is locally invertible everywhere.
   Its image would be both open and compact in R^2, which is impossible.
   The zero phase level is separately excluded as a one-dimensional ray.

9. **Compact zero sets of smaller dimension are possible.** For L=0 absorb
   Y_00 into a coefficient a. Fix R>0 and -R<z_0<R, take d=e_3 and

       a=-i kR exp(ik(z_0-R)).

   Since h_0^(1)(kr)=-i exp(ikr)/(kr), the field exp(ikz)+a h_0^(1)(kr)
   vanishes on the circle r=R,z=z_0. This is an exact one-dimensional zero
   set and does not contradict the surface theorem. It also checks the
   sign in the boundary phase identity.

10. **Changing the incident field destroys the conclusion.** For an incident
    regular spherical wave j_0(kr), choose any R>0 and

        a=-j_0(kR)/h_0^(1)(kR).

    The denominator is nonzero for positive kR by its explicit formula.
    Then j_0(kr)+a h_0^(1)(kr) vanishes on the sphere r=R. Thus the
    coefficient-one *plane wave* is a genuine hypothesis. This changed
    incident field is not a physical counterexample to the user's problem.

11. **Zero coefficients, large L, and arbitrary complex phases.** If all
    coefficients are zero the plane wave is nowhere zero, so the theorem is
    immediate and also consistent with the modulus-polynomial construction.
    The proof has no bound on finite L or coefficient size and never assumes
    coefficients are real. It has no uniform assertion in a limit L->infinity.

12. **No claimed full-problem implication.** A general outgoing scattering
    field has an infinite expansion outside an enclosing sphere; the finite
    algebraic-amplitude argument is unavailable for it. Multi-center sums
    also have distinct radial exponential phases and are not covered. No
    uniqueness theorem for the original complete obstacle class and no
    physical same-far-field pair is asserted here. This is a rigorously
    specified exclusion of a finite single-center counterexample ansatz.

No numerical test was needed or run. All checks above are exact arguments.
There is no known gap in this author proof after these attacks, but it still
requires complete independent fresh review before the root may accept it.
