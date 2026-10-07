import fs from 'node:fs';
import path from 'node:path';
const base=path.resolve('results/c018_topology/T008');
const old=fs.readFileSync(path.join(base,'submission01/PROOF.md'),'utf8');
let text=old.slice(0,old.indexOf('## Lemma 5:'));
text=text.replace('u in [2/25,9/100], v in [1/20,3/20], chi in R/(2pi Z), z in R,','Fix arbitrary finite constants 0<v_min<=v_max. The parameters are\n u in [2/25,9/100], v in [v_min,v_max], chi in R/(2pi Z), z in R,');
text=text.replace('The original fixed v=1/10 is included. Using\nthe displayed compact v interval in this proof does not assert an extension\nof any old fixed-v real inverse or local solution section.','Any prescribed compact positive-v interval is allowed, with the final graph\nneighborhood depending on its bounds. Taking an interval containing 1/10\nincludes the original source family. This does not extend an old fixed-v\nreal-wall inverse or local solution section.');
text=text.replace('Only the inner forward inverse was used; no shell spectral inverse was taken.','In particular this argument applies to a sequence of incidents converging\nin C1 on fixed neighborhoods of the source and observation surfaces, without\nany bound on their norms at infinity or on the normalization factors used\nto obtain that local convergence. The pulled right sides converge in L2,\nthe density inverses are uniformly bounded, and the direct incident values\nand separated potentials converge on the observation sets. Only the inner\nforward inverse was used; no shell spectral inverse was taken.');
let center=fs.readFileSync(path.join(base,'lead/SOURCE_CENTER_ESCAPE_RECONSTRUCTION_004.md'),'utf8');
center=center.slice(center.indexOf('## Exact source asymptotic'),center.indexOf('## Return to the real physical parity obstruction'));
center=center.replace('## Exact source asymptotic, including the negative-center sign','## Lemma 5: source-center escape is excluded along zero pairs approaching the seed');
center=center.replace('## Normalized full forward-response contradiction for |z| tending to infinity','### Normalized full forward-response contradiction for unbounded centers');
center=center.replace('## Exact bounded-center limit from a finite measure, not a plane L2 density','## Lemma 6: bounded-center limits are exactly auxiliary zero-center seeds');
center=center.replace(' zeta_*=-i H0(a)/H3(a)=-i a^3/(C+iD),\n Im zeta_*=-a^3 C/(C^2+D^2)<0.',' zeta_bad=-i H0(a)/H3(a)=-i a^3/(C+iD),\n Im zeta_bad=-a^3 C/(C^2+D^2)<0.');
center=center.replace('Here zeta_* in this paragraph denotes u_*+i v_*, not the exceptional complex\nroot in the first section. In a final freeze use different symbols to avoid\nthis clash. For clarity that exceptional root is zeta_bad.','Here zeta_*=u_*+i v_* is the limiting source parameter. The exceptional\nroot in Lemma 5 was denoted zeta_bad and has negative imaginary part.');
center=center.replace('polynomial,+and hence','polynomial,\nand hence');
text+=center;
const theorem=`## Theorem: complete nearby mirror-wall exclusion for all real source centers

For every prescribed finite interval 0<v_min<=v_max there exists delta>0,
depending on the seed and this interval, such that the following holds.
For all u in [2/25,9/100], v in [v_min,v_max], chi modulo 2pi, ALL real z,
and 0<t<=1, let g and its actual total field U be as defined above. If
rho_A,rho_B are real smooth axisymmetric even functions with

                 ||rho_A||C2+||rho_B||C2<delta,

then U is NOT identically zero on the complete boundary of B. Both additional
controls are identically zero; there is no other incident load. All angular
degrees in the wall class and in the translated incident/scattered fields
are retained. No upper bound on |z| and no uniform higher-derivative wall
bound is imposed. A numerical value of delta is not asserted.

The graphs define distinct strictly nested smooth ball-like materials, each
with connected and simply connected material and exterior, with spherical
connected boundary. Their true inner material barycenter is zero. Thus they
belong to the selected nested SC class and also to CB; those full original
quantified classes have not been reduced to the present symmetry subclass.

In the original fixed coordinates the materials are OA/k,OB/k and the source
is g(k O^T x), with plane component t exp(ik d.x). For t<1 the source is
auxiliary; at t=1 it is precisely the original coefficient-one plane. This
is an exclusion for a near-seed mirror-preserving route, not general CB/SC
uniqueness, a general axisymmetric exclusion, an off-chart state construction,
or an unrestricted continuation/geometry-cost estimate.

Proof. Choose a graph neighborhood satisfying Lemmas 2 and 3 and the stated
positive-radius and separation margins. If no delta existed, there would be
complete positive-t zero pairs with graph norms tending to zero. Lemma 5
rules out every unbounded subsequence of their real source centers. Extract
a subsequence of the bounded centers and all compact source parameters.
Lemma 6 forces its limiting t_*=z_*=0. On compact subsets of the round shell,
Lemma 3 and the exact seed identity

 phi_l=-i H_l(a)j_l+i j_l(a)H_l

give the actual limiting total field

 U0=exp(i chi_*)[phi0+(u_*+i v_*)phi3 P3].

The displayed identity follows directly by expanding H_l=j_l+i y_l. Its
second term is the complete outgoing remainder for each incident seed mode;
both seed walls are zero by Lemma 1. At every member of the sequence, Lemma 4
applies before any limit, because t_n>0 and z_n is a finite real number.
The even part is real and odd part purely imaginary on the actual shell.
On a fixed spherical subannulus inside the seed shell these properties pass
to the limiting field by forward convergence. The two real seed functions
are nonzero, so

 sin chi_*=0,  u_* cos chi_*-v_* sin chi_*=0.

This is impossible for u_*>=2/25. It proves the asserted uniform neighborhood
exclusion without a small-t premise, a small-z premise, or division by t_n.

For completeness choose delta also smaller than a/4 and (b-a)/4 and small
enough for two disjoint smooth radial collar cutoffs. The radii are positive
and the radial gap is at least b-a-2delta. The map
Psi(r theta)=[r+eta_a(r)rho_A(theta)+eta_b(r)rho_B(theta)]theta,
with eta_a,eta_b supported away from zero and infinity and equal to one near
the respective seed spheres, has positive radial derivative and is the
identity near zero and far away for small delta. It is a global smooth
diffeomorphism of R3 mapping the two concentric balls and their full exteriors
to A,B and their exteriors. Each material is diffeomorphic to a ball and its
exterior to the exterior of a ball. These are connected and simply connected
(the latter exterior retracts onto S2); each boundary is S2. This proves the
stated topology, not just homology. Axial rotations fix the first two
barycenter coordinates and reflection fixes the third, so the true barycenter
is zero. The similarity x=Oy/k preserves these facts and converts Helmholtz,
the complete zero walls and the outgoing Sommerfeld condition to the original
fixed k,d. QED.
`;
text+='\n'+theorem+'\n'+old.slice(old.indexOf('## Reproduction appendix'));
fs.writeFileSync(path.join(base,'lead/MATURE_ALL_CENTER_PROOF_005.md'),text,{flag:'wx'});
const defs=text.slice(text.indexOf('## Definitions'),text.indexOf('## Lemma 1'));
fs.writeFileSync(path.join(base,'lead/MATURE_ALL_CENTER_STATEMENT_005.md'),'# All-real-center nearby mirror-wall exclusion\n\n'+defs+'\n'+theorem.slice(0,theorem.indexOf('\nProof.'))+'\n',{flag:'wx'});
console.log('Created complete author draft05 statement/proof; not independently reviewed or submitted.');
