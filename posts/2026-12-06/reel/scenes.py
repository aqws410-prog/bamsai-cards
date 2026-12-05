"""2026-12-06 릴스 · 일기예보(weather) v8 — 장면 1 'TV 날씨 지도 — 서울 핀 위 큰 해 + 왼쪽에서 오른쪽으로 지나가는 소나기 구름(금 ▼5.01%) + 한 주 맑음 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 일요일 고정 — 지난주 성적표(코스피 주간 ▲6.63%, 금요일 ▼5.01%에도 다섯 지수 중 1등, 미 3대 지수 한 주 제자리)
          + 서울 장 마감 뒤 소식(비트코인 4만 달러대 급락·트럼프 최대 300% 관세 경고) + 다음 주 목요일(12/10) FOMC·만기·미국 물가.
흐름: 1 결론(▲6.63%, '소나기 맞고도 한 주 맑음') → 2 코스피 주간 날씨 달력(4일 맑음, 금요일 소나기) → 3 다섯 지수 날씨 카드(서울 쨍쨍, 뉴욕 제자리 흐림)
      → 4 서울 장 마감 뒤 날씨(가상자산 동네엔 우박 · 관세 바람) → 5 다음 주 예보(목요일 특보 셋 + 체크 3) → 6 마침.
비유: 금요일 급락 = 지나가는 소나기(한 주 날씨는 맑음) / 비트코인 급락 = 가상자산 동네에 쏟아진 우박 — 최근 14일 비유(태풍·변덕 풍향계·우산·자물쇠·울타리 구멍·단짠 디저트·구급상자·모임통장·단골손님 등)와 다름.
숫자·사실은 posts/2026-12-06 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes pass{0%{transform:translateX(-60px)}100%{transform:translateX(300px)}}
@keyframes fade2{0%,70%{opacity:1}100%{opacity:0}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
@keyframes fall{from{transform:translateY(0)}to{transform:translateY(200px)}}
@keyframes hail{0%{transform:translateY(0);opacity:1}85%{opacity:1}100%{transform:translateY(230px);opacity:0}}
@keyframes flash{0%{opacity:0}12%{opacity:.7}100%{opacity:0}}
@keyframes blinkx{0%,49%{opacity:1}50%,100%{opacity:.3}}
.pass{animation:pass 1.5s cubic-bezier(.4,.1,.6,1) both, fade2 1.5s linear both}
.spin{transform-box:fill-box;transform-origin:50% 50%;animation:spin 6s linear infinite}
.dropx{position:absolute;width:7px;height:34px;border-radius:4px;background:#7DB4FF;animation:fall .5s linear infinite}
.hailx{position:absolute;width:24px;height:24px;border-radius:50%;background:#F4FAFF;border:4px solid #2B2A3A;animation:hail .8s ease-in infinite}
.blinkx{animation:blinkx .7s steps(1) infinite}
</style>"""

def drops(n, seed, x0, x1, top, cls="dropx"):
    import random
    r = random.Random(seed)
    return "".join(f'<div class="{cls}" style="left:{r.randint(x0, x1)}px;top:{top + r.randint(0, 30)}px;animation-delay:-{r.random()*.8:.2f}s"></div>' for _ in range(n))

def bigsun(s=300):
    rays = "".join(f'<path d="M150 22 v-26" stroke="{L}" stroke-width="12" stroke-linecap="round" transform="rotate({a} 150 150)"/>'
                   f'<path d="M150 22 v-26" stroke="#FFB53D" stroke-width="6" stroke-linecap="round" transform="rotate({a} 150 150)"/>' for a in range(0, 360, 30))
    return (f'<svg viewBox="-10 -10 320 320" width="{s}" height="{s}" overflow="visible"><g class="spin">{rays}</g>'
            f'<circle cx="150" cy="150" r="96" fill="#FFD84D" stroke="{L}" stroke-width="8"/>'
            f'<path d="M112 160 q38 34 76 0" fill="none" stroke="{L}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="118" cy="128" r="9" fill="{L}"/><circle cx="182" cy="128" r="9" fill="{L}"/></svg>')

def cloudsvg(w, fill="#C9D2E6", label=""):
    t = f'<text x="110" y="74" text-anchor="middle" font-size="30" font-family="Jua" fill="{BLUE}">{label}</text>' if label else ""
    return (f'<svg viewBox="0 0 220 110" width="{w}" overflow="visible">'
            f'<path d="M30 96 Q2 96 6 70 Q10 48 36 52 Q38 20 70 22 Q88 0 116 14 Q140 2 156 28 Q186 22 190 52 Q218 54 216 76 Q214 98 188 96 Z" fill="{fill}" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>{t}</svg>')

def wxmap():
    """TV 날씨 지도: 서울 핀 위 큰 해, 소나기 구름이 왼쪽에서 오른쪽으로 지나가며 비를 뿌리고 사라진다."""
    return (f'<div style="position:relative;width:470px;height:560px;background:#9FD3B0;border:6px solid {L};border-radius:30px;overflow:hidden">'
            f'<div class="abs" style="left:-40px;top:300px;width:560px;height:320px;border-radius:50%;background:#7CC092;border-top:6px solid {L}"></div>'
            f'<div class="abs" style="left:85px;top:40px">{bigsun(300)}</div>'
            f'<div class="abs" style="left:36px;top:380px;text-align:center"><div style="font-size:64px;line-height:1">📍</div>'
            f'<div style="font-size:40px;background:#fff;border:4px solid {L};border-radius:14px;padding:0 14px">서울</div></div>'
            f'<div class="abs pass" style="left:0;top:150px;width:240px;height:300px">'
            f'{drops(12, 7, 30, 200, 90)}<div class="abs" style="left:0;top:0">{cloudsvg(240, "#B9C3DA", "금 ▼5.01%")}</div></div>'
            f'</div>')

def dayc(name, kind, val, color, d, hi=False, w=166):
    bg = "#FFF3C4" if hi else "#fff"
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;height:330px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'text-align:center;padding-top:14px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:40px;line-height:1.1">{name}</div>'
            f'<div style="display:flex;justify-content:center;margin-top:8px">{wx_icon(kind, 108)}</div>'
            f'<div style="font-size:38px;line-height:1.2;margin-top:10px;color:{color}">{val}</div></div>')

def title(html, size=84, color=L, d=.05):
    return f'<div style="font-size:{size}px;line-height:1.15;text-align:center;color:{color}"><span class="punch" style="--d:{d}s">{html}</span></div>'

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 18px;color:{L}">{inner}</div>')

# 1 ── 결론 먼저 (TV 날씨 지도): 0초에 숫자·결론·캐스터(클로즈업, 놀람)·지도·해·소나기 구름이 모두 보인다
#      0~1초: 숫자 펀치(0) → 화면 번쩍(.05) → 구름이 지나가며 비(0~1.5) → '한 주 맑음' 도장 쾅(.35) → '쏴아!'(.6) → 캐스터 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 날씨 · 12.06 SUN", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">🌤 코스피 · 지난주(11/30~12/4)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B70;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲6.63%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">소나기 맞고도 <span style="color:#FFE36E">한 주 맑음</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2E3A78">
  <div class="col" style="top:0;bottom:0">
    {crow(
      f'<div style="width:400px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="hop" style="animation:hop .6s ease-out .8s 1 both">{mascot("bamtol", "surprised", "point")}</div></div>',
      f'<div style="position:relative;width:470px;height:560px">{wxmap()}'
      f'{sfx("쏴아!", 250, 40, 80, .6, 8, "#BFE0FF")}'
      f'{stamp("한 주 맑음", 165, 462, .35, -8).replace('style="', 'style="font-size:54px;', 1)}</div>', gap=40)}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .05s both"></div>
</div>
''', "#262B55"))

# 2 ── 코스피 주간 날씨 달력: 4일 맑음, 금요일 소나기
S[2] = (1, page(FX + f'''
{head("코스피 주간 날씨", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF2FA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"4일 <span style='color:{RED}'>맑음</span>,<br>금요일 <span style='color:{BLUE}'>소나기</span>", 88)}
    {stack(crow(dayc("월", "sun", "▲6.21%", RED, .3), dayc("화", "partly", "▲1.21%", RED, .45), dayc("수", "partly", "▲1.22%", RED, .6),
               dayc("목", "sun", "▲3.17%", RED, .75), dayc("금", "storm", "▼5.01%", BLUE, 1.0, True), gap=18),
           '<div style="font-size:34px;color:#55607A">코스피 하루 등락 · 11/30~12/4</div>', gap=18)}
    {crow(chb("owl", "worried", "point", "", 240, 1.3, "a-sl", "squish"),
          rbub("금요일 소나기는<br><b>오픈AI 매출 부진</b> 보도", 1.5, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 다섯 지수 날씨 카드: 서울 쨍쨍, 뉴욕 제자리 흐림
S[3] = (1, page(FX + f'''
{head("지난주 날씨 카드", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEE9FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"서울은 <span style='color:{RED}'>쨍쨍</span>,<br>뉴욕은 <span style='color:#5B6478'>제자리 흐림</span>", 84)}
    {stack(crow(dayc("코스피", "sun", "▲6.63%", RED, .3, True), dayc("코스닥", "partly", "▲0.34%", RED, .45), dayc("나스닥", "cloud", "▲0.24%", RED, .6),
               dayc("S&amp;P", "cloud", "▼0.01%", BLUE, .75), dayc("다우", "cloud", "▼0.03%", BLUE, .9), gap=18),
           '<div style="font-size:34px;color:#55607A">한 주 등락 · 11월 27일 종가 대비</div>', gap=18)}
    {crow(chb("star", "happy", "up", "", 240, 1.2, "a-sl", "hop"),
          rbub("금요일에 ▼5.01%인데도<br>코스피가 <b>다섯 중 1등</b>!", 1.4, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 서울 장 마감 뒤 날씨: 가상자산 동네엔 우박 + 관세 바람
def hailcloud(w=330):
    return (f'<div style="position:relative;width:{w}px;height:280px">{drops(9, 21, 40, w - 70, 110, "hailx")}'
            f'<div class="abs" style="left:0;top:0">{cloudsvg(w, "#9EA8C4")}</div></div>')
S[4] = (1, page(FX + f'''
{head("서울 장 마감 뒤 날씨", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#33306A;--d:0s;color:#fff">
  <div class="col" style="top:0;bottom:0">
    {title("가상자산 동네엔 <span style='color:#BFE0FF'>우박</span>", 84, "#fff")}
    {crow(hailcloud(300),
          card(f'<div style="font-size:36px;color:#6B5A50">비트코인 · 5일(현지)</div><div style="font-size:84px;line-height:1.1;color:{BLUE}"><span class="punch" style="--d:.5s">4만 달러대</span></div><div style="font-size:34px">2024년 1월 이후 최저</div>', 470, .3), gap=40)}
    {card('<div style="font-size:42px;line-height:1.3">AI·양자컴퓨터가 암호를 뚫을까 걱정<br><span style="font-size:34px;color:#6B5A50">(실제로 뚫린 사례는 아직 없어요)</span></div>', 820, .9, "#FFFDF2")}
    {crow(chb("bamtol", "worried", "point", "", 220, 1.3, "a-sl", "squish"),
          rbub("트럼프 대통령은 '공장 안 지으면<br><b>최대 300% 관세</b>' 경고,<br>한국도 거론했어요", 1.5, "t-left", f"font-size:42px;color:{L}"), gap=30)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 다음 주 예보: 목요일(12/10) 특보 셋 + 체크 3
def frow(when, what, sub, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    tag = (f'<span style="margin-left:12px;font-size:28px;background:{L};color:#FFE59A;border-radius:999px;padding:2px 14px;vertical-align:middle">한국 영향 1순위</span>' if hi else "")
    return (f'<div class="a-sl" style="--d:{d}s;width:860px;height:128px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:24px;'
            f'display:flex;align-items:center;gap:24px;padding:0 24px;box-shadow:0 5px 0 rgba(0,0,0,.15)">'
            f'<div style="flex:none;width:150px;text-align:center;font-size:46px">{when}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{what}{tag}</div><div style="font-size:30px;color:#5B5070;line-height:1.2">{sub}</div></div></div>')
def chip(t, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;box-sizing:border-box;background:#FFB27F;border:5px solid {L};border-radius:22px;'
            f'text-align:center;padding:10px 6px;font-size:38px;line-height:1.15">{t}</div>')
S[5] = (1, page(FX + f'''
{head("다음 주 예보", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1070px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("목요일(12/10)엔 <span style='color:#E8590C'>특보 셋</span>", 80)}
    {stack(frow("새벽", "美 FOMC 금리 결정", "인상 확률 약 95%(CME, 4일 기준)", .3, True),
           frow("낮", "선물·옵션 동시 만기", "만기 뒤 외국인이 새로 사는지", .6),
           frow("밤", "미국 11월 소비자물가", "1월 금리 판단의 재료", .9), gap=16)}
    {stack('<div class="a-pop" style="--d:1.3s;font-size:36px">증권가 예상 코스피 <span style="color:#E8590C">5,000~5,900</span></div>',
           crow(chip("점도표", 1.5), chip("미국 물가", 1.7), chip("만기 뒤 외국인", 1.9), gap=40), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.1s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 이투데이, 마켓잉크, 한국경제, 블록미디어, 데일리안</div>
''', "#FFE1CC"))

# 6 ── 마침
S[6] = (1, page(FX + f'''
{head("밤사이 날씨 · 마침", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div class="a-pop" style="--d:.15s;font-size:44px">내일(월) 아침 예보</div>',
           '<div class="a-pop" style="--d:.25s;font-size:88px;line-height:1.15;text-align:center">아침 8시<br>주말 시장 반응</div>',
           '<div class="a-rise" style="--d:.45s;font-size:40px">미국 지수 선물 <span style="color:#E8590C">월요일 아침 8시</span> 거래 시작</div>', gap=16)}
    {rbub("소나기 지나간 자리,<br>다음 주 <b>목요일 특보</b>도 챙겨요!", .7, "t-down", "font-size:44px")}
    {crow(chb("star", "happy", "wave", "", 240, .4, "a-sl", "hop"), '<div style="width:300px"></div>', chb("moon", "happy", "wave", "", 240, .5, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: AP, 연합뉴스, 이투데이, 마켓잉크, 한국경제, SBS, 블록미디어<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.6), 3: (3.6, 1.6), 4: (4.2, 1.6), 5: (4.4, 1.6), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "forecast", .8), (1, .05, "shutter", .5), (1, .1, "rain", .6), (1, .35, "thud", 1), (1, .6, "whoosh", .5), (1, .8, "boing", .6), (1, 1.4, "sparkle", .6),
 (2, .05, "thud", .7), (2, .3, "pop", .4), (2, .45, "pop", .4), (2, .6, "pop", .4), (2, .75, "sparkle", .4), (2, 1.0, "thunder", .5), (2, 1.3, "hmm", .5), (2, 1.5, "pop", .8),
 (3, .05, "thud", .7), (3, .3, "sparkle", .6), (3, .45, "pop", .4), (3, .6, "pop", .4), (3, .75, "pop", .4), (3, .9, "pop", .4), (3, 1.2, "yay", .5), (3, 1.4, "pop", .8),
 (4, .0, "rain", .5), (4, .05, "thud", .7), (4, .3, "pop", .5), (4, .5, "blip_down", .7), (4, .9, "tick", .7), (4, 1.3, "boing", .5), (4, 1.5, "pop", .8),
 (5, .05, "forecast", .7), (5, .3, "whoosh", .5), (5, .6, "whoosh", .5), (5, .9, "whoosh", .5), (5, 1.3, "ding", .5), (5, 1.5, "CHECK1", 1), (5, 1.7, "CHECK2", 1), (5, 1.9, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .25, "pop", .6), (6, .4, "boing", .6), (6, .7, "pop", .8), (6, .9, "jingle", .9),
]
