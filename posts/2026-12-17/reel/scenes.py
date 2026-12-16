"""2026-12-17 릴스 · 탐정 추리(detective) v12 — '결론 먼저' 훅, 장면 1 '손전등 수색 현장 — 어둠 속을 훑는 손전등 빛 아래 쓰러져 있던 반도체 칩 친구가 벌떡 일어서고, 양옆에서 정체 모를 두 손(?)이 받쳐 주는 장면 + 솟구치는 ▲ + 반등 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "이틀 밀린 뉴욕, 무엇이 다시 일으켰을까?" — 원인 찾기가 핵심(애플·마이크론 85억달러 계약 + 트럼프 '中에 반도체 수출 확대' 시사 → 반도체지수 ▲5.99%, 3대 지수 이틀 하락 끝).
          첫 칸(큰 지표 발표·급변: 소매판매는 예상 부합 제자리, 3대 지수 ▲0.43~1.48%) 해당 없음 → 둘째 칸 "왜 올랐지?" 1순위 detective(마지막 12-08, 최근 3일 12-14 chat·12-15 ranking·12-16 news 미사용).
흐름: 1 결론(필라델피아 반도체 ▲5.99%, '반도체가 다시 일어섰다', 칩을 받쳐 준 두 손 ?) → 2 사건 개요(이틀 밀린 3대 지수 모두 ▲, 소매판매는 제자리)
      → 3 첫 번째 손: 애플 × 마이크론 85억달러 계약(마이크론 ▲7.87%) → 4 두 번째 손: 트럼프 '中에 반도체 수출 확대' 시사(중국 측 발표, 구체 내용 없음) · 엔비디아 ▲3.41%·AMD ▲9.30%
      → 5 서울 현장 + 수사 노트(16일 코스피 ▲0.59% 5,039.69, 체크 3) → 6 다음 사건 예고(오늘 밤 마이크론 실적, 18일 한국장).
비유: 넘어진 반도체를 일으켜 세운 '두 손' — 최근 14일 비유(울타리·자물쇠·단골손님·소나기·편의점·한집살림·깁스·번지점프·공사 중단·반반 피자·한파·신호등·핫 차트·체온계)와 다름.
숫자·사실은 posts/2026-12-17 카드·sources.md에 있는 것만 쓴다. 출처들이 공통으로 꼽은 두 원인만 '손'으로 지목하고, 다른 요인을 '무죄'로 단정하지 않는다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes sweep{0%,100%{transform:rotate(-10deg)}50%{transform:rotate(10deg)}}
@keyframes standup{0%{transform:rotate(-78deg) translateY(30px)}55%{transform:rotate(8deg)}75%{transform:rotate(-4deg)}100%{transform:rotate(0)}}
@keyframes handL{0%{transform:translateX(-120px);opacity:0}100%{transform:none;opacity:1}}
@keyframes handR{0%{transform:translateX(120px);opacity:0}100%{transform:none;opacity:1}}
@keyframes upgo{0%{transform:translateY(60px);opacity:0}25%{opacity:1}100%{transform:translateY(-70px);opacity:0}}
.sweep{transform-origin:50% 0;animation:sweep 1.6s ease-in-out infinite}
.standup{transform-origin:50% 95%;animation:standup .7s cubic-bezier(.3,1.3,.5,1) .1s both}
.handL{animation:handL .4s cubic-bezier(.2,1.3,.4,1) .2s both}
.handR{animation:handR .4s cubic-bezier(.2,1.3,.4,1) .3s both}
.upgo{animation:upgo .9s ease-out infinite}
.num .v{white-space:nowrap}
</style>"""

# 탐정 모자 (밤톨이 좌표계)
HAT = (f'<path d="M92 96 q58 -26 116 0 l-6 12 q-52 -18 -104 0 z" fill="#8A6A4A" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M110 92 q4 -46 40 -50 q36 4 40 50 q-40 -12 -80 0 z" fill="#A8845E" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M112 84 q38 -10 76 0" fill="none" stroke="{L}" stroke-width="7"/>')

def hand(label, flip=False, color="#FFE0B8"):
    """받쳐 주는 손(장갑) + 물음표/이름표."""
    tf = ' transform="translate(140 0) scale(-1 1)"' if flip else ""
    return (f'<svg viewBox="0 0 140 150" width="130" height="140" overflow="visible"><g{tf}>'
            f'<path d="M0 70 H60 q14 -34 34 -30 q10 4 2 22 h30 q12 0 12 12 q0 10 -10 12 q10 2 10 12 q0 10 -10 12 q8 2 8 11 q0 11 -12 11 H60 q-10 12 -60 12 Z" '
            f'fill="{color}" stroke="{L}" stroke-width="5" stroke-linejoin="round"/></g>'
            f'<text x="{78 if not flip else 62}" y="40" text-anchor="middle" font-size="46" font-family="Jua" fill="#FFE36E" stroke="{L}" stroke-width="5" paint-order="stroke">{label}</text></svg>')

def torch():
    """손전등 빛 원뿔."""
    return (f'<svg viewBox="0 0 400 420" width="400" height="420" overflow="visible">'
            f'<path d="M180 0 L220 0 L400 420 L0 420 Z" fill="#FFF3B0" opacity=".28"/>'
            f'<rect x="176" y="-36" width="48" height="44" rx="8" fill="#5A5F7A" stroke="{L}" stroke-width="5"/></svg>')

# 1 ── 결론 먼저 (손전등 수색 현장): 0초에 숫자·결론·탐정(클로즈업, 놀람)·칩·두 손이 모두 보인다
#      0~1초: 숫자 펀치(0) → 칩이 벌떡 일어섬(.1~.8) → 두 손 쑥(.2·.3) → '반등!' 도장 쾅(.45) → ▲ 솟구침(상시) → '벌떡!'(.75) → 손전등 빛 흔들림·탐정 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 탐정 · 12.17 THU", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🔍 필라델피아 반도체 · 16일(현지)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲5.99%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">반도체가 <span style="color:#FFE36E">다시 일어섰다</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#2A2544">
  <div class="abs" style="left:0;right:0;bottom:0;height:130px;background:#4A4060;border-top:6px solid {L}"></div>
  <div class="col" style="top:40px;bottom:40px">
    <div style="font-size:40px;color:#FFE9C2">📁 사건 파일 · 누가 일으켜 세웠나?</div>
    {crow(
      f'<div style="width:480px;height:430px">'
      f'<div class="abs sweep" style="left:40px;top:0">{torch()}</div>'
      f'<div class="abs upgo" style="left:205px;top:40px;font-size:76px;color:#FF6B6B;-webkit-text-stroke:5px {L};paint-order:stroke fill">▲</div>'
      f'<div class="abs standup" style="left:140px;top:150px;width:200px">{chip("#BFE3FF")}</div>'
      f'<div class="abs handL" style="left:20px;top:250px">{hand("?")}</div>'
      f'<div class="abs handR" style="left:330px;top:250px">{hand("?", True)}</div>'
      f'{stamp("반등!", 150, 0, .45, -8).replace('style="', 'style="font-size:60px;', 1)}</div>',
      f'<div style="width:330px;margin-bottom:10px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mag() + HAT)}</div>'
      f'{sfx("벌떡!", 120, -30, 72, .75, 8, "#FFE36E")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 사건 개요: 이틀 밀렸던 3대 지수 모두 상승
S[2] = (1, page(FX + f'''
{head("사건 개요 · 모두 올랐다", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    {stack('<div style="font-size:44px;color:#C9D6FF">이틀 밀렸던 뉴욕</div>',
           f'<div style="font-size:84px;line-height:1.1"><span class="punch" style="--d:.1s">3대 지수 <span style="color:#FF8A8F">모두 ▲</span></span></div>', gap=10)}
    <div style="color:{L}">{crow(numbox("다우", "▲0.43%", (0, 250), 0, .4, RED), numbox("S&amp;P500", "▲1.17%", (0, 250), 0, .55, RED), numbox("나스닥", "▲1.48%", (0, 250), 0, .7, RED), gap=50)}</div>
    <div class="a-pop" style="--d:1.0s;width:800px;box-sizing:border-box;background:#FFF8E1;color:{L};border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:42px">
      🛒 11월 소매판매는 <span style="color:#E8590C">예상대로 제자리</span></div>
    {crow(chb("star", "surprised", "up", "", 250, 1.4, "a-sl", "hop"), rbub("누가 반도체를<br><b>일으켜 세웠지?!</b>", 1.6, "t-left", "font-size:50px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 첫 번째 손: 애플 × 마이크론 85억달러 계약
def tag(name, color, d, anim):
    return (f'<div class="{anim}" style="--d:{d}s;width:250px;box-sizing:border-box;background:{color};border:5px solid {L};border-radius:24px;'
            f'padding:20px 0;text-align:center;font-size:54px;box-shadow:0 6px 0 rgba(0,0,0,.15)">{name}</div>')
S[3] = (1, page(FX + f'''
{head("첫 번째 손 · 큰 계약", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:50px;line-height:1.25;text-align:center">🖐 단서 ① <span style="color:#E8590C">손잡은 두 회사</span></div>
    {crow(tag("애플", "#FFFFFF", .2, "a-sl"), f'<div class="a-pop" style="--d:.5s;font-size:96px">🤝</div>', tag("마이크론", "#D9ECFF", .2, "a-sr"), gap=30)}
    {stack('<div style="font-size:40px;color:#6B5A50">미국에서 만드는 메모리 칩 계약</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:.8s;color:#E8590C;-webkit-text-stroke:6px {L};paint-order:stroke fill">85억달러</span></div>', gap=8)}
    {numbox("마이크론", "▲7.87%", (0, 320), 0, 1.1, RED)}
    {crow(chb("owl", "happy", "hold", p_tablet(), 210, 1.4, "a-sl", "squish"),
          rbub("큰 계약 소식에<br><b>반도체주가 번쩍!</b>", 1.6, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 두 번째 손: 트럼프 '中에 반도체 수출 확대' 시사
S[4] = (1, page(FX + f'''
{head("두 번째 손 · 수출 발언", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:50px;line-height:1.25;text-align:center">🖐 단서 ② <span style="color:#E8590C">트럼프 대통령</span></div>
    <div class="a-pop" style="--d:.2s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:18px;padding:18px 24px;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">
      <div style="font-size:60px;line-height:1.25">“중국에 반도체<br><span class="thump" style="--d:.6s;color:#E8590C">수출 늘릴 용의</span>”</div>
      <div style="font-size:32px;color:#6B5A50;margin-top:8px">중국 측 발표 · 미중 정상 반도체 협력</div></div>
    {crow(numbox("엔비디아", "▲3.41%", (0, 300), 0, .8, RED), numbox("AMD", "▲9.30%", (0, 300), 0, .95, RED), gap=60)}
    {nar("단, <b>구체적인 내용</b>은 아직 나오지 않았어요", 0, 0, 1.2, "font-size:38px;text-align:center")}
    {crow(chb("bamtol", "happy", "point", HAT, 220, 1.5, "a-sl", "squish"), rbub("두 손이 함께<br><b>받쳐 줬네요!</b>", 1.7, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 서울 현장 + 수사 노트 (오늘 한국장 체크 3)
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("수사 노트 · 오늘의 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div style="font-size:40px;line-height:1.1;color:#6B5A50">🇰🇷 어제 코스피 5,039.69</div>',
           f'<div style="font-size:96px;line-height:.95"><span class="punch" style="--d:.1s;color:{RED}">▲0.59%</span></div>',
           '<div style="font-size:32px;color:#6B5A50">장 초반 2% 넘게 밀렸다가 상승 전환</div>', gap=12)}
    {stack(note(1, "반도체 반등 이어질까", "필라델피아 반도체 ▲5.99%, 반도체 업종 강한 출발 가능성", .5),
           note(2, "외국인 9거래일 연속 순매도", "매도가 줄어들면 지수 부담이 덜해질 가능성", .95),
           note(3, "유가 3% 안팎 급등", "WTI ▲2.97%, 정유엔 우호적·연료비 업종엔 부담 가능성", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", HAT, 180, 2.0, "a-sl", "squish"), rbub("수사 노트 셋,<br><b>꼭 챙겨요!</b>", 2.2, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.3s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 아시아경제, SBS, 헤럴드경제, 뉴스1, 뉴스핌, 서울신문, 이투데이</div>
''', "#FFE1CC"))

# 6 ── 다음 사건 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:330px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:70px;line-height:1.15">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 탐정 · 다음 사건", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📁 다음 사건 파일</div>
    {crow(daycard("오늘 밤 · 17일(현지)", "마이크론", "실적 발표<br>장 마감 뒤", .15, True), daycard("금요일 · 한국장", "12/18", "성적표 받아 든<br>첫 장", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("마이크론 성적표는 내일 아침 8시,<br><b>탐정이 정리해 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 뉴스핌, 이투데이, 이데일리, 서울신문, 파이낸셜뉴스, 야후파이낸스, SBS Biz<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.9, 1.5), 3: (4.0, 1.55), 4: (4.0, 1.55), 5: (3.9, 1.45), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "tension", .5), (1, .1, "boing", .7), (1, .2, "whoosh", .5), (1, .3, "whoosh", .5), (1, .45, "thud", 1), (1, .75, "sparkle", .8),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "pop", .6), (2, .55, "pop", .7), (2, .7, "pop", .8), (2, 1.0, "tick", .8), (2, 1.4, "question", .6), (2, 1.6, "pop", .8),
 (3, .05, "whoosh", .5), (3, .2, "whoosh", .6), (3, .5, "ding", .7), (3, .8, "dundun", .7), (3, 1.2, "pop", .7), (3, 1.5, "pop", .8), (3, 1.6, "boing", .5),
 (4, .05, "whoosh", .5), (4, .2, "shutter", .7), (4, .6, "ding", .6), (4, .8, "pop", .6), (4, .95, "pop", .7), (4, 1.2, "tick", .8), (4, 1.5, "boing", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
