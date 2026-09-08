import RHKernel

/-!
# Exact theorem types and transitive axiom audit

This file introduces no declarations. Run through the installed interface with
`horizon check --lean KernelAxioms.lean` after building `RHKernel`.
-/

set_option pp.universes true

#check @RHKernel.polynomial_mul_exp_neg_tendsto
#check @RHKernel.polynomial_ray_not_tendsto_zero
#check @RHKernel.exponentialPolynomial_not_forall_eq_zero
#check @RHKernel.exponentialPolynomial_eq_zero_of_eqOn
#check @RHKernel.exponentialPolynomial_not_eqOn_zero

#print axioms RHKernel.polynomial_mul_exp_neg_tendsto
#print axioms RHKernel.polynomial_ray_not_tendsto_zero
#print axioms RHKernel.exponentialPolynomial_not_forall_eq_zero
#print axioms RHKernel.exponentialPolynomial_eq_zero_of_eqOn
#print axioms RHKernel.exponentialPolynomial_not_eqOn_zero
