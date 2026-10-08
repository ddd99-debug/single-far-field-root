# A004 — source-specific failure of an actual hidden-component handoff

Author research only. Terminal lane verdict: CHECKPOINT. This statement is a scoped candidate deduction, not independent acceptance and not the CB/SC terminal theorem.

## Frozen object and hypotheses

Fix k>0, d=e3, p(x)=exp(ik x3) and S(x1,x2,x3)=(-x1,x2,x3). Fix R>0 once. Put

    e(t)=0 (t<=0), e(t)=exp(-1/t) (t>0),
    sigma(t)=e(t)/(e(t)+e(1-t)), eta(s)=2 sigma(4s-2),
    T(s)=2R+(R/8)s, m(s)=(R+T(s))/2, h(s)=(T(s)-R)/2,
    D={x: r=|x|>0, ((r-m(s))/h(s))^2+eta(s)<1}, s=x1/r.

D and SD are real bounded one-sided C-infinity ball-like materials. Each full boundary and own exterior is connected. Let U=p+s_D be the unique actual sound-soft solution on G_D; only s_D is outgoing, with FF4 normalization. Define U_S(x)=U(Sx) only on G_SD.

Their common fluid has exactly two components: H=B_R(0), and an unbounded radial exterior. The inner common wall patches face H; the orbit copies have no common exposed open wall patch. No equality of their actual farfields is assumed.

## Claimed scoped result

There is NO constant nonzero lambda with U_S=lambda U throughout H, including at every Dirichlet resonance of H and without an eigenspace simplicity assumption.

Consequently, on any nonempty open patch J of {r=R, s<-1/2}, an attempted disappearance of a nonzero U coefficient from the H-side row alpha U+beta U_S to the newly exposed material-side row gamma U_S cannot satisfy both value and consistent-normal matching. This remains true for arbitrary complex alpha,beta,gamma with alpha nonzero; bounded rows are NOT normalized to sum1.

The analogous reflected handoff fails as well. This is a precise failure of the displayed original-p transplantation attempt through an actually inaccessible overlap component. It is not a proof that all hidden-component or all finite-orbit transplants fail.

## Limits and first open arrow

The theorem does not prohibit an equal-output pair whose fields are unequal in H, and it does not turn D intersect SD into an admissible final target. It does not classify nonseparable chamber eigengerms. Target-wall closure, no-shared-exposed-wall target geometry and a whole fixed-p matched output have not been constructed.

First open arrow: realize the required FULL actual normal-trace matching on a nonseparable hidden chamber and pay its complete exit with the same fixed-p exterior output. Merely replacing the chamber eigenspace or declaring a boundary density does not pay this arrow.
