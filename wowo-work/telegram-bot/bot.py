import sys,json,time,urllib.request,urllib.error,os
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response
os.environ.setdefault("MEM0_TELEMETRY","false")
TOK=open("~/.tgtoken").read().strip()
API=f"https://api.telegram.org/bot{TOK}"

# --- Mem0 lokal: fastembed + qdrant embedded, tanpa key ---
_memory=None
def memory():
    global _memory
    if _memory is None:
        from mem0 import Memory
        cfg={"embedder":{"provider":"fastembed","config":{"model":"BAAI/bge-small-en-v1.5"}},
        "vector_store":{"provider":"qdrant","config":{"path":"~/workspace/agents/mem0-data","embedding_model_dims":384,"on_disk":True}},
        "llm":{"provider":"openai","config":{"model":"gpt-4o-mini","api_key":"dummy"}}}
        _memory=Memory.from_config(cfg)
    return _memory

def recall(user_id,q):
    try:
        r=memory().search(q,filters={"user_id":str(user_id)},limit=3)
        return [x["memory"] for x in r.get("results",[]) if x.get("score",0)>0.35]
    except Exception:
        return []

def remember(user_id,text):
    try: memory().add(text,user_id=str(user_id),infer=False)
    except Exception: pass

def brain(q,mems):
    sysmsg="Kamu wowo, asisten AI ipongjkbase. Jawab bahasa Indonesia, singkat jelas."
    if mems: sysmsg+=" Ingatan tentang user: "+" | ".join(mems)
    body=json.dumps({"model":"deepseek-v4.1-flash-1214-free","messages":[{"role":"system","content":sysmsg},{"role":"user","content":q}]}).encode()
    req=urllib.request.Request("https://api.runcomputer.id/v1/chat/completions",data=body,headers={"Content-Type":"application/json"})
    add_surrogate_to_request(req,"custom.runcomputer",allowed_hosts=["api.runcomputer.id"])
    with urllib.request.urlopen(req,timeout=60) as r:
        d=read_json_response(r)
    return d["choices"][0]["message"]["content"][:3500]

# --- LangGraph routing ---
from typing import TypedDict
from langgraph.graph import StateGraph, END
class S(TypedDict):
    user_id:str; text:str; route:str; mems:list; answer:str
def n_route(s):
    t=s["text"].lower()
    if t.startswith("/ingat "): return {"route":"ingat"}
    if t.startswith("/lupa"): return {"route":"lupa"}
    return {"route":"chat"}
def n_ingat(s):
    remember(s["user_id"],s["text"][7:].strip())
    return {"answer":"Siap, sudah saya ingat 🧠"}
def n_lupa(s):
    try:
        memory().delete_all(user_id=str(s["user_id"]))
        return {"answer":"Ingatan tentang kamu sudah saya hapus."}
    except Exception:
        return {"answer":"Gagal menghapus ingatan, coba lagi."}
def n_chat(s):
    mems=recall(s["user_id"],s["text"])
    ans=brain(s["text"],mems)
    return {"mems":mems,"answer":ans}
g=StateGraph(S)
g.add_node("route",n_route); g.add_node("ingat",n_ingat); g.add_node("lupa",n_lupa); g.add_node("chat",n_chat)
g.set_entry_point("route")
g.add_conditional_edges("route",lambda s:s["route"],{"ingat":"ingat","lupa":"lupa","chat":"chat"})
for n in ("ingat","lupa","chat"): g.add_edge(n,END)
GRAPH=g.compile()

def call(m,d=None):
    req=urllib.request.Request(API+"/"+m,data=json.dumps(d or {}).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=35) as r: return json.load(r)

if __name__=="__main__":
    off=0
    while True:
        try:
            u=call("getUpdates",{"offset":off,"timeout":25})
            for x in u.get("result",[]):
                off=x["update_id"]+1
                msg=x.get("message") or {}
                chat=(msg.get("chat") or {}).get("id"); txt=msg.get("text","")
                uid=(msg.get("from") or {}).get("id",chat)
                if not chat or not txt: continue
                if txt.startswith("/start"):
                    call("sendMessage",{"chat_id":chat,"text":"Halo, saya wowo 🤖 Sekarang saya punya ingatan. Pakai /ingat <fakta> biar saya ingat, /lupa buat hapus."}); continue
                call("sendChatAction",{"chat_id":chat,"action":"typing"})
                try: ans=GRAPH.invoke({"user_id":str(uid),"text":txt,"route":"","mems":[],"answer":""})["answer"]
                except Exception: ans="Maaf, otak saya error sebentar. Coba lagi ya."
                call("sendMessage",{"chat_id":chat,"text":ans})
        except Exception:
            time.sleep(5)
