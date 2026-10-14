'use strict';
// One-time materialization. Refuses to overwrite any frozen packet or ready marker.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const dir=__dirname,read=n=>fs.readFileSync(path.join(dir,n),'utf8');
const statement=`# C136 packet001: complete confocal-shell source separation

AUTHOR CANDIDATE FOR INDEPENDENT REVIEW. No verification result is a premise.

Fix k>0, a real unit direction d, and exactly p(x)=exp(ik d·x) with coefficient one. Choose any center c, orthonormal frame, real a_1,a_2,a_3, and s_-<s_+ with s_-+a_i>0 for i=1,2,3. In these coordinates write y=x-c and retain d's components in the same frame. Set

    rho_s(y)=sum_i y_i²/(s+a_i)-1,
    D_s={rho_s<0}, Gamma_s=boundary D_s,
    Omega=D_(s_+) minus closure(D_(s_-)), L=Delta+k²,
    E={e in H1_0(Omega;C):Le=0 weakly}.

E is the entire complex Dirichlet eigenspace, including every multiplicity. Normals nu_s point outward from the material D_s. For the same e put q_e=partial_nu_- e and r_e=partial_nu_+ e. Define the full single layers by Phi_k(x)=exp(ik|x|)/(4pi|x|), LPhi_k=-delta, and let g_e=(S_+r_e)|D_+.

Let K=sum_(i<j)(y_i partial_j-y_j partial_i)²+sum_i a_i partial_i². Then K preserves all of E. Let m=dim_C E, P(z)=det(zI-K|E), with P=1 if m=0. For ANY real unit v perpendicular to d set

    Q=partial_v^(2m) P(K), gamma_m=(2m)!(-k²)^m.

The following assertions hold.

(A) For every e in the whole E, the actual correlated sources obey

    q_(Ke)=D_- q_e, r_(Ke)=D_+ r_e, K g_e=g_(Ke) on all D_+.

Here on Gamma_s, lambda_s=|y|²-s, B_s=sI+diag(a_i)-y tensor y, y_T=y-(y·nu_s)nu_s, and the explicit whole-wall operator is

    D_s t=div_Gamma(B_s grad_Gamma t)
            -div_Gamma(y_T t)-k² lambda_s t.

It satisfies the distributional identity

    K(t delta_Gamma_s)=(D_s t)delta_Gamma_s
                         +L(lambda_s t delta_Gamma_s)

for every smooth complex whole-wall density t. The displayed contact term is part of the assertion.

(B) On all D_+, Qg_e=0 for every e in E, whereas Qp=gamma_m p and gamma_m is nonzero. Thus no e in E has S_+r_e=p on D_+. More explicitly, for every ball B compactly contained in D_- and every x0 in B, the order-at-most-4m operator Q gives a finite row c_beta such that

    sum_beta c_beta partial^beta g_e(x0)=0 for all e,
    sum_beta c_beta (ikd)^beta=gamma_m !=0.

If chi is any nonzero nonnegative smooth function compactly supported in B, then phi=Q^dagger(p chi) is compactly supported in B and

    integral_B g_e conjugate(phi)=0,
    integral_B p conjugate(phi)=gamma_m integral_B chi !=0.

In particular the exact distance eta_B=inf_(e in E)||g_e-p||_L2(B) is at least |gamma_m| integral_B chi/||phi||_L2(B)>0. No uniform bound over geometries is asserted.

(C) Let C_ext be empty or any bounded smooth common obstacle whose closure is disjoint from closure(D_+). Assume the own exteriors of D_- union C_ext and D_+ union C_ext are connected. Their actual sound-soft solutions for this same p have different complete complex far fields. More strongly the actual total field for D_- union C_ext cannot vanish on the whole Gamma_+.

This is a confocal subclass theorem, including three unequal axes and arbitrary d, not general N or CB. K and ellipsoid boundary preservation are C012 reuse; aligned prolate coverage is C048/C106 reuse. The source intertwining, explicit nonzero witness and arbitrary-direction triaxial conclusion are the candidate increment relative to those exact supplied statements. No worldwide or full-archive novelty claim is made.
`;
const foundations=`# Proof of C136 packet001

AUTHOR CANDIDATE; no independent verdict is assumed.

## F. Analytic foundation and exact physical conventions

All coordinates are orthonormal, so an arbitrary translated/rotated configuration reduces to the notation y=x-c; p remains exp(ik d·x), with its actual constant phase exp(ik d·c). No incident amplitude is changed. The two ellipsoidal solids are smooth, strictly nested, with connected exteriors. The shell is a bounded smooth domain with both complete boundary components.

Smooth Dirichlet regularity gives e in C-infinity(closure Omega) for every weak e in E: the local elliptic boundary estimate gains two Sobolev derivatives from a right side in H^j and an H1 bound; iteration on finitely many flattened boundary charts and interior charts yields all orders. This estimate does not invert L and requires no exclusion of Dirichlet eigenvalues. Weak testing gives ||grad e||²=k²||e||². If E had an infinite L2-orthonormal sequence, this identity would bound it in H1_0; zero extension into a containing cube and the Fourier high-frequency tail bound give compactness in L2, a contradiction. Hence m is finite, with every resonance and multiplicity retained.

For the chosen Phi, L S_s t=-t delta_Gamma_s. A smooth density has a continuous layer trace and exterior-minus-interior material-normal derivative -t. These follow from Green's identity and the local Laplace singularity 1/(4pi|x-y|); the remaining Helmholtz kernel has lower singular order. The jump for a continuous piecewise smooth u is (partial_nu u_ext-partial_nu u_int)delta_Gamma in Lu. For div(C grad) it is the C-conormal jump. These distributional rules can also be read directly by integrating twice on each side. No inverse single layer or nonresonance premise is used.

The zero extension e^0 satisfies L e^0=q_e delta_Gamma_- -r_e delta_Gamma_+. Its compact support and the fundamental solution give the complete shell Green identity

    e=S_+r_e-S_-q_e in Omega,
    0=S_+r_e-S_-q_e off closure Omega.

The signs use the shell outward normal -nu_- on the inner wall. Equivalently, subtract the right side from e^0 distributionally; the difference is an entire homogeneous outgoing solution and thus zero.

Here are the continuation/uniqueness facts in the exact scopes needed. A homogeneous Helmholtz solution is real analytic, since exp(kt)u(x) is harmonic in four variables; harmonic interior derivative estimates imply analyticity. Vanishing on a nonempty open set propagates through a connected domain. A globally regular homogeneous outgoing solution has zero imaginary Green flux on every sphere. Its outgoing expansion yields flux k times the squared L2 norm of its far field. Zero far field implies zero exterior field: the complete spherical harmonic expansion has radial outgoing Hankel coefficients, each with nonzero leading exp(ikr)/r coefficient. Thus all coefficients vanish, and continuation finishes. This also proves the usual exterior Rellich implication without imposing an artificial finite angular cutoff. For a globally homogeneous distribution obtained below, local elliptic regularity first makes it smooth, so the same argument applies.

The actual sound-soft fields in (C) are the ordinary outgoing solutions on their own smooth connected exteriors. Their standard existence can be obtained by a containing-sphere full outgoing DtN and a Fredholm variational problem. Uniqueness follows by the imaginary Green flux and the preceding Rellich argument, with zero whole-wall boundary terms. This is at fixed geometry and fixed k, not a uniform estimate. Equal complete far fields give equality in their connected common exterior. The proof below only continues actual fields where they already solve L=0.

Finite words in rotations and constant derivatives preserve the entire outgoing expansion, proved explicitly in Section 7A below. Cayley–Hamilton is used for the actual finite matrix on the whole E. No separated eigenfunction completeness, spectral simplicity, exterior extension through material, Pharos result, or singular-incidence countertest is a premise.

`;
const manuscript=read('PROOF.md');
const start=manuscript.indexOf('## 3. A different');
const end=manuscript.indexOf('## 8. Coverage');
if(start<0||end<=start)throw Error('Missing exact proof section boundaries');
const proof=foundations+manuscript.slice(start,end)+`\n# Main scoped theorem\n\n## statement\n\n`+statement+`\n## proof\n\nPart (A) is Sections 3–4; part (B) is Sections 5–7; part (C) is Section 7A. Foundation F supplies the precise smoothness, finite dimension, jumps and outgoing uniqueness scopes. There is no missing assertion within these stated confocal hypotheses. The first unproved extension to general N is the boundary defect (8.1) in the working PROOF.md; it is not set to zero here.\n`;
const deps='# Frozen packet001 dependencies and predecessor boundary\n\n'+read('DEPENDENCIES.md')+'\nThe selected frozen proof includes all load-bearing algebra and the physical/all-mode alternative. Exact symbolic checks are diagnostics, not mathematical premises. No native acceptance is assumed.\n';
const entries=[['STATEMENT_PACKET_001.md',statement],['PROOF_PACKET_001.md',proof],['DEPENDENCIES_PACKET_001.md',deps]];
for(const [name]of entries)if(fs.existsSync(path.join(dir,name)))throw Error('Refusing overwrite: '+name);
if(fs.existsSync(path.join(dir,'REVIEW_READY.json')))throw Error('Refusing existing ready marker');
for(const [name,content]of entries)fs.writeFileSync(path.join(dir,name),content,{encoding:'utf8',flag:'wx'});
const files=entries.map(([name])=>{const b=fs.readFileSync(path.join(dir,name));return {path:'results/c136/'+name,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};});
const ready={problem_id:'c136',packet_id:'001',created_utc:new Date().toISOString(),status:'READY_FOR_OUTER_NATIVE_REVIEW',author_verdict:null,requested_model:'gpt-6-astra',requested_reasoning:'ultra',requested_tier:'priority',backend_identity:'UNKNOWN',scope:'Complete confocal-shell source intertwining and explicit plane separation; arbitrary direction, triaxial axes, all resonances; general N/CB OPEN',submission_owner:'outer_coordinator_only',max_in_flight:1,files};
fs.writeFileSync(path.join(dir,'REVIEW_READY.json'),JSON.stringify(ready,null,2)+'\n',{encoding:'utf8',flag:'wx'});
process.stdout.write(JSON.stringify(ready,null,2)+'\n');
