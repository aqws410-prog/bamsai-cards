"""2026-12-13 릴스 · 일기예보(weather) v9 — 장면 1 '꽁꽁 언 얼음 블록 — 고드름 매달린 얼음 속 다섯 지수 깃발(모두 ▼) + 쏟아지는 눈송이 + 한파 주의보 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 일요일 고정 — 지난주 성적표(다섯 지수 모두 주간 하락: 코스피 ▼3.38%, 다우 ▼3.48%, S&P ▼3.16%, 나스닥 ▼2.48%, 코스닥 ▼0.49%)
          + 주말 美 셧다운 회피(상원 82대 14, 내년 3월 19일까지)·시진핑 방미(13~16일, G20) + 다음 주 오라클(15일)·마이크론(18일) 실적·PPI.
흐름: 1 결론(▼3.38%, '다섯 지수 모두 꽁꽁') → 2 코스피 주간 날씨 달력(오르락내리락, 금요일 폭풍) → 3 다섯 지수 날씨 카드(모두 영하권, 코스닥이 가장 덜 추움)
      → 4 주말 날씨(셧다운 먹구름이 비켜 감 · 시진핑 방미) → 5 다음 주 예보(AI 실적 특보 + 체크 3) → 6 마침.
비유: 다섯 지수 모두 하락 = 다섯 동네 모두 한파 / 셧다운 회피 = 먹구름이 비켜 감 — 최근 14일 비유(소나기·우박·변덕 풍향계·우산·모임통장·편의점·번지점프·공사장·반반 피자 등)와 다름.
숫자·사실은 posts/2026-12-13 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes pass{0%{transform:translate(0,0)}100%{transform:translate(-120px,-70px) scale(.7)}}
@keyframes fade2{0%,70%{opacity:1}100%{opacity:0}}
@keyframes snowf{0%{transform:translate(0,0);opacity:0}10%{opacity:1}100%{transform:translate(30px,620px);opacity:.9}}
@keyframes flash{0%{opacity:0}12%{opacity:.7}100%{opacity:0}}
@keyframes icedrop{0%{transform:translateY(-40px) scaleY(.4)}60%{transform:translateY(6px) scaleY(1.08)}100%{transform:translateY(0) scaleY(1)}}
@keyframes glint{0%,100%{opacity:0}40%{opacity:.9}}
.pass{animation:pass 1.4s cubic-bezier(.4,.1,.6,1) .3s both}
.sunin{animation:fade 1s ease-out .6s both}
.snowx{position:absolute;width:20px;height:20px;border-radius:50%;background:#fff;border:3px solid #9DB7E0;animation:snowf 1.6s linear infinite}
.ice{transform-origin:50% 0;animation:icedrop .5s cubic-bezier(.3,1.4,.5,1) both}
.glint{animation:glint .9s ease-in-out infinite}
</style>"""

def snow(n, seed, x0, x1, y0, y1):
    import random
    r = random.Random(seed)
    return "".join(f'<div class="snowx" style="left:{r.randint(x0, x1)}px;top:{r.randint(y0, y1)}px;animation-delay:-{r.random()*1.6:.2f}s"></div>' for _ in range(n))

def flag(name, val, d):
    return (f'<div style="display:flex;flex-direction:column;align-items:center">'
            f'<div style="background:#fff;border:4px solid {L};border-radius:14px;padding:2px 10px;font-size:30px;line-height:1.2;text-align:center">{name}<br><span style="color:{BLUE}">{val}</span></div>'
            f'<div style="width:6px;height:44px;background:{L}"></div></div>')

def iceblock():
    """꽁꽁 언 얼음 블록: 위에 고드름, 속에 다섯 지수 깃발(모두 ▼)."""
    icicles = "".join(f'<path class="ice" style="animation-delay:{.1 + i * .08:.2f}s" d="M{x} 0 l18 0 l-9 {h} z" fill="#E7F3FF" stroke="{L}" stroke-width="4" stroke-linejoin="round"/>'
                      for i, (x, h) in enumerate(((30, 60), (90, 90), (160, 50), (230, 80), (300, 60), (370, 95), (430, 55))))
    return (f'<div style="position:relative;width:500px;height:560px">'
            f'<div class="abs" style="left:0;top:40px;width:500px;height:440px;box-sizing:border-box;background:linear-gradient(160deg,#DDF0FF,#A9CFF2);'
            f'border:6px solid {L};border-radius:34px;box-shadow:0 8px 0 rgba(0,0,0,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">'
            f'{crow(flag("다우", "▼3.48%", .05), flag("S&amp;P", "▼3.16%", .1), flag("나스닥", "▼2.48%", .15), gap=10)}'
            f'{crow(flag("코스피", "▼3.38%", .2), flag("코스닥", "▼0.49%", .25), gap=24)}'
            f'<div class="abs glint" style="left:30px;top:24px;width:90px;height:22px;border-radius:11px;background:#fff;transform:rotate(-20deg)"></div></div>'
            f'<svg class="abs" style="left:10px;top:476px" width="480" height="100" overflow="visible">{icicles}</svg>'
            f'{snow(14, 5, 0, 470, -60, 300)}'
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

def cloudsvg(w, fill="#C9D2E6", label=""):
    t = f'<text x="110" y="74" text-anchor="middle" font-size="28" font-family="Jua" fill="{L}">{label}</text>' if label else ""
    return (f'<svg viewBox="0 0 220 110" width="{w}" overflow="visible">'
            f'<path d="M30 96 Q2 96 6 70 Q10 48 36 52 Q38 20 70 22 Q88 0 116 14 Q140 2 156 28 Q186 22 190 52 Q218 54 216 76 Q214 98 188 96 Z" fill="{fill}" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>{t}</svg>')

# 1 ── 결론 먼저 (꽁꽁 언 얼음 블록): 0초에 숫자·결론·캐스터(클로즈업, 놀람)·얼음 블록·깃발·눈이 모두 보인다
#      0~1초: 숫자 펀치(0) → 화면 번쩍(.05) → 고드름 툭툭(.1~.6) + 눈 펄펄 → '한파 주의보' 도장 쾅(.35) → '부르르!'(.6) → 캐스터 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 날씨 · 12.13 SUN", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#CFE6FF">❄ 코스피 · 지난주(12/7~11)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#6FB2FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼3.38%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">다섯 지수 <span style="color:#9FD0FF">모두 꽁꽁</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2E3A78">
  <div class="col" style="top:0;bottom:0">
    {crow(
      f'<div style="width:380px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="hop" style="animation:hop .6s ease-out .8s 1 both"><div class="shiver">{mascot("bamtol", "surprised", "point")}</div></div></div>',
      f'<div style="position:relative;width:500px;height:560px">{iceblock()}'
      f'{sfx("부르르!", 300, -10, 70, .6, 8, "#CFE6FF")}'
      f'{stamp("한파 주의보", 150, 470, .35, -8).replace('style="', 'style="font-size:50px;', 1)}</div>', gap=30)}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .05s both"></div>
</div>
''', "#262B55"))

# 2 ── 코스피 주간 날씨 달력: 오르락내리락, 금요일 폭풍
S[2] = (1, page(FX + f'''
{head("코스피 주간 날씨", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF2FA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"오르락내리락,<br>금요일엔 <span style='color:{BLUE}'>폭풍</span>", 88)}
    {stack(crow(dayc("월", "cloud", "▼", BLUE, .3), dayc("화", "sun", "▲", RED, .45), dayc("수", "rain", "▼", BLUE, .6),
               dayc("목", "partly", "▲", RED, .75), dayc("금", "storm", "▼ 급락", BLUE, 1.0, True), gap=18),
           '<div style="font-size:34px;color:#55607A">코스피 하루 오르내림 · 12/7~11</div>', gap=18)}
    {crow(chb("owl", "worried", "point", "", 240, 1.3, "a-sl", "squish"),
          rbub("금요일 찬바람은<br><b>미국발 AI 투자 불안</b>", 1.5, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 다섯 지수 날씨 카드: 모두 영하권, 코스닥이 가장 덜 추움
S[3] = (1, page(FX + f'''
{head("지난주 날씨 카드", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EAF1FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title(f"다섯 곳 모두<br><span style='color:{BLUE}'>영하권</span>", 88)}
    {stack(crow(dayc("다우", "storm", "▼3.48%", BLUE, .3), dayc("코스피", "storm", "▼3.38%", BLUE, .45, True), dayc("S&amp;P", "rain", "▼3.16%", BLUE, .6),
               dayc("나스닥", "rain", "▼2.48%", BLUE, .75), dayc("코스닥", "cloud", "▼0.49%", BLUE, .9), gap=18),
           '<div style="font-size:34px;color:#55607A">한 주 등락 · 12월 4일 종가 대비</div>', gap=18)}
    {crow(chb("star", "teary", "down", "", 240, 1.2, "a-sl", "shiver"),
          rbub("그나마 <b>코스닥</b>이<br>가장 덜 추웠어요", 1.4, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 주말 날씨: 셧다운 먹구름이 비켜 감 + 시진핑 방미
S[4] = (1, page(FX + f'''
{head("주말 사이 날씨", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#33306A;--d:0s;color:#fff">
  <div class="col" style="top:0;bottom:0">
    {title("셧다운 먹구름,<br><span style='color:#FFE36E'>비켜 갔다</span>", 84, "#fff")}
    {crow(f'<div style="position:relative;width:300px;height:260px;overflow:hidden"><div class="abs sunin" style="left:70px;top:50px">{wx_icon("sun", 160)}</div><div class="abs pass" style="left:20px;top:80px">{cloudsvg(260, "#8E98B6", "셧다운")}</div></div>',
          card(f'<div style="font-size:36px;color:#6B5A50">美 상원 · 11일(현지)</div><div style="font-size:96px;line-height:1.1;color:{L}"><span class="punch" style="--d:.5s">82 : 14</span></div><div style="font-size:34px">임시예산안 통과<br>내년 3월 19일까지</div>', 470, .3), gap=40)}
    {crow(chb("bamtol", "happy", "point", "", 220, 1.1, "a-sl", "squish"),
          rbub("시진핑 주석 방미(13~16일),<br>G20에서 트럼프와<br><b>만남 예정</b>이에요", 1.3, "t-left", f"font-size:42px;color:{L}"), gap=30)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 다음 주 예보: AI 실적 특보 + 체크 3
def frow(when, what, sub, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    tag = (f'<span style="margin-left:12px;font-size:28px;background:{L};color:#FFE59A;border-radius:999px;padding:2px 14px;vertical-align:middle">한국 영향 1순위</span>' if hi else "")
    return (f'<div class="a-sl" style="--d:{d}s;width:860px;height:128px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:24px;'
            f'display:flex;align-items:center;gap:20px;padding:0 22px;box-shadow:0 5px 0 rgba(0,0,0,.15)">'
            f'<div style="flex:none;width:170px;text-align:center;font-size:42px">{when}</div>'
            f'<div><div style="font-size:40px;line-height:1.15">{what}{tag}</div><div style="font-size:30px;color:#5B5070;line-height:1.2">{sub}</div></div></div>')
def chip(t, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:240px;box-sizing:border-box;background:#FFB27F;border:5px solid {L};border-radius:22px;'
            f'text-align:center;padding:10px 6px;font-size:38px;line-height:1.15">{t}</div>')
S[5] = (1, page(FX + f'''
{head("다음 주 예보", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1070px;background:#FFFDF6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("다음 주엔 <span style='color:#E8590C'>AI 실적 특보</span>", 78)}
    {stack(frow("15·18일", "오라클·마이크론 실적", "한국 반도체 방향의 단서", .3, True),
           frow("14~15일", "G20 미·중 정상 만남", "무역 휴전 연장 주목", .6),
           frow("15·16일", "미국 PPI·소매판매", "PPI가 예상 웃돌면 부담", .9), gap=16)}
    {stack('<div class="a-pop" style="--d:1.3s;font-size:36px">증권가 예상 코스피 <span style="color:#E8590C">5,000~5,900</span></div>',
           crow(chip("AI 실적", 1.5), chip("외국인 귀환", 1.7), chip("미국 PPI", 1.9), gap=44), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.1s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 이투데이, 아주경제, 한국경제, CBC뉴스</div>
''', "#FFE1CC"))

# 6 ── 마침
S[6] = (1, page(FX + f'''
{head("밤사이 날씨 · 마침", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div class="a-pop" style="--d:.15s;font-size:44px">내일(월) 아침 예보</div>',
           '<div class="a-pop" style="--d:.25s;font-size:88px;line-height:1.15;text-align:center">아침 8시<br>주말 시장 반응</div>',
           '<div class="a-rise" style="--d:.45s;font-size:40px">미국 지수 선물 <span style="color:#E8590C">월요일 아침 8시</span> 거래 시작</div>', gap=16)}
    {rbub("추위가 풀릴지,<br>다음 주 <b>AI 실적</b>에서 확인해요!", .7, "t-down", "font-size:44px")}
    {crow(chb("star", "happy", "wave", "", 240, .4, "a-sl", "hop"), '<div style="width:300px"></div>', chb("moon", "happy", "wave", "", 240, .5, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 이데일리, 파이낸셜뉴스, 이투데이, CBC뉴스, 아주경제, 경향신문<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.6), 3: (3.6, 1.6), 4: (4.0, 1.6), 5: (4.4, 1.6), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "forecast", .8), (1, .05, "shutter", .5), (1, .1, "tick", .5), (1, .35, "thud", 1), (1, .6, "boing", .5), (1, .8, "boing", .6), (1, 1.4, "sparkle", .6),
 (2, .05, "thud", .7), (2, .3, "pop", .4), (2, .45, "pop", .4), (2, .6, "pop", .4), (2, .75, "pop", .4), (2, 1.0, "thunder", .5), (2, 1.3, "hmm", .5), (2, 1.5, "pop", .8),
 (3, .05, "thud", .7), (3, .3, "blip_down", .5), (3, .45, "blip_down", .5), (3, .6, "pop", .4), (3, .75, "pop", .4), (3, .9, "pop", .4), (3, 1.2, "sad", .4), (3, 1.4, "pop", .8),
 (4, .05, "thud", .7), (4, .2, "whoosh", .6), (4, .3, "pop", .5), (4, .5, "sparkle", .6), (4, 1.1, "boing", .5), (4, 1.3, "pop", .8),
 (5, .05, "forecast", .7), (5, .3, "whoosh", .5), (5, .6, "whoosh", .5), (5, .9, "whoosh", .5), (5, 1.3, "ding", .5), (5, 1.5, "CHECK1", 1), (5, 1.7, "CHECK2", 1), (5, 1.9, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .25, "pop", .6), (6, .4, "boing", .6), (6, .7, "pop", .8), (6, .9, "jingle", .9),
]
