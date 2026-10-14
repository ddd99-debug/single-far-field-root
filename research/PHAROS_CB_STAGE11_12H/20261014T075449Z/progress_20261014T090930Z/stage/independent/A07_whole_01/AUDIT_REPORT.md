# A07 whole-object audit — INCOMPLETE coefficient verification

PHAROS nonauthor advice; not a native verifier verdict. The full carrying source, companion consumer, definitions and coefficient certificate have been read. This report does **not** certify the whole theorem: the exact finite-row generation and the remaining local coefficient reductions listed below have not been checked completely. No substantive nonzero residual or counterexample has been found. There is no whole-proof pass or new accepted fact.

Read the immutable INDEPENDENT_RECONSTRUCTION.md and READ_LOG.json for the actual initial exposure boundary, exact accepted-input ranges, and source versions. The reconstruction was saved before either A07 carrying proof was opened. This is not a claim of blindness beyond that initial statement-and-accepted-input exposure.

The accepted inputs reconstruct the full finite-row prescription, periodic inverse with basepoint kernels, independence of both earlier constants on P=0, and actual two-origin entrance. The two-root equations and the sharp 49/33 bound are algebraically consistent, conditional on the proposed constant-plus-two-pole formula. The all-zero branch remains open. The own-wall current normalization is -k^2 Fgap.

## Structural and source audit

The complete WHOLE (lines 1--1030, including every long coefficient line) and the complete NEW_TRANSFER_AND_SOURCE_CONSUMER (1--447) have been read. WHOLE is exactly 312212 bytes with the user-specified SHA256 bfa8ffd33af39ac437b480677329ed1ad7f2117ab23bd979355f00e6d3d78a91. The companion SHA256 is 266bb4a5ddc44bee2c6f78f2d6d9016528209fee4ceb747edfbb4fce8360a0a8. No newer A draft or MAIN01 was read. Full reading and full coefficient verification are different statuses here.

The following checks are independent deductions from the accepted recurrence and the displayed formulas, not credit for the author's symbolic runs.

1. Periodic kernels and gauges (WHOLE 153--246, 490--524). A_l T_l=1 and T_l A_l H=H-w^(-l)H(0). The first gauge and n^4/n^3 second gauge have the required signs. Expanding -(n+5)/(n+4) gives -1-1/n+4/n^2-16/n^3, hence A2 K2=-g2-g3+4g4 and A2 K1=-g1-g2+4g3-16g4. In this particular gauge K2(0)=K1(0)=0, because C4 has only n^4 and n^3 parts; this is not a license to choose a different local inverse. Both functions are smooth periodic by rational identity of the completed periodic states. Constant changes are already paid by aa913's full shifted-column laws.

2. Pole propagation (248--315). Each inverse adds the factor n+(j+p)/2 at its tag p; the lower-tag support prevents repetition of this factor. The displayed denominator tables are consistent with all incoming degrees, including Z2's n+4 pole and the cancellation in its next odd response. Pairing an odd particular with its harmonic correction gives the displayed four and six first-displacement factors. The n+6 pole cancels pointwise; the pre-period denominator is (n+1)(n+2)(n+3)(n+4)(n+5)(n+7), with simple poles. The leading zero polynomial at n=0 and zero gauges make division by n removable. This uses actual combined polynomials at even parameters, not artificial independent values of colliding tags.

   In particular there is no missing small-origin exception at n=2. For a particular tag p in relative degree j, the two complex-polynomial exponents are n+(j+p)/2 and (j-p)/2; the first is at least n+1 and the second is nonnegative. If two tags have opposite actual frequency, they have the same inverse divisor (n+j)^2-(n+p)^2. Thus combining cosine collisions and cancelling the opposite sine representations commutes with transverse inversion, longitudinal differentiation and the actual wall evaluation. For example at n=2,j=7 the tags -5 and 1 represent frequencies -3 and 3 and both have divisor 72. Zero-frequency sine is identically zero. No argument requires an origin larger than 2.

3. Green reflection (316--375). The full divergence identity retains the ordered D operator and actual moving-wall conormals. In its radial residue, only total relative advance six enters the s-current. The volume and lateral terms give h_t R_n-h_n R_t=K_n', with t=-n-8 and h_n h_t=tau(0)rho3. Integration gives G(n)=G(-n-8). Reflection then removes the unpaired simple -2 pole and the central simple -4 pole. The four remaining poles give the two rational fractions. This step still needs the high-coefficient identities to remove the polynomial part.

4. Fifth-wall extraction (658--736). Directly from the j=2 recurrence, c20=-n tau u/2 and c22=n v+n(n+1)ae. At n=-3 these become 3tau u/2 and 3(2ae-v). The sine particular becomes M/8 and Z1(-3)=3(J-V), agreeing with (9.2). The first -3 pole is the j=4,tag2 inverse 4(n+3), so its residue is (Pc,Ps); the harmonic correction is -Pc and the second sine residue is K=-2T2 R2. Its zero period follows from accepted ca96. At the final wall load the first-shift factors are -1 on tag2 and +1 on tag4, with second-wall sine signs -1 and +1. Thus the entire explicit fifth-wall contribution is -Ps(d1+d2)+K(d1-d2). A fifth-wall harmonic introduced in degree four cannot reach any new -3 pole tag 6-j. All subsequent residue shifts have advance at most four. These support bounds also show R2,K,H3 have no explicit fifth-or-higher-wall dependence in this decomposition; they are still correlated actual functions.

5. The factor C1=-(2/3)integral rho3 R3 follows from 1/n=-1/3 and residue 1/2 of the inner fraction. The identity A3(KI)=K(D5+B)-2IR2 gives the sign -2IR2 in (9.7). Subtracting c0 times accepted ca96's full P=0 fifth-wall equation gives exactly (9.9). The J-dependent part of Ps follows without a large expansion: (D+l+2u)J=R/tau+lJ, so ((D+l+2u)^2+V0-tau^2)J=Vstar J+[R'+(4l+2u)R]/tau. Multiplication by -3/4 gives Ps=Ps0-(3/4)Vstar J. No weighted annihilation follows from the unweighted old scalar.

6. Seventh-wall source (779--845). A seventh coefficient enters E2 as nS7; its propagated second-state column starts at relative degree four with only the scalar n+4 denominator. Later inverse tags can add only n+5,n+6,n+7, so this contribution is regular at -1 and -3. All direct lower-degree wall terms except the j=2 first displacement are polynomial at -1. The two relevant sine residues in E3/n are -Vstar/4 multiplying D7 and -2J multiplying S7. Since the outer fraction has residue 1/6, (10.3) follows with coefficients -3/2 and -12. The sixth-wall coefficient of g1 is 4(e f16-a f26), from n(n+5)-n(n+1), with the displayed opposite second-wall sign. With T7'=rho2(S7+B6), the periodic identity integral IR T7'=-integral IR' T7 gives the plus 12 integral rho1 R T7 term in (10.5). This argument retains the full g1low definition; its long expanded transcription is a separate coefficient check.

7. Eighth/ninth walls (826--831) agree with accepted aa913: no bulk term sees these coefficients, and the top odd response gives n(n+7)-n(n+1)=6n. Thus their C0 contribution is 6 integral rho3(e f18+a f28)+integral rho3(f19-f29). The bound and full two-root algebra were reconstructed before author exposure and agree with (8.2)--(8.3), including n=2,m=4 and C0=C9=C1=0.

8. Physical scope and current (617--624, 863--890). The only equality used is on the exposed unbounded common-fluid sector; actual jets enter by the accepted entrance. A constant phase rotation of the actual field gives the distinct even origins, without inventing another incident wave. Each phase has its own complete earlier constants. The entire complementary own walls remain in the current identity, with -k^2 Fgap as in accepted ca96. No source relation here proves exclusion.

Found transcription issue: the second-source certificate heading at WHOLE line 997 says W_p=[n^p](U1,8-U2,8). In that block it must mean W_p=[n^p](U1,6+U2,6), with the second-source projected bulk. The prose, second-row recurrence, and block title distinguish the intended meaning. This is a notation error, not presently a counterexample to the claimed theorem.

The remaining gap is the independent generation of the long e3,g2,g1 and raw wall/bulk coefficient entries from (2.1)--(2.3), together with the unchecked parts of (7.5). Reading or simplifying the printed coefficients alone does not certify that bridge. The more detailed checks below pay specified identities and groups only.

## Further exact coefficient checks

These checks use the complete printed e3 line 935, g2 line 955, g1 line 957, FI line 1027, FC line 1029, and the full definitions. They are checks of specified groups, not a claim that the entire generation has been reconstructed.

The K1 group in line 935 is exactly

    tau[(a^2-e^2/2)K1'+(Lambda'+(5a^2-3e^2)u)K1]
      =A3(Lambda K1)+(a^2/2)A2 K1.

The K2 group has derivative coefficient tau(8Lambda+H), H=6a^2-e^2+(u^2-tau^2)/4. Its undifferentiated coefficient is

    Q+8tau Lambda'+tau u(48a^2-28e^2+u^2-tau^2)
      =Q+8A3 Lambda+4tau u H.

Expanding the COMPLETE B in Q=d1-d2+B yields every term of the printed K2 coefficient; e.g. its a^2 tau u coefficient is -1/2+48=95/2 and e^2 tau u coefficient is 1/2-28=-55/2, and its derivative terms are tau(aa'-ee')+8tau Lambda'=9tau Lambda'. This proves (7.4) for the printed coefficient, retaining the forced state equations.

The separate raw W3 and B3 certificates (987,989) have also been compared in their complete K1,K1',K2,K2',K2'',J,J',I',I'' groups. They sum exactly to the corresponding groups of reduced line 935. In particular the K2'' terms +ae K2''/2 and -ae K2''/2 cancel, every extra K1 term cancels, and the entire I'' group becomes (a^2 tau u/4-ae tau^2/2)I''. This is a full comparison of these specified groups, not an exhaustive comparison of W3+B3 or an independent generation of either raw coefficient.

After replacing I' by Q/tau-2uI, the coefficient of I in g2 is exactly -Q-5A1 Lambda. Accepted g3 has I coefficient -A1 Lambda. Thus F2=-g2-g3+4g4 has I coefficient Q+6A1 Lambda. It follows that the I^2 coefficient in Gaux=e3^0+(a^2/2)F1+(H-I)F2 is -Q-6A1 Lambda. Differentiating -I^3/3-6Lambda I^2 with A3 gives precisely this I^2 coefficient (and the additional I term -12Lambda Q I). No I^3 survives.

After J'=R/tau-2uJ, g1 has J coefficient -2A1 Lambda. Combining the J coefficient of e3 with (a^2/2)F1 gives

    tau[-5a^3a'/3 + aa'e^2+a^2ee'-5e^3e'/3
        +u(-5a^4/3+2a^2e^2-5e^4/3)] = A2 SJ.

That is exactly the J coefficient of A3(SJ J); the source term SJ R remains in the constant group.

The explicit sixth and seventh coefficients in e3 are

    2a^2e r1-2a^3 r2+(a^2/2)(t1+t2),

and those in g1 are 4e r1-4a r2+t1+t2. They cancel in e3^0-(a^2/2)g1. Neither g2 nor g3 contains these wall coefficients. Thus their absence from local T0 is accounted for; they have not been deleted from K1's full forced equation.

The derivative fifth-wall terms also check. After I'' substitution, e3 has coefficient -a^2u/4-ae tau/2 on EACH of d1',d2'. The full g1 has coefficient -u/2 on each, so the addition (a^2/2)F1 leaves -ae tau/2 on each. This is exactly A3 applied to -ae(d1+d2)/2 in T0. The full FC line 1029 has -120ae tau^2(d1'+d2')/(240tau), agreeing with this sign and normalization.

The entire fifth-wall part of the printed FC, not just its differentiated terms, has subsequently been checked. With D=d1-d2 and S=d1+d2 it is exactly

    SI D-(tau/2)[(ae)'+6uae]S-(tau ae/2)S'.

Indeed Q's only fifth-wall part is D, V has none, and T0's only such part is -ae S/2. Expanding -Lambda V in SI reproduces every fifth-wall/curvature cross term of line 1029. In its numerator, whose denominator is 240tau, the leading difference terms are -2660(a^4+e^4)tau D+2760a^2e^2 tau D-1440ae tau v D; the sum terms are -720ae tau^2u S-120tau^2(ae)'S-120ae tau^2 S'. All remaining displayed fifth-wall terms are exactly -240tau Lambda V D. This is a complete source-group check of FC=SI Q+A3T, not a replacement for its remaining source-free terms.

The fourth-wall groups in the same identity also check in full. Define Cc=11a^3/3-ae^2+ev and Cg=a^2e-av-11e^3/3. Then T0's fourth-wall part is c Cc+g Cg and Q's is 2ec+2ag. Every c,c',g,g' term of line 1029 is reproduced by

    c[2e SI+tau(Cc'+6uCc)]+tau Cc c'
      +g[2a SI+tau(Cg'+6uCg)]+tau Cg g'.

The entire fifth-wall group is also paid on the other side of (7.5), directly from e3,g1,g2,g3. These are coefficient decompositions in the common differential ring, with the actual state values retained; they do not give physical freedom to prescribe wall jets. After substituting I',I'', write a superscript zero on g_j,F_j for the constant part in I,J. The explicit fifth-wall parts of the reduced second coefficients are

    g3^0: -Lambda D,
    g2^0: -5Lambda D,
    g1^0: (-14Lambda-3V)D-(tau^2+u^2)S-(u/2)S'.

For instance the full coefficient of I' in g1, divided by tau, is -12a^2+6e^2-2V-lu/2+3tau^2/4+7u^2/4+u'/4; this accounts for all curvature terms, not only those without x,y. The I'' substitution cancels the apparent D' in g1. Consequently F2^0 has fifth part 6Lambda D and F1^0 has fifth part (15Lambda+3V)D+(tau^2+u^2)S+(u/2)S'.

In e3^0, the I'' coefficient divided by tau is a^2u/4-ae tau/2. Its D' cancels the raw D' exactly. Combining its Q term, the full I' coefficient, and every explicit raw d1,d2 term gives the following fifth part of its constant coefficient in I,J:

    [P5+(3/2)Lambda(tau^2-u^2)-6aev
                    +(-2a^2+e^2/2)V]D
    -[(a^2/2)(tau^2+u^2)+(tau/2)((ae)'+6uae)]S
    -(a^2u/4+ae tau/2)S',
    P5=-197a^4/6+145a^2e^2/4-169e^4/12.

Adding (a^2/2)F1^0+H F2^0 cancels the extra sum and derivative terms. The difference coefficient becomes SI, since

    P5+(15a^2/2+36a^2-6e^2)Lambda
                  =-133(a^4+e^4)/12+23a^2e^2/2.

The I-linear difference coefficient in the residual of (7.5) is also zero: it is alpha+2a^2+H+6Lambda, with alpha=-11a^2+4e^2+(tau^2-u^2)/4. The I^2 group was already paid using the full Q. Thus all fifth-wall terms, including sum, difference, both derivatives and their I dependence, agree on both sides of (7.5).

All terms quadratic in the fourth/fifth sources cancel as well. The explicit such part of e3 is (2ac+eg)(2ag+2ec+d1-d2), as seen in its eight c^2,cg,g^2,cd_i,gd_i monomials. Substitution in the I' term contributes its exact negative. No other term in the reduced identity is quadratic in these source variables. The remaining FC test concerns local terms and the unchecked linear groups, not a concealed quadratic fifth-wall remainder.

There is a separate complete k^2 cancellation in the reduced Gaux identity. The only explicit k^2 terms of e3 and g1 are respectively (5a^4/12)(v/2-ae)k^2 and a^2(v/2-ae)k^2. After the J' substitutions, the remaining R multiplier in Gaux-A3(SJ J) is a^4/12. Since [k^2]R=v/2-ae, these cancel exactly. Neither g2,g3,g4 nor FC contains k^2. This checks retention and cancellation of the potential in this coefficient; it does not assert that potential terms may be omitted during row generation.

For FI=A2 SI a compact reproducible expansion is available. Put

    V=N/tau+Z,
    N=(ae)'+(a'x-e'y)/2-v'/2
                      +u(2ae+ax-ey-v-xy/2),
    Z=3(ay+ex)/2+(x^2-y^2)/2.

Then the -Lambda V part of A2 SI is exactly

    -(Lambda'+(2l+4u)Lambda)N-Lambda N'
    -tau[(Lambda'+4uLambda)Z+Lambda Z'].

Together with differentiation of -133(a^4+e^4)/12+23a^2e^2/2-6aev this provides a short group-by-group formula for comparing every entry of line 1027. A subsequent complete manual comparison pays this FI identity, as follows. Write M=Lambda'+(2l+4u)Lambda and P=Lambda'+4uLambda. The numerator printed with an overall -1/12 at line 1027 partitions exactly into

    532tau[(a^4+e^4)u+a^3a'+e^3e']
    -552tau u a^2e^2-276tau(aa'e^2+a^2ee')
    +288tau u aev+72tau[(ae)'v+aev']
    +12[M N+Lambda N'+tau(P Z+Lambda Z')].

To make the finite comparison exhaustive and reproducible, split N into (ae)'+2uae, (a'/2+ua)x, -(e'/2+ue)y, -uxy/2, and -v'/2-uv; split Z into 3ex/2, 3ay/2, and (x^2-y^2)/2. These eight groups reproduce every remaining monomial of the printed numerator. For example, the first N group gives the full mixed a,e derivative coefficients 60a^2a'eu,36a^3e'u,-60ae^2e'u,-36a'e^3u,24a^2a'e',-24a'e^2e',12aa'^2e,-12aee'^2, with their displayed l,u',u^2 and second-derivative terms. The x and y groups give all linear curvature terms; the xy and v groups give all mixed-curvature and v-derivative terms; the quadratic Z group gives all tau(x^2-y^2) and tau(xx'-yy') terms. No source Q,R or state equation is needed for this comparison, only tau'=-2l tau. Thus the entire printed FI equals A2 SI. The full remaining FC comparison and generation of the printed rows remain separate, unpaid obligations.

For FC=SI Q+A3T, its complete highest-derivative groups also agree. Put C=(11/2)SJ-aev. The coefficients of a''',e''',u'',x'',y'',v'' are respectively

    tau a^3/12, -tau e^3/12,
    tau(a^4/12-a^3y/24+ae tau u/4-e^4/12-e^3x/24),
    a^3tau^2/8-e^3tau u/24,
    -a^3tau u/24-e^3tau^2/8, -C/2.

They follow by differentiating the full T0 and V; they match all corresponding terms of line 1029. Its entire l' coefficient is tau times (a^4u/6+a^3a'/6-a^3uy/12+ae tau^3/4-ae tau u^2/4-e^4u/6-e^3e'/6-e^3ux/12), and its entire l^2 coefficient is -3ae tau^4/2+ae tau^2u^2/2. These too match the displayed numerator. Lower-derivative local groups remain unchecked.

An independent top-order check is possible without the certificate. At order n^j, each relative section j has only its top harmonic: particulars are O(n^(j-1)). Write its complex coefficient as d_j=c_j-i s_j, and use a formal bookkeeping variable z. The leading two wall conditions are Re(d(z)e^(iaz))=0 and Re(d(iz)e^(iez))=0. Their simultaneous solutions have the form

    d(z)=-i exp(-(e+ia)z) g(z^2),

with real formal g. The chosen s2=-Lambda and s4=H4/24 set its degree-two and degree-four coefficients to zero; s6=0 fixes its degree-six coefficient to H6/720. Hence the leading lower harmonics admit a degree-eight continuation satisfying both wall values, so W8=0. The final bulk is O(n^7), so B8=0. Also c6=ae(3a^4-10a^2e^2+3e^4)/360, and only -Q0 on this harmonic reaches B7. It gives

    B7=ae(3a^4-10a^2e^2+3e^4)(tau^2-u^2)/720,

which agrees with line 973. This reconstructs e8=0 and the displayed B7 from the generator, but does not independently pay W7 or the lower full coefficients.

For the printed high coefficients, the entire W7+B7 sum (971,973) is zero, and every term of W6+B6 (975,977) cancels except the ten terms of line 929, exactly A3(H6/720). The reduced e5 at line 931 also satisfies its complete claimed identity: its I' coefficient is tau(H4-5a^4)/24, its I coefficient is tau[H4'+6uH4-10ua^4]/24, and its constant part is

    7tau(H6'+6uH6)/360
      -(tau/6)[(ae(a^2-e^2)v)'+6u ae(a^2-e^2)v]+5a^4Q/24.

Expansion of the full Q in Section 3 accounts for every remaining printed e5 monomial, including d1-d2 and all curvature terms. Thus the reductions of the printed e6 and e5 are paid. This still leaves their generation from the finite row, and the exhaustive W5+B5-to-e5 comparison, as separate obligations.

The O(1) remainder of Z2 can also be disposed of directly, without assuming the large e3 table. Let B32(n) be the entire third-row dependence on an arbitrary normalized second-state amplitude Z(s), with all four-degree descendants and the next even sine set to zero. It is the accepted first-row construction at origin N=n+4 with physical leading coefficient h_n Z. A derivative of Z first enters the relative-degree-two particular at n^0 (the mixed n derivative in T^2 is divided by its n divisor), hence can reach at most n^2 in the final four-degree wall load. In the relative-degree-three particular it can reach n^1, again at most n^2 in the next wall displacement. In the final bulk, a derivative of Z lowers the n-degree relative to the n^2 principal longitudinal part; after projection it also reaches at most n^2. Thus the possible n^4,n^3 coefficients of B32 are multiplication operators, with no derivatives of Z.

Evaluate these two multiplication operators at the nowhere-zero Z=w^-2. The leading physical coefficient is then h_(n+4), and the entire column is precisely the accepted homogeneous-origin first source, multiplied by w^-2. Differentiating the accepted complete first inverse gives, at general origin N,

    E1(N)=N^2 A1 Lambda+N Q
          +2N R/((N+1)(N+3))+N A1 V/(N+3).

It is O(N^2). Both high multiplication coefficients must therefore vanish. This proves B32(n)Z=O(n^2) for every smooth n-independent Z, and hence proves that the O(1) part of the rational Z2 cannot contribute to [n^3]E3. This does not require a periodic inverse for an arbitrary new source.

One domain clarification is advisable at WHOLE 805--808 / NEW 362--365: T2 S7 in that formal source split should mean the explicit based interval primitive w^-2 integral_0^s rho2 S7. The definition at WHOLE 155 restricts the periodic inverse to zero-period loads, and S7 by itself is not known to have zero period. Only S7+B6 has that property. The residue argument uses regularity in the parameter of the split interval expression, so no mathematical change is needed; the separate term must not be called periodic. This is a domain clarification, not a refutation of (10.3).

## Exact remaining obligations and current status

The following residuals have NOT been certified zero by this checker. They describe unfinished checking, not discovered nonzero mathematical residuals.

Here is an exact residual convention, to avoid conflating reading, generation and reduction. E2_rec,E3_rec mean the accepted finite recurrence of WHOLE 69--151 with the full periodic states of 167--246; superscript tab means the displayed reduced coefficient. All substitutions use precisely the rules in WHOLE 563--568.

    R_gen,3 = [n^3]E3_rec-e3_tab;
    R_gen,2,j = [n^j]E2_rec-gj_tab, j=1,2;
    R_gen,7 = [n^7]E3_rec;
    R_gen,6 = [n^6]E3_rec-A3(H6/720);
    R_gen,5 = [n^5]E3_rec
      -A3(7H6/360+I H4/24-ae(a^2-e^2)v/6)
      +(5a^4/24)(A1I-Q);
    R_sum,3 = W3+B3-e3_tab;
    R_sum,5 = W5+B5-e5_tab;
    R_G = e3_tab^0+(a^2/2)F1+(H-I)F2
      -A3(-I^3/3-6Lambda I^2+SJ J)-I FI-FC;
    R_FC = FC-SI Q-A3(T0+[(11/2)SJ-aev]V).

In R_G, e3_tab^0 sets only K1,K2 and their derivatives to zero, as in the author definition. F1,F2 are formed from the complete displayed g_j, with all source terms retained. Specified groups of R_sum,3,R_G,R_FC have been shown zero above, but their entire polynomials have not. For the redundant fourth-power certificate, both its generation from E3_rec and R_sum,4=W4+B4-e4_tab remain unchecked. No numerical residual value has been computed or implied.

| Residual or task | Exact source scope | Status |
| --- | --- | --- |
| Generate the full W7,W6,B6,W5,B5 from the ordered finite recurrence; compare W5+B5 with reduced e5 | WHOLE 69--151, 223--246, 379--409; coefficient lines 971,975,977,979,981 and reduced 929,931 | All read; e8 and B7 independently generated, W7+B7 and W6+B6 compared, reduced e6/e5 primitive identities paid; remaining generation and full W5+B5 comparison unchecked |
| Generate the full e3 from the finite row and compare W3+B3 with it | WHOLE 935,987,989, with the same finite operators and full states | All read; full K1,K2,J,I',I'' raw groups compared as specified above; full raw sum and finite-row generation unchecked |
| Generate g2,g1 and compare their full raw columns with the reduced coefficients | WHOLE 955,957,1015,1017,1019,1021 | Read in full; source, derivative-source, I and J groups checked as above; complete generation unchecked |
| Full reduction of Gaux-A3(-I^3/3-6Lambda I^2+SJ J) to I FI+FC | WHOLE 555--576,935,951,953,955,957,1027,1029 | K1,K2,I^2,J, complete explicit sixth/seventh and fifth-wall groups, source-quadratic and k^2 cancellations checked; remaining I-linear and local constant groups unchecked |
| Full verification FC=SI Q+A3 T | WHOLE 528--532,560--575,899--909,1029 | All read; complete FI=A2 SI (1027), all fourth/fifth-wall groups, and the listed highest-derivative/l',l^2 groups checked; remaining lower-derivative local coefficients unchecked |
| Redundant fourth-power raw certificate (not needed by the reflection reduction, but part of the supplied full object) | WHOLE 983,985, with reduced 933 | All read; complete raw generation and comparison not checked |

There are now **no unread source ranges** in WHOLE or NEW_TRANSFER_AND_SOURCE_CONSUMER. The long raw lines 983,985,987,989 were initially inventoried by prefix and subsequently read completely in the character chunks recorded in READ_LOG.json. The table identifies the exact *unchecked mathematical* scope. Reading the whole printed line is not an independent generation or exhaustive comparison of its coefficient.

At this point no substantive nonzero residual or counterexample to the theorem has been found. The two notation/domain points above do not invalidate the necessary two-origin algebra. Nevertheless **the complete theorem is not certified by this review**, because its indispensable full coefficient identities remain unchecked. In particular the report does not assert A=0 or the constant-plus-two-pole theorem as newly established truth. All physical consequences above are either inherited at the exact accepted scope or conditional on that remaining identity. The P=0 exclusion, general X/N/CB/SC, and all-zero branch stay open.

No mathematical computation was executed. The installed default-tier wrapper admits scripts only beneath the project-root computation directory; this assignment confines every new file to the audit directory. The inspected existing regeneration script writes fixed old output paths and was not run. No path restriction, old-stage seal, resource cap, or requested exposure boundary was bypassed. An author's printed audit or saved PASS was not substituted for independent source-identity reasoning.
