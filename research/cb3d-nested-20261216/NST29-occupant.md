# NST29. The predictor can use just the occupant indicator

Take the additional N217 selection at both levels of NST29-predict. Let $E_m$ be the set of angles of the $X$ disk with at least one genuine high mark at contact and $\alpha'_m=|E_m|/(2\pi)=\alpha_m+O(m^{-c})$. Put
\[
 U_m(z)=\int_{E_m}\frac{e^{it}+z}{e^{it}-z}\,\frac{dt}{2\pi},
 \qquad V_0=\log m+s_m-\log c_0,\quad c_0=B'(0).
\]
The full conclusions (1), (3), (4) and (5) of NST29-predict still hold with
\[
 \mathcal V(x)=V_0 U_m(Z(x)),\qquad
 P_m(x)=\exp[-V_0 U_m(Z(x))].
\]
Use this new $\mathcal V$ also in the history factor $\lambda$. Here $A$ may equal the full initial event except for a power-small set. In particular the squared phase error restricted to $D$ is bounded by $C v\,\Pr_*({\cal R})+O(m^{-c})$.

Indeed by N217 the initial mark misses the smaller rectangle only at power-small probability, since excess counts over one are power small by NFA28-gap, and $m=Ln$. At a later contact with a high, apart from power-small cost the unique mark obeys $|\Im(Y/m)|=a_0+O(m^{-0.06})$. Hence
\[
      \log|B(Y/m)|=O(m^{-0.06})
\]
by bounded derivatives uniformly near both banks, including large real parts. There $|Y|\gtrsim m$, so the exterior Green expansion and (2) of NST29-predict give $\Re L(Y)=V_0+O(m^{-0.06})$. The exceptional angular law costs at most a power after weighting by the earlier count as in (3) of NST29-predict. On a joint loss $D$ the argument there applies verbatim. This proves (3) there and thus all the stated consequences.

For this predictor the analytic disk function $p(z)=\exp(-V_0 U_m(z))$ has
\[
       -\log|p(z)|\ge V_0\alpha'_m \frac{1-|z|}{1+|z|}.
\]
On every open arc disjoint from $E_m$ up to a null set its boundary angular speed at an interior point $\theta$ is
\[
 \frac{d}{d\theta}\arg p(e^{i\theta})
       =\frac{V_0}{2}\int_{E_m}
            \csc^2\big((\theta-t)/2\big)\,\frac{dt}{2\pi}
       \ge\frac{V_0\alpha'_m}{2}\sim\frac{f_m}{2}\to\infty .
\]
The lower bound in the disk follows directly from the Poisson kernel. For the derivative differentiate the imaginary boundary kernel $\cot((\theta-t)/2)$ away from the essential support of the indicator. No open arc covering any given portion of the no-high set is assumed. These are statements about the analytic predictor. The rare-event comparison for phases supplies no corresponding differentiability or angular speed for the actual joint correspondence.