# Coordinator 002: exact null-ray quartic, calculation interface only

AUTHOR_RESEARCH. This is not a continuation theorem, not a new physical constraint, and not a premise that a second zero lies on the same branch. It is supplied to avoid imposing an unjustified convexity on the currently investigated rays.

Use the unperturbed escape apex Y=(z,b,ib), b^4=(z^4+z^2-1)/2, in the adapted orthonormal coordinates of C143005. For a real incidence-circle endpoint A=(z+X,S,0), X^2+S^2=2bS. On v(h)=Y+h(A-Y), 0<=h<=1, put d=(2z+4z^3)X+(2b-4b^3)S+8b^4. Direct exact expansion gives

P(v(h)) = h d + h^2 A2 + h^3 A3 + h^4 A4,

A2=6z^2 X^2+12b^3 S-12b^4,
A3=4z X^3+2b S^3-12b^3 S+8b^4,
A4=X^4+S^4/2-2b S^3+4b^3 S-2b^4.

Without imposing the two constraints, the difference is exactly P(Y)+h^2(X^2+S^2-2bS), with P(Y)=z^4+z^2-2b^4-1.

Writing S/b=1+u and using the circle relation gives A4=(b^4/2)(3u^2-1)(u^2-3). In particular its sign is not fixed on the circle. This observation does NOT assert that a second root occurs, that it belongs to the component carrying the zero trace, or that it is new beyond the paid incoming germ. The perturbed all-transverse apex Y_c from C144002 is not silently identified with this unperturbed apex.

Exact arithmetic: COORDINATOR_002B_NULL_RAY_EXACT.py uses only Fraction and polynomial coefficient dictionaries; its actual output has zero residual. The first script required unavailable sympy and failed with ModuleNotFoundError. No installation, float scattering, parameter scan, new model request or independent review occurred.

The actual target remains a new useful same-branch Q arrival or a nonautomatic two-wall constraint on a genuine transport. This algebra alone is not a principal C145 output.

