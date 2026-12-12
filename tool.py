# Created and owned by Shoukhin.
"""Check a proposed tool call against a narrow scalar contract."""
import argparse,json,math
TYPES={"string":str,"integer":int,"boolean":bool,"null":type(None),"number":(int,float)}
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>128:raise ValueError("invalid identifier")
    return x
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    tools=d.get("tools");call=d.get("call")
    if not isinstance(tools,list) or len(tools)>1000 or not isinstance(call,dict):raise ValueError("invalid inventory")
    table={};size=0
    for t in tools:
        if not isinstance(t,dict):raise ValueError("invalid tool")
        n=ident(t.get("name"));params=t.get("parameters")
        if n in table or not isinstance(params,dict) or len(params)>1000:raise ValueError("invalid tool declaration")
        size+=len(params)
        if size>100000:raise ValueError("inventory too large")
        for k,r in params.items():
            ident(k)
            if not isinstance(r,dict) or not isinstance(r.get("type"),str) or r["type"] not in TYPES or type(r.get("required")) is not bool:raise ValueError("invalid parameter declaration")
        table[n]=params
    name=ident(call.get("name"));args=call.get("arguments")
    if not isinstance(args,dict) or len(args)>1000:raise ValueError("invalid arguments")
    for k in args:ident(k)
    if name not in table:return {"passed":False,"issues":[{"code":"unknown_tool"}]}
    contract=table[name];issues=[]
    for k in sorted(set(contract)|set(args)):
        if k not in contract:issues.append({"code":"unexpected_argument"});continue
        if k not in args:
            if contract[k]["required"]:issues.append({"code":"missing_required_argument","parameter":k})
            continue
        v=args[k];kind=contract[k]["type"]
        valid=(type(v) in (int,float) and (type(v) is int or math.isfinite(v))) if kind=="number" else type(v) is TYPES[kind]
        if not valid:issues.append({"code":"wrong_type","parameter":k})
    return {"passed":not issues,"issues":issues}
def pairs(items):
    r={}
    for k,v in items:
        if k in r:raise ValueError("duplicate JSON key")
        r[k]=v
    return r
def reject(_):raise ValueError("nonfinite JSON number")

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as stream:r=audit(json.load(stream,object_pairs_hook=pairs,parse_constant=reject))
        print(json.dumps(r,indent=2,allow_nan=False));return 0 if r['passed'] else 1
    except (OSError,ValueError,OverflowError,RecursionError):p.error("invalid input inventory")
if __name__=="__main__":raise SystemExit(main())
