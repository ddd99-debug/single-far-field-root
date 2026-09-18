# Downstream tests after req1: AUTHOR_ONLY, outside its verdict

These arguments were developed after the exact A-E request was frozen for actual independent review. They are not added silently to that request and are not independently accepted. The original problem remains open. They test two attempted repairs of the same global incidence-extraction route, rather than infer impossibility of a coupled construction.

## 1. General entire scalar reparametrization does not evade the far field

Hypotheses: q=c p_d+H_g, c nonzero, g smooth, U=q+s an actual field outside a bounded obstacle, with s outgoing. Let F be one fixed entire function of ONE complex variable. Test whether V(x)=F(U(x)) can be a homogeneous same-unit-plane outgoing field in a remote exterior, while preserving zeros by F(0)=0.

The full proof of the required decay H_g=O(1/|x|), supplied in req1 section 7, implies U(x)=c p_d(x)+O(1/|x|). Choose a unit vector e perpendicular to d. For every real z take x_R=R e+(z/k)d. Then p_d(x_R)=exp(iz), U(x_R)->c exp(iz). If V=p_d+w with w outgoing homogeneous, w(x_R)->0 and continuity gives F(c exp(iz))=exp(iz) for ALL real z. The entire function F(w)-w/c has zero on that entire circle, hence vanishes identically by the complex identity theorem. Therefore F(w)=w/c everywhere. Now V-p_d=s/c+H_g/c. If V is homogeneous and outgoing, subtraction of s/c makes the entire H_g outgoing outside a ball. The full entire-outgoing uniqueness proof in req1 section 1 gives H_g=0; angular-measure injectivity gives g=0.

This is a direct global test of arbitrary entire scalar functions, not a finite Taylor truncation. It does not cover x-dependent transformations, meromorphic maps with uncontrolled poles, nonlocal operators, or new actual field/geometry corrections. A bounded old zero wall is preserved by many scalar maps locally, but its retention alone does not satisfy the incoming/outgoing condition. This extra argument has NOT been submitted or accepted.

## 2. The actual source correction left by pointwise normalization

Let m=p_d/q in a region where q is nonzero, and V=mU. Req1 section 7 derives the exact volume residual R=(Delta+k^2)V=2 grad m.(grad s-s grad q/q). An admissible new field of incidence p_d would require V+e with an actual correction e satisfying (Delta+k^2)e=-R wherever this decomposition is valid. On each old zero wall where m is regular, preserving that wall requires the WHOLE trace e=0, not a moment condition. Near any zero of q the quotient may not define a smooth field at all; this remains a separate condition. Radiation of e must also be checked, not inferred from the small asymptotic size of R.

If corrections are instead defined through actual scattering separately on two old obstacles, linearity makes the missing condition transparent. Write q=c p_d+H_g, let s_{j,p} denote the actual scattered field for p_d and s_{j,g} that for H_g on obstacle D_j. Then

s_j=c s_{j,p}+s_{j,g},    f_j=c f_{j,p}+f_{j,g}.

If the old q-fields shared f_1=f_2, then

c(f_{1,p}-f_{2,p})=-(f_{1,g}-f_{2,g}).

Thus removing the smooth incoming term by separate correctors preserves equal data precisely when the smooth term itself has equal data for those same walls. This is an equivalent additional physical condition, not a construction, positivity estimate or consequence of the original q equality. It supplies no way to select independently the closed and radiative parts.

Even requiring the plane far field to be the scaled old one is insufficient to derive g=0 without additional hypotheses: it would require H_g to have zero trace on the old walls, and nonzero entire waves CAN vanish on a closed wall. For a concrete exact check, at k=1 the entire j0(r)=sin(r)/r vanishes on the whole sphere r=pi. For the actual unit-plane scattering field U_p on the ball B_pi, U_p+epsilon j0 is the actual solution with incidence p+epsilon j0 and the SAME scattered part, because j0 has zero whole boundary trace and is entire. Subtracting epsilon j0 exactly returns the original one-wall plane solution. This is not a pair, nor a counterexample to req1(E): the subtraction is an independent additive entire field, not multiplication by p/q. Existence of the ordinary ball scattering solution is the standard physical scattering problem; no new numerical or explicit far-field formula is claimed here.

For the explicit auxiliary TWO-wall test in req1(D), the full supplied shell classification decides the correction question exactly and negatively. For general known auxiliary two-wall families it does not: their entire ambiguity spaces and a possible additional common H_g would have to be established, not assumed from this one-field orbit. This is the first unsupported transfer in the proposed repair.

## Boundary of this mechanism

Time reversal, differential extraction, translated averages, pointwise p/q normalization and the additional entire scalar reparametrization have now been tested as concrete global operations, with the missing PDE or whole-wall condition visible. None supplies a new admissible pure-plane pair. Their failure does not constrain an actual coupled change of fields and both walls that changes the common far field. It also does not exclude exceptional original pairs or resolve the transverse/nested alternatives for general competitors.

One first open original physical arrow for this route: construct an exact common outgoing correction and admissible whole walls for the coefficient-one plane, with the full smooth-incidence and volume/trace defects removed together. No sequence or path is inferred from an isolated pair; the earlier conditional continuation route remains a distinct possibility, not a premise here.
