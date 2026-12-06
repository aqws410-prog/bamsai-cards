"""2026-12-07 릴스 · 밤사이 단톡방(chat) v8 — 장면 1 '단톡방 속 알람 카드 — 11시로 돌아가는 시계 바늘 + 흔들리며 울리는 알람 + 오늘 개장 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 월요일 고정 — 주말 이슈: 오늘(7일) 오전 11시부터 미국 증시 하루 23시간 거래 시작(한국 장중에 미국 주가 실시간),
          백악관 '발언 신중히' 이메일(젠슨 황), 비트코인 주말 반등 + 금요일 밤 나스닥 ▼2.37% + 이번 주 목요일(12/10) FOMC·브로드컴·미국 물가.
10-19(잠금화면 알림)·10-26(고정 투표판)·11-02(사진 공유)·11-09(채팅 목록)·11-16(위치 공유 지도)·11-23(그룹통화)·11-30(회비 요청 카드)와 다르게, 알람 카드 구도로 새로 짰다.
흐름: 1 결론(23시간 + '오늘 11시, 뉴욕이 낮에 열린다') → 2 뭐가 달라져?(시간·거래소) → 3 비유(거의 24시간 편의점 — 밤 손님 0.9%, 건너편 가게 걱정)
      → 4 주말 사이 시장 반응(금요일 밤 나스닥·엔비디아, 비트코인) → 5 공지(오늘 시나리오 3) → 6 이번 주 목요일 일정·마무리.
비유: 23시간 거래 = 거의 하루 종일 문 여는 편의점(낮에도 영업, 밤엔 손님이 적어 값이 튈 수 있음, 건너편 한국 가게는 손님 뺏길까 걱정)
      — 최근 14일 비유(우박·소나기·자물쇠·단골손님·울타리 구멍·단짠 디저트·구급상자·모임통장·풍향계·우산·태풍 등)와 다름.
숫자·사실은 posts/2026-12-07 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes buzz{0%,100%{transform:rotate(0)}20%{transform:rotate(-5deg)}40%{transform:rotate(5deg)}60%{transform:rotate(-4deg)}80%{transform:rotate(3deg)}}
@keyframes hourto{from{transform:rotate(-120deg)}to{transform:rotate(-30deg)}}
@keyframes minto{from{transform:rotate(-720deg)}to{transform:rotate(0deg)}}
@keyframes flash{0%{opacity:0}12%{opacity:.6}100%{opacity:0}}
@keyframes ringw{0%{opacity:0;transform:scale(.6)}30%{opacity:1}100%{opacity:0;transform:scale(1.5)}}
@keyframes blinkx{0%,49%{opacity:1}50%,100%{opacity:.3}}
.buzz{animation:buzz .4s ease-in-out var(--d,0s) 4}
.hh{transform-box:view-box;transform-origin:100px 100px;animation:hourto .8s cubic-bezier(.3,1.2,.5,1) both}
.mh{transform-box:view-box;transform-origin:100px 100px;animation:minto .8s cubic-bezier(.3,1,.5,1) both}
.ringw{position:absolute;border:6px solid #FFE36E;border-radius:50%;animation:ringw .6s ease-out var(--d,0s) 3 both}
.blinkx{animation:blinkx .7s steps(1) infinite}
</style>"""

def fmsg(kind, text, d, side="l", mood="normal", w=860, size=40):
    """흐름 배치용 단톡방 메시지(좌표 없음). 860폭 줄 안에서 왼쪽/오른쪽 정렬."""
    av = f'<div style="flex:none;width:96px;height:96px;border-radius:32px;background:#fff;border:4px solid {L};overflow:hidden">{face_svg(kind, mood)}</div>'
    nm = f'<div style="font-size:28px;margin:0 0 6px 4px;opacity:.75">{NAMES.get(kind, kind)}</div>' if side == "l" else ""
    bg = "#FFE36E" if side == "r" else "#fff"
    bubble = f'<div>{nm}<div style="background:{bg};border:4px solid {L};border-radius:26px;padding:14px 26px;font-size:{size}px;line-height:1.3">{text}</div></div>'
    inner = av + bubble if side == "l" else bubble + av
    return (f'<div class="a-rise" style="--d:{d}s;width:{w}px;display:flex;gap:16px;align-items:flex-start;'
            f'justify-content:{"flex-start" if side == "l" else "flex-end"}">{inner}</div>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#AFC2DC;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def nbox(k, v, color, d, w=400, vs=60):
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:#fff;border:4px solid {L};border-radius:24px;'
            f'padding:12px 16px;text-align:center;box-shadow:0 5px 0 rgba(0,0,0,.15)"><div style="font-size:32px">{k}</div>'
            f'<div style="font-size:{vs}px;line-height:1.15;color:{color}">{v}</div></div>')

def title(html, size=80, color=L, d=.1):
    return f'<div style="font-size:{size}px;line-height:1.15;text-align:center;color:{color}"><span class="punch" style="--d:{d}s">{html}</span></div>'

def clock(s=250):
    ticks = "".join(f'<path d="M100 22 v12" stroke="{L}" stroke-width="6" stroke-linecap="round" transform="rotate({a} 100 100)"/>' for a in range(0, 360, 30))
    return (f'<svg viewBox="0 0 200 200" width="{s}" height="{s}" overflow="visible">'
            f'<path d="M38 40 a26 26 0 0 1 40 -16 z" fill="#FFB27F" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M162 40 a26 26 0 0 0 -40 -16 z" fill="#FFB27F" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="100" cy="100" r="80" fill="#fff" stroke="{L}" stroke-width="8"/>{ticks}'
            f'<text x="100" y="58" text-anchor="middle" font-size="26" font-family="Jua" fill="{L}">12</text>'
            f'<g class="hh"><path d="M100 100 V58" stroke="#E8590C" stroke-width="11" stroke-linecap="round"/></g>'
            f'<g class="mh"><path d="M100 100 V36" stroke="{L}" stroke-width="7" stroke-linecap="round"/></g>'
            f'<circle cx="100" cy="100" r="9" fill="{L}"/></svg>')

def alarm_card():
    return (f'<div style="position:relative;width:500px;height:520px">'
            f'<div class="ringw" style="left:95px;top:20px;width:310px;height:310px;--d:.1s"></div>'
            f'<div class="buzz" style="width:500px;--d:.05s;background:#FFE36E;border:6px solid {L};border-radius:34px;box-sizing:border-box;padding:18px 20px 22px;text-align:center;box-shadow:0 8px 0 rgba(0,0,0,.18)">'
            f'<div style="font-size:38px">⏰ 알람 · 오전 11:00</div>'
            f'<div style="display:flex;justify-content:center;margin:6px 0">{clock(250)}</div>'
            f'<div style="font-size:46px;line-height:1.2">뉴욕 증시 개장</div>'
            f'</div></div>')

# 1 ── 결론 먼저: 0초에 숫자·결론·알람 카드·놀란 별콩이(클로즈업)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 알람 흔들림·울림 파동(.05~) → 시계 바늘 11시로 휙(0~.8) → 도장 쾅(.35) → '따르릉!'(.5) → 별콩이 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 단톡방 · 12.07 MON", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🔔 미국 주식 · 오늘부터 하루</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:240px;color:#FFE36E;-webkit-text-stroke:11px {L};paint-order:stroke fill">23시간</span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">오늘 11시, <span style="color:#FFE36E">뉴욕이 낮에 열린다</span></div>
</div>
<div class="chat" style="left:44px;top:660px;width:982px;height:730px">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {crow(
      f'<div style="position:relative;width:330px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div style="animation:hop .6s ease-out .8s 1 both">{mascot("star", "surprised", "up")}</div>'
      f'{sfx("따르릉!", 10, -110, 72, .5, -10, "#FFE36E")}</div>',
      f'<div style="position:relative;width:500px;height:520px">{alarm_card()}'
      f'{stamp("오늘 개장", 60, 425, .35, -8).replace('style="', 'style="font-size:56px;', 1)}'
      f'</div>', gap=50, align="flex-end")}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .05s both"></div>
</div>
''', "#262B55"))

# 2 ── 뭐가 달라져? → 한국 장중에 미국 주가가 실시간으로
S[2] = (1, page(FX + f'''
{head("뭐가 달라져?", 2, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("star", "그럼 뭐가 달라져? 🤔", .1, "r", "surprised")}
    {fmsg("bamtol", "한국 장 열린 동안에도<br>미국 주가가 <span style='color:#E8590C'>실시간</span>으로 움직여!", .5, mood="happy")}
    {crow(nbox("한국시간", "월 11시~토 10시", L, .9, 430, 50), nbox("참여 거래소", '<span class="thump" style="--d:1.4s">5곳</span>', "#E8590C", 1.1, 300, 70), gap=40)}
    {fmsg("owl", "매일 오전 10~11시는<br>한 시간 쉬어요", 1.6, mood="normal")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 비유: 23시간 거래 = 거의 하루 종일 문 여는 편의점
def shop(w=330):
    return (f'<svg viewBox="0 0 220 230" width="{w}" overflow="visible">'
            f'<rect x="14" y="70" width="192" height="150" rx="10" fill="#FFF6EA" stroke="{L}" stroke-width="7"/>'
            f'<path d="M6 74 L22 30 H198 L214 74 Z" fill="#7FC8A9" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M50 30 L40 74 M90 30 L86 74 M130 30 L134 74 M170 30 L180 74" stroke="{L}" stroke-width="5"/>'
            f'<rect x="30" y="102" width="70" height="60" rx="6" fill="#BFE0FF" stroke="{L}" stroke-width="5"/>'
            f'<rect x="122" y="110" width="68" height="110" rx="6" fill="#FFB27F" stroke="{L}" stroke-width="5"/>'
            f'<circle cx="178" cy="168" r="5" fill="{L}"/>'
            f'<g class="blinkx"><rect x="38" y="172" width="64" height="34" rx="8" fill="#E8484A" stroke="{L}" stroke-width="4"/>'
            f'<text x="70" y="197" text-anchor="middle" font-size="22" font-family="Jua" fill="#fff">OPEN</text></g>'
            f'<text x="110" y="62" text-anchor="middle" font-size="22" font-family="Jua" fill="{L}">미국 주식</text></svg>')
def mcard(t, s, d, bg="#fff"):
    return (f'<div class="a-pop" style="--d:{d}s;width:530px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:24px;'
            f'padding:14px 20px;text-align:center;box-shadow:0 5px 0 rgba(0,0,0,.15)"><div style="font-size:44px;line-height:1.2">{t}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50;line-height:1.4">{s}</div></div>')
S[3] = (1, page(FX + f'''
{head("달떡이의 비유", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("23시간 거래 =<br>거의 <span style='color:#E8590C'>하루 종일 편의점</span>", 76)}
    {crow(f'<div class="a-pop" style="--d:.4s">{shop(300)}</div>',
          stack(mcard("낮에도 문 열어요", "한국 장 시간에도 미국 주식 거래", .7),
                mcard('밤 손님은 <span class="thump" style="--d:1.3s;color:#E8590C">0.9%</span>뿐', "하루 거래량 대비 · 값이 튈 수 있어요", 1.0, "#FFF3C4"), gap=18), gap=30)}
    {crow(chb("moon", "worried", "point", "", 230, 1.5, "a-sl", "squish"),
          rbub("건너편 한국 가게는<br><b>손님 뺏길까</b> 걱정도 해요", 1.7, "t-left", "font-size:44px"), gap=30)}
    <div class="a-fade" style="--d:2.1s;font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50;text-align:center">기준가에서 20% 넘게 벗어난 주문은 체결되지 않아요</div>
  </div>
</div>
''', "#30366E"))

# 4 ── 주말 사이 시장 반응
S[4] = (1, page(FX + f'''
{head("주말 사이, 시장은?", 4, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("owl", "서울 장 끝난 <span style='color:#E8590C'>금요일 밤</span>,<br>뉴욕이 크게 내렸어", .1, mood="worried")}
    {crow(nbox("나스닥 (4일)", '<span class="thump" style="--d:.9s">▼2.37%</span>', BLUE, .45, 400, 72),
          nbox("엔비디아", '<span class="thump" style="--d:1.1s">▼7% 넘게</span>', BLUE, .7, 400, 72), gap=40)}
    {fmsg("star", "한국엔 오늘 처음 반영? 😮", 1.3, "r", "surprised")}
    {fmsg("bamtol", "응! 비트코인은 주말 사이<br><span style='color:#E03131'>4만6천 달러대</span>로 반등했어", 1.9, mood="normal")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 공지: 오늘 시나리오 3
def crow3(i, t, s, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:880px;height:150px;box-sizing:border-box;background:#fff;border:4px solid {L};border-radius:24px;'
            f'display:flex;align-items:center;gap:22px;padding:0 26px;box-shadow:0 5px 0 rgba(0,0,0,.12)">'
            f'<div style="flex:none;width:80px;height:80px;border-radius:50%;background:#FFB27F;border:4px solid {L};font-size:48px;display:flex;align-items:center;justify-content:center">{i}</div>'
            f'<div><div style="font-size:48px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50;line-height:1.35">{s}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("📌 단톡방 공지", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="abs" style="left:0;right:0;top:0;height:90px;background:#FFE36E;border-bottom:4px solid {L};font-size:40px;line-height:90px;padding-left:34px">📌 공지 · 밤톨이 · 오늘 한국장</div>
  <div class="col" style="top:90px;bottom:0">
    {title("하락 반영, <span style='color:#E8590C'>11시</span>, 눈치 보기", 72)}
    {stack(crow3(1, "금요일 밤 기술주 하락", "나스닥 ▼2.37% 반영 시 반도체 초반 부담 가능성", .5),
           crow3(2, "11시, 미국 주식 개장", "장중 미국 주가에 반도체주가 더 민감해질 가능성", .95),
           crow3(3, "FOMC 앞 눈치 보기", "목요일 결과 전까지 관망 속 변동성 가능성", 1.4), gap=22)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: YTN, 서울파이낸스, 아시아경제, 한국경제, 연합뉴스, 이투데이</div>
''', "#FFE1CC"))

# 6 ── 마무리: 이번 주 목요일(12/10) + 팔로우
def dcard(when, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;height:250px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{when}</div><div style="font-size:44px;line-height:1.2;text-align:center">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("이번 주 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("큰일은 <span style='color:#E8590C'>목요일(12/10)</span>에!", 70, L, .1)}
    {crow(dcard("새벽 4시", "FOMC<br>결과", .25, True), dcard("아침", "브로드컴<br>실적", .4), dcard("밤 10시 30분", "미국<br>11월 물가", .55), gap=40)}
    {crow(chb("star", "happy", "wave", "", 230, .7, "a-sl", "hop"),
          rbub("내일 아침 8시에<br><b>또 톡할게요!</b>", .9, "t-left", "font-size:46px"),
          chb("owl", "happy", "wave", "", 230, .8, "a-sr", "squish"), gap=24)}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.1s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.2s">출처: 한국경제, 뉴스1, 서울경제TV, 더스쿠프, 연합뉴스, AP, 블록미디어, 인베스팅닷컴<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.5), 3: (4.4, 1.5), 4: (4.2, 1.5), 5: (4.0, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "ring", .8), (1, .05, "msg", .6), (1, .1, "whoosh", .4), (1, .35, "thud", 1), (1, .5, "sparkle", .5), (1, .8, "boing", .6), (1, 1.2, "question", .5),
 (2, .05, "whoosh", .5), (2, .1, "msg", .7), (2, .5, "msg", .7), (2, .9, "pop", .6), (2, 1.1, "pop", .6), (2, 1.6, "msg", .6), (2, 1.7, "ding", .4),
 (3, .05, "whoosh", .5), (3, .1, "thud", .7), (3, .4, "pop", .6), (3, .7, "pop", .6), (3, 1.0, "pop", .6), (3, 1.5, "boing", .5), (3, 1.7, "hmm", .5), (3, 2.1, "tick", .4),
 (4, .05, "whoosh", .5), (4, .1, "msg", .7), (4, .45, "blip_down", .7), (4, .7, "blip_down", .7), (4, 1.3, "msg", .6), (4, 1.4, "question", .4), (4, 1.9, "msg", .6), (4, 2.0, "sparkle", .4),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .1, "thud", .5), (6, .25, "pop", .5), (6, .4, "pop", .5), (6, .55, "pop", .5), (6, .9, "msg", .7), (6, 1.1, "jingle", .9),
]
