"""2026-12-14 릴스 · 밤사이 단톡방(chat) v9 — 장면 1 '단톡방 속 보행 신호등 스티커 — 빨간불 → 초록불로 바뀌며 깜빡 + 반등 신호 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 월요일 고정 — 주말 사이 시장 반응: 11일(금) 밤 코스피200 야간선물 ▲1.99%(필라델피아 반도체 ▲4.24%·마이크론 ▲6.62%, 낮 코스피 ▼5.36%)
          + 주말 이슈: 시진핑 13일(현지) 마이애미 도착, 15일(현지) 트럼프 만찬(올해 4번째), 무역 휴전 내년 1월 만료
          + 이번 주: 오라클 실적(한국시간 15일 아침)·미국 PPI(15일, 예상 5.8%)·마이크론(18일).
10-19(잠금화면 알림)·10-26(고정 투표판)·11-02(사진 공유)·11-09(채팅 목록)·11-16(위치 공유 지도)·11-23(그룹통화)·11-30(회비 요청 카드)·12-07(알람 카드)와 다르게, 신호등 스티커 구도로 새로 짰다.
흐름: 1 결론(▲1.99% + '반등 신호, 초록불 켜졌다') → 2 주말 사이 시장 반응(금요일 밤 반도체) → 3 비유(초록불이어도 좌우 살피기 — 오라클·PPI, 같이 건널 외국인)
      → 4 주말 이슈(시진핑·트럼프 만찬) → 5 공지(오늘 시나리오 3) → 6 이번 주 일정·마무리.
비유: 반등 신호 = 보행 신호등 초록불, 이번 주 이벤트 = 건너기 전 좌우에서 오는 차(오라클 실적·미국 PPI), 외국인 = 같이 건널 친구
      — 최근 14일 비유(얼음·한파·반반 피자·공사장·번지점프·재활·이사 취소·편의점·소나기·우박·자물쇠·단골손님·울타리 구멍 등)와 다름.
숫자·사실은 posts/2026-12-14 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes redoff{0%,30%{opacity:1}45%,100%{opacity:.18}}
@keyframes greenon{0%,30%{opacity:.18}45%{opacity:1}60%{opacity:.5}75%,100%{opacity:1}}
@keyframes flash{0%{opacity:0}12%{opacity:.6}100%{opacity:0}}
@keyframes glow{0%{opacity:0;transform:scale(.6)}30%{opacity:.9}100%{opacity:0;transform:scale(1.6)}}
@keyframes carL{from{transform:translateX(-60px)}to{transform:translateX(0)}}
@keyframes carR{from{transform:translateX(60px)}to{transform:translateX(0)}}
.redoff{animation:redoff 1s linear var(--d,0s) both}
.greenon{animation:greenon 1s linear var(--d,0s) both}
.glow{position:absolute;border:8px solid #5BE38C;border-radius:50%;animation:glow .7s ease-out var(--d,0s) 2 both}
.carL{animation:carL .6s ease-out var(--d,0s) both}
.carR{animation:carR .6s ease-out var(--d,0s) both}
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

def nbox(k, v, color, d, w=400, vs=60):
    return (f'<div class="a-pop" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:#fff;border:4px solid {L};border-radius:24px;'
            f'padding:12px 16px;text-align:center;box-shadow:0 5px 0 rgba(0,0,0,.15)"><div style="font-size:32px">{k}</div>'
            f'<div style="font-size:{vs}px;line-height:1.15;color:{color}">{v}</div></div>')

def title(html, size=80, color=L, d=.1):
    return f'<div style="font-size:{size}px;line-height:1.15;text-align:center;color:{color}"><span class="punch" style="--d:{d}s">{html}</span></div>'

def walker(color):
    # 보행 신호 사람 모양(오리지널 단순 도형)
    return (f'<circle cx="0" cy="-30" r="13" fill="{color}"/>'
            f'<path d="M0 -14 L0 18 M0 18 L-14 44 M0 18 L14 44 M0 -6 L-16 12 M0 -6 L16 12" stroke="{color}" stroke-width="10" stroke-linecap="round"/>')

def signal(s=300, d=.3):
    """보행 신호등: 위 빨간불이 꺼지고 아래 초록불이 켜진다(d초)."""
    return (f'<svg viewBox="0 0 200 330" width="{s}" overflow="visible">'
            f'<rect x="88" y="300" width="24" height="40" fill="#8A7B70" stroke="{L}" stroke-width="5"/>'
            f'<rect x="20" y="10" width="160" height="296" rx="30" fill="#3B3550" stroke="{L}" stroke-width="8"/>'
            f'<g class="redoff" style="--d:{d - .3}s"><circle cx="100" cy="85" r="56" fill="#FF5A5F" stroke="{L}" stroke-width="5"/>'
            f'<g transform="translate(100 88)">{walker("#7A1E22")}</g></g>'
            f'<g class="greenon" style="--d:{d - .3}s"><circle cx="100" cy="228" r="56" fill="#5BE38C" stroke="{L}" stroke-width="5"/>'
            f'<g transform="translate(100 231)">{walker("#145A32")}</g></g></svg>')

def sticker():
    return (f'<div style="position:relative;width:440px;height:520px">'
            f'<div class="glow" style="left:110px;top:250px;width:220px;height:220px;--d:.3s"></div>'
            f'<div style="width:440px;box-sizing:border-box;background:#fff;border:6px solid {L};border-radius:34px;padding:16px 20px 20px;text-align:center;box-shadow:0 8px 0 rgba(0,0,0,.18)">'
            f'<div style="font-size:36px">🚦 금요일 밤 신호</div>'
            f'<div style="display:flex;justify-content:center;margin-top:8px">{signal(250, .3)}</div>'
            f'</div></div>')

# 1 ── 결론 먼저: 0초에 숫자·결론·신호등 스티커·놀란 별콩이(클로즈업)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 빨간불 꺼지고 초록불 켜짐·빛 파동(.3) → 도장 쾅(.4) → '깜빡!'(.55) → 별콩이 통통(.8)
S[1] = (1, page(FX + f'''
{head("밤사이 단톡방 · 12.14 MON", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🌙 금요일 밤 코스피200 야간선물</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲1.99%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">반등 신호, <span style="color:#5BE38C">초록불 켜졌다</span></div>
</div>
<div class="chat" style="left:44px;top:660px;width:982px;height:730px">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {crow(
      f'<div style="position:relative;width:330px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div style="animation:hop .6s ease-out .8s 1 both">{mascot("star", "surprised", "up")}</div>'
      f'{sfx("깜빡!", 20, -110, 72, .55, -10, "#5BE38C")}</div>',
      f'<div style="position:relative;width:440px;height:520px">{sticker()}'
      f'{stamp("반등 신호", 40, 430, .4, -8).replace('style="', 'style="font-size:56px;', 1)}'
      f'</div>', gap=60, align="flex-end")}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .3s both"></div>
</div>
''', "#262B55"))

# 2 ── 주말 사이 시장 반응: 서울 마감 뒤 금요일 밤
S[2] = (1, page(FX + f'''
{head("주말 사이, 시장은?", 2, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("star", "금요일 낮엔 코스피<br><span style='color:#2F6BD8'>▼5.36%</span> 빠졌잖아 😢", .1, "r", "teary")}
    {fmsg("owl", "서울 장 끝난 <span style='color:#E8590C'>금요일 밤</span>,<br>미국 반도체가 반등했어!", .6, mood="happy")}
    {crow(nbox("필라델피아 반도체", '<span class="thump" style="--d:1.4s">▲4.24%</span>', RED, 1.0, 420, 72),
          nbox("마이크론", '<span class="thump" style="--d:1.6s">▲6.62%</span>', RED, 1.2, 380, 72), gap=40)}
    {fmsg("bamtol", "그래서 야간선물도 <span style='color:#E03131'>▲1.99%</span>!<br>미국 선물은 오늘 8시에 열려", 2.0, mood="normal")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 비유: 초록불이어도 좌우 살피기
def car(label, color, cls, d):
    return (f'<div class="{cls}" style="--d:{d}s;display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'<svg viewBox="0 0 200 110" width="260" overflow="visible">'
            f'<path d="M20 70 L40 30 H150 L176 70 Z" fill="{color}" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="8" y="66" width="184" height="30" rx="12" fill="{color}" stroke="{L}" stroke-width="7"/>'
            f'<rect x="58" y="40" width="40" height="26" rx="4" fill="#BFE0FF" stroke="{L}" stroke-width="4"/>'
            f'<rect x="106" y="40" width="40" height="26" rx="4" fill="#BFE0FF" stroke="{L}" stroke-width="4"/>'
            f'<circle cx="52" cy="98" r="15" fill="#3B3550" stroke="{L}" stroke-width="5"/><circle cx="150" cy="98" r="15" fill="#3B3550" stroke="{L}" stroke-width="5"/></svg>'
            f'<div style="background:#fff;border:4px solid {L};border-radius:18px;padding:8px 18px;font-size:42px;line-height:1.2;text-align:center">{label}</div></div>')
S[3] = (1, page(FX + f'''
{head("달떡이의 비유", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("초록불이어도<br><span style='color:#E8590C'>좌우는 살피기!</span>", 80)}
    {crow(car("오라클 실적<br><span style='font-size:32px'>내일 아침</span>", "#FFB27F", "carL", .5),
          f'<div class="a-pop" style="--d:.3s">{signal(210, .3)}</div>',
          car("미국 PPI<br><span style='font-size:32px'>예상 5.8%</span>", "#9AD0F5", "carR", .8), gap=26)}
    {crow(chb("moon", "worried", "point", "", 230, 1.2, "a-sl", "squish"),
          rbub("같이 건널 친구 <b>외국인</b>,<br>지난주 <b>5조원 넘게</b> 팔았어요", 1.4, "t-left", "font-size:44px"), gap=30)}
  </div>
</div>
''', "#30366E"))

# 4 ── 주말 이슈: 미·중 정상
S[4] = (1, page(FX + f'''
{head("주말 이슈", 4, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("owl", "시진핑이 13일(현지)<br><span style='color:#E8590C'>마이애미</span>에 도착했어 ✈️", .1, mood="normal")}
    {crow(nbox("트럼프와 만찬", '<span class="thump" style="--d:.9s">15일</span>', "#E8590C", .5, 380, 72),
          nbox("올해 만남", '<span class="thump" style="--d:1.1s">4번째</span>', "#E8590C", .7, 380, 72), gap=40)}
    {fmsg("star", "무슨 얘기 해? 🤔", 1.3, "r", "surprised")}
    {fmsg("bamtol", "내년 1월 끝나는 <b>무역 휴전</b> 연장,<br>AI 반도체 규제가 거론돼!", 1.8, mood="normal")}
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
    {title("반등 신호, <span style='color:#E8590C'>외국인</span>, 눈치 보기", 70)}
    {stack(crow3(1, "금요일 밤 반도체 반등", "야간선물 흐름이 이어지면 반도체 반등 시도 가능성", .5),
           crow3(2, "외국인이 돌아올까", "매도가 멈춰야 반등이 이어질 수 있다는 분석", .95),
           crow3(3, "오라클·PPI 앞 눈치 보기", "결과 전까지 관망 속 변동성 가능성", 1.4), gap=22)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 이데일리, 시사저널e, 한국경제TV, 아주경제</div>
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
    {title("첫 시험은 <span style='color:#E8590C'>내일 아침 오라클</span>", 66, L, .1)}
    {crow(dcard("12/15 화", "오라클<br>미국 PPI", .25, True), dcard("12/17 목", "ECB<br>영란은행", .4), dcard("12/18 금", "마이크론<br>일본은행", .55), gap=40)}
    {crow(chb("star", "happy", "wave", "", 230, .7, "a-sl", "hop"),
          rbub("내일 아침 8시에<br><b>또 톡할게요!</b>", .9, "t-left", "font-size:46px"),
          chb("owl", "happy", "wave", "", 230, .8, "a-sr", "squish"), gap=24)}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.1s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.2s">한국시간 기준 · 출처: 이데일리, 시사저널e, 서울경제, 파이낸셜뉴스, SBS, 뉴스1, 로이터<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.4, 1.5), 3: (4.0, 1.5), 4: (4.2, 1.5), 5: (4.0, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "msg", .6), (1, .1, "whoosh", .4), (1, .3, "beep", .7), (1, .4, "thud", 1), (1, .55, "sparkle", .5), (1, .8, "boing", .6), (1, 1.2, "ding", .5),
 (2, .05, "whoosh", .5), (2, .1, "msg", .7), (2, .6, "msg", .7), (2, 1.0, "pop", .6), (2, 1.2, "pop", .6), (2, 1.4, "sparkle", .4), (2, 2.0, "msg", .6), (2, 2.1, "ding", .4),
 (3, .05, "whoosh", .5), (3, .1, "thud", .7), (3, .3, "beep", .5), (3, .5, "honk", .5), (3, .8, "honk", .5), (3, 1.2, "boing", .5), (3, 1.4, "pop", .6),
 (4, .05, "whoosh", .5), (4, .1, "msg", .7), (4, .5, "pop", .6), (4, .7, "pop", .6), (4, 1.3, "msg", .6), (4, 1.4, "question", .4), (4, 1.8, "msg", .6),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .1, "thud", .5), (6, .25, "pop", .5), (6, .4, "pop", .5), (6, .55, "pop", .5), (6, .9, "msg", .7), (6, 1.1, "jingle", .9),
]
