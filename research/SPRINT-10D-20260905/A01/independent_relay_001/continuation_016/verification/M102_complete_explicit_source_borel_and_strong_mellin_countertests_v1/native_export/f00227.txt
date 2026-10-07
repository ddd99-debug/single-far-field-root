# Initial bounded exploration

AUTHOR draft, not yet a final theorem. The task is fixed-cutoff Mellin
stability of the tangential Borel model, not actual Psi1.

Let q=exp(-T), initially with 0<T<log(2). The candidate is
P(n)=1, K(s)=1 on [0,T], and epsilon_n=q^n cos(pi*n/2).
Thus a_0=2+T and, for n>=1,
a_n=1+(1-q^n)/n+q^n cos(pi*n/2).
This has a nonzero entire kernel, a nonzero polynomial and positive real
Taylor amplitude coefficients, while satisfying exactly the requested
cutoff remainder bound.

For delta=i*y the base Borel variable is z=2sqrt(-tau/delta), with
argument +/-pi/4. The two geometric phases in epsilon rotate this to
one positive real I0 argument and one purely imaginary argument, both
of modulus exp(-T/2)*|z|. The former should grow faster than the base
when T<log(2). The reflected endpoint should remain bounded near +b.
If the full calculation confirms this, it refutes the inferred base
main term and base logarithmic constant, not necessarily every weaker
subsequential growth lower. It must not be advertised as a cancellation
counterexample if it instead increases growth.

The final proof will retain the n=0 coefficient, the entire finite
Mellin integral, both geometric phases, and both exponential reflections.
No active native output or fresh verdict is a premise. No numerical fit,
extra model/API, native run or public mutation is planned.
