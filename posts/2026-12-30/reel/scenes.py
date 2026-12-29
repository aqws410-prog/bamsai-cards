"""랭킹 카운트다운(ranking) v3 — 2026-12-30 (검수 전). 장면 1 "열기구 순위 발표 — 2만5천 선 점선 아래로 쑥 내려앉는 나스닥 열기구 + 바구니에 매달려 흔들리는 순위 모래주머니 3·2·1(?) + 깜박이는 25,000 점선 + TOP 3 공개 도장 + 놀란 MC 밤톨이 클로즈업" 새 구도.
숫자·사실은 2026-12-30 카드·sources.md 기준.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes sink{0%{transform:translateY(-120px)}55%{transform:translateY(18px)}75%{transform:translateY(-8px)}100%{transform:none}}
@keyframes swing{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes flame{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.6)}}
@keyframes dropIn{0%{opacity:0;transform:translateY(-90px)}60%{opacity:1;transform:translateY(12px)}100%{opacity:1;transform:none}}
@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}
.sink{animation:sink .6s cubic-bezier(.3,1.2,.5,1) both}
.swing{transform-box:fill-box;transform-origin:50% 0;animation:swing .8s ease-in-out infinite}
.swing2{transform-box:fill-box;transform-origin:50% 0;animation:swing .8s ease-in-out .25s infinite}
.blink{animation:blink .6s steps(1) infinite}
.flame{transform-box:fill-box;transform-origin:50% 100%;animation:flame .25s ease-in-out infinite}
.dropin{animation:dropIn .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
.sway{transform-origin:50% 0;animation:sway 1.6s ease-in-out infinite}
</style>"""

# MC 헤드셋 (밤톨이 좌표계)
HS = (f'<path d="M86 120 q66 -96 132 0" fill="none" stroke="{L}" stroke-width="9"/>'
      f'<rect x="72" y="110" width="26" height="40" rx="10" fill="#FF6B6B" stroke="{L}" stroke-width="4"/>'
      f'<rect x="206" y="110" width="26" height="40" rx="10" fill="#FF6B6B" stroke="{L}" stroke-width="4"/>')

def bag(x, y, n, cls):
    """순위 모래주머니 (줄 + 주머니 + 순위 번호)."""
    return (f'<g class="{cls}"><path d="M{x} {y-70} V{y}" stroke="{L}" stroke-width="4"/>'
            f'<path d="M{x-34} {y} q-6 52 8 62 h52 q14 -10 8 -62 q-34 -14 -68 0z" fill="#C9A27A" stroke="{L}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-20} {y+2} q20 -10 40 0" fill="none" stroke="{L}" stroke-width="4"/>'
            f'<text x="{x}" y="{y+50}" text-anchor="middle" font-size="38" font-family="Jua" fill="{L}">{n}</text></g>')

def balloon(w=470):
    """나스닥 열기구 + 2만5천 선 점선 + 순위 모래주머니 3개."""
    return (f'<svg viewBox="0 0 470 560" width="{w}" height="{w*560/470:.0f}" overflow="visible">'
            f'<g class="blink"><path d="M0 70 H470" stroke="#E8590C" stroke-width="6" stroke-dasharray="22 14"/>'
            f'<rect x="300" y="30" width="160" height="40" rx="10" fill="#FFE8A8" stroke="{L}" stroke-width="4"/>'
            f'<text x="380" y="60" text-anchor="middle" font-size="30" font-family="Jua" fill="{L}">25,000</text></g>'
            f'<g class="sink">'
            f'<path d="M235 110 c-120 0 -150 110 -110 190 l60 70 h100 l60 -70 c40 -80 10 -190 -110 -190z" fill="#FF8A5B" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M235 112 c-46 30 -52 150 -30 258 M235 112 c46 30 52 150 30 258" fill="none" stroke="{L}" stroke-width="5"/>'
            f'<path d="M150 200 h170" stroke="#FFE8A8" stroke-width="16" stroke-linecap="round"/>'
            f'<text x="235" y="212" text-anchor="middle" font-size="30" font-family="Jua" fill="{L}">나스닥</text>'
            f'<path class="flame" d="M235 372 q-14 22 0 38 q14 -16 0 -38z" fill="#FFD84D" stroke="{L}" stroke-width="3"/>'
            f'<path d="M190 370 l12 50 M280 370 l-12 50" stroke="{L}" stroke-width="5"/>'
            f'<rect x="190" y="418" width="90" height="52" rx="8" fill="#B07A52" stroke="{L}" stroke-width="6"/>'
            + bag(150, 480, "3", "swing") + bag(235, 500, "2", "swing2") + bag(320, 480, "1", "swing") +
            f'<path d="M150 410 L198 430 M235 430 V470 M320 410 L272 430" stroke="{L}" stroke-width="4"/>'
            f'</g></svg>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#BFE3FF;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def rank(n, d):
    """순위 메달 배지."""
    c = {"3": "#E7A36B", "2": "#D7DDE8", "1": "#FFD84D"}[n]
    return (f'<div class="dropin" style="--d:{d}s;flex:none;width:150px;height:150px;border-radius:50%;background:{c};border:7px solid {L};box-sizing:border-box;'
            f'display:flex;align-items:baseline;justify-content:center;padding-top:22px;box-shadow:0 8px 0 rgba(0,0,0,.18)">'
            f'<span style="font-size:76px;line-height:1">{n}</span><span style="font-size:40px;line-height:1">위</span></div>')

def tag(text, d, bg, size=44):
    return (f'<div class="dropin" style="--d:{d}s;background:{bg};border:5px solid {L};border-radius:20px;'
            f'padding:8px 22px;font-size:{size}px;box-shadow:0 6px 0 rgba(0,0,0,.18)">{text}</div>')

def nb(k, v, d, c, w=260):
    return numbox(k, f"<span style='white-space:nowrap'>{v}</span>", (0, w), 0, d, c).replace('style="left:0px;', 'style="position:relative;flex:none;left:0px;', 1)

# 1 ── 결론 먼저 (열기구 순위 발표)
S[1] = (1, page(FX + f'''
{head("밤사이 순위 발표 · 12.30 WED", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE36E">🎈 나스닥 · 29일(현지)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:210px;color:#7FB2FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼0.61%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill"><span style="color:#FFE36E">2만5천 선</span> 아래로!</div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#EAF6FF">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:repeating-linear-gradient(90deg,#7FB2FF 0 60px,#EAF6FF 60px 120px);border-bottom:5px solid {L}"></div>
  <div class="col" style="top:86px;bottom:0">
    <div style="font-size:38px;color:#3D5A80">🎈 열기구를 끌어내린 모래주머니 TOP 3</div>
    {crow(
      f'<div style="width:470px;height:540px;position:relative">'
      f'<div class="abs" style="left:0;top:0">{balloon(450)}</div>'
      f'</div>',
      f'<div style="width:320px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both;position:relative"><div class="shiver">{mascot("bamtol", "surprised", "up", HS)}</div>'
      f'{stamp("TOP 3 공개", -10, -190, .35, -9).replace('style="', 'style="font-size:54px;white-space:nowrap;', 1)}'
      f'{sfx("쑥!", -60, 40, 80, .7, 10, "#FFD3A8")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 3위 구글 AI 코드 탈취
S[2] = (1, page(FX + f'''
{head("3위 · 구글 해킹", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("🎈 모래주머니 3위", '<span class="blink" style="color:#E8484A">● 성탄절 연휴</span>')}
  <div class="col" style="top:88px;bottom:0">
    {crow(rank("3", .05), '<div style="font-size:76px;line-height:1.15;text-align:left"><span class="punch" style="--d:.2s">구글 AI 코드<br><span style="color:#E8590C">해킹으로 유출</span></span></div>', gap=40)}
    {nar("해커가 테스트 환경에 들어가 <b>제미나이 모델 2종</b> 코드를 빼 갔대요", 0, 0, .55, "font-size:38px")}
    <div class="stack" style="gap:6px">
      <div class="a-fade" style="--d:.9s;font-size:44px;color:#6B5A50">알파벳(구글 모회사)</div>
      <div style="font-size:130px;line-height:1"><span class="punch" style="--d:1.0s;color:{BLUE}">▼1.59%</span></div>
    </div>
    {crow(chb("owl", "worried", "hold", p_tablet(), 240, 1.4, "a-sl", "shiver"), rbub("고객 정보 유출 증거는<br><b>없다</b>고 했어요", 1.6, "t-left", "font-size:48px"), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 2위 국채금리 5.07%
S[3] = (1, page(FX + f'''
{head("2위 · 국채금리", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("🎈 모래주머니 2위", '<span class="blink" style="color:#E8484A">● 29일(현지)</span>')}
  <div class="col" style="top:88px;bottom:0">
    {crow(rank("2", .05), '<div style="font-size:72px;line-height:1.15;text-align:left"><span class="punch" style="--d:.2s">美 10년물<br>국채금리</span></div>', gap=40)}
    <div class="stack" style="gap:6px">
      <div style="font-size:170px;line-height:1"><span class="punch" style="--d:.5s;color:{RED}">5.07%</span></div>
      <div class="a-fade" style="--d:.7s;font-size:44px;color:#6B5A50">5%를 넘어 <b style="color:{RED}">▲상승</b></div>
    </div>
    {nar("추가 금리 인상 기대에 금리(나라 빚 이자)가 올랐어요", 0, 0, 1.0, "font-size:38px")}
    {crow(chb("star", "surprised", "up", "", 230, 1.4, "a-sl", "hop"), rbub("금리가 오르면<br><b>기술주가 무거워져요!</b>", 1.6, "t-left", "font-size:48px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 1위 칩 규제법 앞둔 반도체
S[4] = (1, page(FX + f'''
{head("1위 · 반도체", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF4D6;--d:0s">
  {bar("🎈 모래주머니 1위 · 한국에 제일 무거움", "")}
  <div class="col" style="top:88px;bottom:0">
    {crow(rank("1", .05), '<div style="font-size:72px;line-height:1.15;text-align:left"><span class="punch" style="--d:.2s">칩 규제법<br><span style="color:#E8590C">발효 앞둔 반도체</span></span></div>', gap=40)}
    {crow(tag("📅 1월 1일 발효 · 中 첨단 칩 수출 금지", .55, "#FFE8A8", 42))}
    {crow(nb("마이크론", "▼4.54%", .9, BLUE), nb("브로드컴", "▼1.52%", 1.05, BLUE), nb("엔비디아", "▼1.23%", 1.2, BLUE), gap=40)}
    {crow(rbub("한국 반도체에도<br><b>가장 무거운 추</b>예요", 1.7, "t-right", "font-size:48px"), chb("bamtol", "worried", "point", HS, 230, 1.5, "a-sr", "squish"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 체크 3
checks = [("올해 마지막 거래일", "31일 휴장 · 새해 첫 거래는 1월 4일 오전 10시"),
          ("반도체, 美 약세 이어받을까", "약세가 이어지면 지수 부담 가능성"),
          ("외국인 매도, 멈출까", "29일 4,000억원 넘게 순매도 · 멈추면 수급 부담 줄 가능성")]
rows = "".join(
    f'<div class="a-sl" style="width:840px;height:132px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:50px;line-height:64px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
{head("한국 · 30일(수) 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 한국은 세 가지만")}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:14px">
      <div style="font-size:42px;line-height:1.1;color:#6B5A50">29일 코스피 5,238.44 · 배당락에도 반등</div>
      <div style="font-size:92px;line-height:.95"><span class="punch" style="--d:.1s;color:{RED}">▲1.93%</span></div>
    </div>
    <div class="stack" style="gap:18px">{rows}</div>
    {crow(chb("bamtol", "happy", "point", HS, 180, 2.0, "a-sl", "squish"), rbub("오늘은 <b>이 셋</b>만 보면 돼요!", 2.2, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 디지털타임스, 뉴스1, 뉴데일리, 싱글리스트, 뉴스핌</div>
''', "#FFE1CC"))

# 6 ── 다음 순위 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 발표 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">다음 발표 일정</div>
    {crow(daycard("31일 새벽", "12/31", "美 FOMC<br>의사록", .15, True), daycard("월요일 · 한국", "1/4", "새해 첫 거래<br>오전 10시", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("FOMC 의사록 결과는 내일 아침 8시,<br><b>또 정리해 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HS, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 뉴스핌, 아시아경제, 이데일리, 서울신문, 블록미디어, AP, 디지털타임스<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.55), 3: (4.2, 1.55), 4: (4.2, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "drumroll", .6), (1, .0, "whoosh", .6), (1, .35, "thud", .9), (1, .6, "boing", .6), (1, .7, "thud", .8), (1, .9, "ding", .6),
 (2, .05, "reveal", .7), (2, .2, "thud", .7), (2, .55, "tick", .8), (2, 1.0, "blip_down", .8), (2, 1.4, "boing", .5), (2, 1.6, "pop", .8),
 (3, .05, "reveal", .7), (3, .2, "thud", .7), (3, .5, "thud", .8), (3, 1.0, "tick", .8), (3, 1.4, "question", .6), (3, 1.6, "pop", .8),
 (4, .05, "drumroll", .6), (4, .2, "reveal", .8), (4, .55, "pop", .6), (4, .9, "blip_down", .7), (4, 1.05, "blip_down", .7), (4, 1.2, "blip_down", .7), (4, 1.5, "boing", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
