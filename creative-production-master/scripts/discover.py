"""Public GitHub discovery and commit snapshots without installing third-party code."""
import argparse,csv,json,urllib.parse,urllib.request,datetime
from pathlib import Path
import master
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Creative-Production-Master','Accept':'application/vnd.github+json'})
    with urllib.request.urlopen(req,timeout=15) as r:return json.load(r)
def inspect(repo):
    if not master.re.fullmatch(r'[\w.-]+/[\w.-]+',repo):raise ValueError('Expected owner/repo')
    base='https://api.github.com/repos/'+repo
    metadata=fetch(base);commit=fetch(base+'/commits/'+urllib.parse.quote(metadata['default_branch'],safe=''))
    return {'repo':repo,'url':metadata['html_url'],'revision':commit['sha'],'archived':metadata['archived'],'license_hint':(metadata.get('license') or {}).get('spdx_id')}
if __name__=='__main__':
    p=argparse.ArgumentParser();mode=p.add_mutually_exclusive_group(required=True);mode.add_argument('--find');mode.add_argument('--repo');mode.add_argument('--catalog',action='store_true');p.add_argument('--out',required=True,type=Path);a=p.parse_args()
    if a.out.exists():raise FileExistsError(a.out)
    if a.repo:rows=[inspect(a.repo)]
    elif a.find:rows=[{'repo':x['full_name'],'url':x['html_url'],'description':x['description']} for x in fetch('https://api.github.com/search/repositories?'+urllib.parse.urlencode({'q':a.find+' archived:false','per_page':10}))['items']]
    else:
        with (master.ROOT/'references/catalog.tsv').open(encoding='utf8') as f:rows=list(csv.DictReader(f,delimiter='\t'))
    master.write(a.out,{'date':datetime.datetime.now(datetime.timezone.utc).isoformat(),'results':rows})
