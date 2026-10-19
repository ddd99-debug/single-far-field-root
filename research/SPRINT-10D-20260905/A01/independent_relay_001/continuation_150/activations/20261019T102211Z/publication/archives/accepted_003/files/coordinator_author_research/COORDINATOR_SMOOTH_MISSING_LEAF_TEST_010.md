# Smooth positive-frequency countertest to a missing-leaf inference

AUTHOR_RESEARCH, exact analytic mechanism test. No original Q-zero condition, original plane wave, real-obstacle response, radiation condition or physical same-data counterexample is asserted. This strengthens the test in note009: finite endpoint smoothness alone also does not fill the missing leaf.

Fix k>0 and a_star with Re a_star>0. On T put

phi=b+s^2/a, H(phi)=exp(-1/sqrt(phi)), c=k^2/4.

Here Re phi>0. Indeed for a=A+iC and s=u+iv,

Re(s^2/a)=[A(u^2-v^2)+2Cuv]/(A^2+C^2)>=-v^2/A,

so Re phi>=Re b-(Im s)^2/Re a>0. All square roots use their right-half-plane branches.

Let I^0 H=H and I^n H be the n-fold primitive with zero limit at 0, taken in the right half-plane. It can be defined along the radial segment from 0. Holomorphic uniqueness and path independence follow either by differentiating that integral or taking primitives on this simply connected domain and using the flat limit. For n>=1,

I^nH(phi)=1/(n-1)! integral_0^phi (phi-z)^(n-1)H(z) dz.

Define the full, untruncated function

W(a,phi)=sum_(n>=0) [-c(a-a_star)]^n I^nH(phi)/n!,
V(a,b,s)=a^(-1/2)W(a,b+s^2/a).

On compact subsets, |I^n H(phi)|<=|phi|^n sup_(0<=t<=1)|H(t phi)|/n!, so the series and its derivatives converge normally. Since partial_phi I^nH=I^(n-1)H, termwise differentiation gives W_(a phi)=-c W. A direct complete chain rule gives

(4 partial_a partial_b+partial_s^2+k^2)V
=a^(-1/2)(4 W_(a phi)+k^2 W)=0.

Thus V is an exact positive-frequency Helmholtz field on T, not a formal or finite expansion.

For Re phi>=0, phi!=0, the principal root satisfies Re(1/sqrt(phi))>=1/sqrt(2|phi|). Hence H and every fixed derivative are bounded by a power of |phi|^-1 times exp[-1/sqrt(2|phi|)], and tend to zero faster than any power. The displayed integral bound gives the same flatness to I^nH; normal convergence on a compact a-disc permits all finite a/phi derivatives. Composing with phi and a^(-1/2), whose derivatives are bounded near a_star!=0, proves that all finite derivatives of V from T have zero limits at the missing leaf (a,0,0). This is smooth endpoint behavior, not analytic continuation.

The primitives extend holomorphically to the slit phi-plane C minus (-infinity,0], using the same radial integrals; on each compact angular subregion the endpoint integrals converge uniformly. For every nearby fixed-t shifted-foot leaf

(a,b,s)=(2h-i u,i u,v), u,v real, Re h>0,

phi=i u+v^2/a is in the right half-plane when v!=0, and is nonzero purely imaginary when v=0,u!=0. It therefore lies away from the slit. V has a compatible full ambient germ at every such leaf except u=v=0, and along every compact positive-h segment there.

At a=a_star,s=0, V=a_star^(-1/2)H(b), because every n>=1 term vanishes. It has no holomorphic continuation across b=0: all one-sided derivatives are zero while H is nonzero on the positive axis. Consequently no full ambient germ exists at (a_star,0,0), despite the full PDE, smooth incoming endpoint and all the neighboring fixed-direction leaf charts.

The actual original Q-zero data are precisely NOT supplied by this example. Any successful original-quartic bridge must still use those data or pay the complete Hartogs figure; the example does not rule such a bridge out. It does rule out an inference based only on the three properties just tested. It is not an accepted C150 source theorem and changes no Xi or physical source.
