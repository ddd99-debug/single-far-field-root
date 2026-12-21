# Closing the parabolic case when the positive deviations are sufficiently small

## 1. Extension at an unknown leading order

Keep the visible orthogonal full circular seam with smooth graph of (PC1). Assume a hypothetical physical mirror match. Write $H_\theta(u)=H(u,\theta)$. In **every** nonempty open arc $I$ of the seam there is a smaller nonempty open arc $I'$ on which all $H_\theta/u^2$ extend as in (NC1), with common bounds and a common disk. There is no prescribed pressure or order hypothesis here.

To see this take a single real component of the total, say the real part. It is nonzero by the incident wave. Among transverse coefficients as functions on $I$ take the least degree $j$ with a coefficient not identically zero. If there were none, all angular derivatives would also vanish at every interior point, contrary to boundary nonflatness. The leading term in the unweighted field is $p(\theta)\Im (u+ia)^j$, by the same leading equation used above. This is also the leading term of the reflected real component $Y$, by the match. Restrict to an arc with compact closure in $I$ where $|p|\ge c>0$. Apply the normal continuation proof above, now using derivative bounds through $j+3$, available from smoothness on a uniform tube. Its Taylor calculation with $a=u^2 z$ gives
$$
       u^{-j-1}Y(u,u^2 z;\theta)
                 = j p(\theta) z+B_j(\theta)+O(|u|).
$$
Indeed all orders below $j$ vanish and the pure normal term of degree $j$ is zero. All terms of degree $j$ with two or more tangential factors cost at least two further powers. To use Taylor's formula one can integrate the derivative of each partial derivative on the parabolic path, or Taylor expand in its real parameter from zero with derivatives through $j+2$. For the latter the derivative of the first coordinate is $u$ and the two possible nonzero derivatives of the second coordinate have size $O(|u|^2)$, giving a remainder of order $j+2$. Rouché as in (NC2) gives the assertion.

## 2. From angular agreement on an arc to the entire collar

Assume there is a nonempty open arc $I$ such that for **every pair** of angles there, the difference $H_\theta-H_\varphi$ on the positive side either

* has positive zeros approaching zero with divergent sum of first powers weighted by orders, or
* is bounded in modulus for all sufficiently small $u>0$ by $\exp[-\omega(u)/u]$ with $\omega(u)\to\infty$.

The choices, including rates, may vary by pair. Identity on a positive germ counts. By §1 and the half-plane arguments of (NC1), the graph is independent of angle for $0<u<\delta$ on $I'$ with a common $\delta$. This conclusion also follows if we start with an exactly rotational germ on just an open arc.

In a match the reflected field vanishes on the whole positive graph and is analytic in the open tube $0<u<\delta,\ |a|<c_1u$ for a fixed small $c_1>0$, with all graph points in that tube. It solves the equation in the reflected fluid there. Fix $u$ and consider the real part $V(a,\theta)$ of that reflected field as a function of these last two real variables. Except for $u$ in a set with empty interior this is not identically zero, since otherwise an open subset of the reflected fluid would have vanishing real total. At this $u$, let $a_0$ be the common graph value on $I'$. Analyticity gives $V(a_0,\theta)=0$ for all $\theta$. Write
$$
              V=(a-a_0)^m V_0,\qquad V_0(a_0,\cdot)\not\equiv0
$$
using the first non-identically-zero derivative on the angular circle. The quotient is analytic near that circle. If the smooth graph were to leave $a_0$, take a boundary point of the interior of the angular set where it is $a_0$. All derivatives there of the graph difference vanish. There are also approaching open intervals of disagreement, on which $V_0(H(u,\theta),\theta)=0$. All derivatives of this smooth composition vanish at the boundary point by continuity. Thus the analytic function $V_0(a_0,\cdot)$ is flat there, a contradiction. The circle is connected, so the graph is constant at that $u$. Continuity fills in exceptional $u$. No smooth-branch choice at a singular analytic zero was assumed.

If the whole-circle accessibility in **normal-modes** holds, (NM1) and then (PA1) apply. Thus a match under the arc hypothesis already requires the complete transverse Taylor series of **every** meridian to be that of the same paraboloid.

## 3. Boundedness, another contact, or a necessary flat defect

In addition suppose there is **no further wall meeting in $x>0$**, and retain accessibility. Write $H_{\rm par}$ for the analytic graph of (PA1) at the seam. Under the arc hypothesis, a match requires the common positive profile to differ from $H_{\rm par}$ by a nontrivial **flat** function. Its positive zeros have finite sum of first powers with multiplicity, after possibly shrinking the interval. Nor can the difference be bounded for all sufficiently small $u>0$ by $\exp[-\omega(u)/u]$ with $\omega(u)\to\infty$.

Indeed the zero or fast-decay tests would imply equality on a positive germ by §1 and (NC1). We show why even an exact open parabolic germ is impossible. Let $\mathcal S$ be the connected analytic surface $\rho^2=b^2+2bx,\ x>0$. Consider its relatively open set of local coincidence with $\partial A$ on which the points belong to $G_{MA}$ and the local fluid side of $A$ is in the unbounded common component. It is nonempty by the germ and local opening. At a limit point on $\mathcal S$ the wall $\partial A$ still passes through, and the point belongs to $G_{MA}$ by the no-meeting assumption and the approach from that fluid. A sufficiently small neighborhood in $G_{MA}$ is split by the smooth wall, with the own fluid side connected and hence still in the unbounded common component. The real part of $U_{MA}$ therefore vanishes on the local wall. It is real analytic and is not identically zero there as an ambient function. It also vanishes on the local analytic surface $\mathcal S$ by continuation from open coincidences. In local analytic coordinates flattening $\mathcal S$, the other smooth wall is a graph tangent to it with flat difference at the limit point. Factor out the largest common power of the normal coordinate as in §2, this time with two tangential variables. If open sets of graph disagreement approached the point, all derivatives of the analytic quotient restricted to the plane would vanish there, impossible. Thus the coincidence set in question is relatively closed. It would contain all of $\mathcal S$, contrary to boundedness.

One consequence is a physical exclusion requiring **only one angular patch of wall information**. On a nonempty open arc suppose all the graph Taylor coefficients in $u$ are independent of $\theta$ and at each of its angles the positive transverse Taylor errors are bounded, for every $N\ge1$, by
$$
          C^{N+1}[N!(\log(e+N))^N]^{1/2} u^N .                    \tag{PA10}
$$
The constant and interval may depend on the angle. Under the same global hypotheses far fields cannot agree. Indeed optimizing as after (NC2) first gives the pair condition of §2. Under equality the common Taylor coefficients must then be those of the analytic $H_{\rm par}$. Applying the estimate again against this comparison gives the impossible fast decay in §3. No pressure nondegeneracy, series convergence, assumed reflection jets, or second-phase ansatz is used in this exclusion. In fact the same reasoning works with any fixed exponent strictly less than one in place of $1/2$.

For the scope of this result, start with the smooth radial body $a_{\rm rad}=b\exp(v)$, $v$ the $x$ coordinate of the unit radial vector. Its mirror has strictly smaller radial extent for $v>0$, its only seam is the one in the theorem, and the exterior diagonal is free up to infinity. Locally $u$ increases with $v$, with positive derivative at zero, and changing the radial function in a small seam tube is equivalent to changing the smooth graph $H$ there. In this chart replace the graph near zero on both sides by
$$
               H_{\rm par}(u)+\varepsilon e^{-1/u^4}\cos\theta
$$
with the flat part zero at the origin and a smooth transition to the old graph outside. The change is small in $C^1$ for a narrow enough tube, since the two unperturbed graphs have matching first jets and the cutoff derivative is $O(1/\text{width})$. Thus radial projection is still a diffeomorphism (also directly by monotonicity of the radial angle for each meridian), and the linear strict crossing survives throughout the tube. There is still only one intersection, and the radial body and its exterior are connected with one embedded smooth boundary. Arbitrary sufficiently small smooth changes away from the seam preserving these conditions are allowed. Condition (PA10) follows from analyticity of the comparison and $\sup_{u>0}u^{-N}e^{-1/u^4}=(N/(4e))^{N/4}$. Such a wall need have no rotational positive germ and its entire formal symmetric recursion still admits the local separated jets in the preceding chapter, for every cosine order. This illustrates the difference from finite-jet obstructions and from requiring an analytic or rotational positive germ. It is not a claim of disjointness from all earlier physical exclusions. In particular the assertion here concerns only the specified arc and global hypotheses, not arbitrary mirror pairs or general CB.
