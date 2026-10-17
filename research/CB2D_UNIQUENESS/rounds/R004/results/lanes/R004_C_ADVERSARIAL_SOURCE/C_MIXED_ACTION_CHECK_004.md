# R004 C / author cross-check of the mixed-source action
Status AUTHOR_RESEARCH / author-side check, not final independent verification. RH_MODE=RETHLAS_ONLY.

## Object checked
Full current B/MIXED_ACTION_FULL_SOURCE_001.md, against the fully read R002 N2b characteristic jumps, R003 M_MIXED_COLLAR_004, A/MIXED_COLLAR_BRIDGE_004, B/SOURCE_ACTION_002 and M_ANGULAR_ARRIVALS_001. The exact read hash is in runtime/READING_LEDGER.jsonl. No positive-mass exclusion is supplied by these computations.

## Algebra, original source and domain
For f=p-L and g=p^(-1)-M, the exact Wronskian expansion is
f g'-g f'=-2mu+p^(-1)(L'+mu L)+p(mu M-M')+LM'-ML'.
This agrees with B's source formula and retains both full regular kernels E,E^c, both logarithms and the incident coefficient one. The reference path starts at the physical corner (b,bar b), remains in the w-exterior except at that start, and carries the actual specified winding. Extra turns are part of the whole path; they cannot be inserted only at the endpoint.

The original one-sided C1 field traces justify the full primitive and endpoint values. For the expanded source Fubini step, one transverse start path is enough. The absolute integral of 1/(w-bar a) is O(1+|log epsilon|), while each logarithmic source integral is uniformly bounded; the fixed log|b-a| is integrable in a. The two-source quadratic term separates into products of these integrals. Consequently its absolute bound is O(1+|log epsilon|), integrable in the path distance epsilon. This pays one fixed path, not an arrival-uniform family.

## Moving endpoints
Differentiate the path action with both endpoints moving. Both endpoint Wronskians vanish because each endpoint is a common zero of the two phases. With z'(t)=gamma'(t), the remaining integrand is
gamma'(t)[U_z U#_w+U U#_zw-U#_z U_w-U# U_zw].
The PDE cancels the last two mixed-derivative contributions. The remaining expression is the w derivative of U#U_z-UU#_z, because the additional mixed-derivative pair in that derivative also cancels by the same PDE. Its values at both endpoints are zero. Thus the local derivative of the full action is zero identically.

No missing same-point conjugation or positive square can be recovered from this cancellation. Off the physical diagonal, U# and the reflected kernels are not ordinary complex conjugates at that same point. The reflected equation is at the swapped conjugate point, on the other source face.

## Mean and limit boundary
B's formula is pointwise for a finite actual path. It does not use an angular average or exhaustions, so I find no unlicensed measure interchange in this draft. It explicitly does not assert a common integrable bound over all arrival sheets. Any later averaging of its separate linear/quadratic terms would require a new bound against the particular M001 angular mu.

Finite n almost everywhere is not such a bound. M006's positive defect can force a 1/s-scale sheet tail under the corner-only hypothesis; neither finite n nor a null H=H# zero set gives first-moment integrability. The angular mu cannot be replaced with an arbitrary exhaustion measure. The full action's value is constant, but that does not justify splitting its angular integral into possibly nonintegrable pieces.

## Finding and exact unresolved step
No concrete blocking algebraic, fixed-path Fubini or endpoint-variation error was found in the checked scoped calculation. Its own stated limitation is correct: the derivative is automatic, and the complete mixed terms remain. The first open arrow for mixed arrivals is that the original source and SAME-S global correlation exclude a positive angular-mu mass set of actual mixed collars satisfying both zero phases and the common undifferentiated action. This check supplies no such exclusion and does not alter the independent corner-tail obligation.

Reproduce the five-term Wronskian expansion, the separate absolute source bounds on one transverse path, and the two endpoint cancellations before any mean or limit is introduced.

