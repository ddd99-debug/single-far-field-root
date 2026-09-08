import RHNative.N18FlatGap

/-! Exact exported signatures and transitive axiom audit for the N18 kernel. -/

open Filter Set Asymptotics
open scoped Topology

#check @RHNative.N18FlatGap.eventually_smul_mem_tangent_ball
#print axioms RHNative.N18FlatGap.eventually_smul_mem_tangent_ball

#check @RHNative.N18FlatGap.tendsto_gap_div
#print axioms RHNative.N18FlatGap.tendsto_gap_div

#check @RHNative.N18FlatGap.tendsto_rescaled_graph
#print axioms RHNative.N18FlatGap.tendsto_rescaled_graph

#check @RHNative.N18FlatGap.tendsto_graph
#print axioms RHNative.N18FlatGap.tendsto_graph

#check @RHNative.N18FlatGap.tendsto_normalized_remainder
#print axioms RHNative.N18FlatGap.tendsto_normalized_remainder

#check @RHNative.N18FlatGap.trace_eq_zero_of_positive_tangent_disk
#print axioms RHNative.N18FlatGap.trace_eq_zero_of_positive_tangent_disk

#check @RHNative.N18FlatGap.trace_eq_zero
#print axioms RHNative.N18FlatGap.trace_eq_zero

#check @RHNative.N18FlatGap.multilinear_trace_eq_zero
#print axioms RHNative.N18FlatGap.multilinear_trace_eq_zero
