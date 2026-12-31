"""Create one focused KUI brief, then validate observations against the same scope."""
import argparse, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AREAS = {
    "home": "U01 U02 U18 M08",
    "editor": "U03 U04 U16 M09 M10 M14",
    "tasks": "U05 U06 U07 U11 M04 M06 M13",
    "history": "U08 U09 U11 M05 M06 M07",
    "settings": "U10 M07 M08",
    "dock": "U15 M01 M02 M03",
    "updates": "U10 M08 M13 M14",
    "custom": "U17 U18 M08 M09 M14",
    "shared": "U12 U13 U14 U17 U18 M01 M08 M11 M12 M14",
}
FIELDS = ["任务与完成标志", "参考与改进", "主对象与操作", "状态与恢复", "运动与打断", "替代操作"]

def brief(mode, areas):
    all_cases = json.loads((ROOT/"review/checks.json").read_text())
    ids = set("U13 M11".split())
    if mode != "fix":
        ids.update(["U12","U14"])
    if mode == "new":
        ids.update(["U01","U17","U18","M14"])
    for name in areas:
        ids.update(AREAS[name].split())
    cases = {c["id"]:c for c in all_cases if c["id"] in ids}
    if set(cases) != ids:
        raise ValueError("规则编号无效")
    revision = hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest()[:16]
    return {"mode":mode, "areas":sorted(set(areas)), "revision":revision,
            "design":dict.fromkeys(FIELDS,""), "build":"", "device":"", "reviewer":"",
            "records":{i:{"result":"?", "evidence":"", "note":""} for i in cases}}, cases

def valid(card, expected):
    for key in ("mode","areas","revision"):
        if card[key] != expected[key]:
            raise ValueError("复核范围或规则变化 "+key)
    def filled(v):
        return isinstance(v,str) and bool(v.strip())
    for key in ("build","device","reviewer"):
        if not filled(card[key]):
            raise ValueError(key)
    for key in FIELDS:
        if not filled(card["design"][key]):
            raise ValueError(key)
    if set(card["records"]) != set(expected["records"]):
        raise ValueError("复核项不匹配")
    for i,r in card["records"].items():
        if r["result"] != "P" or not all(filled(r[k]) for k in ("evidence","note")):
            raise ValueError("未通过或缺证据 "+i)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["new","feature","fix"])
    p.add_argument("areas", choices=list(AREAS),nargs="+")
    p.add_argument("--detail",action="store_true")
    g=p.add_mutually_exclusive_group()
    g.add_argument("--out",type=Path)
    g.add_argument("--gate",type=Path)
    a=p.parse_args()
    card,cases=brief(a.mode,a.areas)
    if a.gate:
        valid(json.loads(a.gate.read_text()),card)
        print("本次范围记录齐全，须人工核实证据。全量放行另走 review.py gate。")
        return
    if a.out:
        with a.out.open("x",encoding="utf-8") as f:
            json.dump(card,f,ensure_ascii=False,indent=2)
    print(" · ".join(FIELDS))
    for i,c in cases.items():
        print(i,c["title"],c["expect"] if a.detail else "")
if __name__=="__main__":
    try:
        main()
    except (ValueError,KeyError,OSError,TypeError,AttributeError) as e:
        sys.exit("拦截 "+str(e))
