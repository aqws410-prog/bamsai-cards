"""형식: 밤사이 일기예보 v7 (검수 전 · 2026-11-29 일요일판) — 밤톨이 기상캐스터, 솜부엉 예보관, 별콩이 시청자.
장면 1 새 구도: 위쪽 초대형 ▲0.94% + 결론 '널뛰다 결국 제자리' + '변덕 특보' 도장 + 아래 지붕 위 풍향계(0~1.4초 이리저리 미친 듯 돌다 멈춤)
 + 해/먹구름이 번갈아 깜박이는 하늘 + 캐스터 클로즈업(놀람).
흐름: 1 결론 먼저 → 2 코스피 주간 날씨 달력(쨍쨍↔폭우) → 3 지수별 날씨 카드 5장(모두 해, 코스닥 가장 쨍쨍)
→ 4 주말: 증안펀드 = 비 올 때 다 같이 쓰는 큰 우산(오늘 투자관리위·내일 긴급회의·20조원까지 키울지) + OPEC+ 동결 전망 → 5 다음 주 예보(수출·청문회·고용 + 체크 3) → 6 마침.
핵심 비유: 하루는 쨍쨍, 하루는 폭우 — 변덕 날씨(풍향계가 빙글빙글) / 증안펀드 = 공동 큰 우산.
숫자는 2026-11-29 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes vane{0%{transform:rotate(-30deg)}12%{transform:rotate(160deg)}26%{transform:rotate(-120deg)}42%{transform:rotate(95deg)}58%{transform:rotate(-55deg)}74%{transform:rotate(25deg)}88%{transform:rotate(-8deg)}100%{transform:rotate(0)}}
@keyframes swapA{0%,24%{opacity:1}25%,49%{opacity:0}50%,74%{opacity:1}75%,100%{opacity:0}}
@keyframes swapB{0%,24%{opacity:0}25%,49%{opacity:1}50%,74%{opacity:0}75%,100%{opacity:1}}
@keyframes flash{0%{opacity:0}10%{opacity:.7}100%{opacity:0}}
@keyframes streak{from{transform:translate(0,-60px)}to{transform:translate(-40px,160px)}}
@keyframes sway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes umb{0%{transform:translateY(-260px) scale(.6);opacity:0}70%{transform:translateY(12px) scale(1.04);opacity:1}100%{transform:translateY(0) scale(1);opacity:1}}
.rainl{position:absolute;width:5px;height:46px;border-radius:3px;background:rgba(190,215,255,.85);animation:streak .55s linear infinite}
.sway{animation:sway 1.4s ease-in-out infinite;transform-origin:50% 100%}
.swapA{animation:swapA .8s steps(1) infinite}
.swapB{animation:swapB .8s steps(1) infinite}
</style>"""

def vane(cx, top):
    """지붕 위 풍향계. 화살표가 0초부터 이리저리 돌다가 1.4초에 멈춘다."""
    arrow = (f'<svg width="420" height="140" viewBox="-210 -70 420 140" overflow="visible">'
             f'<path d="M-170 0 H150" stroke="{L}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M190 0 L130 -42 L140 0 L130 42 Z" fill="#FF5A5F" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-185 -50 L-140 0 L-185 50 L-160 0 Z" fill="#7DB4FF" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
             f'<circle r="20" fill="#FFD84D" stroke="{L}" stroke-width="7"/></svg>')
    return (f'<div class="abs" style="left:{cx-12}px;top:{top+60}px;width:24px;height:300px;background:#6B4A2E;border:6px solid {L};border-radius:12px"></div>'
            f'<div class="abs" style="left:{cx-210}px;top:{top}px;width:420px;height:140px;animation:vane 1.4s cubic-bezier(.3,.7,.4,1) both">{arrow}</div>')

def rain(n, seed, x0, x1, y0, y1, cls=""):
    import random
    rnd = random.Random(seed)
    return "".join(f'<div class="rainl {cls}" style="left:{rnd.randint(x0,x1)}px;top:{rnd.randint(y0,y1)}px;animation-delay:-{rnd.random()*.55:.2f}s"></div>' for _ in range(n))

# 1 ── 결론 먼저: 0초에 숫자·결론·캐스터·풍향계가 모두 보인다
S[1] = (1, page(FX + f'''
{stars(10, 129, 0, 160)}
{head("밤사이 날씨 · 11.29 SUN", 1, "#F6EEE4")}
<div class="abs" style="left:0;width:1080px;top:200px;text-align:center;font-size:48px;color:#C9D6FF">코스피 · 지난주(11/23~27)</div>
<div class="abs" style="left:0;width:1080px;top:268px;text-align:center"><span class="punch" style="--d:0s;font-size:210px;line-height:1;color:#FF6B70;-webkit-text-stroke:10px {L};paint-order:stroke fill">▲0.94%</span></div>
<div class="abs" style="left:44px;top:520px;width:982px;height:200px;box-sizing:border-box;background:#FFF1E2;border:6px solid {L};border-radius:40px;box-shadow:0 8px 0 rgba(0,0,0,.25);display:flex;align-items:center;justify-content:center;text-align:center;font-size:84px;line-height:1.15">
  <div>널뛰다 결국 <span style="color:#E8590C">제자리</span></div>
</div>
{stamp("변덕 특보", 700, 455, .35, 10)}
<div class="panel" style="left:44px;top:770px;width:982px;height:610px;background:#33407A;overflow:hidden">
  <div class="swapB">{rain(22, 11, 0, 560, -40, 420)}</div>
  <div class="abs swapA" style="left:400px;top:24px">{wx_icon("sun", 160)}</div>
  <div class="abs swapB" style="left:400px;top:24px">{wx_icon("storm", 160)}</div>
  <div class="abs" style="left:0;top:470px;width:600px;height:0;border-left:300px solid transparent;border-right:300px solid transparent;border-bottom:150px solid #8C5A3C"></div>
  {vane(300, 230)}
  <div class="abs" style="left:590px;top:170px;width:380px"><div class="hop" style="animation:hop .6s ease-out .6s 1 both">{mascot("bamtol", "surprised", "point")}</div></div>
</div>
<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:#FFF6D8;pointer-events:none;animation:flash .45s ease-out .3s both"></div>
{sfx("빙글빙글!", 60, 800, 70, .3, -8, "#FFE36E")}
''', "#262B55"))

# 2 ── 코스피 주간 날씨 달력: 쨍쨍 ↔ 폭우
def day(i, dname, kind, val, color, d, hi=False):
    w, gap = 166, 18
    x = P + i * (w + gap)
    bg = "#FFF3C4" if hi else "#fff"
    return (f'<div class="abs a-pop" style="left:{x}px;top:330px;width:{w}px;height:360px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};border-radius:26px;text-align:center;padding-top:14px">'
            f'<div style="font-size:42px">{dname}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:4px">{wx_icon(kind, 116)}</div>'
            f'<div style="font-size:38px;line-height:1.2;margin-top:8px;color:{color}">{val}</div></div>')
S[2] = (1, page(FX + f'''
{head("지난주 날씨 달력", 2, "#F6EEE4")}
<div class="panel" style="left:44px;top:200px;width:982px;height:1200px;background:#EEF2FA">
  <div class="abs" style="left:0;right:0;top:40px;text-align:center;font-size:88px;line-height:1.15"><span class="punch" style="--d:.05s">하루는 <span style="color:{RED}">쨍쨍</span>,<br>하루는 <span style="color:{BLUE}">폭우</span></span></div>
  {day(0, "23일 월", "rain", "▼3.31%", BLUE, .3)}{day(1, "24일 화", "sun", "▲6.32%", RED, .45, True)}{day(2, "25일 수", "storm", "▼6.16%", BLUE, .6, True)}{day(3, "26일 목", "partly", "▲0.29%", RED, .85)}{day(4, "27일 금", "sun", "▲4.34%", RED, 1.05)}
  <div class="abs" style="left:0;right:0;top:720px;text-align:center;font-size:34px;color:#55607A">코스피 하루 등락</div>
  {ch(mascot("owl", "surprised", "point"), P, 820, 280, 1.3, "a-sl", "squish")}
  {bub("24일 <b style='color:#E03131'>▲6.32%</b>,<br>다음 날 <b style='color:#2F6BD8'>▼6.16%</b>!", 340, 880, 1.5, "t-left", style="font-size:50px")}
</div>
''', "#2B3060"))

# 3 ── 지수별 날씨 카드 5장: 모두 해, 코스닥이 가장 쨍쨍
def card5(i, kind, name, val, d, hi=False):
    w, gap = 166, 18
    x = P + i * (w + gap)
    bg = "#FFF3C4" if hi else "#fff"
    return (f'<div class="abs a-pop" style="left:{x}px;top:300px;width:{w}px;height:390px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};border-radius:26px;text-align:center;padding-top:18px">'
            f'<div style="display:flex;justify-content:center">{wx_icon(kind, 120)}</div>'
            f'<div style="font-size:40px;line-height:1.2;margin-top:10px">{name}</div>'
            f'<div style="font-size:36px;line-height:1.2;margin-top:12px;color:{RED}">{val}</div></div>')
S[3] = (1, page(FX + f'''
{head("지난주 날씨 카드", 3, "#EDEAF8")}
<div class="panel" style="left:44px;top:200px;width:982px;height:1200px;background:#EEE9FF">
  <div class="abs" style="left:0;right:0;top:40px;text-align:center;font-size:88px;line-height:1.15"><span class="punch" style="--d:.05s">다섯 곳 모두 <span style="color:#E8590C">해</span>,<br>코스닥이 <span style="color:{RED}">가장 쨍쨍</span></span></div>
  {card5(0, "sun", "다우", "▲5.46%", .3)}{card5(1, "sun", "S&amp;P", "▲5.60%", .45)}{card5(2, "sun", "나스닥", "▲6.68%", .6)}{card5(3, "partly", "코스피", "▲0.94%", .85)}{card5(4, "sun", "코스닥", "▲9.81%", 1.05, True)}
  <div class="abs" style="left:0;right:0;top:720px;text-align:center;font-size:34px;color:#55607A">한 주 등락 · 11월 20일 종가 대비</div>
  {ch(mascot("star", "happy", "up"), 40, 820, 260, 1.3, "a-sl", "hop")}
  {bub("미국은 <b>1년여 만에</b><br>가장 좋은 한 주였대요", 330, 880, 1.5, "t-left", style="font-size:50px")}
</div>
''', "#30366E"))

# 4 ── 주말: 증안펀드 = 다 같이 쓰는 큰 우산
def umbrella(x, y, w, d):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;animation:umb .6s cubic-bezier(.2,.9,.3,1.2) both;animation-delay:{d}s">'
            f'<svg viewBox="0 0 300 220" width="{w}" overflow="visible">'
            f'<path d="M10 110 Q150 -40 290 110 Q255 92 220 110 Q185 92 150 110 Q115 92 80 110 Q45 92 10 110 Z" fill="#FFB27F" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M150 110 V190 Q150 212 128 212 Q108 212 108 192" stroke="{L}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<text x="150" y="88" text-anchor="middle" font-size="40" fill="{L}" font-family="Jua">증안펀드</text></svg></div>')
def line(t, top, d, anim, bg):
    return (f'<div class="abs {anim}" style="left:{P}px;top:{top}px;width:{IW}px;--d:{d}s;box-sizing:border-box;background:{bg};border:4px solid {L};border-radius:24px;padding:16px 26px;font-size:44px;text-align:center;line-height:1.25">{t}</div>')
S[4] = (1, page(FX + f'''
{head("주말 날씨", 4, "#F6EEE4")}
<div class="panel" style="left:44px;top:200px;width:982px;height:1200px;background:#2F3570;overflow:hidden">
  {rain(30, 23, 0, 960, -40, 420)}
  <div class="abs" style="left:0;right:0;top:34px;text-align:center;font-size:84px;color:#fff;-webkit-text-stroke:6px {L};paint-order:stroke fill"><span class="punch" style="--d:.05s">비 오면 펼칠 <span style="color:#FFE36E">큰 우산</span></span></div>
  {umbrella(311, 150, 360, .2)}
  {line("<b style='color:#E8590C;font-weight:400'>증안펀드</b> = 증시가 크게 흔들릴 때<br>돈을 넣어 받쳐 주는 공동 기금", 420, .6, "a-sl", "#fff")}
  {line("오늘(29일) 투자관리위원회<br>내일(30일) 5대 금융지주 긴급회의", 610, 1.0, "a-sr", "#E6F0FF")}
  {line("10조원대 → <b style='color:{RED};font-weight:400'>20조원</b>까지 키울지 논의", 800, 1.4, "a-sl", "#FFF3C4")}
  {ch(mascot("bamtol", "normal", "point"), P, 950, 230, 1.8, "a-sl", "squish")}
  {bub("산유국 OPEC+도 오늘 회의,<br>생산 <b>동결</b> 전망이에요", 300, 990, 2.0, "t-left", style="font-size:44px")}
</div>
''', "#4A3E78"))

# 5 ── 다음 주 예보 (일정 3 + 체크 3)
def drow(i, date, dayname, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    tag = f'<span style="margin-left:14px;font-size:28px;background:{L};color:#FFE59A;border-radius:999px;padding:2px 14px;vertical-align:middle">한국 영향 1순위</span>' if hi else ""
    return (f'<div class="abs a-sl" style="left:{P}px;top:{170+i*150}px;width:{IW}px;height:130px;box-sizing:border-box;--d:{d}s;background:{bg};border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:24px;padding:0 24px">'
            f'<div style="flex:none;width:170px;text-align:center"><div style="font-size:52px;line-height:1">{date}</div><div style="font-size:26px;color:#6B5A50">{dayname}</div></div>'
            f'<div style="font-size:42px;line-height:1.15">{t}{tag}</div></div>')
def chk(i, t, d):
    x, w = COL3[i]
    return (f'<div class="abs a-pop" style="left:{x}px;top:690px;width:{w}px;height:170px;box-sizing:border-box;--d:{d}s;background:#FFB27F;border:4px solid {L};border-radius:24px;text-align:center;padding-top:16px">'
            f'<div style="font-size:36px">체크 {i+1}</div><div style="font-size:42px;line-height:1.15;margin-top:6px">{t}</div></div>')
S[5] = (1, page(FX + f'''
<div class="abs" style="right:-170px;top:-170px;width:520px;height:520px;border-radius:50%;background:#FFC6A0"></div>
{head("다음 주 예보", 5, L)}
<div class="panel" style="left:44px;top:200px;width:982px;height:1080px;background:#FFFDF6">
  <div class="abs" style="left:0;right:0;top:36px;text-align:center;font-size:84px"><span class="punch" style="--d:.05s">다음 주 <span style="color:#E8590C">예보</span></span></div>
  {drow(0, "1일", "화 오전 9시", "한국 11월 수출<br><span style='font-size:30px'>로이터 전망 <span style='color:{RED}'>▲96.8%</span></span>", .3)}
  {drow(1, "4일", "한국시간 0시", "젠슨 황 美 상원 청문회", .6, True)}
  {drow(2, "4일", "금 · 미국 현지", "미국 11월 고용<br><span style='font-size:30px'>8~9일 FOMC 앞 마지막 큰 지표</span>", .9)}
  {chk(0, "젠슨 황<br>청문회", 1.4)}{chk(1, "수출·<br>증안펀드", 1.75)}{chk(2, "미국<br>고용", 2.1)}
  {cbub("한국엔 <b>젠슨 황 청문회</b>가<br>가장 큰 변수예요", 915, 2.5, "t-up", style="font-size:44px")}
</div>
<div class="src a-fade" style="top:1300px;color:#6B5A50;--d:2.6s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 이투데이, 마켓잉크, 글로벌이코노믹, 로이터, 데일리환경</div>
''', "#FFE1CC"))

# 6 ── 마침
S[6] = (1, page(FX + f'''
{head("밤사이 날씨 · 마침", 6, L)}
<div class="panel" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2">
  <div class="abs" style="left:271px;top:600px;width:440px;height:440px;border-radius:50%;background:#FFC46B;border:6px solid {L};box-sizing:border-box;animation:sunrise .9s cubic-bezier(.2,.9,.3,1) both"></div>
  <div class="abs a-pop" style="left:0;right:0;top:60px;--d:.2s;text-align:center;font-size:44px">내일(월) 아침 예보</div>
  <div class="abs a-pop" style="left:0;right:0;top:130px;--d:.3s;text-align:center;font-size:90px;line-height:1.15">아침 8시<br>주말 시장 반응</div>
  <div class="abs a-rise" style="left:0;right:0;top:370px;--d:.5s;text-align:center;font-size:42px">미국 지수 선물 <span style="color:#E8590C">월요일 아침 8시</span> 거래 시작</div>
  {ch(mascot("star", "happy", "wave"), 40, 640, 250, .5, "a-sl", "hop")}
  {ch(mascot("moon", "happy", "wave"), 690, 630, 250, .6, "a-sr", "squish")}
  {cbub("변덕 날씨 지나고,<br>다음 주 <b>예보</b>도 챙겨요!", 480, .8, "t-down", style="font-size:44px")}
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.0s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1390px;color:#6B5A50;--d:1.1s">출처: AP, 파이낸셜뉴스, 서울경제, 이투데이, 마켓잉크, 한국경제<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.6), 3: (3.6, 1.6), 4: (4.6, 1.6), 5: (4.4, 1.6), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "forecast", .9), (1, .05, "whoosh", .6), (1, .3, "thunder", .6), (1, .35, "thud", .8),
 (1, .6, "boing", .6), (1, .7, "whoosh", .5), (1, 1.4, "ding", .6),
 (2, .05, "thud", .7), (2, .3, "rain", .4), (2, .45, "sparkle", .5), (2, .6, "thunder", .5), (2, .85, "pop", .4), (2, 1.05, "sparkle", .4), (2, 1.3, "boing", .6), (2, 1.5, "pop", .8),
 (3, .05, "thud", .7), (3, .3, "pop", .4), (3, .45, "pop", .4), (3, .6, "pop", .4), (3, .85, "pop", .4), (3, 1.05, "sparkle", .6), (3, 1.3, "yay", .5), (3, 1.5, "pop", .8),
 (4, .0, "rain", .5), (4, .05, "thud", .6), (4, .2, "whoosh", .6), (4, .6, "whoosh", .5), (4, 1.0, "whoosh", .5), (4, 1.4, "ding", .6), (4, 1.8, "boing", .5), (4, 2.0, "pop", .8),
 (5, .05, "forecast", .7), (5, .3, "whoosh", .5), (5, .6, "whoosh", .5), (5, .9, "whoosh", .5), (5, 1.4, "CHECK1", 1), (5, 1.75, "CHECK2", 1), (5, 2.1, "CHECK3", 1), (5, 2.5, "pop", .8),
 (6, .0, "sunrise", .8), (6, .3, "pop", .6), (6, .5, "boing", .6), (6, .8, "pop", .8), (6, 1.0, "jingle", .9),
]
