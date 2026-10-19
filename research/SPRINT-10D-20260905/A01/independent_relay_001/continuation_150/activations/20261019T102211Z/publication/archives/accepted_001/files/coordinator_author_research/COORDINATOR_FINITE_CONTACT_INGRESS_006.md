# Uniform finite-contact ingress calculation

AUTHOR_RESEARCH. A geometric calculation only; no analytic field propagation is claimed.

At a physical endpoint Y0=(a0,0,0) with Re a0>0, P_a=0 and chi!=0, one has P_s!=0. The quartic restricted to the original a leaf has degree four and nonzero leading coefficient. Let m in {2,3,4} be its contact order, so

P(a0+zeta,0,0)=A zeta^m+O(zeta^(m+1)), A!=0.

The equation P_s v-P_b v^2+P_a=0 has a unique analytic small solution v(a,b,s) near Y0, by its v derivative P_s!=0. Solve the analytic ordinary differential equations

a=a0+zeta, ds/dzeta=v(a,b,s), db/dzeta=-v(a,b,s)^2,

with b(0)=s(0)=0. They preserve P=0 and the null metric da db+ds^2. Hence they give the local intrinsic null curve, with a as its regular parameter; no division by P_b is used.

Taylor induction yields v=O(zeta^(m-1)), s=O(zeta^m), b=O(zeta^(2m-1)). Indeed the lower coefficients of P_a on the original leaf vanish, and b,s enter P_a with bounded analytic coefficients, so no lower coefficient is generated before order m-1. Comparing the first nonzero coefficient gives

v=-(m A/P_s(Y0)) zeta^(m-1)+O(zeta^m),
s=-(A/P_s(Y0)) zeta^m+O(zeta^(m+1)),
b=-(m^2 A^2/((2m-1)P_s(Y0)^2)) zeta^(2m-1)+O(zeta^(2m)).

Choose one fixed complex ray for which the real part of the nonzero leading b coefficient times zeta^(2m-1) is positive. Along that ray, Re b has positive order 2m-1, whereas (Im s)^2 is O(|zeta|^(2m)). Re a stays bounded below. Consequently the curve lies in the original actual tube T for all sufficiently small positive ray parameters.

This pays geometric ingress for every finite contact order at a noncharacteristic endpoint, not just folds. It does not produce a full-dimensional continuation, a Hartogs annulus, or a factorwise normal-data transport law. The principal boundary pencil still has the repeated normal root. A theorem connecting this actual characteristic ingress and the zero Dirichlet data to the ambient germ, with all hypotheses checked, remains the precise missing analytic step. The chi=0 aligned case is outside this calculation.
