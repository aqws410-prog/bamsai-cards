"""2026-12-31 릴스 · 뉴스 속보(news) v11 — '결론 먼저' 훅, 장면 1 '봉인 해제 회의록 — 빨간 봉인이 톡 떨어지며 열리는 회의록 봉투에서 솟아오르는 "더 올린다" 쪽지 + 줄줄이 번쩍 드는 위원들의 손 + 추가 인상 도장 + LIVE + 놀란 앵커 밤톨이 클로즈업' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "연준 의사록에 뉴욕이 사흘째 밀린 이유는?" — 美 FOMC 12월 의사록 공개(거의 모든 위원 추가 인상 적절, 일부 0.5%p 거론) 뒤 낙폭 확대, 다우 ▼0.98%로 5만 선 아래
          → 첫 칸(큰 지표 발표·급변: 금리 결정 회의 기록) 1순위 news(마지막 12-24, 최근 3일 12-28 chat·12-29 recipe·12-30 ranking 미사용).
흐름: 1 결론(다우 ▼0.98%, '5만 선 아래로', 회의록 봉투) → 2 현장 기자(뉴욕): 3대 지수 사흘째 ▼, 다우 49,962.51
      → 3 1분 해설: 의사록 = 회의 기록장, 거의 모든 위원 '더 올리자', 12월 0.25%p 인상 → 4.00~4.25%, 1월 인상 확률 85%, 일부 0.5%p
      → 4 같이 흔들린 것: 엔비디아 ▼2.46%·마이크론 ▼1.98%, WTI ▼3.26%, 사이버보안주 강세
      → 5 시민 인터뷰(한국): 30일 코스피 5,177.80 ▼1.16%(폐장), 1년 ▲22.9% + 새해 첫 거래 체크 3 → 6 예고(31일 美 올해 마지막 거래일, 1월 4일 오전 10시 새해 첫 거래).
비유: 의사록 = 봉인된 회의 기록장, 열어 보니 거의 모든 손이 '더 올리자'에 번쩍. 최근 14일 비유(열기구·커피·카드 패·풍향계·언박싱·쿠키 오븐·용수철·심전도·엘리베이터·시소·무지개·엑스레이·높이뛰기·두 손·체온계)와 다름.
숫자·사실은 posts/2026-12-31 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"
GREEN = "#2FA36B"

FX = """<style>
@keyframes sealOff{0%{transform:none;opacity:1}100%{transform:translate(40px,150px) rotate(70deg);opacity:0}}
@keyframes flapOpen{0%{transform:scaleY(1)}100%{transform:scaleY(-1)}}
@keyframes paperUp{0%{transform:translateY(120px)}70%{transform:translateY(-14px)}100%{transform:translateY(0)}}
@keyframes handUp{0%{opacity:0;transform:translateY(70px) scale(.6)}60%{opacity:1;transform:translateY(-10px) scale(1.05)}100%{opacity:1;transform:none}}
@keyframes wig{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
@keyframes livebl{0%,49%{opacity:1}50%,100%{opacity:.25}}
.num .v{white-space:nowrap}
.seal{transform-box:fill-box;transform-origin:50% 50%;animation:sealOff .35s ease-in .05s both}
.flap{transform-box:view-box;transform-origin:50% 86px;animation:flapOpen .3s ease-out .2s both}
.paper{animation:paperUp .5s cubic-bezier(.3,1.3,.5,1) .3s both}
.hand{animation:handUp .4s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
.hand>div{animation:wig .7s ease-in-out infinite;transform-origin:50% 100%}
</style>"""


def hand(d, c="#FFE0C2"):
    """번쩍 든 손(벙어리장갑 모양 손 + 팔)."""
    return (f'<div class="hand" style="--d:{d}s"><div><svg viewBox="0 0 70 130" width="62" height="115">'
            f'<rect x="22" y="58" width="26" height="70" rx="10" fill="#7C8BC9" stroke="{L}" stroke-width="5"/>'
            f'<path d="M14 62 q-6 -40 10 -50 q8 -4 12 6 q4 -14 14 -10 q12 4 8 22 l2 -4 q10 -2 6 14 q-4 18 -14 22z" fill="{c}" stroke="{L}" stroke-width="5" stroke-linejoin="round"/>'
            f'</svg></div></div>')


def envelope(w=360):
    """봉인 해제 회의록: 봉인이 떨어지고(.05) 덮개가 열리며(.2) '더 올린다' 쪽지가 솟는다(.3)."""
    h = int(w * 330 / 360)
    return (f'<svg viewBox="0 0 360 330" width="{w}" height="{h}" overflow="visible" style="display:block">'
            f'<g class="paper"><rect x="62" y="40" width="236" height="170" rx="10" fill="#FFFDF2" stroke="{L}" stroke-width="6"/>'
            f'<text x="180" y="96" text-anchor="middle" font-size="30" font-family="Jua" fill="#6B5A50">FOMC 의사록</text>'
            f'<text x="180" y="156" text-anchor="middle" font-size="50" font-family="Jua" fill="{RED}">더 올린다</text></g>'
            f'<path d="M40 120 L180 200 L320 120 V300 H40 Z" fill="#E8C79A" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M40 300 L150 210 M320 300 L210 210" stroke="{L}" stroke-width="5"/>'
            f'<g class="flap"><path d="M40 120 L180 200 L320 120 Z" fill="#D9B07A" stroke="{L}" stroke-width="7" stroke-linejoin="round"/></g>'
            f'<g class="seal"><circle cx="180" cy="196" r="28" fill="{RED}" stroke="{L}" stroke-width="5"/>'
            f'<text x="180" y="208" text-anchor="middle" font-size="30" font-family="Jua" fill="#fff">연</text></g>'
            f'</svg>')


def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')


def nb(k, v, d, c, w=250):
    return numbox(k, v, (0, w), 0, d, c)


LIVE = (f'<div style="display:inline-flex;align-items:center;gap:12px;background:#E03131;color:#fff;border:5px solid {L};border-radius:14px;'
        f'padding:4px 22px;font-size:44px"><span style="width:22px;height:22px;border-radius:50%;background:#fff;animation:livebl .6s steps(1) infinite"></span>LIVE</div>')
MIC = (f'<svg viewBox="0 0 80 160" width="64"><rect x="22" y="4" width="36" height="56" rx="18" fill="#9AA3B8" stroke="{L}" stroke-width="5"/>'
       f'<rect x="34" y="60" width="12" height="90" rx="6" fill="#4A3838"/></svg>')

# 1 ── 결론 먼저 (봉인 해제 회의록): 0초에 숫자·결론·앵커(클로즈업, 놀람)·봉투가 모두 보인다
#      0~1초: 숫자 펀치(0) → 봉인 톡(.05) → 덮개 열림(.2) → 쪽지 솟음(.3) → '추가 인상' 도장 쾅(.45) → 손 번쩍×3(.55·.65·.75) → 쾅!(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 뉴스 · 12.31 THU", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">🚨 연준 의사록 공개 뒤</div>
  {stack('<div style="font-size:44px;line-height:1;color:#D8E6FF">다우</div>',
         f'<div style="line-height:.9"><span class="punch" style="--d:0s;font-size:230px;color:#7FB2FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼0.98%</span></div>', gap=6)}
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill"><span style="color:#FFD84D">5만 선</span> 아래로!</div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2E3570">
  <div class="col" style="top:0;bottom:0">
    {crow(LIVE, '<div style="font-size:44px;color:#FFE59A">🌙 밤사이 뉴스 속보</div>', gap=24)}
    {crow(
      f'<div style="position:relative;width:380px">'
      f'<div style="display:flex;justify-content:center">{envelope(360)}</div>'
      f'<div style="display:flex;justify-content:center;gap:26px;margin-top:-8px">{hand(.55)}{hand(.65, "#FFD3B0")}{hand(.75)}</div>'
      f'{stamp("추가 인상", 200, -40, .45, 10).replace('style="', 'style="font-size:46px;white-space:nowrap;', 1)}'
      f'{sfx("쾅!", -40, 190, 80, .8, -10, "#FFD84D")}</div>',
      f'<div style="width:400px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "point")}</div></div>',
      gap=40, align="center")}
  </div>
</div>
''', "#262B55"))

# 2 ── 현장 연결: 솜부엉 기자, 뉴욕
S[2] = (1, page(FX + f'''
{head("현장 연결 · 뉴욕", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E6F0FA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "worried", "hold", p_tablet(), 230, .1, "a-sl", "shiver"),
          rbub("3대 지수<br><b>사흘째 하락했어요</b>", .3, "t-left", "font-size:50px"), gap=36)}
    <div style="color:{L}">{crow(nb("다우", "▼0.98%", .6, BLUE), nb("S&amp;P500", "▼0.84%", .75, BLUE), nb("나스닥", "▼0.83%", .9, BLUE), gap=40)}</div>
    {stack('<div style="font-size:46px;line-height:1.1">다우, 5만 선 아래로</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.2s;color:{BLUE};-webkit-text-stroke:6px {L};paint-order:stroke fill">49,962.51</span></div>', gap=10)}
    {nar("의사록이 나온 뒤 <b>낙폭이 커졌어요</b>", 0, 0, 1.6, "font-size:42px;text-align:center")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 1분 해설: 회의 기록장을 열어 보니
def vcard(k, v, d, bg, color, anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;--r:0deg;width:380px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:34px">{k}</div><div style="font-size:60px;line-height:1.15;color:{color};white-space:nowrap">{v}</div></div>')
S[3] = (1, page(FX + f'''
{head("1분 해설 · 회의 기록장", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("moon", "normal", "point", "", 220, .1, "a-sl", "squish"),
          rbub("의사록(회의 기록)을 보니<br>거의 모두 <b>“더 올리자”</b>", .3, "t-left", "font-size:46px"), gap=30)}
    {crow(vcard("12월 인상", "▲0.25%p", .6, "#fff", RED), '<div class="a-fade" style="--d:.8s;font-size:70px">→</div>',
          vcard("기준금리", "4.00~4.25%", .9, "#FFE3E3", RED, "a-stamp"), gap=24)}
    {stack('<div style="font-size:44px;line-height:1.1">1월 또 올릴 확률 (CME 페드워치)</div>',
           f'<div style="font-size:160px;line-height:1"><span class="punch" style="--d:1.3s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">85%</span></div>', gap=10)}
    {nar("일부 위원은 <b>0.5%p 인상</b>도 거론했어요", 0, 0, 1.7, "font-size:40px;text-align:center")}
  </div>
</div>
''', "#30366E"))

# 4 ── 같이 흔들린 것
S[4] = (1, page(FX + f'''
{head("같이 흔들린 것", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("bamtol", "worried", "point", "", 210, .1, "a-sl", "squish"),
          rbub("반도체도<br><b>함께 약세였어요</b>", .3, "t-left", "font-size:48px"), gap=30)}
    <div style="color:{L}">{crow(nb("엔비디아", "▼2.46%", .6, BLUE, 300), nb("마이크론", "▼1.98%", .75, BLUE, 300), gap=50)}</div>
    {card(f'<div style="font-size:38px;color:#6B5A50">🛢 유가 3%대 급락 · WTI</div><div style="font-size:120px;line-height:1.05"><span class="punch" style="--d:1.2s;color:{BLUE}">▼3.26%</span></div><div style="font-size:38px">배럴당 76.36달러</div>', 600, 1.0, "#EEF4FF")}
    {nar(f"반면 <b>사이버보안주</b>는 강세였어요", 0, 0, 1.6, "font-size:40px;text-align:center")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 시민 인터뷰(한국) + 새해 첫 거래 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:{GREEN};border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.25">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;line-height:1.35;color:#5B5070;margin-top:8px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("시민 인터뷰 · 한국은요?", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("star", "surprised", "up", "", 170, .05, "a-sl", "hop"), MIC, rbub("우리 코스피는요?", .2, "t-left", "font-size:46px"), gap=24)}
    <div class="a-pop" style="--d:.4s;width:840px;box-sizing:border-box;background:#EEF4FF;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:34px">30일 올해 마지막 거래일 · 5,177.80</div>
      <div style="font-size:88px;line-height:1.05"><span class="punch" style="--d:.5s;color:{BLUE}">▼1.16%</span></div>
      <div style="font-size:34px">그래도 1년 동안 <span style="color:{RED}">▲22.9%</span></div>
    </div>
    <div class="stack" style="gap:16px">
      {note(1, "연준 '추가 인상' 소화", "1월 인상 확률 85% · 금리 부담 이어지면 기술주 부담 가능성", .9)}
      {note(2, "반도체, 칩 규제법 발효", "1월 1일 발효 · 약세 이어지면 지수 부담 가능성", 1.3)}
      {note(3, "개인 사고, 외국인 팔고", "외국인 매도가 멈추면 수급 부담 줄 가능성", 1.7)}
    </div>
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.0s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 파이낸셜뉴스, 비즈니스코리아, 한국경제TV, AP</div>
''', "#FFE1CC"))

# 6 ── 예고 · 인사
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 뉴스 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">다음 뉴스 일정</div>
    {crow(daycard("31일 · 미국 현지", "12/31", "美 올해 마지막<br>거래일", .15, True), daycard("월요일 · 한국", "1/4", "새해 첫 거래<br>오전 10시", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("올해 마지막 뉴욕장은 내일 아침 8시,<br><b>또 정리해 드릴게요!</b>", .65, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", "", 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: AP, 아시아경제, 파이낸셜뉴스, 이데일리, 블록미디어, 이투데이, 비즈니스코리아<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.8, 1.5), 3: (4.2, 1.5), 4: (4.2, 1.5), 5: (4.3, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .7), (1, .05, "pop", .6), (1, .3, "whoosh", .6), (1, .45, "thud", .9), (1, .55, "boing", .5), (1, .65, "boing", .5), (1, .75, "boing", .5), (1, .8, "thud", .8),
 (2, .1, "whoosh", .5), (2, .3, "pop", .8), (2, .6, "blip_down", .7), (2, .75, "blip_down", .7), (2, .9, "blip_down", .7), (2, 1.2, "slidedown", .7), (2, 1.6, "tick", .8),
 (3, .1, "whoosh", .5), (3, .3, "pop", .8), (3, .6, "pop", .6), (3, .9, "thud", .8), (3, 1.3, "ding", .8), (3, 1.7, "tick", .8),
 (4, .1, "whoosh", .5), (4, .3, "pop", .8), (4, .6, "blip_down", .7), (4, .75, "blip_down", .7), (4, 1.0, "pop", .6), (4, 1.2, "slidedown", .7), (4, 1.6, "tick", .8),
 (5, .05, "whoosh", .5), (5, .2, "pop", .7), (5, .5, "thud", .7), (5, .9, "CHECK1", 1), (5, 1.3, "CHECK2", 1), (5, 1.7, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
