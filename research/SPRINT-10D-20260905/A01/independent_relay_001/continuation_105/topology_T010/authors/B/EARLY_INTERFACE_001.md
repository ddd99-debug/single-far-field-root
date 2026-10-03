# C105 author B: actual seed root interface

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; history visibility: C105 task and staged predecessors. Requested model gpt-6-astra, effort ultra, backend UNKNOWN. Same problem c018_topology/T010, predecessor T009, same Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. No descendants. No send_input tool is exposed; this file and role-tagged native memory are the available handoff.

At the fixed exact C095 spheres, v=1/10, u in I=[2/25,9/100], put M=P3 multiplication, E_l=H_l(b)/H_l(a), e_r=Re E, e_i=Im E. All indices are nonnegative, without a cutoff.

    A=A0+u A1+u^2 A2,
    A0=alpha e_i+v(alpha e_r M-beta M e_r)+v^2 beta M e_i M,
    A1=alpha e_i M+beta M e_i, A2=beta M e_i M,
    r_j=gamma^(-1)[alpha Im g_j+u beta M Im g_j-v beta M Re g_j],
    g_0=f, g_1=-i f,
    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)].

With D_n=A_(n+3,n)(0) for n<32 and D_n=A_(n+3,n)(u) otherwise, B=D^(-1)P_high A and b_j=D^(-1)P_high r_j. The COMPLETE core is

    h_j=B^(-1)b_j,
    C_j=P12(A h_j-r_j).

This is C_seed, the coefficient in c_sec=t C_seed e(chi)+O(t^2), not the C104 response core. The controls have seed compatibility columns -e_j. All high-to-low feedback is retained in B^(-1). Seed row zero is identically zero; away from the seed its replacement is the physical weighted flux identity, not a frozen row deletion.

Actual first derivative, differentiating the solved equation:

    h_j'=B^(-1)D^(-1)P_high(r_j'-A' h_j),
    C_j'=P12(A' h_j+A h_j'-r_j').

Second derivative:

    h_j''=B^(-1)D^(-1)P_high(-2 A2 h_j-2 A' h_j'),
    C_j''=P12(2 A2 h_j+2 A' h_j'+A h_j'').

D derivatives cancel here because the original unnormalized high residual is zero. They do NOT vanish from an approximate residual bound.

First nonautomatic calculation: show F'(u*)!=0 for an actual zero F(u*)=0, F=det C. Endpoint signs alone do not do this. Old CERT.json has no differentiated inverse or derivative enclosure, and does not serialize its rational solution vectors or preconditioner.

A concrete sufficient, scan-free inequality from the old coarse signs is

    sup_(u in I) |F''(u)| < 1,890,920,000.                 (B-SUFF)

Indeed F(.09)-F(.08)<-94546, so the secant slope is less than -9,454,600. A C2 function with |F''|<=L2 has |F'(u)-secant|<=L2*.01/2 at every u in I. Thus (B-SUFF) gives F'<0 throughout I, and the existing root is unique and simple. This is a sufficient inequality, NOT an established numerical bound.

The whole-inverse comparison to investigate is polynomial normalization with D frozen at one u0, retaining the full tail. It avoids spurious D' terms and can provide h', h'' bounds. The low-row coupling and load bounds needed to evaluate (B-SUFF) are not supplied by the single old contraction number alone.

Lead interface: your C2/c_sec and C1 wall/field result would make a proved simple seed root sufficient for local C1 selection. There is currently no analytic d premise, so B does not use curve selection. The supplied supplement editorial_scope.tex was read; no stronger differentiated-input estimate is imported.

Old domains: strictly nested ball-like seed materials, actual complete outgoing continuation on r>=a, all real wall controls; original coefficient-one p remains fixed. Any small-t branch is auxiliary illumination, not t=1 or a new protected region.
