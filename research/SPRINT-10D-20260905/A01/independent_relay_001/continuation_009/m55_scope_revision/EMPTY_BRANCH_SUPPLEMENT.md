

---

# Complete supplement: empty-obstacle branch of the original fixed-plane problem

Fix k>0 and a real unit direction d. Keep the exact incident field

    p_d(x) = exp(i k d dot x)

with coefficient one. Suppose the original admissible class allows the
empty obstacle, and suppose two admissible obstacles have the same full
far field for this incident, with at least one obstacle empty. Then both
obstacles are empty, so they are equal.

Indeed, the scattering solution for the empty obstacle is the incident
itself and its scattered field and far field are zero. Let D be the
other obstacle. Its actual outgoing scattered field therefore has zero
far field. Rellich's lemma implies that this field vanishes outside a
ball containing D. Unique continuation in the connected exterior of D
then implies that it vanishes throughout that exterior.

If D is nonempty, its boundedness and openness imply that its boundary
is nonempty. Smooth exterior boundary regularity permits taking the
trace of the total field on that boundary. Since the scattered field
vanishes, the total trace equals p_d, but the sound-soft boundary
condition requires it to equal zero. This contradicts

    |p_d(x)| = 1 for every real x.

Hence D is empty as well. If the admissible class already excludes the
empty obstacle, this branch is simply absent. The argument imposes no
new condition on the original class.

This proof specifically uses the fixed coefficient-one plane, which
has no real zeros. It does not justify a nonempty-boundary argument for
an empty outer obstacle in the separate general entire-incidence
statements. For D_a=D_b=empty, all entire incidences have the same zero
far field and C_b is the zero map; this is why the explicit C/D scope
convention is necessary.

No assertion here realizes the spectrally repaired field by the fixed
plane at nonzero parameter. In particular, the exact condition
q=C_b p_d for the particular repaired q remains to be proved. The
original uniqueness problem outside this elementary empty-obstacle
branch remains unresolved.
