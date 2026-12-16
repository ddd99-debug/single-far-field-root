# N341. No one-sided loss in an entire regular neighborhood of a transverse double mark

Work in the true one-sheet case $D=\mathbb C\setminus L$, $L$ a full nondegenerate continuum in the interior of the signed inner body, with the actual two-entry profiles of NRS-7,8. Take an ordinary joint incidence $(a,c)$ with an ordinary mark $A$ over $a$ and $B$ over $c$. In particular the three analytic germs are genuine, with identities holding together under continuation. We use the following assumptions at a limiting state.

* The initial low arguments $a,c$ tend to distinct points of $L$, the two marks to finite points in $D$. Use small separated test neighborhoods for adjacent arguments, on actual determinations, with the analytic memories on buffered tests as in NBR43-1. Include fixed choices of sign at the anchors and in the regular terms. Work in a small state neighborhood, with bounds on slightly larger test disks and on the finite data. Limits of states on smaller test disks are taken locally uniformly, equivalently by working with slightly smaller area norms.
* With $W(a,A)=0$, $\widetilde W(c,B)=0$ the two ordinary zero identities, write $p=W_t(a,A)$, $q=\widetilde W_t(c,B)$, differentiating on the ordinary slot; include the two pressures of the ordinary marks. Using the weights of NBR43, the genuine joint differential reads
\[
        C\,da-p\,dA=\theta(D_1\,dc-q\,dB),\qquad \theta\ne0 .        \tag{1}
\]
Here $C,D_1$ are the analytic residual columns after cancellation of the free low derivatives. Require all three determinants
\[
               \det(C,p),\quad\det(D_1,q),\quad\det(p,q)              \tag{2}
\]
nonzero at the limiting state. They are nonzero a.s. at the ordinary limits in the direct transverse situation of NBR43-3 §§1–3. One may also just use the explicit assumptions (1)–(2). This note concerns a single transverse step with two actual ordinary marks.

There is a fixed smaller state neighborhood in which for every sequence of such true germs
\[
        \operatorname{dist}(a,L)\to0
              \quad\Longleftrightarrow\quad
        \operatorname{dist}(c,L)\to0 .                              \tag{3}
\]
In particular this is not only an almost sure assertion on terminal trajectories. It concerns points of the simultaneous true germs in the prescribed regular state neighborhood, not arbitrary states of the abstract control system.

## 1. Uniform equations

Here is the precise local control used below. Write $F,G$ for the two-entry low inputs at fixed anchors. Each of the two ordinary identities determines its own input from its low coordinate, mark and analytic memories. The memory increments at independent test points are bounded analytic columns times the input times the corresponding low differential. These statements follow from the integral formulas of NBR43-1 §1 with the genuine weighted coefficient $k^2/4+1/(4(a-c)^2)$, on each of the finitely many charts. In particular,
\[
     dF=-Q_a\,da-p\,dA,\qquad dG=-Q_c\,dc-q\,dB .
\]
All $C,D_1,Q_a,Q_c,p,q$ are analytic in these states on buffers, with no free derivatives left. They include the regular incident and sine contributions. Equation (1) was obtained by substitution in the joint differential, with $F,G$ both eliminated by the ordinary identities.

There are three useful sets of drivers.

1. For $(c,G)$ solve for $dB$ by one nonzero entry of $q$ and for $da,dA$ by the left matrix in (1).
2. For $(a,F)$ reverse the roles.
3. For $(a,c)$ solve for $dA,dB$ by the last determinant in (2).

In each case adjoin all memory increments and the ordinary input expressions. The resulting analytic ODEs have bounded coefficients and Lipschitz bounds on a fixed smaller ball. Identities not used to solve the systems continue on the actual germs. Our argument does not use path independence for arbitrary free controls. Boundedness on larger test disks gives sequential compactness of initial states on smaller disks by Montel and finite data. There can be fixed finite reductions of the buffers in passing to a limit. The memory evolution evaluates the driving inputs and fixed kernels with bounded operators on the working test spaces; no evolution by unbounded differentiation of a memory at all its test arguments is needed.

Use the following consequence of the third system. There is a uniform $r>0$ such that on any **limiting** solution with $a$ constant, parametrized by $c$ on an ordinary open disk, $G$ determined by its ordinary identity extends to the disk of radius $r$ centered at the starting $c$. Indeed (1) with $da=0$ now determines both ordinary variations, and the regular state ODE with driver $dc$ is analytic with uniform existence radius by Picard iteration. If $G$ was the actual input, this is impossible when $c$ is closer than $r/2$ to $L$ in the chosen small material neighborhood. Approach a nearest point of $L$ on a straight segment inside the disk. Transfer the anchoring back by the rectangular equation as in NRS-4. The true opposite profile would extend through an interior missing point, contradicting the definition of the first inward domain. This test uses in an essential way $\det(p,q)\ne0$.

## 2. Compactness at an ordinary second slot

Take the neighborhoods of the two low coordinates sufficiently small relative to $r$ above, and use fixed inner state buffers throughout. Suppose $a_n\to a_*\in L$ while $c_n\to c_0\in D$. Pass to converging initial states and fixed determinations. At $c_0$ the true driver $G$ is analytic on a fixed disk about $c_0$. Its determination there is fixed after subselection, since the anchored cosine in this one-sheet situation has only the two signs. Use driver 1 in §1 to obtain solutions on a whole smaller disk of fixed radius (now possibly depending on $c_0$), converging to the solution from the limiting data. The solutions agree as germs with the original lifts. This follows by uniqueness from a regular point; alternatively (1) forces any parametrized germ with these drivers to factor through the local analytic solution even at ramification. The unused identities hold throughout the smaller disk by the identity theorem.

Each $a_n(c)$ stays in $D$. In fact before first contact the ordinary mark remains ordinary and the continued $F$ is actual by uniqueness. At contact the continued $a_n$ is a nonconstant holomorphic function with finite local degree. On a small punctured disk at its alleged missing value it therefore continues the actual first input along arbitrary paths by the local inverse elements. NBR43-1 §3 gives the contradiction: transfer to the first inward profiles by the mixed equation, yielding a whole punctured disk inside $D$, impossible for the nondegenerate continuum. This use of maximality is local in the material interior. All equations are continued on genuine determinations, and no boundary regularity of $L$ is being used.

The limiting holomorphic map takes $c_0$ to $a_*\in L$. Since every $a_n$ omits $a_*$, it must be the constant $a_*$ by Hurwitz. But the resulting limiting solution has the true $G$ on an ordinary disk and the forbidden extension of §1. This contradiction proves one direction of (3). The second driver proves the other.

## 3. Local finiteness

There is a useful strengthening of (3). Over a compact set of ordinary second arguments only finitely many simultaneous normalized germs in this neighborhood occur at each second argument, with a uniform bound when local degrees are counted. Indeed (3) keeps the first arguments in an ordinary compact set, both ordinary marks being already compact. Use the closed analytic joint zero set on this compact box with its fixed turns. There are no vertical retained components and each local projection is finite by local analytic parametrization. The marks are simple by (2). Cover by finitely many such buffered charts. In particular a converging sequence of inverse states over a fixed ordinary second position has only finitely many possible underlying genuine projected germs, irrespective of the length of their earlier histories.

The condition (3) supplies no quantitative comparison of the two distances near their joint loss, nor does it assert that an approaching trajectory must remain in the prescribed regular neighborhood.
