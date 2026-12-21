from pathlib import Path
O=Path(__file__).parent
s=(O/"blocks.md").read_text("utf8")
assert "B_{20S}" in s
(O/"blocks-01.md").write_bytes((O/"blocks.md").read_bytes())
s=s.replace("B_{20S}(P)","B_S(P)").replace("The next radius is $r=S/h$ and $L_i=2L$.","The next radius is $r=S/h$ and $L_i=2L$. Take $h>40$, so the local right inverse at $r$ does have the required old exact cap on $B_{20r}(P)$.")
s=s.replace("The analytic estimates of edge-exact.md give a fixed complex radius in the scaled variables. Use Cauchy and then the change of coordinates.",r"""Apply the analytic estimates of edge-exact.md at $\rho=S/40$, so $B_{20\rho}(P)\subset B_S(P)$. They give a fixed positive complex radius in variables scaled by $\rho$, thus a fixed positive (smaller) radius in variables scaled by $S$. Restoring $S$ weights through degree $2L$ from $\rho$ weights costs at most $40^{2L}$ apart from fixed factors, absorbed into $e^{CL}$ also for the Cauchy estimates of the readings below. Use Cauchy and then the change of coordinates.""")
s=s.replace(r"B_{20r_{i+1}}(P)","B_{r_i}(P)").replace("starts at radius $r_i$.","starts at radius $r_i$. This restores the inductive cap on exactly the stated radius, with no claim of a cap on $B_{20r_i}(P)$.")
assert r"20\rho" in s and "B_{r_i}" in s
(O/"blocks.md").write_bytes(s.encode())
