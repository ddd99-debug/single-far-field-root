from pathlib import Path
import urllib.request,hashlib,json
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1];D=A/"native/generation/data/c153.refs/external";D.mkdir(exist_ok=True)
urls={
 "majda_pnas_1976":"https://www.pnas.org/doi/pdf/10.1073/pnas.73.5.1377",
 "petkov_stoyanov_book47":"https://library.slmath.org/books/Book47/files/petkov.pdf"
}
rows=[]
for name,url in urls.items():
 row={"url":url,"at":datetime.now(timezone.utc).isoformat(),"no_access_control_bypass":True}
 try:
  with urllib.request.urlopen(url,timeout=40) as r:
   b=r.read();row.update({"status":r.status,"final_url":r.geturl(),"content_type":r.headers.get("Content-Type"),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()})
  if b.startswith(b"%PDF"):
   (D/(name+".pdf")).write_bytes(b);row["pdf_saved"]=True
   try:
    import fitz
    doc=fitz.open(stream=b,filetype="pdf")
    (D/(name+".txt")).write_text("\n\n".join(f"PAGE {i+1}\n"+p.get_text() for i,p in enumerate(doc)),encoding="utf8")
    if name.startswith("majda"):
     for i,p in enumerate(doc):p.get_pixmap(matrix=fitz.Matrix(2.2,2.2)).save(str(D/(name+f"_p{i+1}.png")))
    row["extracted_pages"]=len(doc)
   except Exception as e:row["extraction_error"]=str(e)
  else:row["pdf_saved"]=False
 except Exception as e:row["error_type"]=type(e).__name__;row["error"]=str(e);row["retry"]=False
 rows.append(row)
(D/"RECOVERY_001.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf8")
print(json.dumps(rows))
