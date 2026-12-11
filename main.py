from __future__ import annotations
import argparse,json,sys
from pathlib import Path
def compare(baseline: dict,candidate: dict,max_drop=.03) -> dict:
 rows=[]; regressions=[]
 for key,old in baseline.items():
  if key not in candidate or not isinstance(old,(int,float)) or not isinstance(candidate[key],(int,float)): continue
  new=candidate[key]; delta=round(new-old,6); row={"metric":key,"baseline":old,"candidate":new,"delta":delta}
  if delta < -max_drop: row["status"]="regression"; regressions.append(key)
  elif delta > max_drop: row["status"]="improved"
  else: row["status"]="stable"
  rows.append(row)
 return {"metrics":rows,"regressions":regressions,"passed":not regressions,"max_allowed_drop":max_drop}
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); c=s.add_parser("compare"); c.add_argument("baseline"); c.add_argument("candidate"); c.add_argument("--max-drop",type=float,default=.03); a=p.parse_args(); r=compare(json.loads(Path(a.baseline).read_text()),json.loads(Path(a.candidate).read_text()),a.max_drop); print(json.dumps(r,indent=2)); sys.exit(1 if not r["passed"] else 0)
if __name__=="__main__":main()
