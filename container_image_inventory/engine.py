import re
from collections import defaultdict
DIGEST=re.compile(r"sha256:[0-9a-f]{64}$")
def parse(ref):
    if not isinstance(ref,str) or not ref or any(c.isspace() for c in ref):raise ValueError("Invalid image reference")
    image,sep,digest=ref.partition("@")
    if sep and not DIGEST.fullmatch(digest):raise ValueError("Invalid sha256 digest")
    last=image.rsplit("/",1)[-1];tag=last.rpartition(":")[2] if ":" in last else ""
    name=image[:-(len(tag)+1)] if tag else image
    if not name or name.endswith("/"):raise ValueError("Missing image name")
    return name,tag,digest
def analyze(data):
    rows=[];versions=defaultdict(set);seen=set()
    for service in data["services"]:
        name=service["name"]
        if name in seen:raise ValueError("Duplicate service name")
        seen.add(name);image,tag,digest=parse(service["image"]);versions[image].add(digest or tag or "latest")
        flags=[]
        if not digest:flags.append("digest not pinned")
        if not digest and tag in ("","latest"):flags.append("floating tag")
        if not service.get("owner"):flags.append("missing owner")
        rows.append({"service":name,"image":image,"tag":tag or "implicit latest","digest_pinned":bool(digest),"owner":service.get("owner",""),"flags":flags})
    for row in rows:
        if len(versions[row["image"]])>1:row["flags"].append("multiple versions in inventory")
        row["flags"]="; ".join(row["flags"]) or "none"
    count=sum(r["flags"]!="none" for r in rows)
    return {"summary":"Local image inventory policy review, not a vulnerability scan.","rows":rows,"metrics":{"unpinned_images":len({row["image"] for row in rows if not row["digest_pinned"]}),"services":len(rows),"pinned":sum(r["digest_pinned"] for r in rows),"actionable":count},"actionable":count}
