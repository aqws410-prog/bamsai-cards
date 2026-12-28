"""요리 레시피(recipe) v6 — 2026-12-29 (검수 전). 장면 1 "카페 커피잔 클로즈업 — 쿠바·칩법 라벨이 붙은 에스프레소 샷 두 잔이 기울어 쪼르륵 떨어지고 김이 피어오름 + 살짝만! 도장 + 쌉쌀! + 놀란 바리스타 밤톨이" 새 구도.
숫자·사실은 2026-12-29 카드·sources.md 기준.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes steam{0%{transform:translateY(0) scale(.7);opacity:0}30%{opacity:.9}100%{transform:translateY(-80px) scale(1.2);opacity:0}}
@keyframes pour{0%{stroke-dashoffset:var(--len)}100%{stroke-dashoffset:0}}
@keyframes tilt{0%{transform:rotate(0)}40%{transform:rotate(-38deg)}100%{transform:rotate(-34deg)}}
@keyframes tiltR{0%{transform:rotate(0)}40%{transform:rotate(38deg)}100%{transform:rotate(34deg)}}
@keyframes ripple{0%{transform:scale(.3);opacity:.9}100%{transform:scale(1.4);opacity:0}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes intoCup{0%{opacity:0;transform:translate(0,-80px) rotate(-12deg)}60%{opacity:1;transform:translate(0,10px) rotate(5deg)}100%{opacity:1;transform:none}}
.stm{transform-box:fill-box;transform-origin:50% 100%;animation:steam 1.1s ease-out infinite}
.tiltL{transform-box:fill-box;transform-origin:85% 85%;animation:tilt .45s cubic-bezier(.3,1.3,.5,1) both}
.tiltR{transform-box:fill-box;transform-origin:15% 85%;animation:tiltR .45s cubic-bezier(.3,1.3,.5,1) .1s both}
.pour{animation:pour .35s ease-out both}
.rip{transform-box:fill-box;transform-origin:50% 50%;animation:ripple .7s ease-out infinite}
.blink{animation:blink .6s steps(1) infinite}
.into{animation:intoCup .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
</style>"""

# 바리스타 앞치마 모자 (밤톨이 좌표계) — 작은 베레모
HAT = (f'<path d="M96 78 q54 -46 112 -4 q6 10 -6 14 q-52 -14 -100 2 q-12 -2 -6 -12z" fill="#6B3E26" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="152" cy="40" r="8" fill="#6B3E26" stroke="{L}" stroke-width="3.6"/>')

def shot(x, y, label, cls):
    """에스프레소 샷 잔 (라벨 포함)."""
    return (f'<g class="{cls}"><path d="M{x} {y} h96 l-10 92 h-76 z" fill="#FFFFFF" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x+6} {y+18} h84 l-7 66 h-70 z" fill="#3B2216"/>'
            f'<rect x="{x-4}" y="{y+36}" width="104" height="38" rx="8" fill="#FFD84D" stroke="{L}" stroke-width="4"/>'
            f'<text x="{x+48}" y="{y+64}" text-anchor="middle" font-size="28" font-family="Jua" fill="{L}">{label}</text></g>')

def cup(w=500):
    """큰 커피잔 클로즈업 + 샷 두 잔이 쪼르륵 + 김."""
    return (f'<svg viewBox="0 0 520 470" width="{w}" height="{w*470/520:.0f}" overflow="visible">'
            + shot(40, 10, "쿠바", "tiltL") + shot(384, 10, "칩법", "tiltR") +
            f'<path class="pour" style="--len:200;stroke-dasharray:200;animation-delay:.25s" d="M168 120 q40 40 70 120" fill="none" stroke="#3B2216" stroke-width="12" stroke-linecap="round"/>'
            f'<path class="pour" style="--len:200;stroke-dasharray:200;animation-delay:.35s" d="M352 120 q-40 40 -70 120" fill="none" stroke="#3B2216" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M418 290 q74 0 74 56 q0 56 -80 56" fill="none" stroke="{L}" stroke-width="14"/>'
            f'<path d="M418 290 q74 0 74 56 q0 56 -80 56" fill="none" stroke="#FFFFFF" stroke-width="6"/>'
            f'<path d="M92 240 h336 l-26 196 q-4 26 -30 26 h-224 q-26 0 -30 -26 z" fill="#FFFFFF" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            f'<ellipse cx="260" cy="244" rx="166" ry="26" fill="#7A4A2E" stroke="{L}" stroke-width="6"/>'
            f'<ellipse class="rip" cx="260" cy="246" rx="60" ry="10" fill="none" stroke="#E9C9A8" stroke-width="5"/>'
            f'<path d="M150 330 h220" stroke="#FFB27F" stroke-width="10" stroke-linecap="round"/>'
            f'<path class="stm" d="M200 200 q-14 -20 0 -40 q14 -20 0 -40" fill="none" stroke="#C9CDD8" stroke-width="8" stroke-linecap="round" style="animation-delay:.1s"/>'
            f'<path class="stm" d="M320 200 q-14 -20 0 -40 q14 -20 0 -40" fill="none" stroke="#C9CDD8" stroke-width="8" stroke-linecap="round" style="animation-delay:.5s"/>'
            f'<ellipse cx="260" cy="466" rx="230" ry="16" fill="#E0D4C4" stroke="{L}" stroke-width="5"/>'
            f'</svg>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#E9D3B8;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def tag(text, d, bg, size=44):
    return (f'<div class="into" style="--d:{d}s;background:{bg};border:5px solid {L};border-radius:20px;'
            f'padding:8px 22px;font-size:{size}px;box-shadow:0 6px 0 rgba(0,0,0,.18)">{text}</div>')

def nb(k, v, d, c, w=280):
    return numbox(k, f"<span style='white-space:nowrap'>{v}</span>", (0, w), 0, d, c).replace('style="left:0px;', 'style="position:relative;flex:none;left:0px;', 1)

# 1 ── 결론 먼저 (커피잔 클로즈업)
S[1] = (1, page(FX + f'''
{head("오늘의 메뉴 · 12.29 TUE", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE36E">☕ 나스닥 · 28일(현지)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:210px;color:#7FB2FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼0.38%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">쓴 샷 둘, 맛은 <span style="color:#FFE36E">살짝 쌉쌀!</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#FFF6EA">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:repeating-linear-gradient(90deg,#B07A52 0 60px,#FFF6EA 60px 120px);border-bottom:5px solid {L}"></div>
  <div class="col" style="top:86px;bottom:0">
    <div style="font-size:38px;color:#7A5A44">☕ 밤사이 카페 · 오늘의 커피</div>
    {crow(
      f'<div style="width:480px;height:470px">'
      f'<div class="abs" style="left:0;top:10px">{cup(480)}</div>'
      f'{stamp("살짝만!", 150, 300, .35, -8).replace('style="', 'style="font-size:50px;', 1)}</div>',
      f'<div style="width:320px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", HAT)}</div>'
      f'{sfx("쌉쌀!", -10, -70, 64, .7, 10, "#FFD3A8")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 쓴 샷 ① 칩 규제법
S[2] = (1, page(FX + f'''
{head("쓴 샷 ① 칩 규제법", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("☕ 첫 번째 샷 · 진하고 쓴맛", '<span class="blink" style="color:#E8484A">● 27일 발표</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:76px;line-height:1.15;text-align:center"><span class="punch" style="--d:.1s">트럼프 “서명은 안 해”<br>그래도 <span style="color:#E8590C">1월 1일 발효</span></span></div>
    {nar("거부권을 안 써서 <b>서명 없이</b> 법이 돼요", 0, 0, .5, "font-size:40px")}
    {crow(tag("🚫 블랙웰급 칩 중국 수출 금지", .8, "#FFE8A8", 42))}
    {crow(nb("SK하이닉스 ADR", "▼2.37%", 1.1, BLUE, 300), nb("마이크론", "▼1.81%", 1.25, BLUE, 300), gap=50)}
    {crow(chb("owl", "worried", "hold", p_tablet(), 240, 1.6, "a-sl", "shiver"), rbub("메모리주가<br><b>제일 썼어요</b>", 1.8, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 쓴 샷 ② 쿠바 공습 (그런데 유가는 ▼)
S[3] = (1, page(FX + f'''
{head("쓴 샷 ② 쿠바 공습", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("☕ 두 번째 샷 · 깜짝 쓴맛", '<span class="blink" style="color:#E8484A">● 28일(현지)</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:80px;line-height:1.15;text-align:center"><span class="punch" style="--d:.1s">미국, <span style="color:#E8590C">쿠바 공습</span></span></div>
    {nar("아바나항 군사시설 타격 · 쿠바는 <b>외교 관계 단절</b>", 0, 0, .45, "font-size:38px")}
    {crow(tag("✈ 항공주 약세", .75, "#FFD3E0"), tag("🚢 크루즈주 약세", .9, "#D7E8FF"), gap=40)}
    <div class="stack" style="gap:6px">
      <div class="a-fade" style="--d:1.1s;font-size:44px;color:#6B5A50">그런데 유가는? WTI 79.89달러</div>
      <div style="font-size:120px;line-height:1"><span class="punch" style="--d:1.2s;color:{BLUE}">▼1.29%</span></div>
    </div>
    {crow(chb("star", "surprised", "up", "", 230, 1.6, "a-sl", "hop"), rbub("공급 차질은<br><b>확인 안 됐대요!</b>", 1.8, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 완성 잔: 살짝 쌉쌀 + 시럽 한 스푼(반도체지수 ▲)
def mug(name, v, d, c):
    return (f'<div class="a-pop" style="--d:{d}s;width:230px;height:230px;border-radius:50%;background:#E9D3B8;border:5px solid {L};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:34px">{name}</div><div style="font-size:50px;color:{c}">{v}</div></div>')
S[4] = (1, page(FX + f'''
{head("완성 · 한 모금", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E2F6EA;--d:0s">
  {bar("☕ 완성! 한 모금 맛보니")}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:84px;line-height:1.1"><span class="punch" style="--d:.1s">생각보다 <span style="color:{BLUE}">살짝 쌉쌀</span></span></div>
    {crow(mug("다우", "▼0.11%", .4, BLUE), mug("S&amp;P500", "▼0.16%", .55, BLUE), mug("나스닥", "▼0.38%", .7, BLUE), gap=40)}
    <div class="a-pop" style="--d:1.1s;width:820px;box-sizing:border-box;background:#FFF8E1;border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:44px;white-space:nowrap">🍯 시럽 한 스푼 · 반도체지수 <span style="color:{RED}">▲0.84%</span></div>
    {crow(rbub("브로드컴 <b>▲1.44%</b>가<br>단맛을 더했어요", 1.7, "t-right", "font-size:48px"), chb("bamtol", "happy", "point", HAT, 230, 1.5, "a-sr", "squish"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 테이블 체크 3
checks = [("오늘은 배당락일", "배당 몫만큼 지수가 낮아 보일 수 있어요"),
          ("반도체, 중국의 대응", "맞대응이 나오면 변동성이 커질 가능성"),
          ("외국인 매수 이어질까", "28일 5,503억원 순매수 · 이어지면 수급 부담 줄 가능성")]
rows = "".join(
    f'<div class="a-sl" style="width:840px;height:132px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:50px;line-height:64px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
{head("한국 테이블 · 29일(화) 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 한국 테이블, 세 가지만")}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:14px">
      <div style="font-size:42px;line-height:1.1;color:#6B5A50">28일 코스피 5,139.09 · 서울이 먼저 썼어요</div>
      <div style="font-size:92px;line-height:.95"><span class="punch" style="--d:.1s;color:{BLUE}">▼2.05%</span></div>
    </div>
    <div class="stack" style="gap:18px">{rows}</div>
    {crow(chb("bamtol", "happy", "point", HAT, 180, 2.0, "a-sl", "squish"), rbub("오늘은 <b>이 셋</b>만 보면 돼요!", 2.2, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: MTN, 미디어펜, 디지털타임스, 뉴스핌, 서울신문, 파이낸셜뉴스</div>
''', "#FFE1CC"))

# 6 ── 다음 메뉴 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 메뉴 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">곧 나올 메뉴</div>
    {crow(daycard("수요일 · 한국", "12/30", "올해 마지막<br>거래일", .15), daycard("금요일", "1/1", "칩 규제법<br>발효", .3, True), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("칩법 앞둔 뉴욕은 내일 아침 8시,<br><b>또 내려 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 서울신문, 파이낸셜뉴스, 뉴스핌, 이투데이, AP, ABC, 국제뉴스, MTN, 미디어펜<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.55), 3: (4.4, 1.6), 4: (3.8, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "sizzle", .8), (1, .2, "whoosh", .5), (1, .3, "pop", .6), (1, .35, "thud", .9), (1, .7, "thud", .8), (1, .9, "ding", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .5, "tick", .8), (2, .8, "pop", .7), (2, 1.1, "blip_down", .7), (2, 1.25, "blip_down", .7), (2, 1.6, "boing", .5), (2, 1.8, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .8), (3, .45, "tick", .8), (3, .75, "pop", .6), (3, .9, "pop", .6), (3, 1.2, "blip_down", .7), (3, 1.6, "question", .6), (3, 1.8, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "sizzle", .5), (4, .4, "pop", .6), (4, .55, "pop", .6), (4, .7, "pop", .6), (4, 1.1, "sparkle", .7), (4, 1.5, "boing", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
