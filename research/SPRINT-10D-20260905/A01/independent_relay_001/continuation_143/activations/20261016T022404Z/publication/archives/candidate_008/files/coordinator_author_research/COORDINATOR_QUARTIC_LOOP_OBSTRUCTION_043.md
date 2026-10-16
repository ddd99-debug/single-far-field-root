# Coordinator focused quartic-loop obstruction candidate043

AUTHOR_RESEARCH, not accepted. Same K, no new uniqueness claim. This is a concrete analytic hostile test of the fixed-original-real-source odd-loop strategy, NOT an assertion that the test pair has equal far fields.

Take r0=1/100, lambda=1-r0^2, D=lambda K. This is a legitimate smooth strictly nested CB geometry containing zero. Let Q={P=0} and Sigma_D={y: (y-v)^2=0 for some v in boundary D}.

Candidate: the component of Q minus Sigma_D containing any real reference-wall point has NO loop with odd winding for q_v for the whole Gamma_D. It suffices to prove the following explicit steps.

1. Write y=x+i eta on Q and t=|eta|<=r0. Expanding P gives
 P(x)=sum_i(6 x_i^2+1)eta_i^2-sum_i eta_i^4,
 grad P(x).eta=4 sum_i x_i eta_i^3.
Hence P(x)>=t^2-t^4>=0, |x|>=rho, rho^2=(sqrt5-1)/2.
Also P(x)<=(6|x|^2+1)t^2 and P(x)>=|x|^4/3+|x|^2-1 imply |x|<1 for t<=r0, since the difference is positive and increasing for |x|^2>=1.
At t=r0, P(x)<=7r0^2, |g|=|grad P(x)|>=2rho>1.5, and |nu.eta_hat|<=2r0^2/rho<3r0^2.

2. Let e be the normalized projection of nu=g/|g| to eta_perp. Then g.e>=2rho sqrt(1-9r0^4)>1.5. The two points v_minus=x-r0 e, v_plus=x+r0 e lie on the REAL incidence circle C_y={v: v.eta=x.eta, |v-x|=r0}.
On the segment |v|<=1.01, Hessian P has norm<15, so
 P(v_minus)<=7r0^2-1.5r0+7.5r0^2< -0.0135.
The scaling to v_minus/lambda moves it by less than1.02r0^2, staying in |v|<1.011 where |grad P|<7. Therefore
 P(v_minus/lambda)< -0.0135+8r0^2<0.
Thus v_minus is in D.
Convexity gives P(v_plus)>=P(x)+r0 g.e>0, so v_plus is outside K and D.
The incidence circle is connected, hence meets boundary D.
Therefore ALL of Q at |Im y|=r0 belongs to Sigma_D. Any Sigma_D-avoiding path in Q from real Gamma_K stays |Im y|<r0.

3. For any such path, the nonempty compact incidence set C_y is a real circle when eta!=0 and the point{x} when eta=0. It varies Hausdorff-continuously, is connected, and is disjoint from boundary D along the path. Its being entirely inside D or entirely outside closure D is locally constant. At the real start it is{x} outside closure D. Thus C_y stays wholly outside closure D along this whole component, and q_v(y) never vanishes for ANY v in closure D, including its interior; do not omit this argument.

4. For a loop in that component, winding n(v) of q_v is continuous/integer on the connected closure D, hence constant. For v=0,
 Re q_0(y)=|x|^2-|eta|^2 >=rho^2-r0^2>0,
so n(0)=0. Therefore n(v)=0 for EVERY v on Gamma_D. No desired odd loop exists for this exact legitimate nested geometry.

Audit the elementary constants, connectedness argument at eta=0, and component language. No physical same-data realization is asserted, no entire inverse/unknown norm is assumed. This would rule out the proposed universal fixed-real-source odd-loop strategy on this test geometry, not T_Q1, actual continued-germ transport with MOVED sources, or the possibility of uniqueness by another route. It is more specific than observing that the direct Y legs hit sources. If already covered by your current calculation, consolidate rather than count twice. Preserve your pending proof/failed attempts; freeze only if complete and resources permit.

