# Downstream test after the capacity candidate — AUTHOR_ONLY

This file is outside req1. It does not inherit any verdict. It tests the actual implication needed if the capacity result were to supply phase028's missing retained geometry. No original pair or continuation component is assumed.

## 1. What is genuinely controlled

For the candidate actual pair, the compact restriction is w=1_M u, not a freely prescribed load. Its transformed field satisfies grad(p^-1 w)=1_M grad(p^-1(u-p)). This keeps the coefficient-one plane and the original normalization; it is why small H1 distance to the free field contradicts the entire second zero wall. The signed surface sources do not disappear. For a positive-capacity reference, the capacity cutoff argument does not give a small right side in (3). Formula(7) is then compatible with the actual field. No sign contradiction, actual residual nonmembership or physical nonexistence follows.

## 2. Exact test of the proposed geometry consequence

Fix a>0 and let E_h={ (x,y,z): (x^2+y^2)/a^2+z^2/h^2<1 }, 0<h<=a. These are actual admissible smooth one-sided solids with connected exteriors, but no equal-far-field pairing is claimed. Their closures contain the flat disk K_a={z=0,x^2+y^2<=a^2}. This disk has a positive capacity lower bound that can be proved without a screen-scattering theorem.

For real smooth compact f>=1 near K_a, the fundamental theorem of calculus and Cauchy--Schwarz give
 |f(x',0)|^2 <= (1/a) integral_(-a,a)|f(x',z)|^2 dz
                    +2a integral_(-a,a)|partial_z f(x',z)|^2 dz.
Integrate over |x'|<a. The cylinder lies in B_(sqrt(2)a), so Hardy's inequality as proved in P bounds its L2 norm squared by8a^2 integral_R3|grad f|^2. Hence
 pi a^2 <=10a integral_R3|grad f|^2,
 cap(K_a)>=pi a/10,
 cap(closure(E_h))>=pi a/10.
Their volume4pi a^2 h/3 tends0. Thus capacity-null degeneration is a strictly more specific mechanism than arbitrary small-volume flattening; a volume-to-capacity inference is false.

The meridian ellipse has the holomorphic map
 Psi_h(w)=((a+h)/2)w+((a-h)/2)w^-1,
 Psi_h(exp(i theta))=a cos(theta)+i h sin(theta).
Its derivative vanishes at w=+-sqrt((a-h)/(a+h)), which approaches the unit circle from inside as h->0. Therefore no one fixed annular neighborhood of that circle makes every Psi_h univalent. The chord quotient between w=i and w=-i is h, so no positive inner-circle chord bound is retained. On every fixed annulus bounded away from0 its first and second derivatives have uniform upper bounds, but univalence and the lower chord fail. All formulas are exact; no floating probe is needed.

This refutes ONLY the inference from a positive capacity lower bound and finite upper meridian derivatives to the retained collar/chord geometry. It is NOT an actual two-wall example, not a physical nonexistence proof, and not a substitute for evaluating the actual second-wall residual of a putative degenerating pair. It is a short downstream test of the new bound's use, not a renewed screen-size project.

## 3. First unsupported physical continuation

One would need an estimate using the ACTUAL second whole zero wall that excludes or resolves positive-capacity degeneration, rather than inferring such an estimate from capacity alone. Neither the cutoff energy identity nor the H1 gap supplies it. The actual signed boundary sources can survive at positive-capacity sets, so the free-space recovery V_Dn->H1 used in section2 is no longer established. Replacing the limit by the free plane would be the first unsupported line. This phase has not constructed a reached coefficient-free endpoint sequence and has not ruled out a fixed positive-capacity distinct original pair.

## 4. Concrete next test

Investigate the ACTUAL two-wall limiting variational space and its surviving normal sources when the inner capacity stays positive: can the complete second-wall trace force the limit restriction to extend across that source, or can an admissible second wall be realized? The present proof works only when capacity tends0. A general compactness statement, an auxiliary source, or the one-wall ellipsoid family does not settle that test. No theorem is asserted for the positive-capacity case.
