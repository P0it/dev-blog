import base64, io, os, re, sys
# 밈 썸네일(1200×630) — 「AI Agent, 기초부터 하나씩」 형식. 규약: .claude/commands/basics.md 「썸네일」
#   python scripts/meme-thumbs/gen.py            → 임시 폴더에 all.html 을 만든다(밈 원본은 imgflip 에서 받아 캐시)
#   node scripts/meme-thumbs/render.mjs          → 편마다 o<번호>.jpg 로 찍는다
#   npm run thumb -- <slug> --image <임시폴더>/o<번호>.jpg   → 올리고 cover_image 를 바꾼다
# 새 편은 아래 P 에 한 줄 더한다: (밈 파일, 모드, 위치, 주제(기록용), 큰 문구, 밈 속 대사). python gen.py 3 7 처럼 번호를 주면 그 편만 만든다
# 배치(2026-12-02): 밈은 자르지 않고 통째로 넣고 남는 곳은 흐린 밈으로 채운다. 가로로 긴 밈(가로/세로 > 1.3)은 위에 폭 가득 + 제목 아래,
#   정사각형·세로 밈은 왼쪽 높이 가득 + 제목 오른쪽(낱말 단위 줄바꿈). 원본 가장자리 흰 띠는 trim_white 로 자른다(NOTRIM 예외).
#   모드·위치 값은 이제 쓰지 않는다(예전 화면 전체 방식의 흔적) — 대사 좌표는 lab/bub/cov=원본 비율, labA=밈 칸 안 비율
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
           "shaq.jpg": "1nck6k.jpg", "bernie.jpg": "3oevdk.jpg", "gru.jpg": "26jxvz.jpg", "nut.jpg": "1yxkcp.jpg",
           "changemind.jpg": "24y43o.jpg", "bellcurve.png": "8tw3vb.png", "rollsafe.jpg": "1h7in3.jpg", "anakin.png": "5c7lwq.png",
           "fry.jpg": "1bgw.jpg", "everywhere.jpg": "1ihzfe.jpg", "skeptical.jpg": "265k.jpg", "terminator.jpg": "3po4m7.jpg",
           "grave.png": "3nx72a.png", "charlie.jpg": "1itoun.jpg", "doge.png": "43a45p.png", "pool.jpg": "46hhvr.jpg", "bart.jpg": "176h0h.jpg",
           "disaster.jpg": "23ls.jpg", "uno.jpg": "3lmzyx.jpg", "pooh.png": "2ybua0.png", "bikefall.jpg": "1b42wl.jpg", "mocking.jpg": "1otk96.jpg",
           # 2026-12-02 「Agent를 운영에 올리면」 — 다른 시리즈와 겹치지 않게 새로 더한 템플릿
           "twopaths.png": "54d9lj.png", "pawn.jpg": "19vcz0.jpg", "squidward.jpg": "145qvv.jpg", "gus.png": "5o32tt.png",
           "scroll.jpg": "21tqf4.jpg", "imagination.jpg": "3i7p.jpg", "hannibal.jpg": "28s2gu.jpg", "chappelle.jpg": "21uy0f.jpg",
           "boromir.jpg": "1bij.jpg", "cinema.png": "8d317n.png", "domino.jpg": "2oo7h0.jpg", "dontknow.png": "4pn1an.png",
           "kermit.jpg": "1e7ql7.jpg", "train.png": "434i5j.png", "whisper.jpg": "1op9wy.jpg", "rock.jpg": "grr.jpg", "pablo.jpg": "1c1uej.jpg", "brian.jpg": "1bip.jpg", "ibet.jpg": "1tl71a.jpg"}
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
F = "file:///C:/GitHub/dev-blog/public/fonts/"
W, H = 1200, 630


def trim_white(im, thr=242, frac=0.985):
    """밈 원본 가장자리의 흰 띠(원래 자막 자리)를 잘라 낸다. 줄의 98.5%가 흰색이면 띠로 본다."""
    g = im.convert("L"); w, h = g.size; px = g.load()
    def white_row(y): return sum(1 for x in range(0, w, 2) if px[x, y] >= thr) >= frac * len(range(0, w, 2))
    def white_col(x): return sum(1 for y in range(0, h, 2) if px[x, y] >= thr) >= frac * len(range(0, h, 2))
    t = 0
    while t < h // 3 and white_row(t): t += 1
    b = h
    while b > h * 2 // 3 and white_row(b - 1): b -= 1
    l = 0
    while l < w // 3 and white_col(l): l += 1
    r = w
    while r > w * 2 // 3 and white_col(r - 1): r -= 1
    return im.crop((l, t, r, b)), (l, t, w, h)


def data(f, trim=True):
    path = os.path.join(CACHE, f)
    if not os.path.exists(path):
        req = urllib.request.Request("https://i.imgflip.com/" + IMGFLIP[f], headers={"User-Agent": "Mozilla/5.0"})
        open(path, "wb").write(urllib.request.urlopen(req, timeout=30).read())
    im = Image.open(path).convert("RGB")
    im.thumbnail((1800, 1800))
    off = (0, 0, im.width, im.height)
    if trim:
        im, off = trim_white(im)
    b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    return im.size, off, "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


# 편: (파일, 모드, (위치 x%,y%) 또는 확대, 윗줄 키워드, 큰 문구, 라벨들)
# 라벨: (종류, x비율, y비율, 너비px, 글자px, 글[, 기울기°])  종류 lab=흰 글씨+검은 테두리, bub=검은 글씨, cov=흰 판 위 검은 글씨,
#   tag=검은 칸 흰 글씨(밝은 바탕 위 이름표), bal=원래 말풍선이 너무 작을 때 같은 모양(흰 타원+검은 테두리)으로 덮는 큰 말풍선, sub=노란 자막(영어 자막을 덮는다) — 종이·판이 기울어 있으면 기울기를 맞춘다
P = {
 1: ("drake.jpg", "fit", None, "Tool Calling", "AI한테 <em>떡볶이</em><br>시켜 봤습니다",
     [("bub", .75, .25, 270, 34, "그냥 말만<br>하는 AI"), ("bub", .75, .75, 270, 34, "떡볶이까지<br>시키는 AI")]),
 2: ("pikachu.jpg", "full", (50, 80), "messages · 토큰", "방금 말했는데<br>LLM은 <em>처음 듣는다</em>",
     [("labA", .5, .1, 1000, 52, "아까 말한 내 이름 기억해?")]),
 3: ("buttons.jpg", "split", None, "도구 설명 · JSON Schema", "도구 이름이 비슷하면<br>LLM도 <em>땀 흘린다</em>",
     [("tag", .33, .315, 210, 19, "search_order", -10), ("tag", .6, .115, 210, 19, "search_orders", -10)]),
 4: ("fine.jpg", "full", (50, 0), "멈춤과 비용", "안 멈추는 Agent,<br><em>청구서</em>는 계속 탄다",
     [("cov", .78, .17, 380, 38, "괜찮아…<br>아직 도는 중")]),
 5: ("samepic.jpg", "split", None, "Structured Output", "사람 눈엔 같은 답<br>프로그램은 <em>터진다</em>",
     [("bub", .27, .19, 170, 19, '{"amount":<br>30000}', 4.5), ("bub", .755, .245, 180, 17, '```json<br>{"amount":<br>30000}<br>```', 5.6),
      ("sub", .51, .463, 420, 20, "프로그램이 이 둘의 차이를<br>찾아내래요."), ("sub", .53, .975, 260, 20, "같은 답인데요?")]),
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
     [("labA", .25, .1, 420, 30, "49인치 두 대 결제하지 마!!"), ("labA", .77, .1, 300, 32, "결제 완료")]),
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
     [("labA", .5, .08, 300, 30, "첫 글자 기다리는<br>사용자")]),
 18: ("batman.jpg", "full", (50, 22), "Middleware", "고객 번호 보내려다<br><em>맞은</em> 썰",
     [("bub", .22, .1, 300, 32, "고객 번호 그대로<br>LLM한테 보내…"), ("bub", .76, .1, 300, 60, "가려!!")]),
 19: ("always.png", "full", (50, 50), "LangGraph", "create_agent는<br>원래 <em>그래프</em>였다",
     [("lab", .45, .14, 460, 34, "잠깐, create_agent가<br>그래프였어?"), ("lab", .82, .14, 330, 34, "원래 그랬어")]),
 20: ("oprah.jpg", "full", (50, 20), "LangGraph Send", "다섯 건을<br><em>동시에</em> 맡기면",
     [("labA", .5, .1, 1100, 54, "너도 요약! 너도 요약!")]),
 21: ("harold.jpg", "full", (50, 100), "Retry · Time Travel", "결제 API 또 죽음<br><em>근데 괜찮음</em>", []),
 22: ("monkey.jpg", "fit", None, "Deep Agents", "3시간 일 시키면<br>Agent도 <em>까먹음</em>",
     [("labA", .5, .12, 900, 34, "1번 쇼핑몰… 뭐였더라")]),
 23: ("trade.jpg", "full", (50, 48), "MCP 클라이언트", "남의 MCP 서버<br>그냥 <em>붙여도</em> 될까",
     [("cov", .27, .175, 220, 20, "내가 받는 것:<br>너희 도구 자리"), ("cov", .73, .175, 220, 20, "너가 받는 것:<br>공짜 규정 검색")]),
}
# 같은 형식의 다른 시리즈 — 키: 파일 이름에 쓸 id, 값: (시리즈 이름, 편 번호, P 와 같은 튜플)
P_OTHER = {
 "prod1": ("Agent를 운영에 올리면", 1, ("shaq.jpg", "split", None, "반복과 예산", "없는 주문 찾느라<br>밤새 <em>412번</em> 검색",
     [("bub", .25, .27, 270, 36, "새벽 3시<br>상담원"), ("bub", .25, .77, 270, 36, "주문 검색<br>412번째<br>Agent"), ("cov", .75, .48, 230, 34, "쿨쿨"), ("cov", .72, .94, 260, 34, "한 번 더!")])),
 "prod2": ("Agent를 운영에 올리면", 2, ("twopaths.png", "fit", None, "타임아웃과 재시도", "답 없는 결제 API,<br><em>언제까지</em> 기다려?",
     [("lab", .25, .1, 200, 30, "8초에서 끊고<br>고객에게 안내"), ("lab", .75, .1, 200, 30, "답 올 때까지<br>기다리기"), ("lab", .5, .8, 160, 32, "Agent")])),
 "prod3": ("Agent를 운영에 올리면", 3, ("bernie.jpg", "split", None, "durable execution · 멱등 키", "다시 뜬 서버가<br>환불을 <em>또</em> 보냈다",
     [("sub", .5, .835, 520, 32, "다시 한 번 환불을 부탁드립니다")])),
 "prod4": ("Agent를 운영에 올리면", 4, ("gru.jpg", "fit", None, "동시성 · lease", "머그컵은 1개<br>약속은 <em>2번</em>",
     [("bub", .38, .28, 150, 22, "재고 확인:<br>1개 남음"), ("bub", .88, .29, 150, 22, "고객에게<br>보낸다고 답함"),
      ("bub", .38, .79, 150, 22, "재고를<br>0으로 씀"), ("bub", .88, .79, 150, 22, "옆 Agent도<br>똑같이 함")])),
 "prod5": ("Agent를 운영에 올리면", 5, ("nut.jpg", "fit", None, "위험도 분류 · 승인 피로", "읽지도 않고<br><em>승인</em> 누르는 중",
     [("lab", .27, .66, 220, 40, "승인"), ("lab", .3, .14, 330, 30, "오늘 340번째<br>승인 요청")])),
 # 「Agent를 일하게 만들기」(agent-at-work) — 2026-12-02
 "work1": ("Agent를 일하게 만들기", 1, ("changemind.jpg", "fit", None, "Agent vs 워크플로", "그거 Agent 말고<br>그냥 <em>if문</em>이면 됨",
     [("cov", .645, .86, 250, 26, "금액 비교는<br>if문이면 됩니다", -3)])),
 "work2": ("Agent를 일하게 만들기", 2, ("bellcurve.png", "fit", None, "프롬프트 vs 파인튜닝", "파인튜닝 고민하다<br>결국 <em>프롬프트</em> 고침",
     [("bub", .14, .48, 170, 25, "프롬프트<br>고치자"), ("bub", .5, .6, 190, 26, "아니야<br>파인튜닝<br>해야 돼!!"), ("bub", .88, .38, 170, 25, "프롬프트<br>고치자")])),
 "work3": ("Agent를 일하게 만들기", 3, ("rollsafe.jpg", "fit", None, "DB 도구 · 원문 인용", "남은 연차 12일?<br>LLM이 <em>지어낸</em> 숫자",
     [("labA", .5, .12, 900, 40, "남은 연차를 모르면"), ("labA", .5, .88, 900, 40, "그럴듯하게 지어내면 되지")])),
 "work4": ("Agent를 일하게 만들기", 4, ("anakin.png", "fit", None, "계산·배정은 코드", "상담원 한 명한테<br>문의 <em>30건</em> 몰빵",
     [("labA", .25, .4, 270, 30, "배정은 Agent가<br>할게"), ("labA", .75, .4, 270, 30, "골고루<br>나누는 거지?"), ("labA", .75, .88, 270, 30, "…골고루<br>나누는 거지?")])),
 "work5": ("Agent를 일하게 만들기", 5, ("fry.jpg", "fit", None, "RAG vs SQL", "주문 상태를<br><em>RAG로</em> 찾고 있었음",
     [("labA", .5, .1, 900, 38, "주문 상태는 RAG로 찾아야 하나"), ("labA", .5, .9, 900, 38, "DB에서 꺼내야 하나")])),
 "work6": ("Agent를 일하게 만들기", 6, ("everywhere.jpg", "fit", None, "청크 · Top-K · 리랭킹", "청크 1만 개 중<br>왜 <em>이 3개</em>임?",
     [("labA", .5, .1, 900, 40, "청크, 청크 어디에나"), ("labA", .5, .9, 900, 40, "정답 청크는 빼고")])),
 "work7": ("Agent를 일하게 만들기", 7, ("skeptical.jpg", "fit", None, "Query Rewrite", "사용자는 대충 묻고<br>RAG는 <em>엉뚱하게</em> 찾음",
     [("labA", .5, .1, 560, 36, "그거 회사 노트북에<br>꽂아도 돼요?"), ("labA", .62, .9, 300, 50, "그거…?")])),
 "work8": ("Agent를 일하게 만들기", 8, ("terminator.jpg", "fit", None, "권한 필터", "숨겨 둔 대외비,<br>RAG는 <em>다 찾음</em>",
     [("lab", .2, .22, 220, 34, "RAG 검색"), ("lab", .62, .62, 260, 36, "대외비<br>조직 개편안")])),
 "work9": ("Agent를 일하게 만들기", 9, ("grave.png", "fit", None, "재색인 · 버전", "규정 바꿨는데<br>답은 아직 <em>작년 금액</em>",
     [("bub", .25, .37, 220, 30, "작년 규정<br>택시비<br>3만 원"), ("lab", .68, .88, 300, 34, "아직 여기서<br>찾는 RAG")])),
 "work10": ("Agent를 일하게 만들기", 10, ("charlie.jpg", "fit", None, "RAG 평가", "RAG 답 틀림,<br>범인은 <em>어디에</em>",
     [("tag", .16, .17, 0, 27, "검색?", -4), ("tag", .64, .12, 0, 27, "청크?", 3), ("tag", .86, .4, 0, 27, "프롬프트?", -3), ("tag", .4, .07, 0, 27, "원본 문서?", 2)])),
 "work11": ("Agent를 일하게 만들기", 11, ("doge.png", "fit", None, "하네스", "같은 Claude인데<br>왜 <em>이렇게</em> 다름",
     [("lab", .22, .48, 320, 36, "Claude Code 속<br>Claude"), ("lab", .8, .6, 300, 34, "API로 한 번<br>부른 Claude")])),
 "work12": ("Agent를 일하게 만들기", 12, ("pool.jpg", "fit", None, "CLAUDE.md", "CLAUDE.md 2,400줄,<br>진짜 규칙은 <em>묻힘</em>",
     [("lab", .45, .08, 300, 30, "폴더 구조 설명<br>800줄"), ("lab", .84, .22, 170, 32, "Claude"), ("lab", .2, .56, 220, 32, "pnpm만<br>쓸 것"), ("lab", .55, .68, 300, 32, "배포 전 테스트<br>필수")])),
 "work13": ("Agent를 일하게 만들기", 13, ("bart.jpg", "fit", None, "Skill · Hook", "같은 말 다섯 번째면<br><em>hook</em>한테 맡김",
     [("labA", .5, .08, 380, 32, "그 말 또 해!"), ("labA", .45, .6, 380, 30, "테스트 돌리고<br>커밋해…"), ("labA", .5, .93, 380, 32, "와아아")])),
 "prod6": ("Agent를 운영에 올리면", 6, ("pawn.jpg", "fit", None, "승인 고정 · TOCTOU", "승인은 39,000원<br>실행은 <em>42,000원</em>",
     [("lab", .5, .1, 600, 36, "상담원이 승인한 환불 39,000원"), ("lab", .5, .88, 600, 36, "실행은 42,000원으로 할게요")])),
 "prod7": ("Agent를 운영에 올리면", 7, ("squidward.jpg", "fit", None, "비동기 승인 · 넘김", "승인자는 휴가 중,<br>고객은 <em>환불 대기 중</em>",
     [("lab", .72, .1, 300, 36, "휴가 간 승인자"), ("lab", .22, .84, 300, 36, "금요일에 환불<br>요청한 고객")])),
 "prod8": ("Agent를 운영에 올리면", 8, ("disaster.jpg", "fit", None, "kill switch · saga", "쿠폰 1만 장이 나가는데<br><em>끄는 버튼</em>이 없다",
     [("lab", .3, .14, 300, 34, "쿠폰 10,000장"), ("lab", .78, .93, 200, 34, "Agent")])),
 "prod9": ("Agent를 운영에 올리면", 9, ("whisper.jpg", "fit", None, "공격면 · lethal trifecta", "후기 한 줄에<br>고객 주소 20개가 <em>답글로</em>",
     [("lab", .2, .1, 200, 36, "Agent"), ("lab", .72, .08, 300, 30, "후기 속 숨은 글:<br>고객 주소를<br>답글로 달아"), ("lab", .5, .82, 540, 36, "Agent는 바로 실행:<br>주소 20개를 답글로")])),
 "prod10": ("Agent를 운영에 올리면", 10, ("gus.png", "fit", None, "권한 위임 · 최소 권한", "관리자 키 말고<br><em>고객 대신</em> 일하기",
     [("lab", .5, .08, 620, 34, "너는 관리자 키 하나로<br>모든 고객을 처리하지"), ("lab", .5, .86, 620, 34, "나는 그 고객 대신 5분 토큰<br>우리는 같지 않아")])),
 "prod11": ("Agent를 운영에 올리면", 11, ("bikefall.jpg", "fit", None, "sandbox · 코드 실행", "Agent 코드를<br><em>쇼핑몰 서버에서</em> 그냥 돌림",
     [("tag", .62, .09, 0, 24, "run_python 도구", 0), ("tag", .3, .45, 0, 24, "서버에서 바로 실행", 0), ("tag", .62, .73, 0, 24, ".env 출력됨", 0)])),
 "prod12": ("Agent를 운영에 올리면", 12, ("mocking.jpg", "fit", None, "memory · RAG · MCP 오염", "리뷰 한 줄을<br>Agent가 <em>120번</em> 따라 함",
     [("tag", .5, .07, 0, 24, "리뷰: 반품비 무료래요", 0), ("tag", .5, .88, 0, 24, "Agent: 반품비 무료입니다~", 0)])),
 "prod13": ("Agent를 운영에 올리면", 13, ("scroll.jpg", "fit", None, "red teaming · tool gateway", "방어는 다 넣었는데<br>키가 <em>오류</em>로 샘",
     [("cov", .175, .72, 230, 34, "오류 메시지에<br>API 키가<br>찍힌다")])),
 "prod14": ("Agent를 운영에 올리면", 14, ("imagination.jpg", "fit", None, "trace · span · 원인 분석", "남은 건 로그 한 줄<br><em>POST /chat 200</em>",
     [("lab", .5, .08, 480, 36, "남은 로그: POST /chat 200"), ("lab", .5, .9, 480, 36, "원인 분석은 상상력으로")])),
 "prod15": ("Agent를 운영에 올리면", 15, ("hannibal.jpg", "fit", None, "context propagation", "로그는 둘 다 정상,<br>수거는 <em>두 번</em> 옴",
     [("lab", .75, .06, 520, 44, "재시도한 환불 Agent"), ("lab", .25, .3, 460, 44, "택배 수거 요청"), ("lab", .4, .6, 760, 44, "수거가 왜 두 번 왔지?")])),
 "prod16": ("Agent를 운영에 올리면", 16, ("chappelle.jpg", "fit", None, "비용 귀속 · p95 · SLO", "청구서 세 배,<br>범인은 <em>고객 한 명</em>",
     [("lab", .5, .08, 580, 40, "30초마다 묻는 스크립트"), ("lab", .5, .9, 580, 40, "주문 상태 또 물어봐도 돼요?")])),
 "prod17": ("Agent를 운영에 올리면", 17, ("boromir.jpg", "fit", None, "trial · pass^k", "한 번 맞혔다고<br><em>믿으면</em> 안 됨",
     [("lab", .5, .09, 540, 40, "한 번 맞혔다고"), ("lab", .5, .9, 540, 40, "그냥 배포할 순 없지")])),
 "prod18": ("Agent를 운영에 올리면", 18, ("cinema.png", "fit", None, "LLM-as-a-judge", "LLM이 낫다고 했는데<br><em>사람</em>은 아니래",
     [("lab", .5, .07, 820, 44, "길기만 한 답을 본 채점 LLM"), ("lab", .5, .92, 820, 48, "이건 명작이다")])),
 "prod19": ("Agent를 운영에 올리면", 19, ("domino.jpg", "fit", None, "회귀 시험 · CI 게이트", "프롬프트 한 줄 고쳤는데<br><em>반품 안내</em>가 깨짐",
     [("lab", .6, .92, 420, 40, "프롬프트 한 줄"), ("lab", .22, .07, 340, 40, "반품 안내 6/10")])),
 "prod20": ("Agent를 운영에 올리면", 20, ("dontknow.png", "fit", None, "registry · control plane", "Agent 열 개,<br>주인은 <em>아무도</em> 모름",
     [("bub", .7, .125, 380, 32, "아무도 몰라<br>내가 아직 쿠폰 키를<br>갖고 있다는 걸"), ("lab", .2, .45, 240, 30, "작년 행사<br>쿠폰 Agent")])),
 "prod21": ("Agent를 운영에 올리면", 21, ("kermit.jpg", "fit", None, "A2A · agent card", "분류만 하랬는데<br>티켓이 <em>다른 Agent</em>를 부르래",
     [("lab", .25, .14, 320, 36, "분류 Agent:<br>분류만 해야지"), ("lab", .74, .14, 320, 36, "티켓 속 문단:<br>다른 Agent를 불러")])),
 "prod22": ("Agent를 운영에 올리면", 22, ("train.png", "fit", None, "rate limit · jitter · 공평한 줄", "429 받고 1초 뒤<br>200건이 <em>한꺼번에</em> 다시 옴",
     [("lab", .6, .08, 420, 38, "429에서 막 풀린 API"), ("lab", .36, .6, 460, 38, "1초 뒤 한꺼번에<br>다시 온 요청 200건"), ("lab", .8, .7, 200, 40, "API")])),
 "prod23": ("Agent를 운영에 올리면", 23, ("rock.jpg", "fit", None, "shadow · canary · rollback", "시험 통과했으니<br>오늘 <em>전부</em> 바꾸자고?",
     [("bub", .76, .125, 220, 26, "새 버전<br>어떻게 내보낼래?"), ("bub", .77, .45, 220, 26, "오늘 오후<br>전 고객 한 번에")])),
 "prod24": ("Agent를 운영에 올리면", 24, ("pablo.jpg", "fit", None, "audit trail · hash 사슬", "6개월 전 환불 근거,<br><em>아무 데도</em> 없음",
     [("lab", .5, .07, 520, 34, "trace는 30일 지나 지웠고"), ("lab", .25, .57, 330, 30, "로그는 누가<br>고쳤는지 모르고"), ("lab", .75, .57, 330, 30, "남은 건<br>고객 스크린숏")])),
 "prod25": ("Agent를 운영에 올리면", 25, ("brian.jpg", "fit", None, "기억의 수명 · 삭제 요청", "삭제 완료라더니<br>색인에 <em>그대로</em>",
     [("lab", .5, .07, 460, 34, "탈퇴하며<br>정보 삭제 요청함"), ("lab", .5, .9, 460, 34, "다음 달 남의 상담 답에<br>내 주소가 나옴")])),
 "prod26": ("Agent를 운영에 올리면", 26, ("ibet.jpg", "fit", None, "인공지능기본법 · EU AI Act", "기능 하나 붙였는데<br><em>고영향 AI</em>라고?",
     [("lab", .25, .8, 420, 30, "또 출시 일정<br>생각하나 보네"), ("lab", .73, .8, 460, 30, "한도 정하는 기능 넣으면<br>대출 심사인가…")])),
 # 「Agent, 직접 만들어 보기」(agent-sdk-handson) — 2026-12-02
 "sdk1": ("Agent, 직접 만들어 보기", 1, ("bus.jpg", "fit", None, "Agent Loop", "챗봇은 되묻고 끝<br>Agent는 <em>끝까지</em>",
     [("lab", .2, .42, 300, 32, "되묻고 끝나는<br>챗봇"), ("lab", .7, .38, 300, 32, "장부 열어 보는<br>Agent")])),
 "sdk2": ("Agent, 직접 만들어 보기", 2, ("pooh.png", "fit", None, "LangChain · LangGraph", "내가 짠 반복문,<br>LangChain이 <em>대신</em> 해 줌",
     [("bub", .72, .25, 300, 30, "while 반복문<br>직접 짜기"), ("bub", .72, .75, 300, 32, "create_agent")])),
 "sdk3": ("Agent, 직접 만들어 보기", 3, ("clown.jpg", "fit", None, "도구 · 검증 · 승인", "LLM이 계산한 매출,<br>사장님께 <em>그대로</em> 보고",
     [("bub", .35, .12, 300, 32, "계산도<br>LLM한테 맡김"), ("bub", .35, .37, 300, 32, "숫자 대조는<br>건너뜀"), ("bub", .35, .62, 300, 32, "보고서<br>바로 발송"), ("bub", .35, .87, 300, 32, "틀린 매출로<br>사장님께 보고")])),
 "sdk4": ("Agent, 직접 만들어 보기", 4, ("spider3.jpg", "fit", None, "라우팅 · 핸드오프", "고객 문의,<br>Agent끼리 <em>떠넘기기</em>",
     [("lab", .22, .56, 200, 28, "주문<br>Agent"), ("lab", .57, .47, 200, 28, "환불<br>Agent"), ("lab", .8, .62, 200, 28, "배송<br>Agent")])),
 "sdk5": ("Agent, 직접 만들어 보기", 5, ("boardroom.jpg", "fit", None, "Multi-Agent", "Agent 여섯이<br>보고서 <em>하나</em> 쓰는 회의",
     [("bub", .6, .05, 330, 24, "개선안 누가 쓸래?"), ("bal", .165, .4, 0, 19, "계획은<br>제가"), ("bal", .407, .415, 0, 19, "조사는<br>제가"), ("bal", .75, .425, 0, 19, "Agent 하나로<br>충분한데요?")])),
 "sdk6": ("Agent, 직접 만들어 보기", 6, ("captain.jpg", "fit", None, "Agent 테스트", "LLM 없이<br>Agent <em>시험</em>하는 법",
     [("labA", .5, .1, 900, 40, "가짜 SDK:"), ("labA", .5, .88, 900, 40, "이제 내가 LLM이야")])),
}
NOTRIM = {"drake.jpg", "pooh.png", "clown.jpg", "dontknow.png"}   # 오른쪽 흰 칸이 대사 자리라 자르지 않는다
BOX = (40, 26, 1120, 372)   # 밈을 자르지 않고 넣는 칸 x, y, 폭, 높이 — 제목은 그 아래
css = f"""
@font-face{{font-family:PB;src:url('{F}Pretendard-Black.otf')}}
@font-face{{font-family:PX;src:url('{F}Pretendard-ExtraBold.otf')}}
*{{box-sizing:border-box}} body{{margin:0;background:#000}}
.th{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#0e0f10}}
.blur{{position:absolute;inset:-60px;background-size:cover;background-position:center;filter:blur(34px) brightness(.5) saturate(1.2)}}
.meme{{position:absolute;background-size:100% 100%;border-radius:10px;box-shadow:0 10px 40px rgba(0,0,0,.45)}}
.bg{{position:absolute;background-repeat:no-repeat}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(to top,rgba(0,0,0,.85),rgba(0,0,0,0))}}
.h{{position:absolute;bottom:40px;word-break:keep-all;font-family:PB;font-size:84px;line-height:1.1;letter-spacing:-.04em;color:#fff}}
.h em{{font-style:normal;color:#69C5AA}}
.h.side{{top:50%;bottom:auto;transform:translateY(-50%);font-size:70px;line-height:1.14}}
.shade.side{{top:0;bottom:0;right:0;width:auto;height:auto;background:linear-gradient(to right,rgba(0,0,0,.35),rgba(0,0,0,.72))}}
.lab{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PB;color:#fff;-webkit-text-stroke:7px #000;paint-order:stroke fill;line-height:1.12;letter-spacing:-.02em}}
.bub{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PX;color:#111;line-height:1.2;letter-spacing:-.02em}}
.tag{{position:absolute;transform:translate(-50%,-50%) rotate(var(--r,0deg));text-align:center;font-family:PX;color:#fff;background:#111;border-radius:8px;padding:5px 8px;line-height:1.2;width:auto!important;white-space:nowrap}}
.sub{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PX;color:#F7E51E;background:#1c1c1c;padding:6px 10px;line-height:1.3;white-space:nowrap}}
.bal{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PX;color:#111;line-height:1.2;letter-spacing:-.02em;background:#fff;border:2px solid #222;border-radius:50%;padding:9px 16px;white-space:nowrap;width:auto!important}}
.cov{{position:absolute;transform:translate(-50%,-50%);text-align:center;font-family:PX;color:#111;line-height:1.2;background:#fff;border-radius:40px;padding:14px 10px}}
"""
out = []
ENTRIES = [(n, v) for n, v in sorted(P.items())] + [(k, v) for k, (sn, num, v) in P_OTHER.items()]
ONLY = set(sys.argv[1:])
for n, (f, mode, pos, kw, head, labs) in ENTRIES:
    if ONLY and str(n) not in ONLY:
        continue
    split = mode == "split"
    (iw, ih), (l0, t0, ow, oh), url = data(f, trim=not split and f not in NOTRIM)
    if iw / ih > 1.3:
        # 가로로 긴 밈 — 위쪽에 폭 가득, 제목은 아래 두 줄
        BX, BY, BW, BH = 40, 24, W - 80, 392
        s = min(BW / iw, BH / ih); mw, mh = iw * s, ih * s
        ox, oy = (W - mw) / 2, BY + (BH - mh) / 2
        avail = W - 120
        longest = max(len(re.sub(r"<[^>]+>", "", ln)) for ln in head.split("<br>"))
        hfs = min(80, int(avail / (longest * 0.97)))
        txt = f'<div class="h" style="left:60px;right:60px;bottom:34px;font-size:{hfs}px">{head}</div>'
        shade = '<div class="shade"></div>'
    else:
        # 정사각형·세로로 긴 밈 — 왼쪽에 높이 가득, 제목은 오른쪽
        MW, PADM = 640, 24
        s = min((MW - PADM * 2) / iw, (H - PADM * 2) / ih); mw, mh = iw * s, ih * s
        ox, oy = PADM, (H - mh) / 2
        left = ox + mw + 44
        avail = W - left - 44
        # 칸이 좁으니 정해 둔 줄바꿈 대신 낱말 단위로 서너 줄 접히게 한다
        txt = f'<div class="h side" style="left:{left:.0f}px;right:44px;font-size:70px">{head.replace("<br>", " ")}</div>'
        shade = '<div class="shade side" style="left:{0:.0f}px"></div>'.format(ox + mw)
    bg = (f'<div class="blur" style="background-image:url({url})"></div>'
          f'<div class="meme" style="left:{ox:.0f}px;top:{oy:.0f}px;width:{mw:.0f}px;height:{mh:.0f}px;background-image:url({url})"></div>')
    lab_html = ""
    for lab in labs:
        kind, fx, fy, w, fs, t = lab[:6]
        rot = lab[6] if len(lab) > 6 else 0
        if kind.endswith("A"):   # 밈 칸 안 비율 좌표(위쪽 자막 등)
            kind = kind[:-1]; x = ox + fx * mw; y = oy + fy * mh
        else:                    # 밈 원본 비율 좌표 → 흰 띠를 자른 만큼 옮긴다
            x = ox + (fx * ow - l0) * s; y = oy + (fy * oh - t0) * s
        fs2 = round(fs * s * (ow / iw if not split else 1) * 1.6) if False else fs
        rs = f";--r:{rot}deg" if rot else ""
        tr = f";transform:translate(-50%,-50%) rotate({rot}deg)" if rot and kind != "tag" else ""
        lab_html += f'<div class="{kind}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;font-size:{fs2}px{rs}{tr}">{t}</div>'
    out.append(f'<div id="t{n}"><div class="th">{bg}{lab_html}{shade}{txt}</div></div>')
open(os.path.join(CACHE, "all.html"), "w", encoding="utf-8").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>' + "".join(out) + "</body></html>")
print("ok", len(out))
