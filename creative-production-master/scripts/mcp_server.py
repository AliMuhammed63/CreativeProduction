"""stdio MCP exposing an explicit project workspace."""
import os,re
from pathlib import Path
from mcp.server.fastmcp import FastMCP
import master
server=FastMCP('Creative Production Master')
workspace=Path(os.environ['CREATIVE_PROJECTS']).resolve(strict=True)
def project(name):
    if not re.fullmatch('[A-Za-z0-9][A-Za-z0-9_-]{0,63}',name):raise ValueError('Invalid project name')
    p=workspace/name
    if p.is_symlink() or (p/'project.json').is_symlink():raise ValueError('Expected local project')
    return p
@server.tool()
def plan_project(name:str)->dict:
    """Validate existing project and return ordered shot timings."""
    return master.plan(master.validate(project(name)))
@server.tool()
def verify_delivery(name:str)->dict:
    """Inspect and fully decode current master."""
    p=project(name);out=(p/master.read(p/'out/current.json')['release']).resolve()
    if not out.is_relative_to((p/'out/runs').resolve()):raise ValueError('Invalid release')
    d=master.read(out/'project.json');return master.check(out/'final.mp4',d,master.plan(d)['frames'],True)
@server.tool()
def render_project(name:str)->dict:
    """Render data-driven local scenes. Custom programs use the local authoring CLI."""
    p=project(name);d=master.validate(p)
    if any(s.get('native') or s['engine'] not in ('offline','ffmpeg','blender') or (s['engine']=='blender' and s.get('source')) for s in d['shots']): raise ValueError('Use local authoring CLI for custom sources')
    return master.run(p,'')
if __name__=='__main__':server.run(transport='stdio')
