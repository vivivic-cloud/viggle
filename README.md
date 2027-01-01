# 바이글 (VIGGLE)

프로그램을 열고 화면의 위치를 지정해 작업을 지시하는 작업대다.

## 주소

**https://vivivic-cloud.github.io/viggle/**

이전 맥 주소(`macbookpro:5177`)는 이 주소로 연결된다.

## 자료 위치

자료는 파이어베이스(`vivivic-4b7ef`)에 있다.

| 칸 | 무엇 |
|---|---|
| `wt_boxes/{id}` | 박스 하나 |
| `wt_chat/{박스id}` | 업무 대화 |
| `wt_dev/{자리}` | 작업 지시 |

`?take=1` 로 들어오면 위치를 지정해 보낸 지시를 받아 `wt_dev` 에 쌓는다.

## 지시 읽기

```bash
python3 tools/지시읽기.py
```
