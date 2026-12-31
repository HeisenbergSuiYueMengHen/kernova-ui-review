"""KUI review generator & gate. Python 3.9+. Does not write to the Android project."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
FIX = ROOT/"evidence"
read=lambda p: json.loads(p.read_text(encoding="utf-8"))
def sha(p):
    with p.open("rb") as f:
        h=hashlib.sha256()
        for part in iter(lambda:f.read(1024*1024),b""):
            h.update(part)
        return h.hexdigest()

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def catalog():
    cases=read(ROOT/"checks.json")
    require(cases and len(cases)==len(set(c["id"] for c in cases)),"编号重复或为空")
    for c in cases:
        require(re.fullmatch("[UM][0-9]{2,3}",c["id"]),c["id"])
        require(c["priority"] in ["P0","P1","P2"] and c["result"] in ["?","F","P"],c["id"])
        for k in ["area","title","steps","observed","expect","source"]:
            require(c[k].strip(),c["id"]+" 缺少 "+k)
        require(c["assets"] or c["result"]=="?",c["id"]+" 缺少证据")
        for a in c["assets"]:
            require(re.fullmatch("[a-z0-9-]+",a) and any((FIX/(a+e)).is_file() for e in (".png",".mp4")),a)
    return cases

def verify():
    manifest=read(ROOT/"evidence.json")
    require(sorted(manifest["files"])==sorted(p.name for p in FIX.iterdir() if not p.name.startswith(".")),"证据清单有变动")
    for name,sig in manifest["files"].items():
        require(sha(FIX/name)==sig,"证据内容变化 "+name)
    trace=read(FIX/"metrics.json")["trace"]
    require(len(trace)==206 and all(a[0]<b[0] for a,b in zip(trace,trace[1:])),"底栏轨迹时间异常")
    return manifest

def version(cases):
    return hashlib.sha256(json.dumps(cases,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:16]

def gate(cases,report=None):
    if report is None:
        records={c["id"]:{"result":c["result"],"evidence":", ".join(c["assets"]),"note":c["observed"]} for c in cases}
    else:
        require(report.get("revision")==version(cases),"规则版本不一致，请使用本轮模板")
        for f in ("build","reviewer","device"):
            require(isinstance(report.get(f),str) and report[f].strip(),"请补充 "+f)
        records=report["records"]
        require(set(records)=={c["id"] for c in cases},"检查项缺失或编号不匹配")
    blocked=[]
    deferred=[]
    for c in cases:
        cid=c["id"]
        item=records[cid]
        res=item["result"]
        require(res in ("F","P","?","D"),"未知状态 "+cid)
        if res=="D":
            require(c["priority"]=="P2",cid+" 高优先级不能延期")
            for key in ("owner","due"):
                require(item.get(key,"").strip(),cid+" 延期缺少 "+key)
            deferred.append(cid)
        if res!="?":
            for k in ("evidence","note"):
                require(isinstance(item.get(k),str) and item[k].strip(),cid+" 缺少 "+k)
        if res in ("?","F"):
            blocked.append(cid)
    print("通过 P · 待整改 F · 待测 ? · 延期 D",dict(Counter(v["result"] for v in records.values())))
    if deferred:
        print("延期"," ".join(deferred))
    if blocked:
        print("暂不通过"," ".join(blocked))
        return 1
    print("记录满足审查条件，仍需人工核对证据及签字。")
    return 0

def scan(project):
    dirs=[project/"app/src/main/java",project/"dependencies/kui/core/src/main/java"]
    require(all(d.is_dir() for d in dirs),"请传入 android 工程目录")
    patterns={
        "解释文案和次要层级":r'\b(?:Note|StudioHint)\s*\(|\bbodySmall\b|\bval hints\b',
        "小于 14 sp 的显式字号":r'fontSize\s*=\s*(?:[0-9]|1[0-3])(?:\.\d+)?\.sp',
        "边界与层叠":r'\b(?:shadowElevation|tonalElevation|HorizontalDivider|shadow|selectable)\b',
        "动画与时序":r'\b(?:spring|tween|animate\w*AsState|AnimatedContent|AnimatedVisibility|animateItem)\s*\(',
        "手势与替代操作":r'\b(?:pointerInput|detectDragGestures|detectTapGestures|customActions|combinedClickable|onLongClick|SwipeToDismissBox|systemGestureExclusion)\b',
        "数据边界":r'\b(?:clearHistory|reset|releasePersistableUriPermission|delete)\s*\(',
    }
    print("# 人工复核候选\n\n仅定位源码，结果不参与通过判定。")
    files=sorted(f for d in dirs for f in d.rglob("*.kt"))
    for label,pat in patterns.items():
        rows=[]
        for f in files:
            for lineno,line in enumerate(f.read_text(encoding="utf-8").splitlines(),1):
                if re.search(pat,line):
                    rows.append("- "+str(f.relative_to(project))+f" L{lineno}  "+line.strip().replace("\x60","'")[:144])
        print("\n##",label,len(rows),"\n")
        print("\n".join(rows))

def build(cases,meta):
    payload={"cases":cases,"revision":version(cases),"build":meta["build"],
             "trace":read(FIX/"metrics.json")["trace"],"labels":meta["labels"]}
    raw=json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    html=(ROOT/"template.html").read_text(encoding="utf-8")
    require(html.count("/*CATALOG*/")==1,"模板标记错误")
    (ROOT/"index.html").write_text(html.replace("/*CATALOG*/",raw),encoding="utf-8")
    print("已生成 index.html",version(cases))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action",choices=["check","build","gate","scan"])
    ap.add_argument("file",nargs="?",type=Path)
    args=ap.parse_args()
    if args.action=="scan":
        scan(args.file or ROOT.parents[1]/"kernova-convert")
        return 0
    cases=catalog()
    meta=verify()
    if args.action=="gate":
        return gate(cases, read(args.file) if args.file else None)
    if args.action=="build":
        build(cases,meta)
    else:
        require(version(cases) in (ROOT/"index.html").read_text(encoding="utf-8"),"网页规则过期，请重新 build")
        print("结构和证据完整",len(cases),"条规则",len(meta["files"]),"份证据")
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, OSError, TypeError, AttributeError) as e:
        print("审查数据错误",e,file=sys.stderr)
        sys.exit(2)
