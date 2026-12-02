import base64, io, os, sys
# 밈 썸네일(1200×630) — 「AI Agent, 기초부터 하나씩」 형식. 규약: .claude/commands/basics.md 「썸네일」
#   python scripts/meme-thumbs/gen.py            → 임시 폴더에 all.html 을 만든다(밈 원본은 imgflip 에서 받아 캐시)
#   node scripts/meme-thumbs/render.mjs          → 편마다 o<번호>.jpg 로 찍는다
#   npm run thumb -- <slug> --image <임시폴더>/o<번호>.jpg   → 올리고 cover_image 를 바꾼다
# 새 편은 아래 P 에 한 줄 더한다: (밈 파일, 모드, 위치, 윗줄 키워드, 큰 문구, 밈 속 대사)
#   모드 full=화면 전체(cover, 위치 x%,y%) · split=세로로 긴 밈을 왼쪽에 높이 꽉, 오른쪽 검은 판 · crop=(x,y,확대폭px)로 한 칸만
#   대사 종류 lab=흰 글씨+검은 테두리 · bub=검은 글씨(흰 말칸 위) · cov=흰 판으로 원문을 가리고 검은 글씨 · 끝에 A=캔버스 비율 좌표
import tempfile, urllib.request
CACHE = os.path.join(tempfile.gettempdir(), "meme-thumbs")
os.makedirs(CACHE, exist_ok=True)
IMGFLIP = {"drake.jpg": "30b1gx.jpg", "fine.jpg": "wxica.jpg", "pigeon.jpg": "1o00in.jpg", "batman.jpg": "9ehk.jpg",
           "harold.jpg": "gk5el.jpg", "monkey.jpg": "2gnnjh.jpg", "pikachu.jpg": "2kbn1e.jpg", "buttons.jpg": "1g8my4.jpg",
           "samepic.jpg": "2za3u1.jpg", "seagull.jpg": "1w7ygt.jpg", "aliens.jpg": "26am.jpg", "boyfriend.jpg": "1ur9b0.jpg",
           "scooby.jpg": "2eeunw.jpg", "exit.jpg": "22bdq6.jpg", "catwoman.jpg": "345v97.jpg", "spidey.jpg": "1tkjq9.jpg",
           "handshake.jpg": "28j0te.jpg", "dragon.jpg": "33e92f.jpg", "panik.png": "3qqcim.png", "skeleton.jpg": "2fm6x.jpg",
           "always.png": "46e43q.png", "oprah.jpg": "gtj5t.jpg", "trade.jpg": "54hjww.jpg",
           "shaq.jpg": "1nck6k.jpg"}
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
F = "file:///C:/GitHub/dev-blog/public/fonts/"
W, H = 1200, 630


def data(f):
    path = os.path.join(CACHE, f)
    if not os.path.exists(path):
        req = urllib.request.Request("https://i.imgflip.com/" + IMGFLIP[f], headers={"User-Agent": "Mozilla/5.0"})
        open(path, "wb").write(urllib.request.urlopen(req, timeout=30).read())
    im = Image.open(path).convert("RGB")
    im.thumbnail((1800, 1800))
    b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    return im.size, "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


# 편: (파일, 모드, (위치 x%,y%) 또는 확대, 윗줄 키워드, 큰 문구, 라벨들)
# 라벨: (종류, x비율, y비율, 너비px, 글자px, 글)  종류 lab=흰 글씨+검은 테두리, bub=검은 글씨, cov=흰 판 위 검은 글씨
P = {
 1: ("drake.jpg", "crop", (0, -1230, 2400), "Tool Calling", "AI한테 <em>떡볶이</em><br>시켜 봤습니다", []),
 2: ("pikachu.jpg", "full", (50, 80), "messages · 토큰", "방금 말했는데<br>LLM은 <em>처음 듣는다</em>",
     [("labA", .5, .1, 1000, 52, "아까 말한 내 이름 기억해?")]),
 3: ("buttons.jpg", "split", None, "도구 설명 · JSON Schema", "도구 이름이 비슷하면<br>LLM도 <em>땀 흘린다</em>",
     [("bub", .3, .2, 200, 26, "search_order"), ("bub", .66, .17, 200, 26, "search_orders")]),
 4: ("fine.jpg", "full", (50, 0), "멈춤과 비용", "안 멈추는 Agent,<br><em>청구서</em>는 계속 탄다",
     [("cov", .78, .17, 380, 38, "괜찮아…<br>아직 도는 중")]),
 5: ("samepic.jpg", "split", None, "Structured Output", "사람 눈엔 같은 답<br>프로그램은 <em>터진다</em>",
     [("bub", .23, .2, 210, 22, '{"amount": 30000}'), ("bub", .72, .2, 210, 22, '```json<br>{"amount": 30000}<br>```')]),
 6: ("seagull.jpg", "split", None, "Context Window", "대화가 길어지면<br>무엇부터 <em>버릴까</em>",
     [("lab", .5, .07, 260, 26, "토큰 1천"), ("lab", .5, .32, 260, 26, "토큰 1만"), ("lab", .5, .57, 260, 26, "토큰 10만"), ("lab", .5, .82, 260, 30, "20만!!!")]),
 7: ("aliens.jpg", "full", (50, 20), "RAG", "LLM은 우리 회사<br>규정을 <em>모른다</em>",
     [("labA", .5, .1, 1100, 50, "회사 규정? 학습할 때 봤겠지")]),
 8: ("boyfriend.jpg", "full", (50, 40), "Agentic RAG", "검색할지 말지<br><em>LLM이</em> 정한다",
     [("lab", .24, .3, 300, 36, "필요할 때만<br>검색"), ("lab", .56, .22, 200, 40, "LLM"), ("lab", .84, .36, 300, 36, "무조건<br>한 번 검색")]),
 9: ("scooby.jpg", "split", None, "LangChain create_agent", "create_agent<br>벗겨 보니 <em>반복문</em>",
     [("lab", .25, .1, 220, 28, "create_agent"), ("lab", .25, .6, 220, 28, "while 반복문")]),
 10: ("exit.jpg", "split", None, "LangGraph", "Agent 흐름은<br><em>내가</em> 정한다",
     [("lab", .42, .32, 230, 22, "LLM에게 맡기기"), ("lab", .82, .32, 200, 22, "그래프로<br>직접 정하기"), ("lab", .4, .86, 200, 26, "내 Agent")]),
 11: ("catwoman.jpg", "full", (50, 100), "Human-in-the-loop", "결제 전에<br><em>사람한테</em> 먼저 묻기",
     [("labA", .25, .1, 520, 40, "49인치 두 대 결제하지 마!!"), ("labA", .77, .1, 400, 40, "결제 완료")]),
 12: ("spidey.jpg", "full", (50, 30), "MCP", "같은 도구를<br><em>또</em> 붙이고 있다면",
     [("lab", .25, .1, 460, 32, "Agent A의 주문 조회 도구"), ("lab", .75, .1, 460, 32, "Agent B의 주문 조회 도구")]),
 13: ("handshake.jpg", "full", (50, 40), "MCP 서버", "한 번 만들면<br><em>어디서든</em> 붙는다",
     [("lab", .16, .38, 320, 38, "Claude"), ("lab", .84, .38, 320, 38, "Cursor"), ("lab", .5, .08, 600, 40, "우리 회사 MCP 서버")]),
 14: ("dragon.jpg", "full", (50, 0), "Multi-Agent", "Agent를 늘리면<br>정말 <em>나아질까</em>",
     [("labA", .17, .08, 300, 34, "조사 Agent"), ("labA", .5, .08, 300, 34, "작성 Agent"), ("labA", .83, .1, 340, 32, "검토 Agent<br>(받은 게 없음)")]),
 15: ("panik.png", "split", None, "평가 · LLM-as-judge", "잘한다는 걸<br><em>숫자로</em> 보여 주려면",
     [("bub", .27, .17, 210, 24, "Agent 답이<br>이상하다"), ("bub", .27, .5, 210, 24, "평가 점수<br>92점"), ("bub", .27, .83, 210, 24, "채점도<br>LLM이 했다")]),
 16: ("pigeon.jpg", "full", (50, 22), "Prompt Injection", "이것은…<br><em>지시</em>입니까?",
     [("labA", .8, .1, 300, 40, "문서 속 한 줄")]),
 17: ("skeleton.jpg", "full", (50, 30), "FastAPI · SSE", "사용자는 30초를<br><em>기다려 주지</em> 않는다",
     [("labA", .5, .1, 1000, 50, "첫 글자 기다리는 사용자")]),
 18: ("batman.jpg", "full", (50, 22), "Middleware", "고객 번호 보내려다<br><em>맞은</em> 썰",
     [("bub", .22, .1, 520, 44, "고객 번호 그대로<br>LLM한테 보내…"), ("bub", .76, .1, 480, 84, "가려!!")]),
 19: ("always.png", "full", (50, 50), "LangGraph", "create_agent는<br>원래 <em>그래프</em>였다",
     [("lab", .45, .14, 460, 34, "잠깐, create_agent가<br>그래프였어?"), ("lab", .82, .14, 330, 34, "원래 그랬어")]),
 20: ("oprah.jpg", "full", (50, 20), "LangGraph Send", "다섯 건을<br><em>동시에</em> 맡기면",
     [("labA", .5, .1, 1100, 54, "너도 요약! 너도 요약!")]),
 21: ("harold.jpg", "full", (50, 100), "Retry · Time Travel", "결제 API 또 죽음<br><em>근데 괜찮음</em>", []),
 22: ("monkey.jpg", "crop", (-150, -520, 1500), "Deep Agents", "3시간 일 시키면<br>Agent도 <em>까먹음</em>", []),
 23: ("trade.jpg", "full", (50, 48), "MCP 클라이언트", "남의 MCP 서버<br>그냥 <em>붙여도</em> 될까",
     [("labA", .5, .1, 1100, 46, "규정 검색 공짜로 줄게, 도구 자리만 줘")]),
}
# 같은 형식의 다른 시리즈 — 키: 파일 이름에 쓸 id, 값: (시리즈 이름, 편 번호, P 와 같은 튜플)
P_OTHER = {
 "prod1": ("Agent를 운영에 올리면", 1, ("shaq.jpg", "split", None, "반복과 예산", "없는 주문 찾느라<br>밤새 <em>412번</em> 검색",
     [("bub", .25, .27, 270, 36, "새벽 3시<br>상담원"), ("bub", .25, .77, 270, 36, "주문 검색<br>412번째<br>Agent"), ("cov", .75, .48, 230, 34, "쿨쿨"), ("cov", .72, .94, 260, 34, "한 번 더!")])),
}
css = f"""
@font-face{{font-family:PB;src:url('{F}Pretendard-Black.otf')}}
@font-face{{font-family:PX;src:url('{F}Pretendard-ExtraBold.otf')}}
*{{box-sizing:border-box}} body{{margin:0;background:#000}}
.th{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#0e0f10}}
.bg{{position:absolute;background-repeat:no-repeat}}
.shade{{position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.92) 0%,rgba(0,0,0,.66) 48%,rgba(0,0,0,0) 78%)}}
.k{{position:absolute;bottom:300px;font:34px PX;color:#fff;letter-spacing:-.01em;white-space:nowrap}}
.k:before{{content:'';display:inline-block;width:18px;height:18px;border-radius:50%;background:#69C5AA;margin-right:10px;vertical-align:1px}}
.k i{{font-style:normal;color:rgba(255,255,255,.55);margin-left:10px}}
.h{{position:absolute;bottom:52px;font-family:PB;font-size:104px;line-height:1.1;letter-spacing:-.04em;color:#fff}}
.h em{{font-style:normal;color:#69C5AA}}
.sp .k{{bottom:auto;top:56px;font-size:30px}} .sp .h{{font-size:80px;bottom:56px}}
.lab{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PB;color:#fff;-webkit-text-stroke:8px #000;paint-order:stroke fill;line-height:1.12;letter-spacing:-.02em}}
.bub{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PX;color:#111;line-height:1.2;letter-spacing:-.02em}}
.cov{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PX;color:#111;line-height:1.2;background:#fff;border-radius:40px;padding:16px 10px}}
"""
out = []
ENTRIES = [(n, "AI Agent, 기초부터 하나씩", n, v) for n, v in sorted(P.items())] + [(k, sn, num, v) for k, (sn, num, v) in P_OTHER.items()]
for n, series_name, num, (f, mode, pos, kw, head, labs) in ENTRIES:
    (iw, ih), url = data(f)
    # 목록에서 1/3 크기로 줄어도 읽히게 윗줄은 짧게 — 시리즈 이름은 목록·글 페이지에 이미 있다(2026-12-02)
    kick = f'<div class="k">#{num}<i>{kw}</i></div>'
    if mode == "split":
        s = H / ih; dw = iw * s; ox, oy = 0, 0
        bg = f'<div class="bg" style="left:0;top:0;width:{dw:.0f}px;height:{H}px;background-image:url({url});background-size:100% 100%"></div>'
        left = dw + 48
        txt = f'<div class="sp">{kick.replace(chr(34)+"k"+chr(34), chr(34)+"k"+chr(34)+f" style={chr(34)}left:{left:.0f}px{chr(34)}")}<div class="h" style="left:{left:.0f}px;right:40px">{head}</div></div>'
        shade = ""
    elif mode == "crop":
        bx, by, bw = pos; s = bw / iw; ox, oy = bx, by
        bg = f'<div class="bg" style="inset:0;background-image:url({url});background-size:{bw}px auto;background-position:{bx}px {by}px"></div>'
        txt = kick.replace('class="k"', 'class="k" style="left:60px"') + f'<div class="h" style="left:58px;right:58px">{head}</div>'
        shade = '<div class="shade"></div>'
    else:
        px, py = pos; s = max(W / iw, H / ih); dw, dh = iw * s, ih * s
        ox, oy = (W - dw) * px / 100, (H - dh) * py / 100
        bg = f'<div class="bg" style="inset:0;background-image:url({url});background-size:cover;background-position:{px}% {py}%"></div>'
        txt = kick.replace('class="k"', 'class="k" style="left:60px"') + f'<div class="h" style="left:58px;right:58px">{head}</div>'
        shade = '<div class="shade"></div>'
    lab_html = ""
    for kind, fx, fy, w, fs, t in labs:
        if kind.endswith("A"):
            kind = kind[:-1]; x = fx * W; y = fy * H
        else:
            x = ox + fx * iw * s; y = oy + fy * ih * s
        lab_html += f'<div class="{kind}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;font-size:{fs}px">{t}</div>'
    out.append(f'<div id="t{n}"><div class="th">{bg}{lab_html}{shade}{txt}</div></div>')
open(os.path.join(CACHE, "all.html"), "w", encoding="utf-8").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>' + "".join(out) + "</body></html>")
print("ok", len(out))
