from pathlib import Path
O=Path(__file__).parent
s=(O/"kelvin.md").read_text("utf8")
assert r"+\int_{G_{A_p}}\nabla\chi" in s
(O/"kelvin-01.md").write_bytes((O/"kelvin.md").read_bytes())
s=s.replace(r"+\int_{G_{A_p}}\nabla\chi",r"-\int_{G_{A_p}}\nabla\chi")
s=s.replace("On the physical wall the fluid outward normal is minus the material normal.",r"""On the physical wall the fluid outward normal is minus the material normal. Indeed the integral of the divergence of $\chi(H\nabla\Re U-\Re U\nabla H)$ over this domain equals the shell integral without the minus sign, while its boundary integral is minus the wall integral minus $\mathcal B$.""")
(O/'kelvin.md').write_bytes(s.encode())
