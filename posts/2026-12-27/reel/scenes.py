"""2026-12-27 릴스 · 일기예보(weather) v11 — 장면 1 '지붕 위 풍향계 — 빙글빙글 돌다 자동차 쪽에 멈추는 화살표 + 바람결 + 바람 바뀜 도장 + 휙!' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 일요일 고정 — 지난주 성적표(12/21~24: 코스피 ▲1.86%, 코스닥 ▼1.30%, 다우 ▲1.95%·S&P500 ▲1.78%·나스닥 ▲1.20%, 뉴욕 2주 연속 상승)
          — 반도체 업종 약세 속 자동차주 급등·기관 순매수가 코스피를 끌어올림 + 주말 칩 규제법 '서명' 예고·중국 '단호한 대응'
          + 다음 주 28일 서울 첫 반응·29일 배당락·31일 FOMC 의사록, 30일 폐장 · 1월 4일 재개장.
흐름: 1 결론(▲1.86%, '코스피 맑음, 반도체는 흐림') → 2 서울 주간 날씨 달력(코스피·코스닥, 25일 휴장) → 3 바람 방향(반도체 흐림 · 자동차 맑음, 기관 순매수·외국인 순매도)
      → 4 뉴욕 날씨 카드(3대 지수 2주 연속 맑음) → 5 다음 주 예보(칩 규제 돌풍 주의보 28일 + 배당락 썰물 + 의사록, 체크) → 6 마침(올해 사흘, 1월 4일 재개장).
비유: 돈이 몰린 쪽 = 풍향계가 가리키는 바람 방향 / 칩 규제 서명 예고 = 돌풍 주의보 / 배당락 = 썰물(배당 몫만큼 물이 빠져 낮아 보임)
      — 최근 14일 비유(소나기·우박·한파·얼음·무지개·먹구름·갈림길 표지판·선물 상자·신호등·시소·엘리베이터·심전도·용수철·쿠키·언박싱 등)와 다름.
숫자·사실은 posts/2026-12-27 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes flash{0%{opacity:0}12%{opacity:.7}100%{opacity:0}}
@keyframes vane{0%{transform:rotate(0deg)}70%{transform:rotate(-740deg)}85%{transform:rotate(-712deg)}100%{transform:rotate(-720deg)}}
@keyframes gust{0%{transform:translateX(-80px);opacity:0}25%{opacity:1}100%{transform:translateX(160px);opacity:0}}
@keyframes sway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
@keyframes ebb{0%{transform:translateY(0)}100%{transform:translateY(26px)}}
.vane{transform-origin:50% 50%;animation:vane .9s cubic-bezier(.3,.7,.3,1) .05s both}
.gust{animation:gust 1.1s ease-in-out infinite}
.sway{transform-origin:50% 100%;animation:sway 1.1s ease-in-out infinite}
.ebb{animation:ebb 1.4s ease-in-out .6s infinite alternate}
</style>"""

def gusts(n=3, w=200, color="#CFE3FF", d=0):
    return "".join(f'<div style="overflow:hidden;width:{w}px;height:46px"><div class="gust" style="animation-delay:{d + i * .25:.2f}s;font-size:44px;line-height:46px;color:{color}">〰〰〰</div></div>' for i in range(n))

def weathervane():
    """지붕 위 풍향계: 화살표가 빙글빙글 돌다 오른쪽 '자동차'를 가리키며 멈춘다. 왼쪽은 '반도체'(구름)."""
    arrow = (f'<svg viewBox="0 0 300 80" width="260" height="70" overflow="visible">'
             f'<path d="M20 40 H250" stroke="{L}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M290 40 L238 12 L238 68 Z" fill="#FF6B6B" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M6 16 L48 40 L6 64 L24 40 Z" fill="#FFD84D" stroke="{L}" stroke-width="6" stroke-linejoin="round"/></svg>')
    house = (f'<svg viewBox="0 0 300 200" width="380" height="253" overflow="visible">'
             f'<rect x="140" y="0" width="20" height="70" fill="{L}"/>'
             f'<path d="M20 120 L150 60 L280 120 Z" fill="#C2410C" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
             f'<rect x="50" y="118" width="200" height="82" fill="#FFE3C4" stroke="{L}" stroke-width="6"/>'
             f'<rect x="128" y="146" width="44" height="54" fill="#8B5E3C" stroke="{L}" stroke-width="5"/></svg>')
    side = lambda t, icon, c: (f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px">{wx_icon(icon, 120)}'
                               f'<div style="background:#fff;border:4px solid {L};border-radius:14px;padding:0 10px;font-size:38px;line-height:1.3;color:{c}">{t}</div></div>')
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'{crow(side("반도체", "cloud", BLUE), f"<div class=vane>{arrow}</div>", side("자동차", "sun", RED), gap=8)}'
            f'<div style="margin-top:-30px">{house}</div></div>')

def title(html, size=84, color=L, d=.05):
    return f'<div style="font-size:{size}px;line-height:1.15;text-align:center;color:{color}"><span class="punch" style="--d:{d}s">{html}</span></div>'

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 18px;color:{L}">{inner}</div>')

# 1 ── 결론 먼저 (풍향계): 0초에 숫자·결론·캐스터(클로즈업, 놀람)·풍향계·두 날씨 팻말이 모두 보인다
#      0~1초: 숫자 펀치(0) → 화면 번쩍(.05) → 풍향계 빙글빙글(.05~.95) + 바람결(.1~) → '바람 바뀜' 도장 쾅(.45) → '휙!'(.6) → 캐스터 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 날씨 · 12.27 SUN", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE3A3">☀ 코스피 · 지난주(12/21~24)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲1.86%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">코스피 맑음, <span style="color:#8EC5FF">반도체는 흐림</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2E3A78">
  <div class="col" style="top:0;bottom:0">
    {crow(
      f'<div style="width:300px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="hop" style="animation:hop .6s ease-out .8s 1 both">{mascot("bamtol", "surprised", "point")}</div></div>',
      f'<div style="position:relative;width:540px;display:flex;flex-direction:column;align-items:center;gap:10px">'
      f'<div style="display:flex;flex-direction:column;align-items:flex-start">{gusts(2, 300, "#CFE3FF", .1)}</div>'
      f'{weathervane()}'
      f'{sfx("휙!", 360, 300, 80, .6, 10, "#FFE066")}'
      f'{stamp("바람 바뀜", 120, 500, .45, -8).replace('style="', 'style="font-size:52px;', 1)}</div>', gap=10)}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .05s both"></div>
</div>
''', "#262B55"))

def dayc(name, kind, val, color, d, hi=False, w=166, h=300):
    bg = "#FFF3C4" if hi else "#fff"
    icon = wx_icon(kind, 100) if kind else '<div style="height:110px;display:flex;align-items:center;justify-content:center;font-size:40px;color:#8A8FA3">쉼</div>'
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'text-align:center;padding-top:14px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:40px;line-height:1.1">{name}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:8px">{icon}</div>'
            f'<div style="font-size:38px;line-height:1.2;margin-top:8px;color:{color}">{val}</div></div>')

# 2 ── 서울 주간 날씨 달력: 오르락내리락 끝에 코스피 ▲, 코스닥 ▼, 25일 휴장
S[2] = (1, page(FX + f'''
{head("서울 주간 날씨", 2, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F1EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(card(f'<div style="font-size:40px">코스피</div><div style="font-size:84px;line-height:1.1;color:{RED}"><span class="punch" style="--d:.3s">▲1.86%</span></div><div style="font-size:34px">5,246.43</div>', 380, .1, "#FFF3C4"),
          card(f'<div style="font-size:40px">코스닥</div><div style="font-size:84px;line-height:1.1;color:{BLUE}"><span class="punch" style="--d:.5s">▼1.30%</span></div><div style="font-size:34px">737.23</div>', 380, .2), gap=40)}
    {stack(crow(dayc("월", "sun", "▲", RED, .7, True), dayc("화", "rain", "▼", BLUE, .8), dayc("수", "partly", "▲", RED, .9),
               dayc("목", "partly", "▲", RED, 1.0), dayc("금", "", "휴장", "#8A8FA3", 1.1), gap=18),
           '<div style="font-size:34px;color:#55607A">코스피 하루 오르내림 · 12/21~24 · 25일 성탄절 휴장</div>', gap=18)}
    {crow(chb("owl", "happy", "point", "", 230, 1.4, "a-sl", "squish"),
          rbub("오르락내리락했지만<br>한 주 성적은 <b>맑음</b>!", 1.6, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 3 ── 바람 방향: 반도체 흐림 · 자동차 맑음, 기관이 받치고 외국인은 팔았다
def side_card(name, kind, word, color, d, bg="#fff"):
    return (f'<div class="a-pop" style="--d:{d}s;width:380px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:28px;'
            f'text-align:center;padding:16px 10px 20px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:46px;line-height:1.1">{name}</div><div style="display:flex;justify-content:center;margin-top:6px">{wx_icon(kind, 140)}</div>'
            f'<div style="font-size:60px;line-height:1.1;margin-top:6px;color:{color}"><span class="punch" style="--d:{d + .2:.2f}s">{word}</span></div></div>')
S[3] = (1, page(FX + f'''
{head("바람은 어디로?", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E8F0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"바람이 <span style='color:{RED}'>자동차</span> 쪽으로", 84)}
    {crow(side_card("반도체 업종", "rain", "한 주 약세", BLUE, .3), side_card("자동차주", "sun", "급등", RED, .6, "#FFF3C4"), gap=40)}
    {stack(crow(card(f'<div style="font-size:38px">기관</div><div style="font-size:58px;line-height:1.15;color:{RED}">순매수</div>', 300, 1.0),
                card(f'<div style="font-size:38px">외국인</div><div style="font-size:58px;line-height:1.15;color:{BLUE}">순매도</div>', 300, 1.2), gap=40),
           '<div class="a-fade" style="--d:1.3s;font-size:32px;color:#55607A">유가증권시장 · 한 주 합계</div>', gap=14)}
    {crow(chb("star", "surprised", "point", "", 220, 1.4, "a-sl", "squish"),
          rbub("자동차가 끌고<br><b>기관이 받쳤구나!</b>", 1.6, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#30366E"))

def bigc(name, kind, val, d, w=270):
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:28px;'
            f'text-align:center;padding:16px 8px 18px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:44px;line-height:1.1">{name}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:6px">{wx_icon(kind, 130)}</div>'
            f'<div style="font-size:54px;line-height:1.1;margin-top:6px;color:{RED}"><span class="punch" style="--d:{d + .2:.2f}s">{val}</span></div></div>')

# 4 ── 뉴욕 날씨 카드: 3대 지수 2주 연속 맑음
S[4] = (1, page(FX + f'''
{head("뉴욕 날씨 카드", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3ECFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"뉴욕은 <span style='color:{RED}'>2주 연속</span><br>맑음", 88)}
    {stack(crow(bigc("다우", "sun", "▲1.95%", .3), bigc("S&amp;P", "sun", "▲1.78%", .5), bigc("나스닥", "partly", "▲1.20%", .7), gap=24),
           '<div style="font-size:34px;color:#55607A">한 주 등락 · 18일 종가 대비(현지) · 24일 조기 폐장</div>', gap=18)}
    {crow(chb("moon", "happy", "wave", "", 230, 1.1, "a-sl", "squish"),
          rbub("다우는 <b>50,539.15</b>,<br>5만 선 위에서<br>한 주를 마쳤어요", 1.3, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 다음 주 예보: 28일 칩 규제 돌풍 주의보 + 29일 배당락 썰물 + 31일 의사록
def fc(day, icon_html, name, sub, d, bg="#fff"):
    return (f'<div class="a-pop" style="--d:{d}s;width:280px;height:380px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;padding:10px 8px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center">'
            f'<div style="font-size:36px;line-height:1.1;color:#C2410C">{day}</div>{icon_html}'
            f'<div style="font-size:40px;line-height:1.15">{name}</div><div style="font-size:30px;line-height:1.25;color:#55607A">{sub}</div></div>')
wave_icon = (f'<div style="height:110px;display:flex;align-items:center"><svg class="ebb" viewBox="0 0 120 60" width="130" height="66" overflow="visible">'
             f'<path d="M4 20 Q19 6 34 20 T64 20 T94 20 T124 20 V60 H4 Z" fill="#74C0FC" stroke="{L}" stroke-width="5" stroke-linejoin="round"/></svg></div>')
S[5] = (1, page(FX + f'''
{head("다음 주 예보", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1070px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack(title("28일, <span style='color:#E8590C'>돌풍 주의보</span>", 80),
           '<div class="a-pop" style="--d:.25s;font-size:36px;line-height:1.35;text-align:center">트럼프 칩 규제법 "서명" 예고 · 중국 "단호한 대응"<br>서울 반도체가 처음 반영하는 날</div>', gap=12)}
    {crow(fc("28일(월)", wx_icon("storm", 100), "반도체<br>첫 반응", "돌풍 주의", .5),
          fc("29일(화)", wave_icon, "배당락", "배당 몫만큼<br>물 빠짐(썰물)", .8),
          fc("31일 새벽", wx_icon("partly", 100), "FOMC<br>의사록", "추가 긴축<br>목소리는?", 1.1), gap=30)}
    {crow(chb("owl", "worried", "point", "", 200, 1.5, "a-sl", "squish"),
          rbub("중국이 맞대응하면<br><b>부담이 커질 수 있어요</b>", 1.7, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.0s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 마켓잉크, 이투데이, 이데일리, SBS, 한국경제</div>
''', "#FFE1CC"))

# 6 ── 마침: 올해 증시 사흘 남았다, 1월 4일 재개장
def dpill(day, label, d, hi=False):
    bg, fg = (L, "#FFF6EA") if hi else ("#fff", L)
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;box-sizing:border-box;background:{bg};color:{fg};border:5px solid {L};border-radius:26px;'
            f'text-align:center;padding:14px 6px;box-shadow:0 6px 0 rgba(0,0,0,.15)"><div style="font-size:64px;line-height:1.05">{day}</div>'
            f'<div style="font-size:32px;line-height:1.25">{label}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 날씨 · 마침", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("올해 증시, <span style='color:#E8590C'>사흘</span> 남았다", 80, L, .1)}
    {crow(dpill("12/28", "배당 막차", .3), dpill("12/30", "올해 폐장", .45, True), dpill("1/4", "새해 첫 거래", .6), gap=40)}
    {rbub("내일 아침 8시엔<br><b>주말 시장 반응</b>을 전할게요!", .9, "t-down", "font-size:44px")}
    {crow(chb("star", "happy", "wave", "", 230, .5, "a-sl", "hop"), '<div style="width:300px"></div>', chb("bamtol", "happy", "wave", "", 230, .6, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.1s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.2s">출처: CBC뉴스, 블루밍비트, 이투데이, 마켓잉크, 더빅데이터<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.6), 3: (4.2, 1.6), 4: (3.8, 1.6), 5: (4.6, 1.6), 6: (3.4, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "forecast", .8), (1, .05, "whoosh", .6), (1, .1, "whoosh", .4), (1, .45, "thud", 1), (1, .6, "boing", .5), (1, .8, "boing", .6), (1, 1.4, "ding", .5),
 (2, .1, "pop", .5), (2, .3, "ding", .5), (2, .5, "blip_down", .5), (2, .7, "pop", .4), (2, .8, "pop", .4), (2, .9, "pop", .4), (2, 1.0, "pop", .4), (2, 1.1, "pop", .4), (2, 1.4, "boing", .5), (2, 1.6, "pop", .8),
 (3, .05, "whoosh", .7), (3, .3, "rain", .3), (3, .5, "blip_down", .4), (3, .6, "sparkle", .5), (3, .8, "ding", .5), (3, 1.0, "pop", .5), (3, 1.2, "pop", .5), (3, 1.4, "boing", .5), (3, 1.6, "pop", .8),
 (4, .05, "thud", .7), (4, .3, "pop", .5), (4, .5, "pop", .5), (4, .7, "pop", .5), (4, 1.1, "boing", .5), (4, 1.3, "pop", .8),
 (5, .05, "forecast", .7), (5, .1, "thunder", .4), (5, .25, "pop", .5), (5, .5, "CHECK1", 1), (5, .8, "CHECK2", 1), (5, 1.1, "CHECK3", 1), (5, 1.5, "hmm", .4), (5, 1.7, "pop", .8),
 (6, .0, "sunrise", .8), (6, .1, "sparkle", .5), (6, .3, "pop", .5), (6, .45, "pop", .5), (6, .6, "pop", .5), (6, .9, "pop", .8), (6, 1.1, "jingle", .9),
]
