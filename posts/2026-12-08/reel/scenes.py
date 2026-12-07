"""2026-12-08 릴스 · 탐정 추리(detective) v11 — '결론 먼저' 훅, 장면 1 '사건 책상 — 반으로 찢어진 합병 계약서(테슬라 | 스페이스X) + 찢긴 틈으로 떨어지는 ▼ 화살표 + 흔들리는 책상 램프 + 결렬 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "테슬라가 하루 만에 10% 넘게 빠졌다, 무슨 일이 있었을까?" — 원인 찾기가 핵심(스페이스X와 합병 협상 종료 → 테슬라 ▼10.36%).
          첫 칸(큰 지표 발표·급변: 3대 지수 ▼0.67~1.49%, 금리 결정 전) 해당 없음 → 둘째 칸 "왜 떨어졌지?" 1순위 detective(마지막 12-03, 최근 3일 12-05 talkshow·12-06 weather·12-07 chat 미사용).
흐름: 1 결론(테슬라 ▼10.36%, '합병 무산에 급락', 찢어진 계약서) → 2 사건 개요(3대 지수 모두 ▼, 다우 사흘 연속)
      → 3 단서 ①: 비유 '한집살림 계획 취소' — 두 회사가 한 지붕 아래 살림을 합치려다 서로의 몸값(기업가치) 계산이 안 맞아 이사가 취소됨
      → 4 단서 ②: 엔비디아 분기보고서 연기(내부통제 취약점) → 엔비디아 ▼5.72%·반도체지수 ▼3.96%
      → 5 서울 현장 + 수사 노트(7일 코스피 ▼0.34%, 오늘 체크 3) → 6 다음 사건 예고(9일 FOMC · 10일 CPI).
비유: 합병 = 한집살림(이사 계획), 기업가치 = 각 집의 몸값 — 최근 14일 비유(소방차·등대·자이로드롭·냄비·세일 매대·우산·모임통장·구급상자·단짠 디저트·울타리·자물쇠·단골손님·소나기·편의점)와 다름.
숫자·사실은 posts/2026-12-08 카드·sources.md에 있는 것만 쓴다. 다른 요인을 '무죄'로 단정하지 않는다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes lamp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
@keyframes tearL{0%{transform:translateX(0) rotate(0)}100%{transform:translateX(-26px) rotate(-6deg)}}
@keyframes tearR{0%{transform:translateX(0) rotate(0)}100%{transform:translateX(26px) rotate(6deg)}}
@keyframes arrowfall{0%{transform:translateY(-40px);opacity:0}20%{opacity:1}100%{transform:translateY(90px);opacity:0}}
@keyframes truck{0%{transform:translateX(0)}100%{transform:translateX(-40px)}}
.lamp{transform-origin:50% 0;animation:lamp 1.2s ease-in-out infinite}
.tearL{animation:tearL .35s ease-out .15s both}
.tearR{animation:tearR .35s ease-out .15s both}
.afall{animation:arrowfall .8s ease-in infinite}
.num .v{white-space:nowrap}
</style>"""

# 탐정 모자 (밤톨이 좌표계)
HAT = (f'<path d="M92 96 q58 -26 116 0 l-6 12 q-52 -18 -104 0 z" fill="#8A6A4A" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M110 92 q4 -46 40 -50 q36 4 40 50 q-40 -12 -80 0 z" fill="#A8845E" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M112 84 q38 -10 76 0" fill="none" stroke="{L}" stroke-width="7"/>')

def half(label, side):
    """찢어진 계약서 반쪽."""
    edge = ("M180 0 l-14 30 l12 26 l-16 30 l14 28 l-12 30 l16 28 l-14 30 l12 28 l-10 30 L180 300" if side == "L"
            else "M10 0 l-14 30 l12 26 l-16 30 l14 28 l-12 30 l16 28 l-14 30 l12 28 l-10 30 L10 300")
    if side == "L":
        d = f"M0 0 H180 {edge[edge.index('l'):]} V300 H0 Z".replace("L180 300 V300", "L180 300")
        d = "M0 0 H180 l-14 30 l12 26 l-16 30 l14 28 l-12 30 l16 28 l-14 30 l12 28 l-10 30 L180 300 H0 Z"
    else:
        d = "M10 0 H190 V300 H10 l-10 -30 l12 -28 l-14 -30 l16 -28 l-12 -30 l14 -28 l-16 -30 l12 -26 l-14 -30 Z"
    lines = "".join(f'<path d="M{30 if side == "L" else 40} {y} h{120}" stroke="#C9BFAE" stroke-width="6" stroke-linecap="round"/>' for y in (150, 180, 210, 240))
    return (f'<svg viewBox="-10 -10 210 320" width="200" height="305" overflow="visible">'
            f'<path d="{d}" fill="#FFFDF2" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<text x="{90 if side == "L" else 100}" y="70" text-anchor="middle" font-size="34" font-family="Jua" fill="{L}">합병</text>'
            f'<text x="{90 if side == "L" else 100}" y="112" text-anchor="middle" font-size="30" font-family="Jua" fill="#E8590C">{label}</text>{lines}</svg>')

def lamp():
    return (f'<svg viewBox="0 0 120 160" width="120" height="160" overflow="visible">'
            f'<path d="M60 0 V50" stroke="{L}" stroke-width="6"/>'
            f'<path d="M20 90 Q60 30 100 90 Z" fill="#3E7D5A" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M24 92 L0 160 H120 L96 92 Z" fill="#FFE36E" opacity=".35"/></svg>')

def house(label, color, w=200):
    return (f'<svg viewBox="0 0 200 200" width="{w}" height="{w}" overflow="visible">'
            f'<path d="M20 90 L100 20 L180 90" fill="{color}" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="36" y="88" width="128" height="100" rx="8" fill="#FFF6EA" stroke="{L}" stroke-width="6"/>'
            f'<rect x="84" y="128" width="32" height="60" rx="6" fill="{color}" stroke="{L}" stroke-width="5"/>'
            f'<text x="100" y="118" text-anchor="middle" font-size="28" font-family="Jua" fill="{L}">{label}</text></svg>')

# 1 ── 결론 먼저 (사건 책상): 0초에 숫자·결론·탐정(클로즈업, 놀람)·찢어진 계약서가 모두 보인다
#      0~1초: 숫자 펀치(0) → 계약서 양쪽으로 벌어짐(.15) → '결렬' 도장 쾅(.35) → ▼ 화살표 떨어짐(상시) → '찌익!'(.7) → 탐정 떨림·램프 흔들림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 탐정 · 12.08 TUE", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🔍 테슬라 · 7일(현지) 마감</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:210px;color:#6FA0FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼10.36%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill"><span style="color:#FFE36E">합병 무산</span>에 급락</div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#3B2F4E">
  <div class="abs" style="left:0;right:0;bottom:0;height:150px;background:#7A5638;border-top:6px solid {L}"></div>
  <div class="abs lamp" style="left:70px;top:0">{lamp()}</div>
  <div class="col" style="top:60px;bottom:40px">
    <div style="font-size:40px;color:#FFE9C2">📁 사건 파일 · 테슬라 × 스페이스X</div>
    {crow(
      f'<div style="width:470px;height:420px">'
      f'<div class="abs tearL" style="left:20px;top:20px">{half("테슬라", "L")}</div>'
      f'<div class="abs tearR" style="left:240px;top:20px">{half("스페이스X", "R")}</div>'
      f'<div class="abs afall" style="left:200px;top:120px;font-size:80px;color:#6FA0FF;-webkit-text-stroke:5px {L};paint-order:stroke fill">▼</div>'
      f'{stamp("결렬!", 120, 300, .35, -8).replace('style="', 'style="font-size:64px;', 1)}</div>',
      f'<div style="width:340px;margin-bottom:10px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mag() + HAT)}</div>'
      f'{sfx("찌익!", 150, -40, 72, .7, 8, "#FFE36E")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 사건 개요: 3대 지수 모두 하락
S[2] = (1, page(FX + f'''
{head("사건 개요 · 모두 내렸다", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:80px;line-height:1.1"><span class="punch" style="--d:.1s">3대 지수 <span style="color:#8EC5FF">모두 ▼</span></span></div>
    <div style="color:{L}">{crow(numbox("다우", "▼0.67%", (0, 250), 0, .4, BLUE), numbox("S&amp;P500", "▼1.02%", (0, 250), 0, .55, BLUE), numbox("나스닥", "▼1.49%", (0, 250), 0, .7, BLUE), gap=50)}</div>
    <div class="a-pop" style="--d:1.1s;width:800px;box-sizing:border-box;background:#FFF8E1;color:{L};border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:46px">
      다우는 <span style="color:{BLUE}">사흘 연속</span> 하락</div>
    {crow(chb("star", "surprised", "up", "", 250, 1.5, "a-sl", "hop"), rbub("하룻밤 새<br><b>무슨 일이?!</b>", 1.7, "t-left", "font-size:52px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 단서 ①: 한집살림 계획 취소 (출처들이 공통으로 꼽은 원인)
S[3] = (1, page(FX + f'''
{head("단서 ① · 한집살림 취소", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div class="a-pop" style="--d:.1s;width:820px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:18px;padding:18px 30px;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">
      <div style="font-size:34px;color:#6B5A50">📄 두 회사 공시 · 7일(현지)</div>
      <div style="font-size:60px;line-height:1.25;margin-top:6px">"기업가치 등 조건에<br><span style="color:#E8590C">합의 못 해</span> 협상 종료"</div></div>
    {crow(f'<div class="a-sl" style="--d:.6s">{house("테슬라", "#FF8A8F")}</div>',
          f'<div class="a-pop" style="--d:.9s;font-size:110px;color:#E03131;-webkit-text-stroke:5px {L};paint-order:stroke fill">✕</div>',
          f'<div class="a-sr" style="--d:.6s">{house("스페이스X", "#8EC5FF")}</div>', gap=40)}
    <div class="a-pop" style="--d:1.2s;font-size:44px;line-height:1.35;text-align:center">합병 = 두 집이 <b style="color:#E8590C;font-weight:400">한집살림</b> 하기<br>서로의 <b style="color:#E8590C;font-weight:400">몸값(기업가치)</b> 계산이 안 맞았어요</div>
    {crow(chb("owl", "worried", "hold", p_tablet(), 230, 1.8, "a-sl", "shiver"), rbub("이사가 취소되자<br>테슬라 <b>▼10.36%</b>", 2.0, "t-left", "font-size:48px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 단서 ②: 반도체 쪽 또 다른 사건
S[4] = (1, page(FX + f'''
{head("단서 ② · 반도체도 흔들", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:76px;line-height:1.1"><span class="punch" style="--d:.1s">엔비디아 <span style="color:#E8590C">보고서 연기</span></span></div>
    {nar("회사 장부를 스스로 점검하는 장치(<b>내부통제</b>)에서<br>중대한 약점을 찾았대요", 0, 0, .4, "font-size:38px;text-align:center")}
    {crow(numbox("엔비디아", "▼5.72%", (0, 250), 0, .8, BLUE), numbox("AMD", "▼4.98%", (0, 250), 0, .95, BLUE), numbox("반도체지수", "▼3.96%", (0, 250), 0, 1.1, BLUE), gap=50)}
    {crow(chb("moon", "teary", "down", "", 230, 1.5, "a-sl", "shiver"), rbub("반도체주가<br><b>함께 밀렸어요</b>", 1.7, "t-left", "font-size:50px"), gap=40)}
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
    {stack('<div style="font-size:42px;line-height:1.1;color:#6B5A50">🇰🇷 어제 코스피 5,223.94</div>',
           f'<div style="font-size:96px;line-height:.95"><span class="punch" style="--d:.1s;color:{BLUE}">▼0.34%</span></div>', gap=14)}
    {stack(note(1, "반도체 대형주", "미국 반도체 약세는 서울 마감 뒤 → 부담이 될 가능성", .5),
           note(2, "외국인 수급", "7일에도 순매도, 이어지면 반등이 더딜 가능성", .95),
           note(3, "원/달러 환율", "2년여 만에 최저 1,314.4원 · FOMC 결과에 주목", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", HAT, 180, 2.0, "a-sl", "squish"), rbub("수사 노트 셋,<br><b>꼭 챙겨요!</b>", 2.2, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.3s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 아시아경제, 뉴스1, 한국경제TV, 뉴데일리, 머니투데이, 서울신문, 이투데이</div>
''', "#FFE1CC"))

# 6 ── 다음 사건 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:250px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 탐정 · 다음 사건", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📁 다음 사건 파일 (현지)</div>
    {crow(daycard("오늘 밤", "12/8", "FOMC<br>회의 시작", .15), daycard("수요일", "12/9", "FOMC<br>금리 결정", .3, True),
          daycard("목요일", "12/10", "美 11월<br>물가(CPI)", .45), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("금리 결정은 목요일 아침 8시,<br><b>탐정이 정리해 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 이투데이, 파이낸셜뉴스, 서울신문, 블록미디어, 더페어, 아시아경제, 뉴스핌<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.8, 1.5), 3: (4.6, 1.6), 4: (3.8, 1.5), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "tension", .5), (1, .15, "whoosh", .6), (1, .35, "thud", 1), (1, .7, "thud", .8), (1, .9, "blip_down", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "blip_down", .6), (2, .55, "blip_down", .7), (2, .7, "blip_down", .8), (2, 1.1, "tick", .8), (2, 1.5, "question", .6), (2, 1.7, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "shutter", .7), (3, .6, "whoosh", .5), (3, .9, "wrong", .6), (3, 1.2, "tick", .8), (3, 1.8, "hmm", .6), (3, 2.0, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "thud", .7), (4, .4, "tick", .8), (4, .8, "blip_down", .6), (4, .95, "blip_down", .7), (4, 1.1, "blip_down", .8), (4, 1.5, "sad", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .45, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
