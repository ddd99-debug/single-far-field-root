from pathlib import Path
O=Path(__file__).parent
def r(a):return (O/(a+".md")).read_text("utf8")
s="## 3."+r("dense").split("## 3.")[1]
s=s.split("We will work in")[0]+r("square-region")+"The estimate that uses"+s.split("The estimate that uses")[1]
s=s.replace('(L4)','(S2)').replace('D3','S6').replace('D4','S7').replace('D6','S9').replace("nonnegative smooth cutoff","even nonnegative smooth cutoff")
a=r("square")
assert "## 3." not in a
(O/"square.md").write_bytes((a+s).encode())
