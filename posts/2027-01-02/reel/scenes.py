"""홈쇼핑(homeshop) v3 — 2027-01-02 (검수 전). 장면 1 "회전 진열대 — 빙글 도는 받침대 위 반도체 칩 상품 + 튀어나오는 가격표(연간 5,342억$) + 역대 최대 도장 + 반짝이 + 헤드셋 쓴 놀란 쇼호스트 밤톨이 클로즈업" 새 구도.
그날 상황: 어젯밤 미국장 신정 휴장(한·일·중도 휴장) → '조용한 날·미국 휴장 다음 날' 1순위 homeshop(개념 하나 소개 = 한 상품 쏠림, 반도체 비중 44.8%).
흐름: 1 결론(수출 1조$ 돌파, 사상 최대·반도체가 끌었다) → 2 오늘의 베스트셀러 반도체(5,342억$ ▲208.1%, 12월 744.5억$)
      → 3 개념: 매출의 44.8%가 한 상품(장점·주의점) → 4 배송 변수 둘(칩법 자동 성립·중국 보복 전망 / 이란 '임박한 건 없다'·브렌트 ▲7.13%)
      → 5 4일 첫 거래 체크 3 → 6 일정(3일 중동 5개국 회의, 4일 오전 10시) · 내일 8시.
숫자·사실은 posts/2027-01-02 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes spin{0%{transform:scaleX(1)}25%{transform:scaleX(.55)}50%{transform:scaleX(-1)}75%{transform:scaleX(-.55)}100%{transform:scaleX(1)}}
@keyframes popout{0%{opacity:0;transform:translateY(60px) scale(.6)}60%{opacity:1;transform:translateY(-14px) scale(1.06)}100%{opacity:1;transform:none}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.3}}
@keyframes sparkle{0%,100%{opacity:.2;transform:scale(.6)}50%{opacity:1;transform:scale(1.15)}}
@keyframes grow{from{stroke-dasharray:0 999}}
.spin{animation:spin 1.6s linear infinite}
.popout{animation:popout .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
.blink{animation:blink .7s steps(1) infinite}
.spk{transform-box:fill-box;transform-origin:50% 50%;animation:sparkle .8s ease-in-out infinite}
.pie{animation:grow 1s ease-out var(--d,0s) both}
</style>"""

# 쇼호스트 헤드셋 (밤톨이 좌표계)
SET = (f'<path d="M92 150 q58 -110 116 0" fill="none" stroke="{L}" stroke-width="8"/>'
       f'<rect x="80" y="140" width="24" height="40" rx="10" fill="#E8484A" stroke="{L}" stroke-width="4"/>'
       f'<path d="M92 178 q4 40 44 40" fill="none" stroke="{L}" stroke-width="5"/><circle cx="140" cy="218" r="9" fill="#333" stroke="{L}" stroke-width="3"/>')

def podium(w=480):
    """회전 진열대: 받침대 위에서 빙글 도는 반도체 칩 + 반짝이."""
    h = w * 470 / 480
    spk = "".join(f'<path class="spk" style="animation-delay:{dl}s" d="M{x} {y} l8 -22 l8 22 l22 8 l-22 8 l-8 22 l-8 -22 l-22 -8z" fill="#FFE36E" stroke="{L}" stroke-width="3"/>'
                  for x, y, dl in ((40, 90, 0), (400, 60, .3), (430, 250, .55), (20, 300, .15)))
    return (f'<div style="position:relative;width:{w}px;height:{h:.0f}px">'
            f'<svg class="abs" style="left:0;top:0" viewBox="0 0 480 470" width="{w}" height="{h:.0f}" overflow="visible">'
            f'<ellipse cx="240" cy="420" rx="200" ry="40" fill="#B07BD8" stroke="{L}" stroke-width="7"/>'
            f'<rect x="40" y="380" width="400" height="40" fill="#C99AE8"/>'
            f'<path d="M40 380 v40 M440 380 v40" stroke="{L}" stroke-width="7"/>'
            f'<ellipse cx="240" cy="380" rx="200" ry="40" fill="#E6CCFA" stroke="{L}" stroke-width="7"/>{spk}</svg>'
            f'<div class="abs" style="left:{w*0.27:.0f}px;top:{h*0.35:.0f}px;width:{w*0.46:.0f}px"><div class="spin">{chip("#8FD3B0")}</div></div>'
            f'</div>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#FFD9E4;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def tag(text, d, bg, size=44, w=None):
    ws = f"width:{w}px;box-sizing:border-box;text-align:center;" if w else ""
    return (f'<div class="popout" style="--d:{d}s;{ws}background:{bg};border:5px solid {L};border-radius:20px;'
            f'padding:10px 24px;font-size:{size}px;box-shadow:0 6px 0 rgba(0,0,0,.18)">{text}</div>')

def nb(k, v, d, c, w=300):
    return numbox(k, f"<span style='white-space:nowrap'>{v}</span>", (0, w), 0, d, c).replace('style="left:0px;', 'style="position:relative;flex:none;left:0px;', 1)

# 1 ── 결론 먼저 (회전 진열대): 0초에 숫자·결론·상품·놀란 쇼호스트가 모두 보인다
#      0~1초: 숫자 펀치(0) → 칩 빙글(상시) → '역대 최대' 도장 쾅(.35) → 가격표 튀어나옴(.6) → '대박!'(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 홈쇼핑 · 01.02 SAT", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE36E">🇰🇷 2026년 한국 수출 (잠정)</div>
  <div style="line-height:.86;white-space:nowrap"><span class="punch" style="--d:0s;font-size:230px;color:#FFE36E;-webkit-text-stroke:11px {L};paint-order:stroke fill">1조$<span style="font-size:120px"> 돌파</span></span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">사상 최대, <span style="color:#FFB0C4">반도체가 끌었다</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#FFF0F4">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:#E8484A;border-bottom:5px solid {L};color:#fff;font-size:42px;line-height:86px;text-align:center"><span class="blink">●</span> ON AIR · 새해 특집 베스트셀러</div>
  <div class="col" style="top:86px;bottom:0">
    {crow(
      f'<div style="position:relative;width:480px">{podium(480)}'
      f'<div class="abs popout" style="--d:.6s;left:90px;top:0px;background:#FFE36E;border:5px solid {L};border-radius:18px;padding:6px 18px;font-size:38px;white-space:nowrap;box-shadow:0 6px 0 rgba(0,0,0,.18)">🏷 연간 5,342억$</div>'
      f'{stamp("역대 최대", 10, 300, .35, -10).replace('style="', 'style="font-size:50px;', 1)}</div>',
      f'<div style="width:320px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", SET)}</div>'
      f'{sfx("대박!", 10, -70, 64, .8, 10, "#FFD3E0")}</div>', gap=30, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 오늘의 베스트셀러: 반도체
S[2] = (1, page(FX + f'''
{head("오늘의 베스트셀러", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("💾 반도체 · 2026년 한 해", '<span class="blink" style="color:#E8484A">● 1일 발표</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:8px">
      <div style="font-size:50px;line-height:1.1;color:#6B5A50">연간 반도체 수출</div>
      <div style="font-size:150px;line-height:1"><span class="punch" style="--d:.1s">5,342억$</span></div>
      <div class="a-pop" style="--d:.5s;font-size:70px;line-height:1.1;color:{RED}">▲208.1%</div>
    </div>
    {nar("한 해 만에 <b>세 배 넘게</b> 팔렸어요", 0, 0, .8, "font-size:42px")}
    {crow(nb("12월 반도체", "744.5억$", 1.1, RED), nb("12월 전체 수출", "1,413억$", 1.3, L), gap=50)}
    {crow(chb("star", "surprised", "up", "", 230, 1.6, "a-sl", "hop"), rbub("월 기준<br><b>역대 최대</b>래요!", 1.8, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 개념: 매출의 44.8%가 한 상품
R = 150
CIRC = 2 * 3.14159 * R
def donut(w=380):
    seg = CIRC * .448
    return (f'<svg viewBox="0 0 400 400" width="{w}" height="{w}" overflow="visible">'
            f'<circle cx="200" cy="200" r="{R}" fill="none" stroke="#E4DCEF" stroke-width="80"/>'
            f'<circle class="pie" style="--d:.3s" cx="200" cy="200" r="{R}" fill="none" stroke="#FF8A8F" stroke-width="80" '
            f'stroke-dasharray="{seg:.1f} {CIRC:.1f}" transform="rotate(-90 200 200)"/>'
            f'<circle cx="200" cy="200" r="{R+40}" fill="none" stroke="{L}" stroke-width="6"/><circle cx="200" cy="200" r="{R-40}" fill="#fff" stroke="{L}" stroke-width="6"/>'
            f'<text x="200" y="196" text-anchor="middle" font-size="40" font-family="Jua" fill="{L}">반도체</text>'
            f'<text x="200" y="244" text-anchor="middle" font-size="46" font-family="Jua" fill="{RED}">44.8%</text></svg>')
S[3] = (1, page(FX + f'''
{head("오늘의 개념 · 한 상품 쏠림", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("📊 전체 수출 중 반도체 몫")}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:74px;line-height:1.15;text-align:center"><span class="punch" style="--d:.1s">수출의 <span style="color:#E8590C">44.8%</span>가<br>한 상품</span></div>
    <div class="a-pop" style="--d:.3s">{donut(380)}</div>
    <div class="stack" style="gap:18px">
      {tag("👍 장점: 사상 최대 수출을 이끈 힘", .9, "#FFE8A8", 44, 820)}
      {tag("⚠️ 주의: 그만큼 반도체 소식이 중요", 1.2, "#FFD3E0", 44, 820)}
    </div>
    {crow(chb("moon", "normal", "point", "", 220, 1.5, "a-sl", "squish"), rbub("한 상품이 <b>절반 가까이</b>면<br>그 상품 소식을 꼭 봐야죠", 1.7, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 배송 변수 둘
def risk(icon, title, sub, d, bg):
    return (f'<div class="popout" style="--d:{d}s;width:840px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:24px;'
            f'padding:18px 28px;box-shadow:0 6px 0 rgba(0,0,0,.18);text-align:center">'
            f'<div style="font-size:48px;line-height:1.25">{icon} {title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#5B4A55;margin-top:6px">{sub}</div></div>')
S[4] = (1, page(FX + f'''
{head("주문 전 주의사항", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF4E0;--d:0s">
  {bar("⚠️ 배송 변수 두 가지")}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:84px;line-height:1.1"><span class="punch" style="--d:.1s">변수는 <span style="color:#E8484A">둘</span></span></div>
    {risk("📦", "칩 수출통제법 자동 성립", "트럼프 서명 없이 법률로 · 블룸버그 “중국, 단계적 보복”", .45, "#FFE8A8")}
    {risk("🛢", "트럼프 “이란 공습, 임박한 건 없다”", "결정은 아직 · 31일 브렌트유 <b style='color:#E03131'>▲7.13%</b>", .8, "#FFD3E0")}
    {crow(rbub("좋은 상품도<br><b>배송 변수</b>는 챙겨야죠", 1.3, "t-right", "font-size:48px"), chb("owl", "worried", "hold", p_tablet(), 230, 1.1, "a-sr", "shiver"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 4일 첫 거래 체크 3
checks = [("수출 기록, 주가엔 얼마나?", "반도체 업종에 관심이 쏠릴 가능성"),
          ("이란, 공습이냐 대화냐", "공습 재개면 유가 부담↑, 대화 진전이면 부담↓ 가능성"),
          ("칩 규제, 중국의 응수", "보복 카드가 나오면 반도체 변동성 커질 가능성")]
rows = "".join(
    f'<div class="a-sl" style="width:840px;height:132px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:50px;line-height:64px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
{head("새해 첫 거래 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 주문 전 체크, 세 가지만")}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:14px">
      <div style="font-size:42px;line-height:1.1;color:#6B5A50">한·미 모두 쉬고 · 첫 장은</div>
      <div style="font-size:100px;line-height:.95"><span class="punch" style="--d:.1s;color:#E8590C">4일(월)</span></div>
    </div>
    <div class="stack" style="gap:18px">{rows}</div>
    {crow(chb("bamtol", "happy", "point", SET, 180, 2.0, "a-sl", "squish"), rbub("이 셋만 <b>챙겨 두세요!</b>", 2.2, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 연합뉴스, 서울경제, 한국경제, 뉴스1, 파이낸셜뉴스, 헤럴드경제, 서울신문</div>
''', "#FFE1CC"))

# 6 ── 일정 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 방송 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📅 연휴 끝, 이 두 날을 보세요</div>
    {crow(daycard("일요일", "01/03", "중동 5개국<br>이란 회의", .15), daycard("월요일", "01/04", "새해 첫 거래<br>오전 10시", .3, True), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="abs" style="left:301px;top:320px;width:380px;height:380px;border-radius:50%;background:#FFC46B;border:5px solid {L};animation:sunrise 1s cubic-bezier(.2,.9,.3,1) both"></div>
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("지난주 성적표는 내일 아침 8시,<br><b>또 소개해 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", SET, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 연합뉴스, 파이낸셜뉴스, 한국경제TV, 싱글리스트, 뉴스1<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.6, 1.55), 3: (4.6, 1.55), 4: (4.4, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "chaching", .8), (1, .2, "sparkle", .6), (1, .35, "thud", .9), (1, .6, "pop", .8), (1, .8, "ring", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .5, "ding", .6), (2, .8, "tick", .8), (2, 1.1, "pop", .7), (2, 1.3, "pop", .7), (2, 1.6, "boing", .5), (2, 1.8, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .8), (3, .3, "drumroll", .4), (3, .9, "pop", .6), (3, 1.2, "pop", .6), (3, 1.5, "boing", .5), (3, 1.7, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "tension", .6), (4, .45, "pop", .6), (4, .8, "pop", .6), (4, 1.1, "boing", .5), (4, 1.3, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
