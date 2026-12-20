"""2026-12-21 릴스 · 밤사이 단톡방(chat) v10 — 장면 1 '단톡방 속 시소 스티커 — 왼쪽 ▲야간선물, 오른쪽 📄청구서가 기우뚱 흔들림 + 월요일 첫 장 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 월요일 고정 — 주말 사이 시장 반응: 18일(금) 밤 코스피200 야간선물 ▲1.16%(미국 3대 지수 사흘 연속 ▲, 나스닥 ▲1.92%·S&P500 ▲1.46%)
          + 주말 이슈: 18일(현지) 마러라고 한미 정상회담, 트럼프 '무역적자 900억달러(주장)·합의 못 하면 떠나야' — 발언 뒤 국내 증시 첫 거래일
          + 이번 주: 21일 수출(1~20일)·앤트로픽 나스닥100 편입, 23일(현지) PCE(예상 3.7%, 근원 3.3%), 25일 성탄절 휴장.
10-19(잠금화면 알림)·10-26(고정 투표판)·11-02(사진 공유)·11-09(채팅 목록)·11-16(위치 공유 지도)·11-23(그룹통화)·11-30(회비 요청 카드)·12-07(알람 카드)·12-14(신호등 스티커)와 다르게, 시소 스티커 구도로 새로 짰다.
흐름: 1 결론(▲1.16% + '신호는 <span style="color:#FF6B6B">▲</span>, 변수는 청구서') → 2 주말 사이 시장 반응(금요일 밤 미국) → 3 주말 이슈(마러라고 '청구서')
      → 4 비유(시소 — 무게추는 수출·외국인·PCE) → 5 공지(오늘 시나리오 3) → 6 이번 주 일정·마무리.
비유: 이번 주 시장 = 시소(한쪽 반등 신호, 한쪽 청구서), 이번 주 무게추 = 수출·외국인·PCE
      — 최근 14일 비유(신호등·음원 차트·체온계·손전등·높이뛰기·엑스레이·무지개·한파·얼음 등)와 다름(시소는 11-03 이후 처음).
숫자·사실은 posts/2026-12-21 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes teeter{0%{transform:rotate(0)}18%{transform:rotate(-11deg)}38%{transform:rotate(9deg)}56%{transform:rotate(-7deg)}74%{transform:rotate(5deg)}100%{transform:rotate(-3deg)}}
@keyframes sway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes flash{0%{opacity:0}12%{opacity:.5}100%{opacity:0}}
.teeter{transform-origin:50% 50%;animation:teeter 1.1s ease-out var(--d,0s) both, sway 1.6s ease-in-out calc(var(--d,0s) + 1.1s) infinite}
</style>"""

def fmsg(kind, text, d, side="l", mood="normal", w=860, size=40):
    """흐름 배치용 단톡방 메시지(좌표 없음)."""
    av = f'<div style="flex:none;width:96px;height:96px;border-radius:32px;background:#fff;border:4px solid {L};overflow:hidden">{face_svg(kind, mood)}</div>'
    nm = f'<div style="font-size:28px;margin:0 0 6px 4px;opacity:.75">{NAMES.get(kind, kind)}</div>' if side == "l" else ""
    bg = "#FFE36E" if side == "r" else "#fff"
    bubble = f'<div>{nm}<div style="background:{bg};border:4px solid {L};border-radius:26px;padding:14px 26px;font-size:{size}px;line-height:1.3">{text}</div></div>'
    inner = av + bubble if side == "l" else bubble + av
    return (f'<div class="a-rise" style="--d:{d}s;width:{w}px;display:flex;gap:16px;align-items:flex-start;'
            f'justify-content:{"flex-start" if side == "l" else "flex-end"}">{inner}</div>')

def nbox(k, v, color, d, w=400, vs=60):
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:#fff;border:4px solid {L};border-radius:24px;'
            f'padding:12px 16px;text-align:center;box-shadow:0 5px 0 rgba(0,0,0,.15)"><div style="font-size:32px">{k}</div>'
            f'<div style="font-size:{vs}px;line-height:1.15;color:{color}">{v}</div></div>')

def title(html, size=80, color=L, d=.1):
    return f'<div style="font-size:{size}px;line-height:1.15;text-align:center;color:{color}"><span class="punch" style="--d:{d}s">{html}</span></div>'

def seesaw(left, right, w=440, d=.2):
    """시소: 판자 양 끝에 라벨, 가운데 삼각 받침. 판자가 기우뚱 흔들린다(d초)."""
    return (f'<div style="position:relative;width:{w}px;height:{int(w*.62)}px">'
            f'<div class="teeter" style="--d:{d}s;position:absolute;left:0;right:0;top:{int(w*.16)}px;height:{int(w*.26)}px">'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:24px;background:#C98B5A;border:5px solid {L};border-radius:12px"></div>'
            f'<div style="position:absolute;left:0;bottom:30px">{left}</div>'
            f'<div style="position:absolute;right:0;bottom:30px">{right}</div></div>'
            f'<svg style="position:absolute;left:50%;margin-left:-60px;bottom:0" width="120" height="{int(w*.2)}" viewBox="0 0 120 90" preserveAspectRatio="none">'
            f'<path d="M60 6 L112 86 H8 Z" fill="#8A7B70" stroke="{L}" stroke-width="7" stroke-linejoin="round"/></svg></div>')

def tag(html, bg, size=40):
    return f'<div style="background:{bg};border:4px solid {L};border-radius:18px;padding:6px 14px;font-size:{size}px;line-height:1.15;text-align:center;white-space:nowrap">{html}</div>'

def sticker():
    sw = seesaw(tag("<span style='color:#E03131'>▲</span> 반등<br>신호", "#FFD0D0", 36), tag("📄<br>청구서", "#FFF3C4", 36), 380, .2)
    return (f'<div style="width:440px;box-sizing:border-box;background:#fff;border:6px solid {L};border-radius:34px;padding:16px 20px 22px;text-align:center;box-shadow:0 8px 0 rgba(0,0,0,.18)">'
            f'<div style="font-size:36px">⚖️ 월요일 첫 장은?</div>'
            f'<div style="display:flex;justify-content:center;margin-top:14px">{sw}</div></div>')

# 1 ── 결론 먼저: 0초에 숫자·결론·시소 스티커·놀란 별콩이(클로즈업)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 시소 기우뚱(.2) → 도장 쾅(.4) → '기우뚱!'(.55) → 별콩이 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 단톡방 · 12.21 MON", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🌙 금요일 밤 코스피200 야간선물</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲1.16%</span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">신호는 <span style="color:#FF6B6B">▲</span>, 변수는 <span style="color:#FFE36E">‘청구서’</span></div>
</div>
<div class="chat" style="left:44px;top:660px;width:982px;height:730px">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {crow(
      f'<div style="position:relative;width:330px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div style="animation:hop .6s ease-out .8s 1 both">{mascot("star", "surprised", "up")}</div>'
      f'{sfx("기우뚱!", 0, -110, 70, .55, -10, "#FFE36E")}</div>',
      f'<div style="position:relative;width:440px;height:470px">{sticker()}'
      f'{stamp("발언 뒤 첫 장", 30, 400, .4, -7).replace('style="', 'style="font-size:52px;', 1)}'
      f'</div>', gap=60, align="flex-end")}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .2s both"></div>
</div>
''', "#262B55"))

# 2 ── 주말 사이 시장 반응: 금요일 밤 미국
S[2] = (1, page(FX + f'''
{head("주말 사이, 시장은?", 2, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("star", "금요일 밤엔<br>무슨 일 있었어? 🤔", .1, "r", "surprised")}
    {fmsg("owl", "미국 3대 지수가<br><span style='color:#E03131'>사흘 연속</span> 올랐어!", .6, mood="happy")}
    {crow(nbox("나스닥", '<span class="thump" style="--d:1.4s">▲1.92%</span>', RED, 1.0, 380, 76),
          nbox("S&amp;P500", '<span class="thump" style="--d:1.6s">▲1.46%</span>', RED, 1.2, 380, 76), gap=40)}
    {fmsg("bamtol", "그래서 야간선물도 <span style='color:#E03131'>▲1.16%</span>!<br>미국 선물은 오늘 8시에 열려", 2.0)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 주말 이슈: 마러라고 '청구서'
S[3] = (1, page(FX + f'''
{head("주말 이슈 · 한미 정상회담", 3, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("owl", "18일(현지) <span style='color:#E8590C'>마러라고</span> 정상회담,<br>트럼프가 이렇게 말했어", .1)}
    {nbox("트럼프가 주장한 무역적자", '<span class="thump" style="--d:.9s">900억달러</span>', "#E8590C", .5, 600, 84)}
    <div class="a-pop" style="--d:1.2s;background:#FFF3C4;border:5px solid {L};border-radius:26px;padding:16px 34px;font-size:54px;line-height:1.25;text-align:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">📄 “합의 못 하면<br><b>떠나야 할 것</b>” <span style="font-size:36px">(주한미군)</span></div>
    {fmsg("bamtol", "AP는 무역적자를 줄이려는<br><b>협상 전술</b>로 봤어!", 1.9)}
  </div>
</div>
''', "#3A3468"))

# 4 ── 비유: 시소의 무게추
S[4] = (1, page(FX + f'''
{head("달떡이의 비유", 4, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("이번 주 시장은 <span style='color:#7B3FC4'>시소</span>!", 84)}
    {seesaw(tag("<span style='color:#E03131'>▲</span> 반등 신호<br><span style='font-size:30px'>야간선물 <span style=\'color:#E03131\'>▲1.16%</span></span>", "#FFD0D0", 42),
            tag("📄 청구서<br><span style='font-size:30px'>무역적자 압박</span>", "#FFF3C4", 42), 820, .4)}
    {crow(nbox("무게추 ①", "수출", "#7B3FC4", .9, 250, 56), nbox("무게추 ②", "외국인", "#7B3FC4", 1.1, 250, 56), nbox("무게추 ③", "PCE", "#7B3FC4", 1.3, 250, 56), gap=40)}
    {crow(chb("moon", "normal", "point", "", 220, 1.6, "a-sl", "squish"),
          rbub("어느 쪽으로 기울지는<br><b>이 무게추 셋</b>에 달렸어요", 1.8, "t-left", "font-size:44px"), gap=30)}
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
    {title("오늘 장 <span style='color:#E8590C'>체크 3</span>", 76)}
    {stack(crow3(1, "금요일 밤 신호가 이어질까", "야간선물 흐름이 이어지면 강한 출발 가능성", .5),
           crow3(2, "12월 1~20일 수출", "1~10일 반도체 <span style='color:#E03131'>▲243.8%</span> — 이어지면 정점 걱정 완화 분석", .95),
           crow3(3, "외국인 매도가 멈출까", "11거래일 연속 순매도 — 수급이 나아져야 반등 힘", 1.4), gap=22)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 브릿지경제, 파이낸셜뉴스, 디지털타임스, 이비엔</div>
''', "#FFE1CC"))

# 6 ── 마무리: 이번 주 일정 + 팔로우
def dcard(when, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;height:250px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{when}</div><div style="font-size:42px;line-height:1.2;text-align:center">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("이번 주 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("열쇠는 <span style='color:#E8590C'>수요일 밤 PCE</span>", 70, L, .1)}
    {crow(dcard("12/21 월", "수출<br>앤트로픽 편입", .25), dcard("12/23 수 밤", "미국 PCE<br>예상 3.7%", .4, True), dcard("12/25 금", "성탄절<br>한·미 휴장", .55), gap=40)}
    {crow(chb("star", "happy", "wave", "", 230, .7, "a-sl", "hop"),
          rbub("내일 아침 8시에<br><b>또 톡할게요!</b>", .9, "t-left", "font-size:46px"),
          chb("owl", "happy", "wave", "", 230, .8, "a-sr", "squish"), gap=24)}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.1s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.2s">한국시간 기준 · 출처: 서울경제, 아시아경제, 디지털타임스, 이데일리, 이비엔<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.4, 1.5), 3: (4.4, 1.5), 4: (4.2, 1.5), 5: (4.0, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "msg", .6), (1, .1, "whoosh", .4), (1, .2, "boing", .7), (1, .4, "thud", 1), (1, .55, "sparkle", .5), (1, .8, "boing", .6), (1, 1.2, "ding", .5),
 (2, .05, "whoosh", .5), (2, .1, "msg", .7), (2, .6, "msg", .7), (2, 1.0, "pop", .6), (2, 1.2, "pop", .6), (2, 1.4, "sparkle", .4), (2, 2.0, "msg", .6), (2, 2.1, "ding", .4),
 (3, .05, "whoosh", .5), (3, .1, "msg", .7), (3, .5, "pop", .6), (3, .9, "thud", .6), (3, 1.2, "tension", .5), (3, 1.9, "msg", .6), (3, 2.0, "ding", .4),
 (4, .05, "whoosh", .5), (4, .1, "thud", .7), (4, .4, "boing", .6), (4, .9, "pop", .5), (4, 1.1, "pop", .5), (4, 1.3, "pop", .5), (4, 1.6, "boing", .5), (4, 1.8, "pop", .6),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .1, "thud", .5), (6, .25, "pop", .5), (6, .4, "pop", .5), (6, .55, "pop", .5), (6, .9, "msg", .7), (6, 1.1, "jingle", .9),
]
