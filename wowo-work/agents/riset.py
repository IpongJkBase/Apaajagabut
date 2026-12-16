#!/usr/bin/env python3
"""Agent riset: LangGraph + MCP fetch/filesystem + DeepSeek free Runcomputer.
Pakai: riset.py "topik" [url1 url2 ...]
Tanpa URL: cari via DuckDuckGo html, ambil 3 hasil pertama, fetch via MCP.
"""
import sys,json,os,re,subprocess,urllib.request,urllib.parse
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

class MCP:
    def __init__(self,cmd,env=None):
        e=dict(os.environ); e.update(env or {})
        self.p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=e)
        self.i=0
        self.call("initialize",{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"riset","version":"1"}})
        self.notify("notifications/initialized")
    def _send(self,o): self.p.stdin.write(json.dumps(o)+"\n"); self.p.stdin.flush()
    def notify(self,m): self._send({"jsonrpc":"2.0","method":m})
    def call(self,m,params):
        self.i+=1; self._send({"jsonrpc":"2.0","id":self.i,"method":m,"params":params})
        while True:
            line=self.p.stdout.readline()
            if not line: raise RuntimeError("MCP mati")
            o=json.loads(line)
            if o.get("id")==self.i: return o.get("result",o)
    def tool(self,name,args):
        r=self.call("tools/call",{"name":name,"arguments":args})
        return "\n".join(c.get("text","") for c in r.get("content",[]))
    def close(self):
        try: self.p.terminate()
        except Exception: pass

def search_urls(topic,n=3):
    q=urllib.parse.quote(topic)
    url=f"https://news.google.com/rss/search?q={q}&hl=id&gl=ID&ceid=ID:id"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    xml=urllib.request.urlopen(req,timeout=30).read().decode("utf-8","ignore")
    items=[]
    for it in re.finditer(r"<item>(.*?)</item>",xml,re.S):
        b=it.group(1)
        title=re.search(r"<title>([^<]+)</title>",b)
        link=re.search(r"<link>([^<]+)</link>",b)
        date=re.search(r"<pubDate>([^<]+)</pubDate>",b)
        src=re.search(r"<source[^>]*>([^<]+)</source>",b)
        if title and link:
            items.append(f"{title.group(1)} | {src.group(1) if src else ''} | {date.group(1) if date else ''} | {link.group(1)}")
        if len(items)>=8: break
    return items

def brain(prompt):
    body=json.dumps({"model":"deepseek-v4.1-flash-1214-free","messages":[
        {"role":"system","content":"Kamu agent riset. Tulis laporan markdown bahasa Indonesia, ringkas, hanya dari sumber yang diberikan, sebut URL sumber."},
        {"role":"user","content":prompt}]}).encode()
    req=urllib.request.Request("https://api.runcomputer.id/v1/chat/completions",data=body,headers={"Content-Type":"application/json"})
    add_surrogate_to_request(req,"custom.runcomputer",allowed_hosts=["api.runcomputer.id"])
    with urllib.request.urlopen(req,timeout=120) as r:
        d=read_json_response(r)
    return d["choices"][0]["message"]["content"]

from typing import TypedDict
from langgraph.graph import StateGraph, END
class S(TypedDict):
    topic:str; urls:list; sources:str; report:str; path:str

def n_cari(s):
    return {"urls": s["urls"] or search_urls(s["topic"])}
def n_fetch(s):
    mcp=MCP(["~/workspace/agents/.venv/bin/mcp-server-fetch"])
    parts=[]
    for u in s["urls"][:8]:
        link=u.rsplit("|",1)[-1].strip() if "|" in u else u
        head=u.rsplit("|",1)[0].strip() if "|" in u else u
        try:
            body=mcp.tool("fetch",{"url":link,"max_length":4000})[:4000]
            if "error" in body.lower()[:200] or len(body)<300: body="(isi artikel tidak terambil, pakai judul di atas)"
        except Exception:
            body="(isi artikel tidak terambil, pakai judul di atas)"
        parts.append(f"## Sumber: {head}\nURL: {link}\n{body}")
    mcp.close()
    return {"sources":"\n\n".join(parts)}
def n_tulis(s):
    rep=brain(f"Topik: {s['topic']}\n\nBuat laporan: judul, ringkasan 3-5 poin, kesimpulan, daftar sumber.\n\n{s['sources'][:15000]}")
    return {"report":rep}
def n_simpan(s):
    slug=re.sub(r"[^a-z0-9]+","-",s["topic"].lower()).strip("-")[:50]
    outdir="~/workspace/your_files"
    path=f"{outdir}/riset-{slug}.md"
    mcp=MCP(["npx","-y","@modelcontextprotocol/server-filesystem",outdir])
    mcp.tool("write_file",{"path":path,"content":s["report"]})
    mcp.close()
    return {"path":path}

g=StateGraph(S)
for name,fn in [("cari",n_cari),("fetch",n_fetch),("tulis",n_tulis),("simpan",n_simpan)]:
    g.add_node(name,fn)
g.set_entry_point("cari")
g.add_edge("cari","fetch"); g.add_edge("fetch","tulis"); g.add_edge("tulis","simpan"); g.add_edge("simpan",END)
GRAPH=g.compile()

if __name__=="__main__":
    topic=sys.argv[1]; urls=sys.argv[2:]
    r=GRAPH.invoke({"topic":topic,"urls":urls,"sources":"","report":"","path":""})
    print("URL:",r["urls"]); print("File:",r["path"]); print(r["report"][:800])
