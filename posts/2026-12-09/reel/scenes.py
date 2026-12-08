"""2026-12-09 릴스 · 병원 진료(clinic) v5 — '결론 먼저' 훅, 장면 1 '재활 치료실 엑스레이 라이트박스 — 깜박이며 켜지는 판독기 속 두 다리(튼튼한 소프트웨어 다리 | 깁스한 반도체 다리) + 흔들리는 목발 + 회복 중 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "엔비디아는 또 내렸는데, 나스닥은 어떻게 올랐을까?" — 원인 찾기가 핵심(소프트웨어주 반등, 마이크로소프트 ▲3.99%).
          첫 칸(큰 지표 발표·급변: 3대 지수 ▲0.48~0.84%, 금리 결정 전) 해당 없음 → 둘째 칸 "왜 올랐지?" 1순위 detective는 12-08 사용(최근 3일) → 2순위 clinic(마지막 12-01, 최근 3일 12-06 weather·12-07 chat·12-08 detective 미사용).
흐름: 1 결론(나스닥 ▲0.84%, '소프트웨어 덕에 반등', 엑스레이) → 2 접수(3대 지수 모두 ▲, 다우 사흘 만에 반등)
      → 3 진단 ①: 튼튼한 다리 = 소프트웨어주(마이크로소프트 ▲3.99%, 저가 매수) → 4 진단 ②: 깁스한 다리 = 반도체(엔비디아 ▼0.77%·AMD ▼2.27%·반도체지수 ▼0.65%)
      → 5 처방전(8일 코스피 ▲2.00%, 오늘 체크 3) → 6 다음 진료 예약(9일 FOMC·브로드컴 · 10일 CPI).
비유: 한쪽 다리(반도체)는 아직 깁스, 다른 다리(소프트웨어)가 힘을 내 목발 짚고 한 걸음 — 최근 14일 비유(편의점·한집살림·소나기·단골손님·자물쇠·울타리·단짠 디저트·구급상자·모임통장·우산·세일 매대·점도표 가격표·냄비)와 다름.
숫자·사실은 posts/2026-12-09 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"
GREEN = "#2FA36B"

FX = """<style>
@keyframes flick{0%{opacity:.15}8%{opacity:1}14%{opacity:.3}22%{opacity:1}100%{opacity:1}}
@keyframes crutch{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes step{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
.flick{animation:flick .6s linear .15s both}
.crutch{transform-origin:50% 100%;animation:crutch .9s ease-in-out infinite}
.step{animation:step .8s ease-in-out infinite}
.num .v{white-space:nowrap}
</style>"""

# 청진기·머리 거울 (밤톨이 좌표계 소품)
STETH = (f'<path d="M80 236 Q150 286 220 236" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M80 236 Q74 224 82 216 M220 236 Q226 224 218 216" fill="none" stroke="#5B6B8C" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M196 254 Q206 266 204 276" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="204" cy="284" r="12" fill="#C9D3E6" stroke="{L}" stroke-width="4"/>')
MIRROR = f'<circle cx="150" cy="118" r="20" fill="#E8F1FF" stroke="{L}" stroke-width="4"/><circle cx="150" cy="118" r="7" fill="#9FB7E0"/>'

def leg(label, cast=False, w=112):
    """엑스레이 속 다리 뼈. cast=True면 깁스."""
    bone = (f'<path d="M45 10 h60 v20 q-10 10 -10 30 v170 q0 20 10 30 v20 h-60 v-20 q10 -10 10 -30 v-170 q0 -20 -10 -30 z" '
            f'fill="#EAF6FF" stroke="#BFE3FF" stroke-width="5"/>')
    c = ""
    if cast:
        c = (f'<rect x="22" y="70" width="106" height="150" rx="22" fill="#FFFFFF" stroke="{L}" stroke-width="5"/>'
             + "".join(f'<path d="M24 {y} q52 14 102 0" fill="none" stroke="#C9D3E6" stroke-width="5"/>' for y in (98, 126, 154, 182, 206))
             + f'<text x="75" y="160" text-anchor="middle" font-size="44" font-family="Jua" fill="{BLUE}">▼</text>')
    else:
        c = f'<text x="75" y="160" text-anchor="middle" font-size="54" font-family="Jua" fill="#FF6B6B" stroke="{L}" stroke-width="3" paint-order="stroke">▲</text>'
    return (f'<div style="text-align:center"><svg viewBox="0 0 150 290" width="{w}" height="{w*290/150:.0f}" overflow="visible">{bone}{c}</svg>'
            f'<div style="font-size:34px;color:#FFE59A;margin-top:6px">{label}</div></div>')

def crutch(h=300):
    return (f'<svg viewBox="0 0 60 300" width="{h/5:.0f}" height="{h}" overflow="visible">'
            f'<path d="M8 10 h44" stroke="{L}" stroke-width="16" stroke-linecap="round"/><path d="M8 10 h44" stroke="#C9A27A" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M14 14 L26 280 M46 14 L34 280" stroke="{L}" stroke-width="10" stroke-linecap="round"/><path d="M14 14 L26 280 M46 14 L34 280" stroke="#C9A27A" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M18 120 h24" stroke="{L}" stroke-width="10" stroke-linecap="round"/></svg>')

def lightbox():
    return (f'<div style="position:relative;width:440px;height:400px;box-sizing:border-box;background:#1C2633;border:6px solid {L};border-radius:24px;box-shadow:0 8px 0 rgba(0,0,0,.25)">'
            f'<div class="abs flick" style="inset:14px;border-radius:14px;background:#2E4560"></div>'
            f'<div class="abs" style="left:0;right:0;top:20px;text-align:center;font-size:32px;color:#BFE3FF">X-RAY · 나스닥</div>'
            f'<div class="abs" style="left:0;right:0;top:64px;display:flex;justify-content:center;gap:56px">{leg("소프트웨어")}{leg("반도체", True)}</div></div>')

# 1 ── 결론 먼저 (재활 치료실 엑스레이): 0초에 숫자·결론·의사(클로즈업, 놀람)·엑스레이·목발이 모두 보인다
#      0~1초: 숫자 펀치(0) → 판독기 깜박이며 켜짐(.15) → '회복 중' 도장 쾅(.4) → 목발 흔들림(상시) → '번쩍!'(.7) → 의사 통통(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 병원 · 12.09 WED", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🏥 나스닥 · 8일(현지) 마감</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:220px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲0.84%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill"><span style="color:#FFE36E">소프트웨어</span> 덕에 반등</div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#DDEBF5">
  <div class="col" style="top:30px;bottom:30px">
    <div style="font-size:40px;color:#3B4A63">🩻 재활 치료실 · 오늘의 판독</div>
    {crow(
      f'<div style="position:relative;width:520px;height:470px;display:flex;align-items:flex-start;justify-content:center">{lightbox()}'
      f'{stamp("회복 중!", 150, 360, .4, -6).replace('style="', 'style="font-size:60px;white-space:nowrap;', 1)}</div>',
      f'<div style="position:relative;width:330px;height:470px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both">'
      f'<div class="abs crutch" style="left:250px;top:150px">{crutch(300)}</div>'
      f'<div class="abs hop" style="left:0;top:110px;width:300px">{mascot("bamtol", "surprised", "point", STETH + MIRROR)}</div>'
      f'{sfx("번쩍!", 90, 20, 72, .7, 8, "#FFE36E")}</div>', gap=20)}
  </div>
</div>
''', "#262B55"))

# 2 ── 접수: 3대 지수 모두 올랐다
S[2] = (1, page(FX + f'''
{head("접수 · 모두 올랐다", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:80px;line-height:1.1"><span class="punch" style="--d:.1s">3대 지수 <span style="color:#FF8A8F">모두 ▲</span></span></div>
    <div style="color:{L}">{crow(numbox("다우", "▲0.63%", (0, 250), 0, .4, RED), numbox("S&amp;P500", "▲0.48%", (0, 250), 0, .55, RED), numbox("나스닥", "▲0.84%", (0, 250), 0, .7, RED), gap=50)}</div>
    <div class="a-pop" style="--d:1.1s;width:800px;box-sizing:border-box;background:#FFF8E1;color:{L};border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:46px">
      다우는 <span style="color:{RED}">사흘 만에</span> 반등</div>
    {crow(chb("star", "surprised", "up", "", 250, 1.5, "a-sl", "hop"), rbub("엔비디아는 또 내렸는데<br><b>어떻게 나았지?!</b>", 1.7, "t-left", "font-size:50px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 진단 ①: 튼튼한 다리 = 소프트웨어주
S[3] = (1, page(FX + f'''
{head("진단 ① · 튼튼한 다리", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:72px;line-height:1.1"><span class="punch" style="--d:.1s">힘쓴 다리는 <span style="color:#E8590C">소프트웨어</span></span></div>
    {stack('<div style="font-size:44px;line-height:1.1;color:#6B5A50">마이크로소프트</div>',
           f'<div style="font-size:150px;line-height:.95;-webkit-text-stroke:7px {L};paint-order:stroke fill"><span class="thump" style="--d:.6s;color:#FF6B6B">▲3.99%</span></div>', gap=10)}
    {nar("전날 많이 내린 기술주를 싸게 사려는 손님<br>(<b>저가 매수</b>)이 소프트웨어주로 몰렸어요", 0, 0, 1.0, "font-size:40px;text-align:center")}
    {crow(chb("owl", "happy", "hold", p_tablet(), 230, 1.5, "a-sl", "squish"), rbub("이 다리가<br><b>나스닥을 받쳤어요</b>", 1.7, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 진단 ②: 깁스한 다리 = 반도체
S[4] = (1, page(FX + f'''
{head("진단 ② · 깁스한 다리", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:76px;line-height:1.1"><span class="punch" style="--d:.1s">반도체는 <span style="color:{BLUE}">아직 깁스</span></span></div>
    {nar("보고서 제출 연기로 급락했던 <b>엔비디아</b>가<br>하루 더 내렸어요", 0, 0, .4, "font-size:40px;text-align:center")}
    {crow(numbox("엔비디아", "▼0.77%", (0, 250), 0, .8, BLUE), numbox("AMD", "▼2.27%", (0, 250), 0, .95, BLUE), numbox("반도체지수", "▼0.65%", (0, 250), 0, 1.1, BLUE), gap=50)}
    {crow(chb("moon", "teary", "down", "", 230, 1.5, "a-sl", "shiver"), rbub("그래서 나스닥은<br><b>목발 짚고 한 걸음</b>", 1.7, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 처방전: 서울 + 오늘 한국장 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:{GREEN};border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("℞ 처방전 · 오늘 한국장", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div style="font-size:42px;line-height:1.1;color:#6B5A50">🇰🇷 어제 코스피 5,328.41</div>',
           f'<div style="font-size:96px;line-height:.95"><span class="punch" style="--d:.1s;color:{RED}">▲2.00%</span></div>',
           '<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50">2.11% 하락 출발 뒤 반등</div>', gap=12)}
    {stack(note(1, "반도체 대형주", "반도체지수 ▼0.65% · SK하이닉스 ADR ▲2.47%, 엇갈린 신호", .5),
           note(2, "외국인 수급", "8일 1조 원 넘게 순매도, 이어지면 반등 폭이 줄 가능성", .95),
           note(3, "원/달러 환율", "1,320.2원으로 반등 · 금리 결정에 따라 흔들릴 가능성", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", STETH + MIRROR, 180, 2.0, "a-sl", "squish"), rbub("처방 셋,<br><b>꼭 챙겨요!</b>", 2.2, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.3s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 뉴스1, 서울신문, 디지털타임스, 알파경제, 서울파이낸스, 파이낸셜뉴스, 이투데이</div>
''', "#FFE1CC"))

# 6 ── 다음 진료 예약 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 병원 · 다음 진료", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📋 다음 진료 예약 (현지)</div>
    {crow(daycard("오늘 밤 · 수", "12/9", "FOMC 결정<br>브로드컴 실적", .15, True), daycard("목요일", "12/10", "美 11월<br>물가(CPI)", .3), gap=70)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("금리 결정 결과는 내일 아침 8시,<br><b>진료 차트로 정리해 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", STETH + MIRROR, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 이투데이, 파이낸셜뉴스, 서울신문, 블록미디어, 한국경제, 서울경제, 더페어<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.5), 3: (4.4, 1.5), 4: (3.8, 1.5), 5: (3.9, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "sparkle", .5), (1, .15, "shutter", .6), (1, .4, "thud", 1), (1, .7, "ding", .8), (1, .9, "boing", .5),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "pop", .6), (2, .55, "pop", .7), (2, .7, "pop", .8), (2, 1.1, "tick", .8), (2, 1.5, "question", .6), (2, 1.7, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .7), (3, .6, "sparkle", .6), (3, 1.0, "tick", .8), (3, 1.5, "boing", .5), (3, 1.7, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "thud", .7), (4, .4, "tick", .8), (4, .8, "blip_down", .6), (4, .95, "blip_down", .7), (4, 1.1, "blip_down", .8), (4, 1.5, "sad", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
