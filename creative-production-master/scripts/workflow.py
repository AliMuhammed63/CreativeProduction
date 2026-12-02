"""Checkpoint specialist deliveries and invalidate downstream handoffs when sources change."""
import argparse,datetime,json
from pathlib import Path
import master
roles={'direction':('direction.md',[]),'storyboard':('storyboard.json',['direction']),'picture':('project.json',['storyboard']),'sound':('sound.md',['storyboard']),'review':('review.md',['picture','sound'])}
def status(p,state):
    result={}
    for role,(file,parents) in roles.items():
        f=p/file;r=state.get(role,{})
        ready=all(result[n]=='done' for n in parents)
        done=ready and f.is_file() and master.digest(f)==r.get('hash') and all(state[n]['hash']==r.get('parents',{}).get(n) for n in parents)
        result[role]='done' if done else 'ready' if ready else 'waiting'
    return result
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('project',type=Path);a.add_argument('action',choices=['status','complete','note']);a.add_argument('value',nargs='?');args=a.parse_args();p=args.project.resolve();f=p/'handoffs.json'
    with master.studio.lock(p):
        state=master.read(f) if f.exists() else {}
        if args.action=='complete':
            name=args.value;file,parents=roles[name]
            if status(p,state)[name]=='waiting':raise ValueError('Missing prerequisite handoff')
            out=p/file
            if not out.is_file() or not out.stat().st_size:raise ValueError('Missing deliverable '+file)
            if name=='picture':master.validate(p)
            if name=='review' and master.read(p/'out/current.json')['sha256'] not in out.read_text(encoding='utf8'):raise ValueError('Review must cite current MP4 hash')
            state[name]={'hash':master.digest(out),'parents':{n:state[n]['hash'] for n in parents}};master.write(f,state)
        elif args.action=='note':
            if not args.value:raise ValueError('Missing note')
            with (p/'decisions.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps({'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'note':args.value},ensure_ascii=False)+'\n')
        print(json.dumps(status(p,state),indent=2))
