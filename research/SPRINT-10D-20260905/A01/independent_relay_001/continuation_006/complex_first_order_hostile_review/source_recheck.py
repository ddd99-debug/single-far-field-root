"""Read the original Kirsch PDF in memory and retain access metadata only."""
from pathlib import Path
from urllib.request import urlopen
from io import BytesIO
from hashlib import sha256
from datetime import datetime, timezone
import json
from pypdf import PdfReader

url = "https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"
with urlopen(url, timeout=30) as response:
    data = response.read()
    final_url = response.geturl()
digest = sha256(data).hexdigest()
reader = PdfReader(BytesIO(data))
metadata = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "requested_url": url,
    "final_url": final_url,
    "byte_count": len(data),
    "sha256": digest,
    "pdf_pages": len(reader.pages),
    "inspected_pdf_page_indices": [3, 7],
    "corresponding_printed_pages": [83, 87],
    "full_source_saved": False,
    "source_role": "Kirsch fixed-domain shape derivative and its trace convergence",
}
assert len(reader.pages) == 17
assert digest == "626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34"
Path(__file__).with_name("SOURCE_ACCESS_METADATA.json").write_text(
    json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(metadata, indent=2))
for index in [3, 7]:
    print("PDF page index", index)
    print(reader.pages[index].extract_text())
