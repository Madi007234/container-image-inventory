import argparse,json,pathlib
def review(lines):
    output=[];seen=set()
    for line in lines:
        ref=line.strip()
        if not ref or ref.startswith('#'):continue
        digest='@sha256:' in ref
        tag=ref.rsplit('/',1)[-1].split('@')[0].partition(':')[2]
        output.append({'image':ref,'pinned_digest':digest,'mutable_latest':not digest and tag in ('','latest'),'duplicate':ref in seen})
        seen.add(ref)
    return output
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file');a=p.parse_args();print(json.dumps(review(pathlib.Path(a.file).read_text().splitlines()),indent=2))
