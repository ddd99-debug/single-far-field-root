# Forward-defined finite window for the unchanged W1 instance

Status: author derivation, conditional on the exact historical interfaces in PROOF section 0; independent W2 review pending. No numerical geometry is supplied, so this is not a numerical certificate.

The ONLY state is AC6_NEW_JOINT_W1_FIRST_OUTPUT, and the ONLY ordinary/effective pair is the W1 pair (phi,r). The carrier construction does not replace that pair. Symbols alpha=1/2 and t below are unrelated to the already executed outer step a or the original channel attenuation t_h.

| Order | Definition made before N | Why it is finite/positive |
|---|---|---|
| 1 | Original state, all five margins, e>0, V, phi,r and every fixed-order price | Frozen W1 conditional input |
| 2 | Actual whole-wall collar, E_j, full M0 and K_ref, fixed P, sphere45 observation C_obs | Smooth fixed body, positive reach/gap; full outgoing inverse |
| 3 | Matrix coefficient bounds L1,L2,L3; r_A=min(1/(8E1),1/(4K_ref L1)); K0=2M0; M1,M2,M3 | Finite matrix derivative sums and Neumann series on complete weak space |
| 4 | Whole source C8/C9 kernel constants with two observation derivatives; D8,D9 | Fixed DtN H11->H10 and H12->H11, source orders11/12, observer distance>2/k; sphere45 distance1/k |
| 5 | Real annular negative tensor, one finite phase list and amplitudes, Ah,j,Ag,j,C9,Cosc,N0 | Physical mean-zero lift, positive coefficient cover, noncritical mixed covectors, full N37 calculation |
| 6 | General-t Cnl=M2(Ah,1 Ag,1/2+Ag,1^2/8)+(M3/6)(Ah,1+Ag,1/2)^3 | Full Hessian and cubic remainder |
| 7 | Cerr of PROOF(4.5), Cgeom=Ah,6 alpha+(Ag,6/2)alpha^2+alpha^2 P6 | Fixed controls and carrier functions only |
| 8 | r6,C4,U4,D4,Cq; delta_geom from PROOF(5.10) | Whole weak inverse plus complete H4 collar estimates, actual area/normal and microscopic geometry |
| 9 | d_res from PROOF(6.1); tau_cap=min(1/4,d_res/(2e)) | Every frozen eligibility slack is strictly positive |
| 10 | N_*=1+ceil max(N0,1,128Cerr/e,2Cgeom/delta_geom,(alpha^2/tau_cap)^(1/15)) | Finite maximum of preceding constants; every larger integer works |
| 11 | t_*=alpha N_*^-7; tau_*=alpha^2 N_*^-15 | 0<tau_*<tau_cap and t_* N_*^3<=1 |

The full delta_geom list is r6/2; 1/(16E1); 1/(16 r_ref E2); eps_tube; 1/(4kE0); c44/(4E0); (g0-3delta/4)/(4E0); s_gap_next/(4E0); eps_zero/[4max(1,Cq)]; eps_vortex/[4max(1,Cq)]; 1/[32max(1,Cq)]; q_min/[4max(1,Cq)]; and each required protected-set clearance/(4E0). Definitions and exact geometric proof are PROOF section5. There is no threshold defined by testing whether an update succeeds.

The residual budget is the minimum of e/4, (e_*-e)/4, e(theta-mu)/[4(1+mu)], and one quarter of each next-use slack divided by max(1,its coefficient of e). The next gap slack is also separately debited for actual inner displacement. V stays fixed, so angle >=(e theta-d_res)/(e+d_res)>mu.

## Tested exponent and constant table

| Quantity | Before substitution | After t=alpha N^-7, tau=alpha^2 N^-15 | Result |
|---|---|---|---|
| Leakage / tau | C9 t N^-9/tau | (C9/alpha)N^-1 | Paid |
| Compensated phase error / tau | (t^2/2)(Cosc N^-2)/tau | Cosc/(2N) | Paid by larger Cerr coefficient Cosc |
| Nonlinear / tau | Cnl t^3 N^5/tau | Cnl alpha N^-1 | Paid |
| Mixed phi-carrier / tau | M2 P1(Ah,1 tN+(Ag,1/2)t^2N^4) | M2 P1(Ah,1 alpha N^-6+(Ag,1/2)alpha^2N^-10) | Paid |
| Ordinary quadratic / tau | (M2/2)tau P1^2 | (M2/2)alpha^2P1^2N^-15 | Paid |
| C6 height | Ah,6 tN^6+(Ag,6/2)t^2N^9+tau P6 | Ah,6 alpha N^-1+(Ag,6/2)alpha^2N^-5+alpha^2P6N^-15 | <delta_geom/2 |
| Whole path absolute residual change | u^2tau||K||+tau Cerr/N | <=(49/32)e tau | <d_res |
| Rejected path error normalized by u^2tau | u t||W_N||/(u^2tau) | N||W_N||/(u t) | Diverges as u->0; not used |
| Endpoint upper factor | 1-tau+tau/2+4tau/128 | 1-15tau/32 | Strict finite decrease |
| Endpoint lower factor | 1-(195+1)tau/128 | 1-49tau/32 | >=79/128 at tau<=1/4 |

## r=0

No carriers and no frequency selection are used. With the same forward graph and geometric definitions, put

    tau_*=(1/2)min{1/4,d_res/(2e),
                  delta_geom/[2max(1,P6)],
                  e/[64max(1,M2 P1^2)]},
    rho(u)=u tau_* phi.

The maximum denominators handle zero norms without division by zero. Taylor gives error <=tau_*e/128, all path reserves hold, and the same endpoint constants follow. N_* and t_* are NOT_APPLICABLE on this branch.

No n,h, source row, root or original-plane coefficient is changed. Constants can be extremely large, N_* extremely large and tau_* extremely small, but all are finite and forward-defined at this single state.
