"""홈쇼핑(homeshop) v2 — 2026-12-26 (검수 전). 장면 1 "언박싱 테이블 — 들썩이며 열리는 택배 상자(칩 규제법) + 튀어나오는 '옵션: 대통령 선택' 꼬리표 + 서명 예고 도장 + 놀란 쇼호스트 밤톨이(헤드셋) 클로즈업" 새 구도.
그날 상황: 어젯밤 미국장 성탄절 휴장(한국·유럽도 휴장) → '조용한 날·미국 휴장 다음 날' 1순위 homeshop(개념 하나 소개 = 서명과 집행 재량).
흐름: 1 결론(331:0, '서명은 OK, 세부는 대통령 몫') → 2 본품 구성(AI 칩 통제 강화 · 동맹국 장비 미국 수준) → 3 옵션은 대통령이 고른다(세기 다이얼)
      → 4 주의사항(중국 '단호한 대응', 희토류 검토 보도) + 먼저 써 본 도쿄 후기(닛케이 ▼0.61%) → 5 28일 체크 3 → 6 마감 임박 일정 · 내일 8시.
숫자·사실은 posts/2026-12-26 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes lid{0%,100%{transform:rotate(0)}30%{transform:rotate(-14deg) translateY(-10px)}60%{transform:rotate(6deg)}}
@keyframes popout{0%{opacity:0;transform:translateY(60px) scale(.6)}60%{opacity:1;transform:translateY(-14px) scale(1.06)}100%{opacity:1;transform:none}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.3}}
@keyframes needle{0%,100%{transform:rotate(-38deg)}50%{transform:rotate(38deg)}}
@keyframes swing{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
.lid{transform-box:fill-box;transform-origin:0% 100%;animation:lid .7s ease-in-out infinite}
.popout{animation:popout .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
.blink{animation:blink .7s steps(1) infinite}
.needle{transform-box:fill-box;transform-origin:50% 100%;animation:needle 1.6s ease-in-out infinite}
.swing{transform-origin:50% 0;animation:swing 1.2s ease-in-out infinite}
</style>"""

# 쇼호스트 헤드셋 (밤톨이 좌표계)
SET = (f'<path d="M92 150 q58 -110 116 0" fill="none" stroke="{L}" stroke-width="8"/>'
       f'<rect x="80" y="140" width="24" height="40" rx="10" fill="#E8484A" stroke="{L}" stroke-width="4"/>'
       f'<path d="M92 178 q4 40 44 40" fill="none" stroke="{L}" stroke-width="5"/><circle cx="140" cy="218" r="9" fill="#333" stroke="{L}" stroke-width="3"/>')

def parcel(w=470):
    """들썩이는 뚜껑의 택배 상자 + 운송장."""
    return (f'<svg viewBox="0 0 470 400" width="{w}" height="{w*400/470:.0f}" overflow="visible">'
            f'<rect x="40" y="150" width="390" height="236" rx="16" fill="#D9A066" stroke="{L}" stroke-width="7"/>'
            f'<rect x="205" y="150" width="60" height="236" fill="#C98B4E" stroke="{L}" stroke-width="5"/>'
            f'<rect x="70" y="250" width="150" height="100" rx="10" fill="#fff" stroke="{L}" stroke-width="5"/>'
            f'<text x="145" y="290" text-anchor="middle" font-size="30" font-family="Jua" fill="{L}">칩 규제법</text>'
            f'<path d="M88 316 h114 M88 334 h80" stroke="#9AA0B8" stroke-width="6" stroke-linecap="round"/>'
            f'<g class="lid"><path d="M30 150 L440 150 L420 108 L50 108 Z" fill="#E7B47C" stroke="{L}" stroke-width="7" stroke-linejoin="round"/></g>'
            f'<path d="M150 100 l-14 -34 M235 92 l0 -40 M320 100 l14 -34" stroke="#FFD84D" stroke-width="9" stroke-linecap="round"/>'
            f'</svg>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#FFD9E4;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def tag(text, d, bg, size=44, w=None):
    ws = f"width:{w}px;box-sizing:border-box;text-align:center;" if w else ""
    return (f'<div class="popout" style="--d:{d}s;{ws}background:{bg};border:5px solid {L};border-radius:20px;'
            f'padding:10px 24px;font-size:{size}px;box-shadow:0 6px 0 rgba(0,0,0,.18)">{text}</div>')

def nb(k, v, d, c, w=250):
    return numbox(k, f"<span style='white-space:nowrap'>{v}</span>", (0, w), 0, d, c).replace('style="left:0px;', 'style="position:relative;flex:none;left:0px;', 1)

# 1 ── 결론 먼저 (언박싱 테이블): 0초에 숫자·결론·상자·놀란 쇼호스트가 모두 보인다
#      0~1초: 숫자 펀치(0) → 뚜껑 들썩(상시) → '서명 예고' 도장 쾅(.35) → '옵션: 대통령 선택' 꼬리표 튀어나옴(.6) → '어머나!'(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 홈쇼핑 · 12.26 SAT", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE36E">📦 칩 규제법 · 하원 표결(21일)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:220px;color:#FFE36E;-webkit-text-stroke:11px {L};paint-order:stroke fill">331:0</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">서명 OK, <span style="color:#FFB0C4">세부는 대통령 몫</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#FFF0F4">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:#E8484A;border-bottom:5px solid {L};color:#fff;font-size:42px;line-height:86px;text-align:center"><span class="blink">●</span> ON AIR · 성탄절 특집 언박싱</div>
  <div class="col" style="top:86px;bottom:0">
    {crow(
      f'<div style="width:470px;height:470px">'
      f'<div class="abs" style="left:0;top:40px">{parcel(470)}</div>'
      f'<div class="abs popout" style="--d:.6s;left:70px;top:0;background:#FFE36E;border:5px solid {L};border-radius:18px;padding:6px 18px;font-size:40px;white-space:nowrap;box-shadow:0 6px 0 rgba(0,0,0,.18)">🏷 옵션: 대통령 선택</div>'
      f'{stamp("서명 예고", 230, 300, .35, -10).replace('style="', 'style="font-size:46px;', 1)}</div>',
      f'<div style="width:320px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", SET)}</div>'
      f'{sfx("어머나!", -20, -70, 60, .8, 10, "#FFD3E0")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 오늘의 상품: 본품 구성
S[2] = (1, page(FX + f'''
{head("오늘의 상품 · 본품 구성", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("📦 칩 수출통제 현대화법", '<span class="blink" style="color:#E8484A">● 상·하원 통과</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:84px;line-height:1.1"><span class="punch" style="--d:.1s">본품 <span style="color:#E8590C">두 가지</span></span></div>
    <div class="stack" style="gap:24px">
      {tag("① 고성능 AI 칩 통제 강화", .5, "#FFE8A8", 50, 800)}
      {tag("② 동맹국 장비도 <span style='color:#E8484A'>미국 수준</span>으로", .8, "#FFD3E0", 50, 800)}
    </div>
    {nar("상원 <b>만장일치</b>, 하원 <b>331 대 0</b>으로 통과했어요", 0, 0, 1.1, "font-size:40px")}
    {crow(chb("star", "surprised", "up", "", 250, 1.4, "a-sl", "hop"), rbub("구성이<br><b>꽤 센데요?</b>", 1.6, "t-left", "font-size:52px"), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 옵션은 대통령이 고른다 (세기 다이얼)
def dial(w=420):
    return (f'<svg viewBox="0 0 420 250" width="{w}" height="{w*250/420:.0f}" overflow="visible">'
            f'<path d="M30 220 A180 180 0 0 1 390 220 Z" fill="#fff" stroke="{L}" stroke-width="7"/>'
            f'<path d="M30 220 A180 180 0 0 1 120 64 L210 220 Z" fill="#BFD8FF"/>'
            f'<path d="M300 64 A180 180 0 0 1 390 220 L210 220 Z" fill="#FFC9C9"/>'
            f'<path d="M30 220 A180 180 0 0 1 390 220" fill="none" stroke="{L}" stroke-width="7"/>'
            f'<text x="70" y="205" font-size="34" font-family="Jua" fill="{L}">약하게</text>'
            f'<text x="282" y="205" font-size="34" font-family="Jua" fill="{L}">세게</text>'
            f'<g class="needle"><rect x="203" y="70" width="14" height="150" rx="7" fill="#E8484A" stroke="{L}" stroke-width="4"/></g>'
            f'<circle cx="210" cy="220" r="22" fill="#FFE36E" stroke="{L}" stroke-width="6"/></svg>')
S[3] = (1, page(FX + f'''
{head("옵션은 따로 · 대통령 선택", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("🎛 옵션: 얼마나 세게?", '<span class="blink" style="color:#E8484A">● 24일 NBC</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:70px;line-height:1.15;text-align:center"><span class="punch" style="--d:.1s">“서명할 것, 세부는<br><span style="color:#E8590C">대통령에게 달렸다</span>”</span></div>
    <div class="a-pop" style="--d:.5s">{dial(440)}</div>
    {nar("“최첨단 칩은 지키고, <b>다른 칩은 팔고 싶다</b>”", 0, 0, .9, "font-size:40px")}
    {crow(chb("bamtol", "worried", "point", SET, 230, 1.3, "a-sl", "squish"), rbub("집행을 <b>누그러뜨릴</b> 수도<br>있다는 관측이에요", 1.5, "t-left", "font-size:46px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 주의사항 + 먼저 써 본 도쿄 후기
S[4] = (1, page(FX + f'''
{head("구매 전 주의사항", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF4E0;--d:0s">
  {bar("⚠️ 주의사항 · 중국 반응")}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:84px;line-height:1.1"><span class="punch" style="--d:.1s">중국 <span style="color:#E8484A">“단호한 대응”</span></span></div>
    {tag("로이터: 희토류 수출 제한 검토", .45, "#FFE8A8", 46)}
    <div class="a-fade" style="--d:.7s;font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#6B5A50">구체적 조치 발표는 아직이에요</div>
    <div class="stack" style="gap:6px">
      <div class="a-fade" style="--d:1.0s;font-size:42px;color:#6B5A50">먼저 써 본 후기 · 25일 도쿄 닛케이</div>
      <div style="font-size:130px;line-height:1"><span class="punch" style="--d:1.1s;color:{BLUE}">▼0.61%</span></div>
    </div>
    {crow(rbub("AI·반도체주가<br><b>먼저 움찔</b>했어요", 1.6, "t-right", "font-size:48px"), chb("owl", "worried", "hold", p_tablet(), 230, 1.4, "a-sr", "shiver"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 28일 한국장 체크 3
checks = [("칩 규제, 얼마나 세게?", "서명·집행 수위에 따라 반도체 변동성 커질 가능성"),
          ("중국은 어떻게 맞설까", "희토류 같은 보복이 나오면 휴전 기대 흔들릴 가능성"),
          ("배당 막차는 28일", "29일 배당락일엔 고배당 업종 주가 낮아질 가능성")]
rows = "".join(
    f'<div class="a-sl" style="width:840px;height:132px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:50px;line-height:64px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
{head("28일(월) 한국장 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 장바구니 체크, 세 가지만")}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:14px">
      <div style="font-size:42px;line-height:1.1;color:#6B5A50">서울은 25일 휴장 · 첫 장은</div>
      <div style="font-size:100px;line-height:.95"><span class="punch" style="--d:.1s;color:#E8590C">28일(월)</span></div>
    </div>
    <div class="stack" style="gap:18px">{rows}</div>
    {crow(chb("bamtol", "happy", "point", SET, 180, 2.0, "a-sl", "squish"), rbub("이 셋만 <b>담아 두세요!</b>", 2.2, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: SBS, 한국경제, 아이뉴스24, VOA, 뉴시스, AP, 한국경제TV, 비즈니스포스트</div>
''', "#FFE1CC"))

# 6 ── 마감 임박 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("마감 임박 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">⏰ 올해 한국장, 3일 남았어요</div>
    {crow(daycard("월요일", "12/28", "배당 막차<br>한국장 재개", .15, True), daycard("수요일", "12/30", "올해 폐장<br>31일은 휴장", .3), gap=60)}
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
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 한국경제TV, 비즈니스포스트, 더페어, 아시아경제<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.4, 1.55), 3: (4.4, 1.55), 4: (4.4, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "chaching", .8), (1, .2, "boing", .6), (1, .35, "thud", .9), (1, .6, "pop", .8), (1, .8, "ring", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .5, "pop", .7), (2, .8, "pop", .7), (2, 1.1, "tick", .8), (2, 1.4, "boing", .5), (2, 1.6, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .8), (3, .5, "pop", .6), (3, .9, "tick", .8), (3, 1.3, "hmm", .6), (3, 1.5, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "tension", .6), (4, .45, "pop", .6), (4, .7, "tick", .6), (4, 1.1, "blip_down", .8), (4, 1.4, "boing", .5), (4, 1.6, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
