"""형식: 밤사이 단톡방 v7 (장면 1 '모임통장 회비 입금 요청 카드 + 떨어지는 동전 + 납입 결정 도장' 새 구도 · 검수 전 · 2026-11-30 월요일판) — 주말 증안펀드 납입 결정을 단톡방 '모임통장 회비 걷기'로 풀었다.
원칙(2026-10-17 훅 규칙): 장면 1 = 결론(10.7조 + '증안펀드, 돈 걷는다')을 0초부터 크게. 시그니처: 단톡방 속 송금(회비) 요청 카드 + 동전 낙하 + 띠링·쾅.
10-19(잠금화면 알림)·10-26(고정 투표판)·11-02(사진 공유)·11-09(채팅 목록)·11-16(위치 공유 지도)·11-23(그룹통화)와 다르게, 회비 요청 카드 구도로 새로 짰다.
흐름: 1 회비 요청(결론) → 2 "오늘 바로 사?" 답(발동 기준 재논의·20조원대 검토) → 3 비유(모임통장: 걷기 ≠ 쓰기) → 4 주말 사이 시장 반응(금요일 밤 반도체·나스닥, 비트코인, OPEC+) → 5 공지(오늘 시나리오 3) → 6 이번 주 일정·마무리.
숫자는 2026-11-30 카드·sources.md에 있는 것만 쓴다. ('10.7조'는 카드의 10조7,600억원을 줄여 쓴 표기 — 한국경제TV 제목과 같은 표기)
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes punch2{0%{transform:scale(1)}12%{transform:scale(1.15)}24%{transform:scale(.96)}34%{transform:scale(1.04)}46%,100%{transform:scale(1)}}
@keyframes jolt2{0%,100%{transform:translateX(0)}20%{transform:translateX(-16px)}40%{transform:translateX(14px)}60%{transform:translateX(-9px)}80%{transform:translateX(5px)}}
@keyframes buzz{0%,100%{transform:rotate(0)}20%{transform:rotate(-4deg)}40%{transform:rotate(4deg)}60%{transform:rotate(-3deg)}80%{transform:rotate(2deg)}}
@keyframes coin{0%{transform:translateY(-120px) rotate(0);opacity:0}15%{opacity:1}80%{opacity:1}100%{transform:translateY(330px) rotate(540deg);opacity:0}}
@keyframes zoom2{0%{transform:scale(1)}30%{transform:scale(1.06)}100%{transform:scale(1)}}
@keyframes glow{0%,100%{box-shadow:0 0 0 0 rgba(255,227,110,.0)}50%{box-shadow:0 0 0 18px rgba(255,227,110,.45)}}
.p2{display:inline-block;transform-origin:50% 60%;animation:punch2 1.1s ease-out var(--d,0s) both, jolt2 .45s ease-out calc(var(--d,0s) + .05s) both}
.buzz{animation:buzz .45s ease-in-out var(--d,0s) 3}
.coin{position:absolute;font-size:70px;animation:coin 1.1s cubic-bezier(.4,0,.8,.6) var(--d,0s) both}
.zoom2{transform-origin:50% 50%;animation:zoom2 .7s ease-out var(--d,0s) both}
.glow{animation:glow 1s ease-in-out var(--d,0s) infinite}
</style>"""

def coins(d0, xs):
    return "".join(f'<div class="coin" style="left:{x}px;top:110px;--d:{d0 + i*.12:.2f}s">🪙</div>' for i, x in enumerate(xs))

# 1 ── 결론 먼저: 0초에 숫자·결론·회비 요청 카드·놀란 별콩이가 모두 보인다
S[1] = (1, page(FX + f'''
{stars(14, 130, 0, 180)}
{head("밤사이 단톡방 · 11.30 MON", 1, "#F6EEE4")}
<div class="abs" style="left:0;width:1080px;top:188px;text-align:center;font-size:44px;color:#C9D6FF">증안펀드 · 29일(일) 납입 결정</div>
<div class="abs" style="left:0;width:1080px;top:246px;text-align:center"><span class="p2" style="--d:0s;font-size:220px;line-height:1;color:#FFE36E;-webkit-text-stroke:10px {L};paint-order:stroke fill">10.7조</span></div>
<div class="abs" style="left:0;width:1080px;top:490px;text-align:center;font-size:80px;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">증안펀드, <span style="color:#FFE36E">돈 걷는다</span></div>
<div class="chat zoom2" style="left:44px;top:630px;width:982px;height:560px;--d:.3s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="abs buzz" style="left:{P}px;top:118px;width:{IW}px;height:400px;--d:.1s">
    <div class="glow" style="width:{IW}px;height:400px;box-sizing:border-box;background:#FFE36E;border:6px solid {L};border-radius:34px;padding:26px 36px;--d:.6s">
      <div style="font-size:44px">💸 모임통장 회비 입금 요청</div>
      <div style="font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#6B5A50;margin-top:10px">보내는 곳: 증안펀드 · 약정해 둔 돈</div>
      <div style="font-size:92px;line-height:1.15;margin-top:6px">10조7,600억원</div>
      <div style="margin-top:12px;display:inline-block;background:#fff;border:5px solid {L};border-radius:999px;padding:6px 34px;font-size:40px">입금하기</div>
    </div>
  </div>
  {coins(.25, [80, 300, 520, 760])}
</div>
{stamp("납입 결정", 600, 1020, .4, -12)}
<div class="abs" style="left:40px;top:1200px;width:420px"><div class="shiver">{mascot("star", "surprised", "up")}</div></div>
{sfx("띠링!", 470, 1215, 76, .0, 8, "#8FE3A1")}
{sfx("쾅!", 880, 170, 80, .4, -10, "#FFE36E")}
{sfx("짤랑!", 720, 1330, 76, .7, -6, "#FFE36E")}
''', "#262B55"))

# 2 ── 답: 오늘 바로 사? → 아직 모으는 단계
S[2] = (1, page(FX + f'''
{head("오늘 바로 사?", 2, "#F6EEE4")}
{chat("💬 밤사이 단톡방 (4)", 44, 200, 982, 1180, 0, f"""
  {msg("star", "그럼 오늘 바로<br>주식 사는 거야? 🤔", 110, .1, "r", "surprised")}
  {msg("bamtol", '아니! 지금은 <b>돈을 모으는</b> 단계야.<br>전액을 곧바로 넣는 건 아니래', 310, .6, mood="normal")}
  {numbox("발동 기준 (2020년 지침)", '<span style="font-size:.8em">코스피 1500선</span>', COL2[0], 560, 1.1, L)}
  {numbox("오늘 오전 회의", '<span class="thump" style="--d:1.6s;font-size:.8em">20조원대 검토</span>', COL2[1], 560, 1.35, RED)}
  {msg("owl", '기준이 너무 낮아서<br><b>다시 논의</b>한대!', 820, 1.9, mood="surprised")}
""")}
''', "#2B3060"))

# 3 ── 비유: 증안펀드 = 모임통장 (걷기 ≠ 쓰기)
S[3] = (1, page(FX + f'''
{head("달떡이의 비유", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="abs" style="left:0;right:0;top:36px;text-align:center;font-size:76px;line-height:1.2"><span class="p2" style="--d:.1s">증안펀드 =<br>반 친구들 <span style="color:#E8590C">모임통장</span></span></div>
  {numbox("1단계 · 29일 결정", "회비 걷기", COL2[0], 260, .5, RED)}
  {numbox("2단계 · 아직 미정", "통장으로 사기", COL2[1], 260, .85, "#6B5A50")}
  <div class="abs a-fade" style="left:{P}px;top:450px;width:{IW}px;text-align:center;font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50;--d:1.1s">평소엔 '낼게!' 약속(약정)만 해 두다가, 이번에 실제로 돈을 걷는다<br>언제 쓸지 규칙(발동 기준)은 다시 정한다</div>
  {ch(mascot("moon", "happy", "point"), P, 560, 260, 1.4, "a-sl", "squish")}
  {bub("걷는 것과 쓰는 건<br><b>다른 단계</b>야!<br>실제로 사면 2008년 이후 처음", 320, 600, 1.6, "t-left", style="font-size:44px")}
  <div class="abs a-fade" style="left:{P}px;top:900px;width:{IW}px;text-align:center;font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#6B5A50;--d:2.2s">대통령: "할 수 있는 건 다 해봐야" · 효과엔 의문도 함께 밝혀</div>
</div>
''', "#30366E"))

# 4 ── 주말 사이 시장 반응
S[4] = (1, page(FX + f'''
{head("주말 사이, 시장은?", 4, "#F6EEE4")}
{chat("💬 밤사이 단톡방 (4)", 44, 200, 982, 1180, 0, f"""
  {msg("owl", '서울 장 끝난 <b>금요일 밤</b>,<br>미국 반도체가 반등했어!', 110, .1, mood="happy")}
  {numbox("필라델피아 반도체", '<span class="thump" style="--d:.8s">▲4.69%</span>', COL2[0], 330, .45, RED)}
  {numbox("나스닥 (27일)", '<span class="thump" style="--d:1.0s">▲2.31%</span>', COL2[1], 330, .7, RED)}
  {msg("star", "한국엔 오늘 처음 반영? 😮", 560, 1.3, "r", "happy")}
  {msg("bamtol", '비트코인은 <b>6만 달러 아래</b>,<br>OPEC+는 산유량 결정을 6월로', 730, 1.9, mood="normal")}
""")}
''', "#4A3E78"))

# 5 ── 공지: 오늘 시나리오 3
checks = [("금요일 밤 반도체 반등", "▲4.69%가 반영되면 반도체 업종이 힘받을 가능성"),
          ("오전 회의 결과", "증액·투입 기준이 나오면 하단을 받칠 가능성"),
          ("청문회 앞둔 경계", "젠슨 황 일정 앞 반도체 변동성 커질 가능성")]
rows = "".join(
    f'<div class="abs a-sl" style="left:{P}px;top:{300+i*190}px;width:{IW}px;height:166px;box-sizing:border-box;--d:{.5+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:80px;height:80px;border-radius:50%;background:#FFB27F;border:4px solid {L};font-size:48px;display:flex;align-items:center;justify-content:center">{i+1}</div>'
    f'<div><div style="font-size:52px">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:29px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
<div class="abs" style="right:-170px;top:-170px;width:520px;height:520px;border-radius:50%;background:#FFC6A0"></div>
{head("📌 단톡방 공지", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="abs" style="left:0;right:0;top:0;height:90px;background:#FFE36E;border-bottom:4px solid {L};font-size:40px;line-height:90px;padding-left:34px">📌 공지 · 밤톨이 · 오늘 한국장</div>
  <div class="abs" style="left:0;right:0;top:140px;text-align:center;font-size:80px"><span class="p2" style="--d:.1s">반도체 반등에 <span style="color:#E8590C">펀드까지?</span></span></div>
  {rows}
  {ch(mascot("bamtol", "happy", "point"), 680, 805, 220, 2.0, "a-sr", "squish")}
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.3s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 서울경제, 파이낸셜뉴스, 뉴시스, 아시아경제, 이투데이</div>
''', "#FFE1CC"))

# 6 ── 마무리: 이번 주 일정 + 팔로우
def daycard(day, date, t, col, d, hi=False):
    x, w = col
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="abs a-pop" style="left:{x}px;top:110px;width:{w}px;height:280px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:30px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.05">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("이번 주 일정 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="abs" style="left:{P}px;top:30px;font-size:42px;color:#FFC08A">이번 주, 이 날짜만!</div>
  {daycard("화 오전 9시", "12/1", "한국<br>11월 수출", COL3[0], .15)}
  {daycard("한국 4일 0시", "12/3", "젠슨 황<br>청문회", COL3[1], .3, True)}
  {daycard("금요일(현지)", "12/4", "미국<br>11월 고용", COL3[2], .45)}
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="abs" style="left:300px;top:320px;width:380px;height:380px;border-radius:50%;background:#FFC46B;border:5px solid {L};animation:sunrise 1s cubic-bezier(.2,.9,.3,1) both"></div>
  {ch(mascot("star", "happy", "wave"), 40, 230, 260, .3, "a-sl", "hop")}
  {ch(mascot("owl", "happy", "wave"), 660, 230, 260, .4, "a-sr", "squish")}
  {bub("내일 아침 8시에<br><b>또 톡할게요!</b>", 330, 40, .65, "t-down", "50%", "font-size:44px")}
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 파이낸셜뉴스, 한국경제, 한국경제TV, 머니투데이, 아시아경제, 헤럴드경제, 서울경제, 뉴시스, AP, 로이터, AFP, IT타임스, 코리안투데이<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.5), 3: (4.4, 1.5), 4: (4.2, 1.5), 5: (4.2, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "msg", .9), (1, .05, "thud", .8), (1, .1, "boing", .4), (1, .25, "sparkle", .5), (1, .3, "whoosh", .5), (1, .4, "thud", .9), (1, .5, "sparkle", .4), (1, .7, "ding", .6), (1, .9, "question", .6),
 (2, .05, "whoosh", .5), (2, .1, "msg", .7), (2, .6, "msg", .7), (2, 1.1, "pop", .6), (2, 1.35, "pop", .6), (2, 1.9, "msg", .6), (2, 2.0, "ding", .4),
 (3, .05, "whoosh", .5), (3, .1, "thud", .7), (3, .5, "pop", .6), (3, .85, "pop", .6), (3, 1.1, "tick", .4), (3, 1.4, "boing", .6), (3, 1.6, "ding", .7), (3, 2.2, "tick", .4),
 (4, .05, "whoosh", .5), (4, .1, "msg", .7), (4, .45, "sparkle", .6), (4, .7, "sparkle", .6), (4, 1.3, "msg", .6), (4, 1.4, "yay", .4), (4, 1.9, "msg", .6),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 2.0, "boing", .5),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .45, "pop", .6), (6, .65, "msg", .7), (6, .9, "jingle", .9),
]
