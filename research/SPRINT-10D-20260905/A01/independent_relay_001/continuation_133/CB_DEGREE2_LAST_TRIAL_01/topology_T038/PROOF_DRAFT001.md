# Complete assembly for the fixed-family degree-two separation

This proof uses the exact modules listed below as parts of ONE chain. Author labels record provenance and are never premises. Every module is provided in full; mathematical checks cannot be replaced by a previous review or by a hash.

## 1. Input and physical closure

FAMILY_FREEZE and OLD_THRESHOLD_BINDING_PROOF define one finite integer n using ONLY old degree-zero/one thresholds before degree-two discovery. The old modules P2/P3/P4 and old PROOF are included in full. Apply the single-determinant mass clarification to old PROOF section5: mass is det(DPsi), stiffness det(DPsi) DPsi^-1 DPsi^-T. No other old bytes are edited.

For each fixed z, the actual whole-exterior response exists uniquely for the smooth bounded graph. The mathematical comparison U0+W1+...+W4 is independently defined by full outgoing spherical series, whose bilateral collar is proved in old P2 sections5–6. Its singularities lie inside the material. The actual correction e on the CURRENT exterior cancels its whole boundary defect. Hence this comparison plus e equals the physical original-plane field, by the complete outgoing uniqueness argument. This does not extend an unknown physical field through a solid.

The full source at the reference sphere is

    Q_s=(2s+1)(-1)^s exp(-ia)/(a scriptH_s(a)),
    scriptH_s(a)=sum_(r=0)^s (s+r)!/[r!(s-r)!] (i/(2a))^r.

All s are retained. Positive squared-Hankel coefficients imply |scriptH_s|>=1. Fixed-output Gaunt reverse paths are finite functionals of this infinite source, not a finite PDE solve. Every actual material and the incident plane are rotationally invariant about d, so uniqueness gives full axial symmetry, and therefore m!=0 coefficients vanish in the full output space.

The complete old quantitative argument, with thresholds instantiated by OLD_THRESHOLD_BINDING_PROOF, proves Z1 nonempty and every geometry assertion of conclusion1. The current theorem does not depend on any inference from the number of controls.

## 2. Exact correlated output

Set K=H2+5H1+10H0 and G=(H0,a(H1+3H0)), with output norm |u|+|v| on C² and input REAL l1. On EVERY Z1 point K=H2 exactly.

Let t_j=1/scriptH_j, epsilon_j=(-1)^(j+1), and E_l be the positive Gaunt average in P_jP_l. The exact complete-source first derivative is

    DK(0)[epsilon_j P_j]=5[t2 E2(t_s)-3t1 E1(t_s)+2t_j].

The exact sphere anchor at integer-pi radii is

    H0(0)=0,
    H1(0)=3pi/[(a+i)(b+i)],
    H2(0)=-15pi(ab+3)/[(a²+3ia-3)(b²+3ib-3)].

For example the last expression follows from A2(x)=-15x/(x²+3ix-3) at x in pi Z, obtained from the complete sphere response and the elementary j2,h2 formulas. Neither the input plane nor its degree-two component is adjusted.

## 3. Uniform finite linear expansion and all-root elimination

Module A003_RIGOROUS_LINEAR_ALL_ROOT derives an EXACT rational expression for the two Gaunt averages from the neighboring Hankel recurrences. It then controls the logarithmic derivative by differentiating the actual finite-polynomial defect, not an unexplained asymptotic O-term. A Cauchy estimate is used only for a displayed rational function on a proved pole-free complex disk.

For lambda=j(j+1)/(2a)<=36 it proves

    |DK[epsilon_j P_j] - Phi(lambda)/a²|<=R/a³,
    Phi(lambda)=exp(-i lambda)(-60+60i lambda+(15/2)lambda²),
    R=110000*C36,  C36=(157985/4)exp(36),
    |DK[epsilon_j P_j]|<=12000/a².

All new thresholds hold at the immutable a, without increasing it. The limiting real row at the four prescribed target lambdas equals ell composed with Jinf, where

    ell(u,v)=60 Re u+15pi Im u+(5pi/2)Re v-20 Im v,
    ||ell||<77.

The finite-row defect E=a² Re DK-ell composed with J_a has norm<1 by the explicit rounded-degree and old finite-matrix estimates. For EVERY z in Z1, the old complete remainder R_G satisfies

    J_a z=-G(0)-R_G(z), |R_G(z)|<=M/a², |z|1<=4/a.

Consequently

    a³ Re[K(0)+DK z]
      =a³ Re K(0)-ell(aG(0))-ell(aR_G(z))+a E z.

The exact source algebra gives

    |a³ Re K(0)-ell(aG(0))+(15/2)pi²|<1.

The two remaining terms have magnitude<4 each, since a>8pi M and ||E||<1. Therefore, using pi>3,

    Re[K(0)+DK z]<-58/a³                       (1)

for ALL Z1. This uses value remainders only, not a derivative estimate away from the sphere or uniqueness of the low-order root. A003 prints the source numerator, denominator and constants in full.

## 4. Complete quadratic term

The exact second Taylor trace is W2(a)=i f²Q+f S_a(fQ), where S_a=scriptH'/scriptH is the full outgoing DtN remainder after i-1/a. Module B002_COMPLETE_QUADRATIC_K proves

    |K[W2]|<=C_Q Z²/a²,
    C_Q=4816210+(2222279895/2)exp(36)
                    +(374388903375/4)exp(72).

The proof retains BOTH terms. The first uses a controlled a^-2 derivative cancellation. The second transposes the full source pairing onto the low output polynomial T=5[t2P2+3t1P1+2]. Its leading polynomial is (15/2)(1+mu)². An exact product calculation and the source-specific single (1+mu) gain pay the angular multiplier; the actual imaginary outgoing remainder is separately bounded by17532exp(36)/a². No real-part-only DtN or arbitrary incident density replaces Q.

All reverse-band, reciprocal, derivative and pole constants are explicit. In particular the exact constant comparison is C_Q<C_B/100, with the old C_B=9+219exp(36)+216exp(72)+3888exp(108). Since a>128pi C_B and Z<=4/a,

    a³ |K[W2]|<1/(800pi).                       (2)

This comparison is at the already chosen finite a, not a new asymptotic threshold.

## 5. Complete cubic, quartic and current-exterior correction

Module C002_COMPLETE_CUBIC_QUARTIC_GAIN derives the noncommuting exact cubic trace

    W3(a)=(2/3)f³Q-i[f²S_a(fQ)+f S_a(f²Q)]
       -f S_a(f S_a(fQ))
       +f²(-Delta_S)(fQ)/(2a²)-f³(-Delta_S)Q/(6a²).

It includes the source angular derivative, both noncommuting S terms and all curvature cancellations. Positive Gaunt reverse paths bound only the fixed outputs of the COMPLETE fields. The resulting estimates are

    |K[W3]|<=40000exp(80) Z³/a,
    |K[W4]|<=30 R4 Z4, R4=8*48^4.

For the remaining actual outgoing correction e, old P2 gives the complete current-wall trace and normal bounds. Module C001_FIXED_OUTPUT_GREEN_GAIN projects the exact full Green formula onto l<=2 BEFORE applying norms. Its test is j_l(r)P_l(mu), whose full ambient gradient is bounded on the true current wall; no radial-normal substitution is made. Both boundary terms, true area, graph derivatives and poles remain. It proves

    |K[e]|<=3000 a C_* Z5.

The extra fixed-output factor1/a improves the former all-angle bound but does not change the PDE or delete its tail. With the immutable thresholds, the full sum obeys

    a³ |K[W3]+K[W4]+K[e]|
                <10^-8+51/(56pi)<1/3.             (3)

The modules print every constant and exact finite arithmetic comparison; no numerical scattering, scan or asymptotic endpoint is involved.

## 6. Strict separation and physical scope

The exact comparison decomposition of the actual response gives

    K(z)=K(0)+DK z+K[W2]+K[W3]+K[W4]+K[e].

Combine (1)–(3). Since1/(800pi)+1/3<1,

    Re K(z)<-57/a³<=-50/a³  for EVERY z in Z1.

At these points K=H2. Thus |H2|>=50/a³>0 and Z2 is empty. This proves the precise statement for this one frozen family.

The old positive gap>=pi/(2k), compact support, positive reach, all-order smoothness, ball-like topology, connected entire boundary and own exterior, and fixed exclusive ball centered at(a+pi/2)d/k of radius pi/(8k) remain unchanged. No unknown field is evaluated in an opponent's material. The physical fields have the SAME coefficient-one original p, and only their scattered parts are outgoing. No statement about general CB/SC uniqueness or higher-mode full matching follows.

## Reproduction and evidence boundary

All carrying mathematical modules and their complete old dependencies are inside this packet with SHA256 binding. Exact scripts check the printed finite polynomial/rational identities and integer comparisons; their actual returns are retained. Their outputs do not replace the analytic arguments. No prior acceptance, author agreement, service judgement, floating calculation or formal proof is a premise. This assembly is an author candidate until both genuinely new nonauthors finish whole-chain reconstruction.
