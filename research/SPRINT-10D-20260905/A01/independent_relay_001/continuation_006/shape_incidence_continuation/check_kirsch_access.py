"""Read the public primary PDF in memory; retain only access metadata and hashes."""
import hashlib
import io
import json
import argparse
from pathlib import Path
from datetime import datetime,timezone
import urllib.request
from pypdf import PdfReader

source="https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output",default="SOURCE_ACCESS_20260908.json")
args=parser.parse_args()
if Path(args.output).name != args.output:
    raise ValueError("Output must be a simple filename")
destination=Path(__file__).resolve().parent/args.output
if destination.exists():
    raise FileExistsError("Preserve existing source evidence")
with urllib.request.urlopen(source,timeout=30) as response:
    data=response.read()
    final_url=response.geturl()
    status=response.status
reader=PdfReader(io.BytesIO(data))
pages={i:reader.pages[i].extract_text() for i in range(2,9)}
record={
    "accessed_at_utc":datetime.now(timezone.utc).isoformat(),
    "source_url":source,"final_url":final_url,"http_status":status,
    "pdf_bytes":len(data),"pdf_sha256":hashlib.sha256(data).hexdigest(),
    "pdf_page_count":len(reader.pages),
    "extracted_zero_based_page_indices":list(pages),
    "printed_page_numbers":[82,83,84,85,86,87,88],
    "page_text_sha256":{str(i):hashlib.sha256(t.encode("utf-8")).hexdigest()
                        for i,t in pages.items()},
    "full_pdf_saved":False,"full_text_saved":False,
    "scope":"Primary source access evidence only; no theorem certification.",
}
destination.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
print(json.dumps(record,indent=2))
for index,content in pages.items():
    print("\nPDF zero-based page",index)
    print(content)
