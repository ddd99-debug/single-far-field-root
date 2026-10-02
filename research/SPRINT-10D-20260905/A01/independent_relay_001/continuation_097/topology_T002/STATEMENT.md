# Submitted scoped theorem: all-scale reflected-curvature obstruction

Fix k>0 and d in S^2. The incident field is the unchanged coefficient-one plane p(x)=exp(i*k*d.x). Choose an orthonormal frame e1,e2,e3 with e3=d and e1 perpendicular to d. Let R be reflection negating the e1 coordinate. For any finite a>0, real tau in[1/40,1/20], and real eta in C-infinity(S^2) with support in {|omega1|>=1/4} and ||eta||_infinity<=1/10, define

    F_plus/minus(omega)=1 +/- omega1+omega1^2/2
        -(2/5)*omega1^2*(1-omega1^2)+tau*omega1^2*omega2*omega3,
    rho_plus=a*(F_plus+eta),
    rho_minus=a*(F_minus+eta composed with R),
    D_plus/minus={r*omega:omega in S^2, 0<=r<rho_plus/minus(omega)}.

The radial notation includes the origin. Let U_j=p+s_j be the actual Helmholtz solution on the whole own exterior G_j=R^3 minus closure(D_j), zero on every actual material wall, with s_j alone outgoing and s_j(r theta)=exp(ikr)f_j(theta)/(4pi r)+O(r^-2).

Then f_plus is not equal to f_minus. This holds at every scale k*a>0, for every allowed smooth control eta, with no derivative-size restriction on eta, no simple-eigenvalue or nonresonance assumption, and no angular truncation.

Both materials are finite, smooth and one-sided, path connected and simply connected, with connected full boundaries and own exteriors: they satisfy SC and CB. They are nonnested and have no common relatively open wall. Their boundaries intersect exactly on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2. The materials themselves overlap and both contain the open ball B_(47a/160)(0). Their entire common fluid is connected. The points a*e1 and -a*e1 are opposite non-diagonal witnesses. When eta=0, each body has no continuous rotation axis.

Equivalently, on the whole fluid sphere Sigma={|x|=3a}, let C_j be the complete interior Helmholtz Cauchy relation of H^1 fields in B_(3a) minus closure(D_j), with zero trace on every material wall. The relation includes all zero-outer-trace Dirichlet modes. Let Lambda_out be the complete outgoing exterior-sphere DtN and b_p=(partial_r-Lambda_out)p. There is no common trace g with realizing fields such that (g,Lambda_out*g+b_p) belongs to both C_plus and C_minus. The full affine same-data matching set is empty, including at every interior resonance.

This is a scoped family obstruction. It does not prove general CB/SC uniqueness and does not construct an equal-data pair. Historical E, common-wall propagation, and constant-rational-angle conclusions are not resubmitted as new claims.
