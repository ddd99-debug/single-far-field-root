"""Use the pinned Lake environment in formal/Scattering."""
from pathlib import Path
import os, sys, subprocess, tempfile, shutil, hashlib

names = ["Illumination", "PositiveKernel", "BeamDensity", "UniformSynthesis", "BeamAssembly"]
extra=["SourceOrders","DirectionalPDE","JetEquation","JetChart","AxialFields","ArrayCorrections","WallCorrection","ResonantRepair","WallFamily"]
here = Path(__file__).resolve().parent
project = here.parent

if "--inside" not in sys.argv:
    subprocess.run(["lake","env",sys.executable,"-B",str(Path(__file__).resolve()),"--inside"],
                   cwd=project,check=True)
    sys.exit(0)
env = os.environ.copy()
paths = [os.path.abspath(p) for p in env["LEAN_PATH"].split(os.pathsep) if p]
with tempfile.TemporaryDirectory(prefix="beam-replay-") as d:
    work = Path(d)
    env["LEAN_PATH"] = os.pathsep.join([d]+paths)
    def run(*cmd):
        print(" ".join(cmd),flush=True)
        subprocess.run(list(cmd),env=env,cwd=d,check=True)
    run("lean","--version")
    for n in names+extra+["InspectCombined"]:
        source=(here.parent/"illumination" if n in names else here)/(n+".lean")
        shutil.copyfile(source,work/source.name)
        print(hashlib.sha256(source.read_bytes()).hexdigest(), source.name, flush=True)
        if n != "InspectCombined":
            run("lean","-o",n+".olean",source.name)
    run("leanchecker","-v",*extra)
    print("PASS independent source and wall kernel replay.",flush=True)
    print("Checking the unconditional theorem independently",flush=True)
    sys.exit(subprocess.run(["lean","InspectCombined.lean"],env=env,cwd=d).returncode)
