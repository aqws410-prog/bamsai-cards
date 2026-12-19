"""2026-12-20 릴스 · 일기예보(weather) v10 — 장면 1 '무지개 개선문 — 그려지며 걸리는 일곱 빛 무지개 아래 다섯 지수 깃발(모두 ▲) + 흔들리는 해 + 한파 끝 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 일요일 고정 — 지난주 성적표(다섯 지수 모두 주간 상승: 나스닥 ▲5.51%, 코스닥 ▲5.52%, S&P ▲3.33%, 코스피 ▲1.70%, 다우 ▲1.19%)
          + 주말 한미 정상회담(약 2시간, 새 합의 없음)·앤트로픽 21일 나스닥100 편입 + 다음 주 23일(현지) PCE 물가(예상 3.7%)·25일 성탄절 휴장.
흐름: 1 결론(▲5.51%, '다섯 지수 모두 올랐다') → 2 뉴욕 날씨 카드(3대 지수 맑음) → 3 서울 주간 날씨 달력(코스피·코스닥, 외국인 찬바람은 아직)
      → 4 주말 날씨(정상회담 구름 조금 · 앤트로픽 입성) → 5 다음 주 예보(23일 물가 갈림길 + 체크 3) → 6 마침(25일 휴장 선물 상자).
비유: 지난주 한파 뒤 이번 주 무지개 / 외국인 매도 = 아직 남은 찬바람 / PCE = 날씨 갈림길 표지판 — 최근 14일 비유(소나기·우박·한파·먹구름·신호등·편의점·번지점프·공사장·반반 피자·체온계·손전등·높이뛰기·엑스레이 등)와 다름.
숫자·사실은 posts/2026-12-20 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes flash{0%{opacity:0}12%{opacity:.7}100%{opacity:0}}
@keyframes arc{from{stroke-dashoffset:var(--len)}to{stroke-dashoffset:0}}
@keyframes sway{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes glint{0%,100%{opacity:0}40%{opacity:.9}}
@keyframes wind{0%{transform:translateX(-60px);opacity:0}30%{opacity:1}100%{transform:translateX(140px);opacity:0}}
.sway{transform-origin:50% 100%;animation:sway 1.2s ease-in-out infinite}
.spin{animation:spin 6s linear infinite}
.glint{animation:glint .9s ease-in-out infinite}
.wind{animation:wind 1.4s ease-in-out infinite}
</style>"""

def flag(name, val, d):
    return (f'<div style="display:flex;flex-direction:column;align-items:center"><div class="sway" style="animation-delay:{d:.2f}s;display:flex;flex-direction:column;align-items:center">'
            f'<div style="background:#fff;border:4px solid {L};border-radius:14px;padding:2px 10px;font-size:30px;line-height:1.2;text-align:center">{name}<br><span style="color:{RED}">{val}</span></div>'
            f'<div style="width:6px;height:40px;background:{L}"></div></div></div>')

def rainbow():
    """무지개 개선문: 일곱 빛 아치가 차례로 그려지고, 그 아래 다섯 지수 깃발(모두 ▲)."""
    import math
    cols = ["#FF6B6B", "#FFA94D", "#FFE066", "#8CE99A", "#74C0FC", "#748FFC", "#B197FC"]
    arcs = ""
    for i, c in enumerate(cols):
        r = 240 - i * 22
        ln = int(math.pi * r) + 10
        arcs += (f'<path d="M{250 - r} 280 A{r} {r} 0 0 1 {250 + r} 280" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" '
                 f'style="--len:{ln};stroke-dasharray:{ln};stroke-dashoffset:{ln};animation:arc .5s ease-out {.05 + i * .06:.2f}s both"/>')
    outline = f'<path d="M-1 280 A251 251 0 0 1 501 280" fill="none" stroke="{L}" stroke-width="5" style="--len:800;stroke-dasharray:800;stroke-dashoffset:800;animation:arc .5s ease-out .05s both"/>'
    return (f'<div style="position:relative;width:500px;height:560px">'
            f'<svg class="abs" style="left:0;top:20px" width="500" height="300" overflow="visible">{outline}{arcs}</svg>'
            f'<div class="abs spin" style="left:380px;top:-30px">{wx_icon("sun", 120)}</div>'
            f'<div class="abs" style="left:0;top:230px;width:500px;display:flex;flex-direction:column;align-items:center;gap:8px">'
            f'{crow(flag("다우", "▲1.19%", .3), flag("S&amp;P", "▲3.33%", .38), flag("나스닥", "▲5.51%", .46), gap=10)}'
            f'{crow(flag("코스피", "▲1.70%", .54), flag("코스닥", "▲5.52%", .62), gap=24)}</div>'
            f'<div class="abs glint" style="left:70px;top:60px;width:70px;height:18px;border-radius:9px;background:#fff;transform:rotate(-30deg)"></div>'
            f'</div>')

def dayc(name, kind, val, color, d, hi=False, w=166, h=300):
    bg = "#FFF3C4" if hi else "#fff"
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'text-align:center;padding-top:14px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:40px;line-height:1.1">{name}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:8px">{wx_icon(kind, 100)}</div>'
            f'<div style="font-size:38px;line-height:1.2;margin-top:8px;color:{color}">{val}</div></div>')

def bigc(name, kind, val, d, w=270):
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:28px;'
            f'text-align:center;padding:16px 8px 18px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:44px;line-height:1.1">{name}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:6px">{wx_icon(kind, 130)}</div>'
            f'<div style="font-size:54px;line-height:1.1;margin-top:6px;color:{RED}"><span class="punch" style="--d:{d + .2:.2f}s">{val}</span></div></div>')

def title(html, size=84, color=L, d=.05):
    return f'<div style="font-size:{size}px;line-height:1.15;text-align:center;color:{color}"><span class="punch" style="--d:{d}s">{html}</span></div>'

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 18px;color:{L}">{inner}</div>')

# 1 ── 결론 먼저 (무지개 개선문): 0초에 숫자·결론·캐스터(클로즈업, 놀람)·다섯 깃발·해가 모두 보인다
#      0~1초: 숫자 펀치(0) → 화면 번쩍(.05) → 무지개 일곱 줄 그려짐(.05~.6) + 깃발 톡톡(.3~.62) → '한파 끝' 도장 쾅(.4) → '활짝!'(.65) → 캐스터 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 날씨 · 12.20 SUN", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE3A3">☀ 나스닥 · 지난주(12/14~18)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲5.51%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">다섯 지수 <span style="color:#FFD84D">모두 올랐다</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2E3A78">
  <div class="col" style="top:0;bottom:0">
    {crow(
      f'<div style="width:380px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="hop" style="animation:hop .6s ease-out .8s 1 both">{mascot("bamtol", "surprised", "point")}</div></div>',
      f'<div style="position:relative;width:500px;height:560px">{rainbow()}'
      f'{sfx("활짝!", 20, 40, 70, .65, -10, "#FFE066")}'
      f'{stamp("한파 끝", 170, 470, .4, -8).replace('style="', 'style="font-size:54px;', 1)}</div>', gap=30)}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .05s both"></div>
</div>
''', "#262B55"))

# 2 ── 뉴욕 날씨 카드: 3대 지수 모두 맑음
S[2] = (1, page(FX + f'''
{head("뉴욕 날씨 카드", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EAF1FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"뉴욕은 한 주 내내<br><span style='color:{RED}'>맑음</span>", 88)}
    {stack(crow(bigc("나스닥", "sun", "▲5.51%", .3), bigc("S&amp;P", "sun", "▲3.33%", .5), bigc("다우", "partly", "▲1.19%", .7), gap=24),
           '<div style="font-size:34px;color:#55607A">한 주 등락 · 12월 11일 종가 대비(현지)</div>', gap=18)}
    {crow(chb("owl", "happy", "point", "", 240, 1.1, "a-sl", "squish"),
          rbub("3대 지수 모두<br><b>사흘 연속 상승</b>으로<br>한 주를 마쳤어요", 1.3, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 서울 주간 날씨 달력: 오르락내리락 끝에 코스피·코스닥 모두 ▲, 외국인 찬바람은 아직
S[3] = (1, page(FX + f'''
{head("서울 주간 날씨", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F1EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(card(f'<div style="font-size:40px">코스피</div><div style="font-size:84px;line-height:1.1;color:{RED}"><span class="punch" style="--d:.3s">▲1.70%</span></div>', 380, .1),
          card(f'<div style="font-size:40px">코스닥</div><div style="font-size:84px;line-height:1.1;color:{RED}"><span class="punch" style="--d:.5s">▲5.52%</span></div>', 380, .2, "#FFF3C4"), gap=40)}
    {stack(crow(dayc("월", "sun", "▲", RED, .7), dayc("화", "rain", "▼", BLUE, .8), dayc("수", "partly", "▲", RED, .9),
               dayc("목", "sun", "▲", RED, 1.0, True), dayc("금", "cloud", "▼", BLUE, 1.1), gap=18),
           '<div style="font-size:34px;color:#55607A">코스피 하루 오르내림 · 12/14~18</div>', gap=18)}
    {crow(chb("star", "worried", "point", "", 230, 1.4, "a-sl", "squish"),
          stack('<div style="overflow:hidden;width:200px;height:56px"><div class="wind" style="font-size:46px;line-height:56px;color:#748FFC">〰〰</div></div>',
                rbub("외국인은 <b>11거래일 연속</b><br>순매도 · 찬바람은 아직", 1.6, "t-left", "font-size:44px"), gap=6), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 주말 날씨: 정상회담 구름 조금 + 앤트로픽 입성
S[4] = (1, page(FX + f'''
{head("주말 사이 날씨", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#33306A;--d:0s;color:#fff">
  <div class="col" style="top:0;bottom:0">
    {title("주말엔 <span style='color:#FFE36E'>구름 조금</span>", 84, "#fff")}
    {crow(f'<div class="a-pop" style="--d:.2s">{wx_icon("partly", 200)}</div>',
          card(f'<div style="font-size:34px;color:#6B5A50">한미 정상회담 · 18일(현지)</div><div style="font-size:74px;line-height:1.15"><span class="punch" style="--d:.5s">약 2시간</span></div><div style="font-size:36px;line-height:1.3">조선 협력 재확인,<br><b style="color:{BLUE}">새 합의는 없었다</b></div>', 540, .3), gap=36)}
    {crow(chb("moon", "worried", "hold", "", 220, 1.0, "a-sl", "squish"),
          rbub("트럼프 대통령은<br><b>무역적자·주한미군 비용</b><br>문제를 꺼냈어요", 1.2, "t-left", f"font-size:42px;color:{L}"), gap=30)}
    {card(f'<div style="font-size:40px;line-height:1.3">☀ 앤트로픽, 21일 <b style="color:{RED}">나스닥100 입성</b></div>', 760, 1.7, "#FFF3C4")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 다음 주 예보: 23일 물가 갈림길 + 체크 3
def way(icon, cond, res, d, color):
    return (f'<div class="a-pop" style="--d:{d}s;width:400px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'text-align:center;padding:14px 10px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="display:flex;justify-content:center">{wx_icon(icon, 110)}</div>'
            f'<div style="font-size:38px;line-height:1.2">{cond}</div><div style="font-size:34px;line-height:1.25;color:{color}">{res}</div></div>')
def chip(t, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:240px;box-sizing:border-box;background:#FFB27F;border:5px solid {L};border-radius:22px;'
            f'text-align:center;padding:10px 6px;font-size:36px;line-height:1.15">{t}</div>')
S[5] = (1, page(FX + f'''
{head("다음 주 예보", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1070px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack(title("23일, <span style='color:#E8590C'>물가 갈림길</span>", 80),
           '<div class="a-pop" style="--d:.25s;font-size:36px">미국 11월 PCE 물가 · 시장 예상 <b>3.7%</b></div>', gap=12)}
    {crow(way("sun", "예상보다 낮으면", "금리 인상 우려↓<br>반등 가능성", .5, RED), way("rain", "예상보다 높으면", "추가 긴축 우려<br>부담", .8, BLUE), gap=40)}
    {stack('<div class="a-pop" style="--d:1.2s;font-size:36px">증권가 예상 코스피 <span style="color:#E8590C">4,800~5,800</span></div>',
           crow(chip("PCE 물가", 1.4), chip("외국인 매도", 1.6), chip("짧은 연말 장", 1.8), gap=40), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.0s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 이투데이, 마켓잉크, 공감신문, 뉴스핌</div>
''', "#FFE1CC"))

# 6 ── 마침: 25일 성탄절 휴장 선물 상자
def gift(d):
    return (f'<div class="a-pop" style="--d:{d}s"><svg viewBox="0 0 160 160" width="170" overflow="visible">'
            f'<rect x="14" y="60" width="132" height="92" rx="10" fill="#FF8A8F" stroke="{L}" stroke-width="6"/>'
            f'<rect x="6" y="40" width="148" height="30" rx="8" fill="#FF6B6B" stroke="{L}" stroke-width="6"/>'
            f'<rect x="68" y="40" width="24" height="112" fill="#FFE066" stroke="{L}" stroke-width="5"/>'
            f'<path d="M80 40 Q50 4 40 30 Q44 44 80 40 Q110 4 120 30 Q116 44 80 40Z" fill="#FFE066" stroke="{L}" stroke-width="5" stroke-linejoin="round"/></svg></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 날씨 · 마침", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(gift(.15), stack('<div class="a-pop" style="--d:.2s;font-size:44px">25일(금) 성탄절</div>',
                            '<div class="a-pop" style="--d:.3s;font-size:84px;line-height:1.1">한·미 휴장</div>',
                            '<div class="a-rise" style="--d:.45s;font-size:36px">미국은 24일 조기 폐장</div>', gap=10), gap=36)}
    {rbub("내일 아침 8시엔<br><b>주말 시장 반응</b>을 전할게요!", .7, "t-down", "font-size:44px")}
    {crow(chb("star", "happy", "wave", "", 240, .4, "a-sl", "hop"), '<div style="width:300px"></div>', chb("bamtol", "happy", "wave", "", 240, .5, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 이데일리, 뉴스핌, CBC뉴스, 한국경제, 이투데이, 마켓잉크<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.6), 3: (4.2, 1.6), 4: (4.4, 1.6), 5: (4.4, 1.6), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "forecast", .8), (1, .05, "shutter", .5), (1, .1, "sparkle", .6), (1, .3, "pop", .4), (1, .4, "thud", 1), (1, .65, "boing", .5), (1, .8, "boing", .6), (1, 1.4, "yay", .5),
 (2, .05, "thud", .7), (2, .3, "pop", .5), (2, .5, "pop", .5), (2, .7, "pop", .5), (2, 1.1, "boing", .5), (2, 1.3, "pop", .8),
 (3, .1, "pop", .5), (3, .3, "ding", .5), (3, .5, "ding", .5), (3, .7, "pop", .4), (3, .8, "pop", .4), (3, .9, "pop", .4), (3, 1.0, "pop", .4), (3, 1.1, "pop", .4), (3, 1.4, "hmm", .5), (3, 1.6, "whoosh", .7),
 (4, .05, "thud", .7), (4, .2, "whoosh", .6), (4, .3, "pop", .5), (4, .5, "thud", .6), (4, 1.0, "hmm", .5), (4, 1.2, "pop", .8), (4, 1.7, "sparkle", .6),
 (5, .05, "forecast", .7), (5, .25, "pop", .5), (5, .5, "sparkle", .5), (5, .8, "rain", .4), (5, 1.2, "ding", .5), (5, 1.4, "CHECK1", 1), (5, 1.6, "CHECK2", 1), (5, 1.8, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .15, "pop", .6), (6, .3, "jingle", .5), (6, .4, "boing", .6), (6, .7, "pop", .8), (6, .9, "jingle", .9),
]
