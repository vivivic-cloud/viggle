#!/usr/bin/env python3
"""지정한 박스를 파이어베이스에서 지운다.

  python3 박스지우기.py 본뜸.json          # 무엇을 지울지 표시만 한다
  python3 박스지우기.py 본뜸.json 진짜      # 실제로 지운다

⚠ 본뜸 파일 없이 실행하지 않는다. 되돌릴 수 없다.
  본뜸은 작업자 방의 대화가 들어 있으므로 공개 저장소에 커밋하지 않는다.
⚠ 딸린 칸(parent 가 있는 것)을 **먼저** 지운다. 부모를 먼저 지우면 딸린 칸이 떠돈다.
⚠ `vp_*` 는 지정된 관리자 계정만 지울 수 있다. 이 도구로는 지울 수 없다.
"""
import json, sys, urllib.parse, urllib.request
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from 열쇠 import 열쇠          # 열쇠는 한 벌만 탄다 (10-16 막힌 일)
KEY = "AIzaSyB9X_hzd2D3goQ7oenK53Pz805P1c7oSqs"; PROJ = "vivivic-4b7ef"
뿌리 = f"https://firestore.googleapis.com/v1/projects/{PROJ}/databases/(default)/documents/artifacts/{PROJ}/public/data"

def 토큰():
    return 열쇠()

def 지우기(tok, 칸, 아이디):
    q = urllib.request.Request(f"{뿌리}/{urllib.parse.quote(칸)}/{urllib.parse.quote(아이디, safe='')}",
                               headers={"Authorization": "Bearer " + tok}, method="DELETE")
    urllib.request.urlopen(q).read()

def 아이디(x): return x["name"].rsplit("/", 1)[-1]
def 이름(x): return x.get("fields", {}).get("name", {}).get("stringValue", "")

if __name__ == "__main__":
    본 = json.load(open(sys.argv[1], encoding="utf-8"))
    진짜 = len(sys.argv) > 2 and sys.argv[2] == "진짜"
    줄 = ([("wt_boxes", x) for x in 본["딸린칸"]]      # 딸린 칸 먼저
         + [("wt_boxes", x) for x in 본["본체"]]
         + [("wt_dev",   x) for x in 본["지시방"]])
    print(f"{'지운다' if 진짜 else '보기만 한다'} — 모두 {len(줄)}개")
    tok = 토큰() if 진짜 else None
    for 칸, x in 줄:
        i = 아이디(x)
        if 진짜:
            지우기(tok, 칸, i); print(f"  지웠다  {칸}/{i}  {이름(x)}")
        else:
            print(f"  지울 것 {칸}/{i}  {이름(x)}")
    if not 진짜: print("\n정말 지우려면 뒤에 「진짜」 를 붙여라.")
