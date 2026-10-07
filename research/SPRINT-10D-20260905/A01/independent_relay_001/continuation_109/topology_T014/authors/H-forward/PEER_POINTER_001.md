# H-forward early interface (author research)

2026-10-04T09:27Z. Requested gpt-6-astra/ultra; backend UNKNOWN. Author ID 01a10639-6539-7dd2-8535-fd6fb5a80104. Native send_input is not exposed in this context; file plus native memory is the actual exchange mechanism, with no delivery receipt claimed.

Same geometry/field as C095 and C109. For every real level r=exp(s), define the physical normal map T_s on X_r and the area map Lambda_s=j_s T_s, j_s=r^2 M_r sqrt(J_r), transported to S^2. Put h_s=r^(1/2)sqrt(M_r) and a_s=1/2+M_s/(2M). Then the ACTUAL gauged radial map is

    B(s)=a_s + r^(-1) M_r^(-1/2) Lambda_s M_r^(-1/2).

The r^(-1) factor matters away from r=1. Equivalently B(s)f=a_s f+h_s r sqrt(J_r) T_s(h_s^(-1)f). This retains the outward material normal and true area.

Developing: fixed-domain pullback with identity near a fixed external sphere, the full outgoing T_R, and an ordinary physical variational inverse K_s. Local inverse-difference identity proves moving-s differentiability, without global smallness to a sphere. Expected bound for weak Lambda'_s is C_E^2 (1+L_s K_s)^2 L'_s, with fixed trace extension E, L_s the pulled form norm, and L'_s its derivative norm. Higher regularity then gives R2/R3 on C-infinity zonal data.

First substantive limitation: this is a Sobolev estimate, not C1. Complex-angle conjugation requires more than a real forward inverse; ordinary principal cancellation does not establish boundedness at width sigma+s-log Q. Exploring an actual outgoing parametrix for that gap, independently of the lead's farther-boundary/lens proof.
