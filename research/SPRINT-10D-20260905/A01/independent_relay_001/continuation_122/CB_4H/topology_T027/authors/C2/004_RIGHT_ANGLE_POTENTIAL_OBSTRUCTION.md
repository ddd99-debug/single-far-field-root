# A finite-order compatibility obstruction at the actual exposed seam

CLAIM_ID=C122-C2-CAP-SEAM-001, version 001. AUTHOR CANDIDATE; no independent review/service acceptance. Scope: SAME C1 cap family, primary L=10pi, and in fact every positive scale L for which this construction is used. No whole-CB uniqueness assertion.

## 1. Local lemma, exact statement

Let w be a real C-infinity function up to the corner of a planar quadrant, with finite nonzero vanishing order m at the corner. Let q be C-infinity there. Assume

    (partial_x^2+partial_y^2)w+q(x,y)w=0

in the quadrant and w=0 on both coordinate faces. Then q_xy(0,0)=0.

The function need not have a convergent Taylor series or satisfy the equation in the opposite quadrants. All equations below are finite jet identities at the true-side corner. The quadrant can have either sign on each coordinate.

## 2. Complete proof of the local lemma

Write the homogeneous Taylor pieces w=P_m+P_(m+1)+..., where m is the least nonzero order. Both face traces give P_j(x,0)=P_j(0,y)=0 for every j. Write q=q_0+q_1+q_2+..., with

    q_2=(q_xx/2)x^2+q_xy xy+(q_yy/2)y^2.

The degree m-2 equation is Delta P_m=0. A real homogeneous harmonic polynomial in two variables is r^m(A cos(m theta)+B sin(m theta)). Vanishing on y=0 forces A=0; vanishing on x=0 forces m to be even and B nonzero. In particular m>=2. Denote B by a.

The degree m-1 equation is Delta P_(m+1)=0. Since m+1 is odd, the two face zeros force P_(m+1)=0.

The degree m equation is Delta P_(m+2)=-q_0 P_m. Since Delta(r^2 P_m)=4(m+1)P_m, its complete homogeneous solution with both face zeros is

    P_(m+2)=-q_0 r^2 P_m/[4(m+1)]
             +b r^(m+2) sin((m+2)theta).

At degree m+2 the PDE gives, with n=m+4,

    Delta P_n=-q_0 P_(m+2)-q_2 P_m,

because P_(m+1)=0. Writing P_n=r^n f(theta), f(0)=f(pi/2)=0, the angular equation is f''+n^2 f equal to the displayed forcing at r=1. Integrating it against sin(n theta) on [0,pi/2] gives zero by integration by parts at BOTH endpoints. The q_0 P_(m+2) contribution is a linear combination of sin(m theta) and sin((m+2)theta), so its integral is zero. The x^2 P_m and y^2 P_m terms have only angular frequencies m,m-2,m+2 and have zero integral as well (the frequency-zero term when m=2 is identically zero).

Only the mixed potential coefficient remains. Its exact factor is

    I_m=int_0^(pi/2) sin((m+4)theta) cos(theta)sin(theta)sin(m theta) dtheta
       =1/4[-1/3+1/((m+1)(m+3))]
       =-m(m+4)/[12(m+1)(m+3)] != 0.

For reproduction: product-to-sum reduces this to (1/4) times the difference of the integrals of sin(2theta)cos(4theta) and sin(2theta)cos((2m+4)theta). For even m those integrals are -1/3 and -1/((m+1)(m+3)), respectively. Thus 0=-a q_xy I_m. Since a!=0, q_xy=0. This proves the lemma for EVERY possible finite leading order, not just the small diagnostic orders in 003.

## 3. Actual-source and wall provenance for the same cap

Fix the unchanged physical k>0, d, p(x)=exp(ik d.x), coefficient one. Let y=(k/L)x in the d-aligned coordinates of C1/006; the SAME cap walls and cutoffs are used. Put c=21/20 and X=y/c, so the actual equation becomes

    (Delta_X+kappa^2)u=0,   kappa=c L>0.

This is a coordinate change of actual total fields, not a change of incident wave. The transformed incident is exp(i kappa X_3); only the transformed scattered part is outgoing at the original infinity.

Each complete material is invariant under rotation about d, and the original p is invariant under those rotations. Rotate the actual solution. It has the same all-wall Dirichlet condition, same original incidence and outgoing scattered part, so exterior Dirichlet uniqueness gives the same field. Thus each actual field is axisymmetric. This does not truncate spherical harmonics: all physically present axisymmetric angular degrees remain.

Assume, solely for contradiction, the complete fixed-Sigma response difference R_L is zero. The outgoing all-mode Rellich argument in the read C033 proof and connected continuation imply equality U_+=U_- in O only. At the exposed equatorial circle the common field is smooth up to either own wall. Its common jets have both true zero traces.

More precisely, in the shear's plateau |mu|<w/2, the EXPOSED plus wall for mu>0 is exactly r_dimensionless=c(1+mu); the EXPOSED minus wall for mu<0 is exactly r_dimensionless=c(1-mu). The opposing buried faces include the nonzero flat eta terms and are NOT replaced by these analytic surfaces. The common exterior near the seam is exactly

    |X|>1+|mu|,  mu=X_3/|X|.

Both exposed faces are genuine zero walls of the actual common exterior field. The fields in H, the three hidden circles, overlap band and both opponent cells remain part of each actual scattering problem. None is deleted or assigned a load. The contradiction below is obtained before any continuation from O to H.

## 4. Exact Kelvin and parabolic-coordinate calculation

Invert locally away from the origin:

    Z=X/|X|^2,  R=|Z|,  v(Z)=R^-1 u(Z/R^2).

The three-dimensional Kelvin identity gives

    (Delta_Z+kappa^2 R^-4)v=0.

This is a local mathematical transformation of the true field in a neighborhood of the exposed seam, not a physical source placed at the inversion center. Define parabolic coordinates

    xi=R+Z_3,  eta=R-Z_3,  a=sqrt(xi),  b=sqrt(eta).

All are smooth with a,b>0 near the circle xi=eta=1. Inversion maps |X|=1+mu to xi=1, and |X|=1-mu to eta=1. The actual common exterior becomes a<1,b<1 locally. For axisymmetric v,

    Delta_Z v=4/(xi+eta)[partial_xi(xi v_xi)+partial_eta(eta v_eta)]
             =1/(a^2+b^2)[v_aa+a^-1 v_a+v_bb+b^-1 v_b].

Since R=(a^2+b^2)/2, multiply the equation by a^2+b^2 and set W=sqrt(ab)v. Direct differentiation gives

    W_aa+W_bb+Q(a,b)W=0,
    Q(a,b)=1/(4a^2)+1/(4b^2)+16 kappa^2/(a^2+b^2)^3.

At a=b=1,

    Q_ab=768 kappa^2 ab/(a^2+b^2)^5=24 kappa^2>0.

The two true exposed zero faces are now a=1 and b=1. Put x=a-1,y=b-1 and apply the local lemma to the real part of W.

## 5. Nontrivial finite-order jet from the original source

The read C033 finite-boundary-order lemma applies to Re U_+ at the exposed circle. Its hypotheses hold on the smooth one-sided own wall. Re U_+ is nonzero on every open part of its connected own exterior: otherwise continuation and the values Re U_+((2pi n/k)d)=1+O(1/n) contradict each other. The actual source and outgoing decay therefore supply nontriviality, not an arbitrary eigenfield choice.

The local coordinate changes and positive weights preserve finite vanishing order. Axisymmetry makes every azimuthal derivative zero; in the smooth (a,b,azimuth) coordinates near the circle, finite nonzero three-dimensional order is consequently finite nonzero two-dimensional order. Smooth true-side derivatives and both true zero faces meet every hypothesis of the lemma. It requires Q_ab(1,1)=0, contradicting 24 kappa^2>0.

## 6. Candidate conclusion and exact scope

For the SAME sheared cap pair at every L in [5pi,15pi], including L=10pi, the actual complete response R_L is nonzero. This is a finite-scale SC/CB SUBCLASS exclusion, not all-CB uniqueness or a counterexample. It neither assumes nor computes a resonance, a multiplicity, a small-size inequality, an inverse or a near root. No exterior-to-hidden equality is asserted from connectedness. On this excluded family that conditional implication is vacuous; its proposed propagation proof still fails at the buried strips.

The carrying new calculation is the mixed-potential compatibility condition at a genuine exposed seam, tied to the actual original-p axial symmetry and finite-order jet. Its applicability beyond this axisymmetric local geometry is NOT established. Without source-implied axisymmetry the omitted azimuthal part of the transformed PDE must be retained, and the present two-variable argument is unavailable.

First open arrow for terminal CB: this excluded cap subclass -> control or exclusion of arbitrary legal CB original-plane pairs. No such arrow is claimed. First review obligation for this candidate: independently reconstruct the all-m angular compatibility and the Kelvin/physical-domain map on these exact bytes.

## 7. Reproducibility and evidence

C1/006,007,009 supply the exact object and fixed original physical contract, FULL read. C1/005 and inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md were FULL read; only the latter's finite-order, smoothness, Rellich and continuation proofs are needed here. Exterior Dirichlet uniqueness is the ordinary homogeneous outgoing zero-wall energy/Rellich argument; no hidden eigenvalue assumption enters. The displayed coordinate and angular calculations are self-contained.

003_formal_jet_check.cjs and its raw log check the first resonance at m=4,8 and the even leading case m=2 using exact BigInt rational arithmetic with K symbolic. These checks motivated the argument; they are NOT its all-m proof. 002_formal_jet_check.py failed to execute (exit 1, no output) through the Windows app-alias python executable; it was not retried or installed. No floating calculation exists.

Known-denied MCP endpoints are untouched. No reviewers or service calls were opened by this leaf author. No claim of acceptance or world-first novelty is made.
