const fs=require('fs'),crypto=require('crypto');
const at=new Date().toISOString(),tag=at.replace(/[:.]/g,'-'),root='results/c150';
fs.mkdirSync(root+'/history',{recursive:true});
const old=root+'/SEED_ATLAS.md',bytes=fs.readFileSync(old),snapshot=root+'/history/SEED_ATLAS_before_review004_sync_'+tag+'.md';
fs.writeFileSync(snapshot,bytes,{flag:'wx'});
const text=`# Current actual source atlas after accepted review004

Updated ${at}. This is the live scope, superseding earlier source-stage checkpoints. Reviews001--004 have actual independent acceptance at their exact frozen scopes. All original hypotheses, whole M, original t, both phases and old chart scales remain unchanged.

## Accepted endpoint and whole-support coverage

For every S in the original M, accepted R supplies a physically labelled tau-root lift from the real Q wall to an endpoint with Re h>0 and actual Q-open zero labels before the endpoint. It makes no right-root uniqueness claim.

The accepted endpoint classification is exhaustive:

1. P_a!=0: review001 G supplies the actual full ambient seed, including chi=0.
2. P_a=0, chi!=0: review002 H supplies the seed for all finite a-contact orders 2,3,4, with no P_b assumption.
3. P_a=chi=0: smooth Q gives P_b!=0. Review004 S excludes axial aligned physical points. For nonaxial points, review003 X covers P_aa=0; for P_aa!=0, review004 S proves the universal corrected strict Schur inequality, so review003 F applies.

Thus M_paid=M is ACCEPTED by review004 M. No aligned endpoint class remains unpaid in the original support problem. The seed is a full ambient two-phase Helmholtz germ with an actual open T match and the original local Q-zero germ. Smoothness per finite derivative is never used as analyticity.

## Accepted actual domains and finite radii

The original physical tube is T={Re a>0,Re b_s>0,Re a Re b_s>(Im s_s)^2}. A0 requires the real center to be exterior and its entire closed real characteristic disk to avoid Dbar; every original A1, G and leaf chart keeps its exact domain and branch labels.

The complete original007 proof propagates each new seed along every required compact portion of its SAME positive-real-half-plane null leaf. Its bounded a-domain G, seed disc G0, r0, epsilon_leaf, R=2epsilon_leaf, actual finite M_r and M_R, and harmonic measure omega provide an explicit positive transverse radius rho_C>epsilon_leaf and finite compact bounds. These propagate full fields; they do not assert Q-zero at arbitrary other leaf points.

The entire unchanged set

K_M={S+h(nu+i t):S in M, h_lambda_wall(S)<=h<=h_0(S), h>=h_c}

has an ACCEPTED finite compatible ambient cover and positive collar. The wall roots vary continuously because f'(r+h)>0. Compactness follows from the whole compact M and the fixed wall interval/cut. Boundary-centered balls from different feet glue through a nonempty open intersection with the convex physical tube; smaller finite covers give positive margins and finite derivative bounds. No numerical uniform radius is invented.

Review004 D also ACCEPTS the entire hard right graph Z+i h t for Z in the original shell W, h>=h_c, including both walls, intervening shell and rim. A0 pays feet outside M; K_M pays feet in M. The full original soft-to-hard source interpolation is paid by these new charts, T and the unchanged K0 buffer, with actual open matches and a positive compact source collar.

These are source-field domains. Holomorphy of U there does not assign a Green root across q(Y,Z)=0 or turn a projected homotopy into a lifted carrying relation.

## Current carrying boundary and post-freeze author work

No new Xi connection or longer carrying interval is accepted. The original Xi, period -U as a nonzero ambient germ, both Green terms, all walls/sides/root histories, original coefficient-one planes and negative-b carrying pieces remain.

Post-freeze AUTHOR_RESEARCH includes the whole fixed-direction boundary family E_t={Re a>0,Re b_s=0,Im s_s=0}, the exact Xi index -1, the mandatory b_s=B_t face tests, and the common q-preserving flow. Their claims are separate from the frozen review004 verdict. The common flow pays its geometric root histories and shared-side maps; full source membership on the original interval is unproved.

The first unpaid main implication is actual matching source-field coverage of a complete retained-Xi deformation through [b,b+2R_g], including the required negative-b faces and every side. A sufficient collar bound is not a necessary condition for all other charts or mechanisms. Useful middle outside the complete old zero atlas, T_QN and general CB remain unresolved. Source results allow C0=0; inherited C149 short target transport still requires C0!=0.

## Evidence and historical provenance

The exact current acceptance is review_004/ACCEPTANCE.json, binding native run 20261019T115705Z_1180cb2a6454, returned correct at 2026-10-19T12:02:23.722504Z with no gaps/errors. The complete response was read and raw bytes checked. Earlier accepted R/G/H/F/X proofs and all used original antecedents are in the immutable packets.

The preceding atlas text is a CHRONOLOGICAL HISTORICAL CHECKPOINT ONLY, preserved at ${snapshot}. Its statements that whole M or aligned classes were unpaid describe earlier stages and are not current claims. No frozen packet was modified for this synchronization.
`;
fs.writeFileSync(old,text);
fs.appendFileSync('memory/c150/events.jsonl',JSON.stringify({utc:at,event:'LIVE_ATLAS_SYNCHRONIZED_TO_REVIEW004',snapshot,snapshot_sha256:crypto.createHash('sha256').update(bytes).digest('hex'),frozen_packets_modified:false,new_mathematical_claim:false})+'\n');
console.log(JSON.stringify({live:old,history:snapshot,bytes:Buffer.byteLength(text)}));
