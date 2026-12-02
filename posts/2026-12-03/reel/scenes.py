"""2026-12-03 릴스 · 탐정 추리(detective) v10 — '결론 먼저' 훅, 장면 1 '사건 현장 — 구멍 난 철조망 울타리(수출통제) + 구멍 너머로 이어진 칩 발자국 + 깜박이는 경광등 + 현장 보존 테이프' 새 구도 (검수 전).
그날 상황: "다우는 7일째 올랐는데, 반도체는 왜 꺾였을까?" — 젠슨 황이 하원 비공개 조사에서 일부 엔비디아 칩의 중국 우회 반출을 인정 → 엔비디아 약 3%↓, 반도체지수 ▼2.59%.
          첫 칸(큰 지표 발표·급변: 3대 지수 ▲0.63~▼0.45%, 금리 결정 없음) 해당 없음 → '왜 꺾였지?' 원인 찾기가 핵심 → 둘째 칸 1순위 detective(마지막 11-28, 최근 3일 11-30 chat·12-01 clinic·12-02 recipe 미사용).
흐름: 1 결론(반도체지수 ▼2.59%, ''중국 반출' 인정에 꺾였다', 사건 현장) → 2 사건 개요(다우 ▲0.63% 7연속 vs 나스닥 ▼0.45%·반도체 ▼2.59%, 돈은 헬스케어·금융으로)
      → 3 결정적 단서: 비유 '수출통제 울타리에 난 구멍' — 젠슨 황 12시간 넘는 하원 비공개 조사에서 우회 반출 인정(관여·위반은 부인), 엔비디아 약 3%↓
      → 4 서울 현장(2일 코스피 ▲1.22% 5거래일 연속, 장중 3% 넘게 → 오후 '중국 반출' 소식에 상승폭 축소) → 5 수사 노트(오늘 체크 3)
      → 6 다음 사건 예고(3일 상원 공개 청문회 · 4일 고용 · 8~9일 FOMC).
비유: 수출통제 = 울타리, 우회 반출 = 울타리 구멍 — 최근 14일 비유(등대·자이로드롭·냄비·세일 매대·우산·모임통장·구급상자·단짠 디저트 등)와 다름.
숫자·사실은 posts/2026-12-03 카드·sources.md에 있는 것만 쓴다. 다른 요인(금리 등)을 '무죄'로 단정하지 않는다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes siren{0%,49%{background:#FF4D4D;box-shadow:0 0 60px 20px rgba(255,77,77,.55)}50%,100%{background:#4D7CFF;box-shadow:0 0 60px 20px rgba(77,124,255,.55)}}
@keyframes stepin{0%{opacity:0;transform:scale(.4)}100%{opacity:1;transform:none}}
@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}
@keyframes chipgo{0%{transform:translate(0,0);opacity:1}100%{transform:translate(120px,-30px);opacity:0}}
@keyframes flow{0%{transform:translateX(-30px);opacity:0}30%{opacity:1}100%{transform:translateX(30px);opacity:0}}
.siren{animation:siren .5s steps(1) infinite}
.step{animation:stepin .25s ease-out var(--d,0s) both}
.sway{transform-origin:50% 0;animation:sway 1.4s ease-in-out infinite}
.chipgo{animation:chipgo 1.1s ease-in infinite}
.flow{animation:flow 1s ease-in-out infinite}
.num .v{white-space:nowrap}
</style>"""

# 탐정 모자 (밤톨이 좌표계)
HAT = (f'<path d="M92 96 q58 -26 116 0 l-6 12 q-52 -18 -104 0 z" fill="#8A6A4A" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M110 92 q4 -46 40 -50 q36 4 40 50 q-40 -12 -80 0 z" fill="#A8845E" stroke="{L}" stroke-width="3.6" stroke-linejoin="round"/>'
       f'<path d="M112 84 q38 -10 76 0" fill="none" stroke="{L}" stroke-width="7"/>')

def fence(w=520, hole=True, label="수출통제 울타리"):
    """철조망 울타리 — 가운데 구멍 + 구멍 너머로 빠져나가는 칩."""
    posts = "".join(f'<rect x="{x}" y="40" width="22" height="250" rx="6" fill="#B08A64" stroke="{L}" stroke-width="5"/>' for x in (20, 240, 458))
    wires = "".join(f'<path d="M20 {y} H480" stroke="#6C7488" stroke-width="5"/>' for y in (80, 130, 180, 230))
    mesh = "".join(f'<path d="M{x} 60 l40 200" stroke="#9AA3B8" stroke-width="3"/><path d="M{x+40} 60 l-40 200" stroke="#9AA3B8" stroke-width="3"/>' for x in range(30, 470, 40))
    gap = (f'<path d="M170 110 q20 -30 60 -14 q46 6 50 44 q8 46 -34 62 q-44 14 -70 -12 q-26 -34 -6 -80 z" fill="#2E2A52" stroke="{L}" stroke-width="6" stroke-dasharray="14 8"/>'
           if hole else "")
    tag = (f'<rect x="150" y="262" width="200" height="50" rx="10" fill="#FFD84D" stroke="{L}" stroke-width="5"/>'
           f'<text x="250" y="297" text-anchor="middle" font-size="26" font-family="Jua" fill="{L}">{label}</text>')
    return (f'<svg viewBox="0 0 500 320" width="{w}" height="{w*320/500:.0f}" overflow="visible">{mesh}{wires}{posts}{gap}{tag}</svg>')

def chipicon(s=70):
    return (f'<svg viewBox="0 0 60 60" width="{s}" height="{s}"><rect x="10" y="10" width="40" height="40" rx="7" fill="#BFD3FF" stroke="{L}" stroke-width="5"/>'
            + "".join(f'<path d="M{x} 2v8M{x} 50v8" stroke="{L}" stroke-width="4"/>' for x in (20, 30, 40))
            + f'<text x="30" y="37" text-anchor="middle" font-size="16" font-family="Jua" fill="{L}">칩</text></svg>')

def tape(text="KEEP OUT · 현장 보존 · KEEP OUT · 현장 보존 · KEEP OUT"):
    return (f'<div style="width:1100px;background:#FFD84D;border-top:5px solid {L};border-bottom:5px solid {L};font-size:34px;line-height:52px;white-space:nowrap;text-align:center;transform:rotate(-4deg)">{text}</div>')

# 1 ── 결론 먼저 (사건 현장): 0초에 숫자·결론·탐정(클로즈업, 놀람)·구멍 난 울타리가 모두 보인다
#      0~1초: 숫자 펀치(0) → 경광등 깜박(상시) → "인정!" 도장 쾅(.35) → 칩이 구멍으로 빠져나감(상시) → '뚫렸다!'(.7) → 탐정 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 탐정 · 12.03 THU", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🔍 필라델피아 반도체지수 · 2일</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:220px;color:#6FA0FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼2.59%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill"><span style="color:#FFE36E">'중국 반출'</span> 인정에 꺾였다</div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#2E2A52">
  <div class="abs siren" style="left:40px;top:24px;width:60px;height:60px;border-radius:50%;border:5px solid {L}"></div>
  <div class="abs siren" style="right:40px;top:24px;width:60px;height:60px;border-radius:50%;border:5px solid {L};animation-delay:.25s"></div>
  <div class="abs" style="left:-60px;top:110px">{tape()}</div>
  <div class="col" style="top:180px;bottom:0">
    {crow(
      f'<div style="width:470px;height:460px">'
      f'<div class="abs" style="left:0;top:40px">{fence(470)}</div>'
      f'<div class="abs chipgo" style="left:180px;top:150px">{chipicon(64)}</div>'
      f'<div class="abs chipgo" style="left:200px;top:180px;animation-delay:.55s">{chipicon(54)}</div>'
      f'{stamp("인정!", 130, 360, .35, -8).replace('style="', 'style="font-size:60px;', 1)}</div>',
      f'<div style="width:360px;margin-bottom:10px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mag() + HAT)}</div>'
      f'{sfx("뚫렸다!", 120, -40, 70, .7, 8, "#FFE36E")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 사건 개요: 같은 날, 엇갈린 성적
S[2] = (1, page(FX + f'''
{head("사건 개요 · 엇갈린 밤", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:78px;line-height:1.1"><span class="punch" style="--d:.1s">다우 <span style="color:#FF8A8F">7일 연속 ▲</span></span></div>
    <div style="color:{L}">{crow(numbox("다우", "▲0.63%", (0, 250), 0, .4, RED), numbox("나스닥", "▼0.45%", (0, 250), 0, .55, BLUE), numbox("반도체지수", "▼2.59%", (0, 250), 0, .7, BLUE), gap=50)}</div>
    <div class="a-pop" style="--d:1.1s;width:800px;box-sizing:border-box;background:#FFF8E1;color:{L};border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:44px">
      💸 기술주 <span class="flow" style="display:inline-block">→</span> <span style="color:#E8590C">헬스케어·금융</span>으로 이동</div>
    {crow(chb("star", "surprised", "up", "", 250, 1.5, "a-sl", "hop"), rbub("같은 날인데<br><b>왜 반도체만?!</b>", 1.7, "t-left", "font-size:50px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 결정적 단서: 울타리 구멍 (출처들이 공통으로 꼽은 원인)
S[3] = (1, page(FX + f'''
{head("결정적 단서 · 울타리 구멍", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div class="a-pop" style="--d:.1s;width:820px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:18px;padding:18px 30px;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">
      <div style="font-size:34px;color:#6B5A50">📄 젠슨 황 진술 · 하원 비공개 조사 12시간 넘게</div>
      <div style="font-size:60px;line-height:1.25;margin-top:6px">"일부 칩, 중국으로<br><span style="color:#E8590C">우회 반출</span>됐다" 인정</div></div>
    {crow(f'<div class="a-pop" style="--d:.6s">{fence(420)}</div>',
          stack(f'<div class="a-pop" style="--d:.9s;font-size:40px;line-height:1.3;text-align:center">수출통제 = <b style="color:#E8590C;font-weight:400">울타리</b><br>우회 반출 = <b style="color:#E8590C;font-weight:400">구멍</b></div>',
                numbox("엔비디아", "약 ▼3%", (0, 250), 0, 1.2, BLUE), gap=24), gap=40)}
    {nar("엔비디아는 회사의 <b>관여·수출통제 위반</b>은 부인했어요", 0, 0, 1.6, "font-size:36px")}
    {crow(chb("owl", "worried", "hold", p_tablet(), 230, 1.9, "a-sl", "shiver"), rbub("울타리가 <b>더 높아질까</b><br>걱정이 커졌어요", 2.1, "t-left", "font-size:46px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 서울 현장: 오후에 소식이 닿았다
S[4] = (1, page(FX + f'''
{head("서울 현장 · 2일 코스피", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E2F6EA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div style="font-size:42px;line-height:1.1">🇰🇷 코스피 5,348.86 · 5거래일 연속 상승</div>',
           f'<div style="font-size:150px;line-height:.95"><span class="punch" style="--d:.15s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">▲1.22%</span></div>', gap=18)}
    {crow(numbox("삼성전자", "▲1.19%", (0, 300), 0, .6, RED), numbox("SK하이닉스", "▲2.46%", (0, 300), 0, .75, RED), gap=50)}
    <div class="a-pop" style="--d:1.1s;width:820px;box-sizing:border-box;background:#3A3460;color:#FFF6EA;border:5px solid {L};border-radius:26px;text-align:center;padding:18px 0">
      <div style="font-size:36px;color:#FFC08A">⏰ 장중 3% 넘게 뛰었다가</div>
      <div style="font-size:54px;margin-top:4px">오후 <span class="thump" style="--d:1.4s;color:#FFE36E">'중국 반출'</span> 소식에 주춤</div></div>
    {crow(chb("star", "worried", "down", "", 230, 1.6, "a-sl", "squish"), rbub("미국 반도체 하락은<br><b>서울 장 끝난 뒤!</b>", 1.8, "t-left", "font-size:46px"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 수사 노트 (오늘 한국장 체크 3)
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:14px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:44px;line-height:62px;text-align:center">{n}</div>'
            f'<div><div style="font-size:44px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("수사 노트 · 오늘의 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:62px;line-height:1.1;color:#FFF6EA;-webkit-text-stroke:3px {L};paint-order:stroke fill"><span class="punch" style="--d:.1s">오늘 한국장, 볼 것은 셋</span></div>
    {stack(note(1, "반도체 대형주", "미국 반도체 약세·규제 불확실성 → 변동성 커질 가능성", .5),
           note(2, "외국인 수급", "순매수가 이어지면 지수가 버틸 가능성, 끊기면 부담", .95),
           note(3, "헬스케어·금융 업종", "미국처럼 돈이 옮겨 가면 상대적으로 강할 가능성", 1.4), gap=22)}
    {crow(chb("bamtol", "normal", "point", HAT, 200, 2.0, "a-sl", "squish"), rbub("수사 노트 셋,<br><b>꼭 챙겨요!</b>", 2.2, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.3s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 서울신문, MTN, 한국경제, 블록미디어, AP, 노컷뉴스, 국제뉴스</div>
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
    {crow(daycard("오늘 밤", "12/3", "젠슨 황<br>공개 청문회", .15, True), daycard("금요일", "12/4", "美 11월<br>고용보고서", .3),
          daycard("다음 주", "<span style='font-size:58px'>12/8~9</span>", "FOMC<br>금리 결정", .45), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("청문회 결과는 내일 아침 8시,<br><b>탐정이 정리해 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 이투데이, MTN, 서울신문, 국민일보, 한국경제, AP, 뉴스1, 노컷뉴스, 국제뉴스<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.8, 1.5), 3: (4.6, 1.6), 4: (4.0, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "tension", .5), (1, .2, "whoosh", .5), (1, .35, "thud", 1), (1, .7, "thud", .8), (1, .9, "ding", .5),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "pop", .6), (2, .55, "blip_down", .7), (2, .7, "blip_down", .8), (2, 1.1, "tick", .8), (2, 1.5, "question", .6), (2, 1.7, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "shutter", .7), (3, .6, "pop", .6), (3, .9, "ding", .6), (3, 1.2, "blip_down", .8), (3, 1.6, "tick", .8), (3, 1.9, "hmm", .6), (3, 2.1, "pop", .8),
 (4, .05, "whoosh", .5), (4, .15, "sparkle", .7), (4, .6, "pop", .6), (4, .75, "pop", .6), (4, 1.1, "thud", .7), (4, 1.6, "boing", .5), (4, 1.8, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .45, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
