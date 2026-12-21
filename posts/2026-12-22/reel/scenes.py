"""2026-12-22 릴스 · 탐정 추리(detective) v13 — '결론 먼저' 훅, 장면 1 '엘리베이터 층 표시판 — 1·2·3·4층 불이 차례로 켜지며 4층 도착(띵!) + 문 틈 사이 정체 모를 세 그림자(?) + 돋보기 든 놀란 탐정 클로즈업 + 4일째 상승 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "앤트로픽 4% 밀려도 뉴욕 증시는 왜 나흘째 올랐을까?" — 원인 찾기가 핵심(앤트로픽 나스닥100 편입 첫날 ▼4.2%에도 빅테크 강세로 S&P500 4거래일 연속 ▲).
          첫 칸(큰 지표 발표·급변: 지표 없음, 3대 지수 ▲0.45~0.66%) 해당 없음 → 둘째 칸 "왜 올랐지?" 1순위 detective(마지막 12-17, 최근 3일 12-19 clinic·12-20 weather·12-21 chat 미사용).
흐름: 1 결론(S&P500 ▲0.66%, '뉴욕 4일째 상승', 엘리베이터 4층 도착) → 2 사건 개요: 한 승객(앤트로픽 ▼4.2%, 장중 한때 11%대)이 내렸는데 엘리베이터(3대 지수)는 올라감
      → 3 주범 지목: 줄을 당긴 빅테크 3인조(알파벳 ▲2.7%·MS ▲1.5%·메타 ▲1.4%) → 4 무거운 짐: 반도체 수출통제법(상원 만장일치, 반도체지수 ▼0.68%) + 미 10년물 5% 위
      → 5 서울 현장 + 수사 노트(21일 코스피 5,290.34 ▲2.72%, 12월 1~20일 수출 789억달러 역대 최대, 체크 3) → 6 다음 사건 예고(23일 현지 PCE·GDP, 25일 휴장).
비유: 지수 = 엘리베이터. 한 승객(앤트로픽)이 내렸어도 줄을 당긴 힘센 셋(빅테크)이 끌어올렸고, 반도체 칸엔 무거운 짐(수출통제 법안)이 실렸다.
      최근 14일 비유(신호등·핫 차트·체온계·두 손·높이뛰기·엑스레이·무지개·시소·번지점프·공사 중단·반반 피자·한파)와 다름.
숫자·사실은 posts/2026-12-22 카드·sources.md에 있는 것만 쓴다. 출처들이 공통으로 꼽은 원인(대형 기술주)만 주범으로 지목하고, 다른 요인을 '무죄'로 단정하지 않는다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"
ORANGE = "#E8590C"

FX = """<style>
@keyframes lampon{0%{background:#3A3550;color:#8A82A8;box-shadow:none}100%{background:#FFD84D;color:#3A2A1A;box-shadow:0 0 26px rgba(255,216,77,.9)}}
@keyframes lampoff{0%{background:#3A3550}40%{background:#FFE9A0}100%{background:#3A3550}}
@keyframes peek{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes rise{0%{transform:translateY(90px)}100%{transform:translateY(0)}}
@keyframes slideout{0%{transform:translateX(0)}100%{transform:translateX(-26px) rotate(-6deg)}}
@keyframes heavy{0%,100%{transform:translateY(0)}50%{transform:translateY(8px)}}
.lamp{width:96px;height:96px;box-sizing:border-box;border-radius:50%;border:5px solid #1E1A2E;background:#3A3550;color:#8A82A8;font-size:56px;line-height:86px;text-align:center}
.lit{animation:lampon .12s steps(1) both;animation-delay:var(--d,0s)}
.blink{animation:lampoff .3s ease-out both;animation-delay:var(--d,0s)}
.peek{display:inline-block;animation:peek 1.1s ease-in-out infinite;animation-delay:var(--d,0s)}
.rise{animation:rise .7s cubic-bezier(.2,1.2,.4,1) both}
.heavy{display:inline-block;animation:heavy 1s ease-in-out infinite}
.num .v{white-space:nowrap}
</style>"""

# 탐정 모자 (밤톨이 좌표계)
HAT = (f'<path d="M92 96 q58 -26 116 0 l-6 12 q-52 -18 -104 0 z" fill="#8A6A4A" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M110 92 q4 -46 40 -50 q36 4 40 50 q-40 -12 -80 0 z" fill="#A8845E" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M112 84 q38 -10 76 0" fill="none" stroke="{L}" stroke-width="7"/>')
# 앤트로픽 이름표(달떡이 역할극)
NAME = (f'<rect x="88" y="226" width="124" height="40" rx="10" fill="#fff" stroke="{L}" stroke-width="4"/>'
        f'<text x="150" y="254" text-anchor="middle" font-size="22" fill="#7B6FD6" font-family="Jua">앤트로픽</text>')

def shadow(d):
    """문 틈 사이 정체 모를 그림자(범인 후보)."""
    return (f'<div class="peek" style="--d:{d}s"><svg viewBox="0 0 90 150" width="84" height="140">'
            f'<circle cx="45" cy="34" r="28" fill="#1E1A2E"/><path d="M8 150 Q8 70 45 70 Q82 70 82 150 Z" fill="#1E1A2E"/>'
            f'<text x="45" y="48" text-anchor="middle" font-size="38" font-family="Jua" fill="#FFE36E">?</text></svg></div>')

def elevator():
    """층 표시판 + 엘리베이터 문(틈 사이 그림자 셋). 0.1·0.2·0.3초 1~3층 깜박, 0.4초 4층 켜짐."""
    lamps = "".join(f'<div class="lamp blink" style="--d:{.1 + i * .1:.1f}s">{i + 1}</div>' for i in range(3))
    lamps += '<div class="lamp lit" style="--d:.4s">4</div>'
    return (f'<div style="width:470px;display:flex;flex-direction:column;align-items:center;gap:18px">'
            f'<div style="display:flex;gap:12px;align-items:center;background:#1E1A2E;border:5px solid {L};border-radius:60px;padding:12px 18px">'
            f'<div style="font-size:60px;color:#FF6B6B;line-height:1">▲</div>{lamps}</div>'
            f'<div style="position:relative;width:420px;height:380px;box-sizing:border-box;background:#C9CDD8;border:7px solid {L};border-radius:14px;overflow:hidden">'
            f'<div class="abs" style="left:0;top:0;bottom:0;width:150px;background:#AEB4C4;border-right:5px solid {L}"></div>'
            f'<div class="abs" style="right:0;top:0;bottom:0;width:150px;background:#AEB4C4;border-left:5px solid {L}"></div>'
            f'<div class="abs" style="left:150px;right:150px;top:0;bottom:0;background:#FFF3C4"></div>'
            f'<div class="abs" style="left:0;right:0;bottom:0;display:flex;justify-content:center;gap:0">{shadow(.2)}{shadow(.45)}{shadow(.7)}</div>'
            f'</div></div>')

# 1 ── 결론 먼저 (엘리베이터 층 표시판): 0초에 숫자·결론·탐정(클로즈업, 놀람)·엘리베이터가 모두 보인다
#      0~1초: 숫자 펀치(0) → 1·2·3층 불 깜박(.1·.2·.3) → 4층 불 켜짐 '띵!'(.4) → '4일째 상승' 도장 쾅(.55) → 그림자 셋 들썩(상시) → 탐정 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 탐정 · 12.22 TUE", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🔍 앤트로픽 ▼4.2%에도 S&amp;P500</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲0.66%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">뉴욕 <span style="color:#FFE36E">4일째 올랐다</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#2A2544">
  <div class="col" style="top:30px;bottom:30px">
    <div style="font-size:40px;color:#FFE9C2">📁 사건 파일 · 누가 끌어올렸나?</div>
    {crow(
      f'<div style="position:relative">{elevator()}'
      f'{sfx("띵!", 300, 160, 76, .4, 10, "#FFE36E")}'
      f'{stamp("4일째 상승!", 70, 250, .55, -8).replace('style="', 'style="font-size:52px;white-space:nowrap;', 1)}</div>',
      f'<div style="width:330px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mag() + HAT)}</div></div>',
      gap=30, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 사건 개요: 한 승객이 내렸는데 엘리베이터는 올라갔다
S[2] = (1, page(FX + f'''
{head("사건 개요 · 이상한 엘리베이터", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:48px;line-height:1.25;text-align:center">나스닥100 편입 첫날, <span style="color:#FFE36E">앤트로픽</span></div>
    {crow(f'<div class="a-sl" style="--d:.1s;width:240px"><div style="animation:slideout .6s ease-out .3s both"><div class="shiver">{mascot("moon", "teary", "down", NAME)}</div></div></div>',
          stack(f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:.3s;color:#8EC5FF;-webkit-text-stroke:6px {L};paint-order:stroke fill">▼4.2%</span></div>',
                '<div style="font-size:38px;color:#C9D6FF">장중 한때 11%대까지 밀려</div>', gap=6), gap=30)}
    <div style="font-size:46px;text-align:center">그런데 엘리베이터(3대 지수)는?</div>
    <div style="color:{L}">{crow(numbox("다우", "▲0.45%", (0, 250), 0, .9, RED), numbox("S&amp;P500", "▲0.66%", (0, 250), 0, 1.05, RED), numbox("나스닥", "▲0.52%", (0, 250), 0, 1.2, RED), gap=50)}</div>
    {crow(chb("star", "surprised", "up", "", 220, 1.5, "a-sl", "hop"), rbub("한 명이 내렸는데<br><b>왜 올라가지?!</b>", 1.7, "t-left", "font-size:50px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 주범 지목: 줄을 당긴 빅테크 3인조
def suspect(name, pct, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:240px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:18px 6px;color:{L}">'
            f'<div style="font-size:40px;line-height:1.2">{name}</div>'
            f'<div style="font-size:64px;line-height:1.15;color:{RED}">{pct}</div></div>')
S[3] = (1, page(FX + f'''
{head("주범 지목 · 줄을 당긴 셋", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("bamtol", "happy", "point", HAT, 230, .1, "a-sl", "squish"),
          rbub("엘리베이터 줄을<br><b>당긴 범인은?</b>", .3, "t-left", "font-size:48px"), gap=30)}
    {crow(suspect("알파벳", "▲2.7%", .7), suspect("마이크로<br>소프트", "▲1.5%", .85), suspect("메타", "▲1.4%", 1.0), gap=40)}
    {stack('<div style="font-size:44px;line-height:1.1;color:#6B5A50">주범은 바로</div>',
           f'<div style="font-size:130px;line-height:1.05"><span class="punch" style="--d:1.3s;color:{ORANGE};-webkit-text-stroke:6px {L};paint-order:stroke fill">빅테크</span></div>', gap=8)}
    {nar("대형 기술주가 지수를 <b>끌어올렸어요</b>", 0, 0, 1.7, "font-size:42px;text-align:center")}
  </div>
</div>
''', "#30366E"))

# 4 ── 무거운 짐: 반도체 수출통제 법안 + 금리 5%
S[4] = (1, page(FX + f'''
{head("단서 · 반도체 칸의 무거운 짐", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "worried", "hold", p_tablet(), 210, .1, "a-sl", "squish"), rbub("반도체 칸엔<br><b>무거운 짐이!</b>", .3, "t-left", "font-size:48px"), gap=36)}
    <div class="a-pop" style="--d:.5s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:22px;padding:18px 24px;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">
      <div style="font-size:36px;color:#6B5A50">📦 20일(현지) 美 상원 만장일치 통과</div>
      <div style="font-size:64px;line-height:1.25"><span class="heavy">中 겨냥 <span style="color:{ORANGE}">칩 수출통제법</span></span></div>
      <div style="font-size:34px;color:#6B5A50">블랙웰급 AI 칩·제조 장비의 중국행을 막는다</div></div>
    {stack('<div style="font-size:44px;line-height:1.1">필라델피아 반도체지수</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.0s;color:{BLUE};-webkit-text-stroke:6px {L};paint-order:stroke fill">▼0.68%</span></div>', gap=8)}
    {nar("미 10년물 국채금리도 <b>다시 5% 위로</b>", 0, 0, 1.5, "font-size:42px;text-align:center")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 서울 현장 + 수사 노트 (오늘 한국장 체크 3)
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:{ORANGE};border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("서울 현장 · 수사 노트", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div style="font-size:40px;line-height:1.1;color:#6B5A50">🇰🇷 그 전날(21일) 코스피 5,290.34</div>',
           f'<div style="font-size:96px;line-height:.95"><span class="punch" style="--d:.1s;color:{RED}">▲2.72%</span></div>',
           '<div style="font-size:32px;color:#6B5A50">12월 1~20일 수출 789억달러 · 같은 기간 역대 최대</div>', gap=12)}
    {stack(note(1, "수출통제 법안 여파", "장비·소부장 업종 변동성이 커질 가능성", .5),
           note(2, "급등 뒤 숨 고르기?", "코스피 ▲2.72% 뒤 반도체지수 ▼0.68%, 쉬어 갈 가능성", .95),
           note(3, "금리 5%와 외국인", "외국인 매도가 이어지면 지수에 부담이 될 가능성", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", HAT, 180, 1.9, "a-sl", "squish"), rbub("수사 노트 셋,<br><b>꼭 챙겨요!</b>", 2.1, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 디지털타임스, 이투데이, 뉴데일리, 헤럴드경제, AP, 이데일리</div>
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
    {crow(daycard("23일(현지)", "PCE", "물가·GDP 발표<br>한국 밤 10:30", .15, True), daycard("25일 · 금요일", "12/25", "성탄절<br>한·미 증시 휴장", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("PCE 결과는 24일 아침 8시,<br><b>탐정이 정리해 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: AP, 이데일리, 서울신문, 이코노미블록, 헤럴드경제, 이투데이<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.5), 3: (4.0, 1.55), 4: (3.9, 1.5), 5: (3.9, 1.45), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "tension", .5), (1, .1, "tick", .6), (1, .2, "tick", .6), (1, .3, "tick", .6), (1, .4, "ding", 1), (1, .55, "thud", 1), (1, .7, "question", .5),
 (2, .05, "whoosh", .5), (2, .1, "boing", .5), (2, .3, "blip_down", .8), (2, .35, "slidedown", .5), (2, .9, "pop", .6), (2, 1.05, "pop", .7), (2, 1.2, "pop", .8), (2, 1.5, "question", .7), (2, 1.7, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "boing", .5), (3, .3, "pop", .7), (3, .7, "pop", .6), (3, .85, "pop", .7), (3, 1.0, "pop", .8), (3, 1.3, "dundun", .8), (3, 1.7, "tick", .8),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "pop", .7), (4, .5, "thud", .8), (4, 1.0, "blip_down", .8), (4, 1.5, "tick", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 1.9, "boing", .5), (5, 2.1, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
