# C009 — hostile source/log/endpoint and summability check

AUTHOR_RESEARCH, responding to the lead's final bounded scrutiny request. A004/A005/A006 were read FULL. This is not independent acceptance. The lead proposed the confocal logarithmic integral; the proof below reconstructs that proposal and supplies the precise dominated-limit argument. It supersedes any need to rely on the informal endpoint-flux passage in C007 or A004.

## Precise scoped statement

For fixed f>0 and a>1, A004's coefficients d_n define a bounded continuous density on the CLOSED focal interval, analytic on its interior. Its full outgoing line potential has angular projection

    w_n(xi)=-(d_n/B_n)H_n(xi), xi>1.

Consequently it realizes the complete actual sound-soft scattered field of that prolate spheroid. Its nonzero analytic density has full focal support. Combining equal original-plane far fields with this support and the OLD confocal exclusion gives injectivity among prolate spheroids whose centers lie on the SAME z-axis, with their symmetry axis the z-axis and incident p=exp(iz). Original k,d are restored by a real similarity with the axis PARALLEL TO d. No claim for arbitrary orientation of the common axis relative to d is justified by this axial source representation.

Hypotheses are those fixed finite parameters, the regular complete angular spectrum, exact outgoing radial solutions, and the fixed smooth exterior Dirichlet estimate. Dependencies are reconstructed below and in C007/C008; the old complete C097 and C106 proofs are explicitly scoped in C010. No numerical asymptotic, interior nonresonance, selected shell multiplicity, endpoint source or hypothesized matched state is introduced.

## 1. Summability before using any source singularity

The construction order can be made noncircular. First construct S_n, P_n, H_n from their ODEs and set d_n=B_n I_n(a)/H_n(a). Their definitions and estimates do not require a previously constructed line density.

The potentially dangerous steps in the estimates check as follows.

1. On a fixed [1,a], the regular radial Volterra equation in tau=arcosh(xi) has double-integral kernel sinh(u)/sinh(s)<=1 for 0<=u<=s. Taking absolute values compares it with the equation for cosh(M tau), M^2=lambda_n+f^2a^2. This pays exp(C_a n) growth and the derivative at the FIXED a>1; no endpoint derivative denominator is taken at a=1.
2. For a fixed X>a and sufficiently large n, lambda_n-f^2X^2>=m(m+1), m=floor(n/2). Positive Volterra iteration gives P_n(X)>=Legendre_m(X)>0. The integral representation of the latter gives the lower bound in A004 by integrating over 0<=theta<=pi/3. Since |I_n(X)|<=sqrt(2) and I_n(X)=I_n(1)P_n(X), one obtains an arbitrary exponential gain by choosing X first. The n threshold and constants may depend on X. This ordering is legitimate and does not claim a parameter-uniform estimate or discard a tail.
3. The outgoing radial flux is f>0. It gives H_n(a)!=0 at every real a>1. At the regular singular endpoint xi=1 a solution with zero logarithmic coefficient is a multiple of the real regular solution; its flux vanishes. Therefore B_n!=0. The Wronskian identity 2B_n=(a^2-1)(P_n H_n'-P_n'H_n)|a has the correct sign and factor: (xi^2-1)H_n' tends to 2B_n while the other term tends to zero.
4. On the fixed spheroid, conormal differentiation of H_n(xi)S_n/H_n(a) is the smooth positive metric multiplier times [H_n'(a)/H_n(a)]S_n. Pullback Sobolev norms are equivalent to those on the sphere. Angular energy/interpolation gives ||S_n||H^(1/2)<=C(1+n)^(1/2), and pairing against S_n gives the lower bound for its negative norm. The bounded exterior DtN, with invertible smooth metric multiplication, therefore bounds the scalar quotient by C(1+n). No lower bound on |H_n(a)| is silently assumed. Exterior uniqueness/Fredholm solvability here imposes no interior-eigenvalue restriction.

Thus |d_n|<=D_M exp(-Mn) for EVERY fixed M>0, with constants for the ONE fixed geometry. Low n, including zeros of I_n(a), cause no difficulty and are absorbed into the constants; no division by I_n(a) occurs.

For the log argument, full smoothness in the eta-coordinate at its degenerate endpoints is more than is needed. A simple sufficient bound avoids that issue entirely. The equation on S2 gives ||S_n||H^2(S2)<=C(1+n)^2, so Sobolev embedding yields ||S_n||infinity<=C(1+n)^2. Therefore sum d_n S_n converges UNIFORMLY on [-1,1], yielding a bounded continuous h. Parseval gives ||h||L2(-f,f)^2=f sum|d_n|^2. The source potential is then defined as an ordinary integral on its full support, with no endpoint atoms. Analyticity on the OPEN interval follows by the scaled local complex ODE estimate proved in C008; endpoint analyticity is neither needed nor presumed.

## 2. Exact uniform logarithmic majorant

For xi>1 and -1<=eta<=1 put x=(f sqrt((xi^2-1)(1-eta^2)),0,f xi eta). Let R(t)=|x-te3|. The endpoint distances are R(f)=f(xi-eta) and R(-f)=f(xi+eta). For -1<eta<1, elementary integration gives

    int_-f^f dt/R(t)
      =log((f-z+R(f))/(-f-z+R(-f)))
      =log((xi+1)/(xi-1))=:L(xi).                    (9.1)

The same formula at eta=+/-1 follows either by its limit or by directly integrating 1/|z-t| outside the segment. Thus it is UNIFORM over the entire angular interval, not merely away from the focal endpoints. Since |exp(iR)|=1 for real x,t,

    |w(xi,eta)| <= ||h||infinity L(xi).              (9.2)

For 0<epsilon=xi-1<1/2, L(xi)/|log epsilon| is bounded by an absolute constant and tends to 1. This controls both angular endpoint regions without a separate flux calculation.

## 3. Interior logarithmic coefficient and dominated projection

Fix -1<eta<1 and t0=f eta. As xi decreases to 1, x approaches t0 e3. Decompose

    w-h(t0)L(xi)
      =int [h(t)-h(t0)] exp(iR(t))/R(t) dt
        +h(t0) int [exp(iR(t))-1]/R(t) dt.          (9.3)

The second integral has modulus at most 2f because |exp(iR)-1|<=R. In the first, fix a small delta>0. On |t-t0|<delta its modulus is at most omega_h(delta)L(xi), where omega_h is the continuity modulus. On the complementary interval, for xi sufficiently close to 1, R(t)>=delta/2, so that portion is bounded independently of xi. Divide by L(xi), first let xi decrease to 1 and then delta decrease to zero. This proves

    w(xi,eta)/log(xi-1) -> -h(f eta).              (9.4)

No pointwise endpoint limit is needed. From (9.2), the left side is uniformly bounded for small epsilon. For each FIXED n, S_n is integrable on [-1,1]. Dominated convergence therefore gives

    lim_(xi down to1) [int_-1^1 w(xi,eta)S_n(eta)deta]
                          /log(xi-1) = -d_n.      (9.5)

This explicitly closes the exchange of angular projection and the singular limit. The unsupported shortcut would have been to project an interior-point expansion without any uniform angular majorant; (9.1)-(9.5) supply what that shortcut lacks. No concentrated endpoint contribution can remain in this limit.

## 4. Radial identification and full physical return

For every xi>1, the integral field is smooth at both prolate poles, solves Helmholtz off its internal line, and is outgoing. Projection onto a FIXED S_n gives the radial ODE. The complete integral has the uniform outgoing far-field expansion of a compact L1 source; r=f xi+O(1/xi) uniformly in eta, so its projected radial solution is outgoing and equals c_n H_n. Equation (9.5) then gives c_n B_n=-d_n. As B_n!=0, this is exactly the coefficient claimed in the statement.

At xi=a the projections are -d_n H_n(a)/B_n=-I_n(a) in EVERY n. Completeness gives w=-p in L2 on the entire wall. Both sides are smooth there because the source is separated from the wall, hence the equality holds on its complete real boundary, including both poles. Exterior uniqueness identifies this explicit integral with the actual scattered field in its OWN exterior. This completes the source representation without invoking the optional thin-tube flux argument or swapping n and the far-field limit.

The compact L1 density also makes its far field exactly int h(t)exp(-ist)dt, entire in s. Combined with the nonzero interior analytic density and full-support proof in C008, equal far fields force equal focal intervals. Only after that reduction does the old complete confocal energy obstruction identify the size parameter. Each physical solution is used on its own exterior; the focal integral supplies an explicitly constructed continuation, not a presumed physical extension through solid.

## Findings, scope and reproduction

No remaining unsupported implication was found in this bounded author reconstruction when the dominated log argument above is included. This does not confer independent acceptance on A004/A005 or freeze a D1 object; those are lead decisions and subsequent evidence gates. The main scope hazard is dropping the incidence/axis alignment. The other dangerous shortcuts are endpoint projection without (9.2), confusing sphere Sobolev control with unproved coordinate endpoint estimates, or demanding unjustified uniformity as f,a vary. The proof above needs none of those shortcuts.

For the broader radial target, the first unproved arrow remains a complete nonspheroidal second same-field wall or a lawful joint construction with an actual paid all-order source bound. B005 was read FULL solely as an AUTHOR shell-sign countertest: its chosen eigenfield has no established original-plane Cauchy identification. It is not a matched pair and is not a premise of the prolate conclusion; its older spectral seed dependencies were not independently reconstructed here.

Reproduce with the exact integral (9.1), continuity split (9.3), dominated projection (9.5), the fixed-n outgoing ODE and the prior all-n coefficient bounds, in that order. All evidence is analytic. There is no numerical or executable mathematical claim, new role, external request, service call or change of route.
