$ErrorActionPreference='Stop'
$root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$old=Join-Path $root 'review_packet001';$new=Join-Path $root 'review_packet002'
if(Test-Path -LiteralPath $new){throw 'Packet002 already exists; refusing overwrite'}
[IO.Directory]::CreateDirectory($new)|Out-Null
$changes=@()
function ReplaceOne([string]$file,[string]$from,[string]$to){
 $path=Join-Path $new $file;$s=[IO.File]::ReadAllText($path)
 if(([regex]::Matches($s,[regex]::Escape($from))).Count -ne 1){throw "Nonunique replacement in $file"}
 [IO.File]::WriteAllText($path,$s.Replace($from,$to),[Text.UTF8Encoding]::new($false))
 $script:changes+=@{file=$file;old_literal=$from;new_literal=$to}
}
foreach($f in @('STATEMENT.md','PROOF.md','DEPENDENCIES.md')){[IO.File]::Copy((Join-Path $old $f),(Join-Path $new $f),$false)}
ReplaceOne 'STATEMENT.md' 'Let A be a smooth bounded axial material with connected whole exterior. Let B be a smooth enclosing material whose whole boundary lies in A''s fluid, at positive separation.' 'Let 0<Q<1. Let A and B be smooth bounded axial materials, each with connected whole exterior, with closure(A) contained in B and positive boundary separation. Thus the whole exterior of B is contained in the exterior of A. Their complete boundaries are X_Q and X_1.'
ReplaceOne 'STATEMENT.md' 'Assume these are embedded regular full surfaces, M,J have the stated nonzero analytic branches on the required ellipses, M,J are positive on real angles, and both polar continuations are regular.' 'Assume ALL real levels Q<=r<=1 form a regular embedded outward-nested foliation of the intervening shell, and explicitly require partial_s X_r=r sqrt(J_r) nu_r for s=log r, where nu_r is the MATERIAL-OUTWARD unit normal and sqrt(J_r)>0 on real angles. This independently checkable geometric orientation is a hypothesis; it is not inferred from positivity of the unsigned metric. Assume M,J have the stated nonzero analytic branches on the required ellipses, M,J are positive on real angles, and both polar continuations are regular.'
ReplaceOne 'STATEMENT.md' 'this is a same-fixed-output-frame shear, not a new source column.' 'this is a same-fixed-output-frame shear in the stated NORMALIZED physical-coordinate spaces, not a new source column. On returning to dimensional x=Oy/k, normal displacements and the center scale by 1/k, normal derivatives by k, areas by k^-2 and volumes by k^-3; the displayed norm constant is not asserted unchanged for an independently chosen dimensional product norm.'
$oldEnd='A next projected old-anchor input may exist while its actual source cost involves Kcompat(K0)/t0. No enlarged state, protected tube or original-plane endpoint follows from the claims above.'
$newEnd='The conditional old-anchor reduction used for the source-cost diagnosis is fully defined in DEFINITIONS.md, including its real spaces, reduction map, actual columns, complete augmented inverse and the assumed C1 section. Under those additional explicitly stated OLD-domain hypotheses, Part III derives the finite input identity and its Kcompat(K0)/t0 source cost; neither those hypotheses nor a favorable bound is proved at a new state. No enlarged state, protected tube or original-plane endpoint follows from the claims above.'
ReplaceOne 'STATEMENT.md' $oldEnd $newEnd
ReplaceOne 'PROOF.md' 'These follow by differentiating the actual meridian and taking the material-outward orthogonal direction. For a positively oriented round level they give nu=(sqrt(1-mu^2),mu), fixing the sign. The same orientation persists on the stated outward regular foliation.' 'Differentiate the actual conformal meridian. Its partial_s vector is the displayed orthogonal direction times the positive r sqrt(J_r). The explicit material-outward orientation hypothesis in STATEMENT identifies its sign. Thus the normal here is the actual outward normal without appealing to a round example or silently selecting one of two metric normals.'
$oldBlock=@'
On the old augmented inverse domain the projected next source inputs have the identity

 eta_lambda,1=(D_lambda d)^-1 Kcompat(K0)/t0.

This identity is an explicitly CONDITIONAL old-domain input relation, not a claim that those inverse premises have been established in a new region. Restoring its physical u input gives ell^2 e_u^T(D_lambda d)^-1 Kcompat(K0)/t0. None of (I1)-(II1) bounds that actual quantity favorably. Real Kcompat cannot commute with multiplication by gamma or i.
'@
$newBlock=@'
For the separately specified OLD-domain hypotheses and exact maps in DEFINITIONS.md put F=the complete fixed real reduction, T(h_A,c)=F[-E(a0 h_A)+C_c c], Kcompat(g)=pi_c T^-1 Fg, and Y_lambda=-T^-1 F C_lambda. These are maps on the full indicated trace/shape spaces, not a truncated matrix. Differentiating the assumed actual augmented C1 section at fixed t0 yields T times its normal/control derivative plus F C_lambda=0. Since d(lambda)=c_sec(t0,lambda)/t0, this gives pi_c Y_lambda=t0 G with G=D_lambda d. The cancelling reduced equation is

 T(h_A,eta_c)+F C_lambda eta_lambda=-F K0, eta_c=0.

Applying T^-1 and then pi_c proves 0=-Kcompat(K0)+t0 G eta_lambda. Thus, under the explicit given invertibility of G,

 eta_lambda,1=G^-1 Kcompat(K0)/t0.

For the second identified term beta ell^2 times this input, D_t^-1 divides its u entry by beta. Its physical normalized u contribution is therefore ell^2 e_u^T G^-1 Kcompat(K0)/t0, with lambda=(u,chi) and e_u=(1,0). This derives the sign and normalization from the complete stated finite relation; existence and bounds of T, F and the assumed section remain OLD-domain hypotheses, not conclusions for a new geometry. The reduced equation does not itself recover a deleted real constant. None of (I1)-(II1) bounds this source cost favorably. Real-linearity alone does not justify commuting Kcompat with gamma or i; no blanket prohibition on special commuting cases is asserted.
'@
ReplaceOne 'PROOF.md' $oldBlock $newBlock
ReplaceOne 'DEPENDENCIES.md' 'The complete declared object is STATEMENT.md and PROOF.md in this directory.' 'The complete declared object is STATEMENT.md, PROOF.md and DEFINITIONS.md in this directory, with this dependency boundary.'
ReplaceOne 'DEPENDENCIES.md' 'The conditional formula for a subsequent old-anchor compatibility input in Part III is labelled as such.' 'The conditional formula for a subsequent old-anchor compatibility input in Part III is derived from the full explicit extra hypotheses, spaces and definitions in DEFINITIONS.md. The current claims do not establish those inverse/section hypotheses or their bounds at a new point.'
$defs=@'
# Exact conditional old-anchor reduction for the application diagnosis

These definitions are ADDITIONAL HYPOTHESES only for the final finite source-cost identity in PROOF Part III. They are not used to prove coefficient Claim I or center Claim II, and they are not established outside an old attained local chart by this packet. They are stated fully so that the conditional algebra has a checkable meaning; no old acceptance is imported.

Fix the actual given anchor t0,lambda*=(u*,chi*),c=0 and background total field V* vanishing on both full walls. Let a0=partial_nuA V*, b0=partial_nuB V*. Assume Im b0 has a nonzero analytic reciprocal on the OLD reduction domain used here. Let W be the full physical complex trace space A_H^(1/4), regarded as a real Banach space. Let X_A be the supplied real inner-normal/gauge domain, with its declared old norm, and X_c=R^2 for the two actual real augmented controls. Let Y0=P_ge1 A_H^(1/4)(R); P_ge1 deletes the real degree-zero harmonic only. Define

 T0 g=Re g-(Re b0/Im b0)Im g.

Assume these reciprocal/multiplier maps are bounded on the specified OLD domains. Let N:Y0->Y be the GIVEN bounded real full normalization into the specified old output Banach space Y. N includes every old shifted-row normalization and any real flux correction; it is not a Galerkin projection. Define F=N P_ge1 T0:W->Y. All operators below act on their full infinite input spaces. If N has a kernel or a dropped physical equation, no equivalence with the full zero problem is inferred here; the statement below concerns exactly this declared reduced system. Full physical/constant recovery requires its separate old premises.

The actual source is I=(1-t)exp(i chi)(m+zeta h)+tp+exp(i chi)zeta sum_j c_j r_j, zeta=u+i/10, with fixed-denominator residual exp(-i chi)Tr_BU/zeta*. At the anchor put C_cj=Msrc r_j, C_u=(1-t0)Msrc h/zeta*, C_chi=-i t0 fP. For real eta_lambda=(eta_u,eta_chi) set C_lambda eta_lambda=C_u eta_u+C_chi eta_chi, and C_c c=sum_j C_cj c_j. These are the actual fixed source columns, not free complex loads. The h in C_u is the regular incident template, not a wall speed.

Define T:X_A x R^2 -> Y by

 T(h_A,c)=F[-E(a0 h_A)+C_c c].

Assume T is a bounded real isomorphism on THESE OLD domains and that the physical traces in this formula, C_lambda and the particular K0 belong to the stated domains. This is an explicit extra old inverse hypothesis, not a consequence of forward scattering. Its norm is not supplied numerically and is not extended to ell!=0. Let pi_c:X_A x R^2->R^2 be coordinate projection and define the actual bounded real compatibility map Kcompat:W->R^2 by

 Kcompat(g)=pi_c T^-1 Fg.

Assume an actual augmented C1 local section at this fixed t0, in the same normal/source frame and these full spaces: varying lambda near lambda* supplies both complete zero walls and augmented controls c_sec(t0,lambda), and its complete differential after this actual reduction is

 T(d_lambda h_A,d_lambda c_sec)+F C_lambda d_lambda=0.

This derivative identity is part of the stipulated exact section/reduction hypotheses; the usual eliminated outer real speed is accounted for because T0(b0 h_B)=0. It is not an assertion of C1 regularity from a continuous section or of an off-chart state. Define d(lambda)=c_sec(t0,lambda)/t0 and G=D_lambda d at lambda*. Assume G is a real invertible 2x2 map. Define e_u=(1,0). The complete old high-row inverse and finite transversality have been explicitly isolated as hypotheses rather than silently inherited.

Then Y_lambda=-T^-1 F C_lambda is exactly that section's inner-normal/control differential, so pi_c Y_lambda=t0 G. Applying this to the specified cancelling reduced problem gives the conditional identity derived in PROOF Part III. A factor 1/t0 in its u component is a normalization identity, not a lower bound on the actual cost: the numerator may have cancellations. Conversely no favorable numerator bound or new whole real correction follows from its existence. The uneliminated outer speed, omitted real constant, mean/modulus, actual center, full source and all nonlinear/geometry budgets remain obligations of the physical application.
'@
[IO.File]::WriteAllText((Join-Path $new 'DEFINITIONS.md'),$defs,[Text.UTF8Encoding]::new($false))
$changes+=@{file='DEFINITIONS.md';operation='ADDED_COMPLETE_CONDITIONAL_MAP_DEFINITIONS';new_literal=$defs}
$rows=Get-ChildItem -LiteralPath $new -File|Sort-Object Name|ForEach-Object{(Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()+'  '+$_.Name}
[IO.File]::WriteAllLines((Join-Path $new 'CHECKSUMS.sha256'),$rows,[Text.UTF8Encoding]::new($false))
[IO.File]::WriteAllText((Join-Path $root 'closeout/PACKET002_EXACT_REPLACEMENTS.json'),($changes|ConvertTo-Json -Depth 10),[Text.UTF8Encoding]::new($false))
Get-ChildItem -LiteralPath $new -File|ForEach-Object{@{file=$_.Name;bytes=$_.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()}}|ConvertTo-Json -Depth 5
