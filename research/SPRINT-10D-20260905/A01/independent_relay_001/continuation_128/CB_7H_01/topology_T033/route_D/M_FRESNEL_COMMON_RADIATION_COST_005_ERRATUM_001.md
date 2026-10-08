# Exact coefficient correction, original bytes preserved

ROOT identified an arithmetic inconsistency after reading M_FRESNEL_COMMON_RADIATION_COST_005.md. M independently confirms it: area_R=pi A^2 R, A^2=pi/k, and C_sigma=16pi^2 give C_sigma area_R=16pi^4 R/k, not the printed16pi^3 R/k.

The corrected sentence is: each individual full far-field norm squared is asymptotic to **16pi^4 R/k** for that exact contraction choice. All displayed definitions and the general limit ||F_j,new||^2/area_R -> C_sigma are unchanged. The coefficient was a multiplication error, not a change of surface measure, far-field convention or the qualitative divergent-cost argument.

The original005 bytes remain immutable. Any final carrying packet must include this correction and bind both files; no prior review or acceptance is claimed for either. This is an author repair, not independent acceptance.
