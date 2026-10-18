# Preserved C147 front atlas

Frozen review_001 A-E have native independent acceptance. Additions outside
that frozen scope remain AUTHOR_RESEARCH. Native memory NOT_INITIALIZED.
All radii below are the OLD chosen witnesses, never replacements.

| Domain | Exact original input | Field/root and zero scope |
|---|---|---|
| A0 | X in physical exterior G_D and the full real closed disk centered X, normal I, radius |I| disjoint from closure D | Original principal roots, both full fields, all Green terms. Only actually Q-connected components have zero labels. |
| A1 | dist(Y,F)<d1; original old apex R_c+iB_c e_c, F={R_c+X+iT e_c:0<=T<=B_c, X.e_c=0, |X|<=min(B_c-T,B_c-T_c)} | Single matched full field from C145003 finite cover and all-overlap gluing. No new numerical d1 supplied or selected. |
| G | B(Y_*,R_g), original R_g<B_* | Both actual endpoint full germs and their endpoint Q-zero component. |
| 015 | H_lambda(B_d(Y_*)), original d<R_g/32, lambda0=1-R_g/(4B_*) | Already contained in A0 union G with the original all-component gluing. No new Q zero from an off-Q contraction. |
| Seeded leaf | (a,0,0), Re a>0, in original support null coordinates | Full germs on actual compact paths; another Q root has no automatic zero label. |

The full original 003 section 1–2, full 009, full 015 and complete
coordinator007 leaf proof have been read. The individual old acceptance
scopes must remain distinguished from author017 and later.
No arbitrary maximal extension domain is substituted for this atlas.

## Actual A1 projection and symbol (no smooth-boundary assumption)

For Y=X_Y+iI_Y define
u=(X_Y-R_c).e_c, X_perp=X_Y-R_c-u e_c, r_perp=|X_perp|,
v=I_Y.e_c, I_perp=I_Y-v e_c, h=B_c-T_c.
Minimize f(T)=(v-T)^2+[r_perp-c(T)]_+^2 over 0<=T<=B_c.
This is a finite exact minimization of a one-variable piecewise
quadratic; it is not a numerical scan.

Its candidates are:
T_left=clamp(v,0,T_c);
if a=B_c-r_perp>=T_c, T_flat=clamp(v,T_c,a);
T_slope=clamp((v+a)/2,max(T_c,a),B_c) when max(T_c,a)<=B_c.
Take the candidate with smallest f; equality gives the same unique
Euclidean projection because F is convex.
Set theta=min(1,c(T)/r_perp) if r_perp>0, and theta=0 otherwise.
Then C_proj=R_c+theta X_perp+iT e_c and
w=Y-C_proj=u e_c+(1-theta)X_perp+i[(v-T)e_c+I_perp].
Therefore the actual bilinear symbol is
w.w=u^2+[r_perp-c(T)]_+^2-(v-T)^2-|I_perp|^2
 +2i[u(v-T)+(1-theta)X_perp.I_perp].
At dist(Y,F)=d1 the actual inner ball is B(C_proj,d1), and the
front criterion is |w.w|/d1^2>0. Convexity alone does not prove it.
For the actual 017 target substitute X_Y=(Re x,alpha,beta),
I_Y=(Im x,Bt2,Bt3), retaining the ORIGINAL R_c,B_c,e_c,T_c,d1.
No values for those witnesses have been invented.

The leaf proof's usable width is also retained explicitly.
For an actual chosen compact a-path, its proof fixes G_a,G0,r0,
0<epsilon<min(min Re a/4,r0/4), R=2epsilon, and
rho_C=min_C r^(1-omega(a))*R^omega(a)>epsilon.
Any epsilon<r'<rho_C gives a transverse neighborhood
|(b-epsilon,s)|<r'. These quantities depend on the original seed
and actual chosen compact path. There is no uniform infinite-leaf
width or universal zero tag.

## Current front tests

PROOF.md gives the unchanged-G exit computation:
C!=0 excludes every real postcontact radial null point;
C=0 leaves at most one candidate in 0<tau<B_*.
A separate actual boundary point of G is always usable by the
maximum-modulus repair in PROOF.md section 4.
None of these points has yet been proved outside the complete atlas.
The regular T boundary and the regular single-contact A0 boundary
are characteristic; Q noncharacteristicity cannot replace their tests.

