#!/usr/bin/env python3
"""장부(wt_asked)에서 **아직 안 끝난 것**을 내놓는다 — 「하는중」 과 「여쭘」.

  python3 tools/관리자/멈춘것.py

⚠ `남은것.py` 는 지시판(`wt_dev`)만 본다. 장부(`wt_asked`)는 별개이므로 둘 다 확인한다.
   작업이 끝나도 장부를 「하는중」 으로 두면 작업대에 완료되지 않은 것으로 표시된다.
⚠ 「여쭘」 은 사용자의 답을 기다리는 지시다. 코드와 자료로 정할 수 있는 것인지 먼저 확인한다.
닫는 것은 `장부찍기.py <id> <상태> "<한 줄>"`.
"""
import json, urllib.request, time
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from 열쇠 import 열쇠          # 열쇠는 한 벌만 탄다 (10-16 막힌 일)
KEY="AIzaSyB9X_hzd2D3goQ7oenK53Pz805P1c7oSqs"; PROJ="vivivic-4b7ef"
뿌리=f"https://firestore.googleapis.com/v1/projects/{PROJ}/databases/(default)/documents/artifacts/{PROJ}/public/data"
t=열쇠()
d=json.load(urllib.request.urlopen(urllib.request.Request(뿌리+"/wt_asked?pageSize=300",headers={"Authorization":"Bearer "+t})))
이제=time.time(); 줄=[]
for doc in d.get("documents",[]):
    f=doc.get("fields",{})
    st=f.get("상태",{}).get("stringValue","")
    if st not in ("하는중","여쭘"): continue
    때=f.get("때",{})
    초=int(때.get("integerValue",0) or 0) or (int(때.get("doubleValue",0) or 0))
    if 초>1e12: 초/=1000
    줄.append((초, st, f.get("자리",{}).get("stringValue",""),
               (f.get("말",{}).get("stringValue","") or f.get("한줄",{}).get("stringValue",""))[:110],
               doc["name"].rsplit("/",1)[1]))
for 초,st,자리,말,i in sorted(줄):
    지남 = int((이제-초)/60) if 초 else "?"
    print(f"[{st}] {지남}분 지남 · {자리} · {i}")
    print(f"     {말}")
