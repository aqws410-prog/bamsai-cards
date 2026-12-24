"""요리 레시피(recipe) v5 — 2026-12-25 (검수 전). 장면 1 "오븐 창 클로즈업 — 노릇하게 구워진 쿠키(3대 지수 ▲) 위 초코칩만 까맣게 타며 연기가 피어오름 + 깜박이는 타이머 + 칩만 탔다 도장 + 놀란 셰프 밤톨이" 새 구도.
숫자·사실은 2026-12-25 카드·sources.md 기준.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes smoke{0%{transform:translateY(0) scale(.6);opacity:0}25%{opacity:.85}100%{transform:translateY(-70px) scale(1.25);opacity:0}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes flick{0%,100%{transform:scaleY(1) rotate(-3deg)}50%{transform:scaleY(.8) rotate(3deg)}}
@keyframes glowo{0%,100%{opacity:.35}50%{opacity:.75}}
@keyframes intoBowl{0%{opacity:0;transform:translate(0,-80px) rotate(-12deg)}60%{opacity:1;transform:translate(0,10px) rotate(5deg)}100%{opacity:1;transform:none}}
.smk{transform-box:fill-box;transform-origin:50% 100%;animation:smoke 1s ease-out infinite}
.blink{animation:blink .6s steps(1) infinite}
.flick{transform-box:fill-box;transform-origin:50% 100%;animation:flick .28s ease-in-out infinite}
.glowo{animation:glowo .5s ease-in-out infinite}
.into{animation:intoBowl .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
</style>"""

# 셰프 모자 (밤톨이 좌표계)
HAT = (f'<rect x="102" y="70" width="96" height="34" rx="8" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="114" cy="56" r="26" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="186" cy="56" r="26" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="150" cy="40" r="32" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<rect x="105" y="72" width="90" height="22" fill="#fff"/>')

def cookie(cx, cy, r, label, burnt=True):
    chips = [(-.35, -.3), (.3, -.38), (.05, .05), (-.4, .3), (.38, .28)]
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#E9B872" stroke="{L}" stroke-width="5"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{r-10}" fill="none" stroke="#D39A4E" stroke-width="4" stroke-dasharray="6 10"/>'
    for i, (dx, dy) in enumerate(chips):
        x, y = cx + dx * r, cy + dy * r
        out += f'<path d="M{x-9} {y+6} q9 -20 18 0 z" fill="{"#1B120D" if burnt else "#6B3E26"}" stroke="{L}" stroke-width="3"/>'
        if burnt and i % 2 == 0:
            out += (f'<path class="smk" style="animation-delay:{i*.18:.2f}s" d="M{x} {y-8} q-10 -14 0 -26 q10 -12 0 -26" '
                    f'fill="none" stroke="#8C8C9A" stroke-width="6" stroke-linecap="round"/>')
    out += f'<text x="{cx}" y="{cy+r+40}" text-anchor="middle" font-size="30" font-family="Jua" fill="{L}">{label}</text>'
    return out

def oven(w=520):
    """오븐 창 속 쿠키 트레이 + 깜박이는 타이머."""
    return (f'<svg viewBox="0 0 520 470" width="{w}" height="{w*470/520:.0f}" overflow="visible">'
            f'<rect x="6" y="6" width="508" height="458" rx="34" fill="#E8E2F5" stroke="{L}" stroke-width="7"/>'
            f'<rect x="6" y="6" width="508" height="84" rx="34" fill="#C9C1E0" stroke="{L}" stroke-width="7"/>'
            f'<circle cx="62" cy="48" r="20" fill="#fff" stroke="{L}" stroke-width="5"/><path d="M62 48 L62 32" stroke="{L}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="120" cy="48" r="20" fill="#fff" stroke="{L}" stroke-width="5"/><path d="M120 48 L134 40" stroke="{L}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="330" y="22" width="160" height="52" rx="10" fill="#1B1F3A" stroke="{L}" stroke-width="5"/>'
            f'<text class="blink" x="410" y="62" text-anchor="middle" font-size="38" font-family="Jua" fill="#FF6B6B">0:01</text>'
            f'<rect x="40" y="114" width="440" height="318" rx="24" fill="#3B2A22" stroke="{L}" stroke-width="7"/>'
            f'<rect class="glowo" x="52" y="126" width="416" height="294" rx="18" fill="#FF9A3D"/>'
            f'<rect x="64" y="318" width="392" height="18" rx="8" fill="#9AA0B8" stroke="{L}" stroke-width="5"/>'
            + cookie(140, 250, 58, "", True) + cookie(260, 250, 58, "", True) + cookie(380, 250, 58, "", True) +
            f'<path class="flick" d="M150 420 c10 -26 0 -40 -8 -54 c-6 14 -18 30 -8 54 z" fill="#FFD84D" stroke="{L}" stroke-width="4"/>'
            f'<path class="flick" d="M270 420 c10 -26 0 -40 -8 -54 c-6 14 -18 30 -8 54 z" fill="#FFD84D" stroke="{L}" stroke-width="4" style="animation-delay:.1s"/>'
            f'<path class="flick" d="M390 420 c10 -26 0 -40 -8 -54 c-6 14 -18 30 -8 54 z" fill="#FFD84D" stroke="{L}" stroke-width="4" style="animation-delay:.2s"/>'
            f'</svg>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#FFD9A8;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def tag(text, d, bg, size=44):
    return (f'<div class="into" style="--d:{d}s;background:{bg};border:5px solid {L};border-radius:20px;'
            f'padding:8px 22px;font-size:{size}px;box-shadow:0 6px 0 rgba(0,0,0,.18)">{text}</div>')

def nb(k, v, d, c):
    return numbox(k, f"<span style='white-space:nowrap'>{v}</span>", (0, 250), 0, d, c).replace('style="left:0px;', 'style="position:relative;flex:none;left:0px;', 1)

# 1 ── 결론 먼저 (오븐 창 클로즈업): 0초에 숫자·결론·오븐·놀란 셰프 밤톨이가 모두 보인다
S[1] = (1, page(FX + f'''
{head("오늘의 요리 · 12.25 FRI", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE36E">🍪 필라델피아 반도체지수 · 24일</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:210px;color:#7FB2FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼0.90%</span></div>
  <div style="font-size:80px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">쿠키는 ▲, <span style="color:#FFE36E">칩만 탔다!</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#FFF3E2">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:repeating-linear-gradient(90deg,#FFB27F 0 60px,#FFF6EA 60px 120px);border-bottom:5px solid {L}"></div>
  <div class="col" style="top:86px;bottom:0">
    <div style="font-size:38px;color:#7A5A44">🎄 밤사이 빵집 · 성탄 이브 특선</div>
    {crow(
      f'<div style="width:480px;height:470px">'
      f'<div class="abs" style="left:0;top:20px">{oven(480)}</div>'
      f'{stamp("칩만 탔다!", 150, 250, .35, -8).replace('style="', 'style="font-size:46px;', 1)}</div>',
      f'<div style="width:320px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", HAT)}</div>'
      f'{sfx("앗 뜨거!", -30, -70, 58, .7, 10, "#FFD3A8")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 재료 ① 달콤한 반죽 = 미·중 무역휴전 연장
S[2] = (1, page(FX + f'''
{head("재료 ① 달콤한 반죽", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("🧈 재료 ① 버터·설탕 듬뿍", '<span class="blink" style="color:#E8484A">● 23일 발표</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:84px;line-height:1.1"><span class="punch" style="--d:.1s">미·중 휴전 <span style="color:#E8590C">6개월 연장</span></span></div>
    {nar("1월 10일 끝날 휴전이 <b>2027년 7월 10일</b>까지 늘었대요", 0, 0, .4, "font-size:38px")}
    {crow(tag("🧈 관세 인하 유지", .7, "#FFE8A8"), tag("🍬 희토류 유예 유지", .9, "#FFD3E0"), gap=40)}
    <div class="stack" style="gap:6px">
      <div class="a-fade" style="--d:1.1s;font-size:42px;color:#6B5A50">반죽 완성 → 오븐으로!</div>
      <div style="font-size:120px;line-height:1"><span class="punch" style="--d:1.2s;color:{RED}">3대 지수 ▲</span></div>
    </div>
    {crow(chb("star", "happy", "up", "", 250, 1.6, "a-sl", "hop"), rbub("무역 걱정이 줄어<br><b>달콤하게</b> 부풀었어요", 1.8, "t-left", "font-size:46px"), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 재료 ② 마지막 1분, 센 불 = 트럼프 "서명하겠다"
S[3] = (1, page(FX + f'''
{head("재료 ② 마지막 1분 센 불", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("🔥 재료 ② 장 막판, 센 불", '<span class="blink" style="color:#E8484A">● NBC 인터뷰</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:74px;line-height:1.15;text-align:center"><span class="punch" style="--d:.1s">트럼프 “칩 수출통제법,<br><span style="color:#E8590C">서명하겠다</span>”</span></div>
    {nar("“문제가 많을 수 있는 법”이라면서도 <b>거부권은 안 쓴대요</b>", 0, 0, .5, "font-size:38px")}
    {crow(nb("반도체지수", "▼0.90%", .9, BLUE), nb("AMD", "▼1.34%", 1.05, BLUE),
          f'<div class="stack" style="width:250px;flex:none">{nb("엔비디아", "▲0.72%", 1.2, RED)}'
          f'<div class="a-fade" style="--d:1.2s;margin-top:8px;font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#6B5A50">상승 폭 줄여</div></div>', gap=50, align="flex-start")}
    {crow(chb("owl", "worried", "hold", p_tablet(), 240, 1.6, "a-sl", "shiver"), rbub("칩만 <b>까맣게</b><br>타 버렸어요…", 1.8, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 완성 접시
def plate(name, v, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:230px;height:230px;border-radius:50%;background:#F4D19B;border:5px solid {L};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:34px">{name}</div><div style="font-size:50px;color:{RED}">{v}</div></div>')
S[4] = (1, page(FX + f'''
{head("완성 접시", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E2F6EA;--d:0s">
  {bar("🍪 완성! 성탄 이브 짧은 장")}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:80px;line-height:1.1"><span class="punch" style="--d:.1s">쿠키는 <span style="color:{RED}">노릇노릇</span></span></div>
    {crow(plate("다우", "▲0.86%", .4), plate("S&amp;P500", "▲0.71%", .55), plate("나스닥", "▲0.63%", .7), gap=40)}
    <div class="a-pop" style="--d:1.1s;width:780px;box-sizing:border-box;background:#FFF8E1;border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:42px;white-space:nowrap">조기 폐장 · 다우·S&amp;P500 <span style="color:{RED}">2주 연속 ▲</span></div>
    {crow(rbub("중국 외교부는<br><b>“단호한 대응”</b> 경고!", 1.7, "t-right", "font-size:48px"), chb("bamtol", "worried", "point", HAT, 230, 1.5, "a-sr", "squish"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 식탁 체크 3
checks = [("칩 규제법 서명 시점", "실제 서명 소식에 반도체 변동성 커질 가능성"),
          ("중국의 대응", "희토류 같은 보복이 나오면 휴전 기대 흔들릴 가능성"),
          ("외국인 수급", "24일 다시 순매도 · 이어지면 지수 부담")]
rows = "".join(
    f'<div class="a-sl" style="width:840px;height:132px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:50px;line-height:64px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
{head("한국 식탁 · 28일(월) 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 한국 식탁, 세 가지만")}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:14px">
      <div style="font-size:42px;line-height:1.1;color:#6B5A50">24일 코스피 5,246.43 · ‘거부권 기대’ 반영</div>
      <div style="font-size:92px;line-height:.95"><span class="punch" style="--d:.1s;color:{RED}">▲0.44%</span></div>
    </div>
    <div class="stack" style="gap:18px">{rows}</div>
    {crow(chb("bamtol", "happy", "point", HAT, 180, 2.0, "a-sl", "squish"), rbub("다음 장은 <b>이 셋</b>만 보면 돼요!", 2.2, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 서울경제, 뉴스1, 한국경제, 뉴스핌, 미디어펜, SBS</div>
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
    <div style="font-size:42px;color:#FFC08A">빵집 쉬는 날 · 다시 여는 날</div>
    {crow(daycard("금요일 · 성탄절", "12/25", "한·미 증시<br>모두 휴장", .15, True), daycard("월요일", "12/28", "한국장<br>다시 열려요", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="abs" style="left:301px;top:320px;width:380px;height:380px;border-radius:50%;background:#FFC46B;border:5px solid {L};animation:sunrise 1s cubic-bezier(.2,.9,.3,1) both"></div>
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("성탄절 사이 소식은 내일 아침 8시,<br><b>또 구워 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 서울경제, 뉴스1, 한국경제, SBS, 뉴스핌, 미디어펜, 파이낸셜뉴스<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.55), 3: (4.4, 1.6), 4: (3.8, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "sizzle", 1), (1, .2, "boing", .6), (1, .35, "thud", .9), (1, .7, "thud", .8), (1, .9, "ding", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "tick", .8), (2, .7, "pop", .7), (2, .9, "pop", .7), (2, 1.2, "sparkle", .7), (2, 1.6, "boing", .5), (2, 1.8, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .8), (3, .5, "tick", .8), (3, .9, "blip_down", .7), (3, 1.05, "blip_down", .7), (3, 1.2, "pop", .6), (3, 1.6, "sizzle", .6), (3, 1.8, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "sparkle", .7), (4, .4, "pop", .6), (4, .55, "pop", .6), (4, .7, "pop", .6), (4, 1.1, "ding", .6), (4, 1.5, "boing", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
