"""2026-12-28 릴스 · 밤사이 단톡방(chat) v11 — 장면 1 '단톡방 속 카드 패 스티커 — 펼쳐진 두 장(서명 예고·단호한 대응) 옆에서 뒤집힌 한 장(?)이 들썩이며 흔들림 + 첫 시험대 도장 + 두근!' 새 구도, col·crow 정렬 (검수 전).
그날 상황: 월요일 고정 — 주말 이슈: 24일(현지) 트럼프 칩 수출통제법 '서명' 예고(美 하원 21일 331대 0) → 서울 장 마감 뒤 나와 28일이 국내 반도체 첫 반영,
          25일 중국 외교부 '단호한 대응', 27일 중국 상무부 대미 무역장벽 조사 2건 결론·발표 보류 + 주말 사이 시장 반응: 27일(일) 사우디 증시 ▼0.7%(후티 공격·유조선 피격)
          + 이번 주: 28일 배당 막차·29일 배당락·30일 폐장·31일 새벽 FOMC 의사록·1월 4일 오전 10시 새해 첫 거래.
10-19(잠금화면 알림)·10-26(고정 투표판)·11-02(사진 공유)·11-09(채팅 목록)·11-16(위치 공유 지도)·11-23(그룹통화)·11-30(회비 요청 카드)·12-07(알람 카드)·12-14(신호등 스티커)·12-21(시소 스티커)와 다르게, 카드 패 스티커 구도로 새로 짰다.
흐름: 1 결론(331 : 0 + '서명 예고 뒤 오늘이 첫 시험대') → 2 주말 이슈(서명 예고·첫 반영) → 3 주말 사이 시장 반응(사우디 ▼0.7%, 선물 8시)
      → 4 비유(중국이 쥔 카드 — 펼친 카드·뒤집힌 카드) → 5 공지(오늘 시나리오 3) → 6 이번 주 일정·마무리.
비유: 중국의 대응 = 손에 쥔 카드 패(‘단호한 대응’은 펼쳤고, 무역장벽 조사 결과는 아직 뒤집어 둔 카드)
      — 최근 14일 비유(시소·엘리베이터·심전도·용수철·쿠키·언박싱·풍향계·썰물·무지개·한파·신호등 등)와 다름.
숫자·사실은 posts/2026-12-28 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes flip{0%{transform:rotateY(0)}30%{transform:rotateY(60deg)}55%{transform:rotateY(-20deg)}75%{transform:rotateY(25deg)}100%{transform:rotateY(0)}}
@keyframes jitter{0%,100%{transform:translateY(0) rotate(8deg)}50%{transform:translateY(-14px) rotate(12deg)}}
@keyframes flash{0%{opacity:0}12%{opacity:.5}100%{opacity:0}}
.flip{animation:flip .9s ease-out var(--d,0s) both, jitter .7s ease-in-out calc(var(--d,0s) + .9s) infinite}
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


def tag(html, bg, size=40):
    return f'<div style="background:{bg};border:4px solid {L};border-radius:18px;padding:6px 14px;font-size:{size}px;line-height:1.15;text-align:center;white-space:nowrap">{html}</div>'

def pcard(top, main, w=150, rot=0, bg="#fff", d=0, cls="a-pop", fs=34):
    """펼친 카드(앞면): 위 작은 글, 가운데 큰 글."""
    h = int(w * 1.4)
    return (f'<div class="{cls}" style="--d:{d}s;flex:none;width:{w}px;height:{h}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:20px;'
            f'transform:rotate({rot}deg);box-shadow:0 6px 0 rgba(0,0,0,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:8px;color:{L}">'
            f'<div style="font-size:{int(fs*.7)}px;color:#6B5A50;line-height:1.1;text-align:center">{top}</div>'
            f'<div style="font-size:{fs}px;line-height:1.15;text-align:center">{main}</div></div>')

def back(w=150, d=.15, label="?"):
    """뒤집힌 카드(뒷면): 줄무늬 + 물음표, 들썩이며 흔들린다."""
    h = int(w * 1.4)
    return (f'<div style="flex:none;width:{w}px;height:{h}px;perspective:600px"><div class="flip" style="--d:{d}s;width:100%;height:100%;box-sizing:border-box;'
            f'background:repeating-linear-gradient(45deg,#7B3FC4 0 14px,#9A63DA 14px 28px);border:5px solid {L};border-radius:20px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.18);display:flex;align-items:center;justify-content:center">'
            f'<div style="width:{int(w*.62)}px;height:{int(w*.62)}px;border-radius:50%;background:#FFE36E;border:5px solid {L};font-size:{int(w*.46)}px;line-height:1;display:flex;align-items:center;justify-content:center;color:{L}">{label}</div></div></div>')

def hand(w=150, d=.15):
    return crow(pcard("트럼프", "서명<br>예고", w, -10, "#FFD0D0", 0, ""), pcard("중국", "단호한<br>대응", w, 0, "#FFF3C4", 0, ""), back(w, d), gap=14, align="center")

def sticker():
    return (f'<div style="width:560px;box-sizing:border-box;background:#fff;border:6px solid {L};border-radius:34px;padding:16px 20px 26px;text-align:center;box-shadow:0 8px 0 rgba(0,0,0,.18)">'
            f'<div style="font-size:36px">🃏 남은 한 장은?</div>'
            f'<div style="display:flex;justify-content:center;margin-top:18px">{hand(150, .15)}</div></div>')

# 1 ── 결론 먼저: 0초에 숫자·결론·카드 패 스티커·놀란 별콩이(클로즈업)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 뒤집힌 카드 들썩(.15) → 화면 번쩍(.2) → 도장 쾅(.4) → '두근!'(.55) → 별콩이 통통(.8)
S[1] = (1, page(FX + f"""
{head("밤사이 단톡방 · 12.28 MON", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🇺🇸 美 하원 칩 수출통제법 표결</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FFE36E;-webkit-text-stroke:11px {L};paint-order:stroke fill">331 : 0</span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">서명 예고 뒤 <span style="color:#FFE36E">오늘이 첫 시험대</span></div>
</div>
<div class="chat" style="left:44px;top:660px;width:982px;height:730px">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {crow(
      f'<div style="position:relative;width:300px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div style="animation:hop .6s ease-out .8s 1 both">{mascot("star", "surprised", "up")}</div>'
      f'{sfx("두근!", 0, -110, 70, .55, -10, "#FFE36E")}</div>',
      f'<div style="position:relative;width:560px;height:420px">{sticker()}'
      f'{stamp("첫 시험대", 150, 360, .4, -7).replace('style="', 'style="font-size:52px;', 1)}'
      f'</div>', gap=40, align="flex-end")}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .2s both"></div>
</div>
""", "#262B55"))

# 2 ── 주말 이슈: 서명 예고 → 오늘 첫 반영
S[2] = (1, page(FX + f"""
{head("주말 이슈 · 칩 수출통제법", 2, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("owl", "24일(현지) 트럼프가<br>칩 규제법에 <b>“서명하겠다”</b>고 했어", .1)}
    {nbox("美 하원 표결 · 21일(현지)", '<span class="thump" style="--d:.9s">331 : 0</span>', "#E8590C", .5, 600, 84)}
    {fmsg("star", "근데 왜 오늘이<br>첫 반응이야? 🤔", 1.2, "r", "surprised")}
    {fmsg("bamtol", "서울 장이 끝난 뒤 나온 말이고<br>25일은 쉬었거든. <b>오늘 처음 반영!</b>", 1.8)}
  </div>
</div>
""", "#2B3060"))

# 3 ── 주말 사이 시장 반응
S[3] = (1, page(FX + f"""
{head("주말 사이, 시장은?", 3, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("star", "주말엔 시장이<br>다 쉬었지? 😴", .1, "r", "normal")}
    {fmsg("owl", "일요일에도 여는 <b>중동 증시</b>가 있어!", .6, mood="happy")}
    {nbox("27일(일) 사우디 증시", '<span class="thump" style="--d:1.4s">▼0.7%</span>', BLUE, 1.0, 600, 96)}
    {fmsg("bamtol", "후티 공격·유조선 피격이 겹쳤어.<br>미국 선물은 <b>오늘 오전 8시</b>에 열려", 1.9)}
  </div>
</div>
""", "#3A3468"))

# 4 ── 비유: 중국이 쥔 카드 패
S[4] = (1, page(FX + f"""
{head("달떡이의 비유", 4, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("중국 손에 쥔 <span style='color:#7B3FC4'>카드 패</span>", 80)}
    {crow(pcard("25일 · 외교부", "“단호한<br>대응”", 250, -4, "#FFF3C4", .4, "a-pop", 50),
          back(250, .8),
          gap=60)}
    {crow(tag("27일 · 무역장벽 조사 2건 결론", "#fff", 38), tag("결과는 <b>보류</b>", "#E9DDFB", 38), gap=20)}
    {crow(chb("moon", "normal", "point", "", 220, 1.4, "a-sl", "squish"),
          rbub("뒤집힌 카드를 <b>언제 펼칠지</b>가<br>이번 주 변수예요", 1.6, "t-left", "font-size:44px"), gap=30)}
  </div>
</div>
""", "#4A3E78"))

# 5 ── 공지: 오늘 시나리오 3
def crow3(i, t, s, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:880px;height:150px;box-sizing:border-box;background:#fff;border:4px solid {L};border-radius:24px;'
            f'display:flex;align-items:center;gap:22px;padding:0 26px;box-shadow:0 5px 0 rgba(0,0,0,.12)">'
            f'<div style="flex:none;width:80px;height:80px;border-radius:50%;background:#FFB27F;border:4px solid {L};font-size:48px;display:flex;align-items:center;justify-content:center">{i}</div>'
            f'<div><div style="font-size:48px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50;line-height:1.35">{s}</div></div></div>')
S[5] = (1, page(FX + f"""
{head("📌 단톡방 공지", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="abs" style="left:0;right:0;top:0;height:90px;background:#FFE36E;border-bottom:4px solid {L};font-size:40px;line-height:90px;padding-left:34px">📌 공지 · 밤톨이 · 오늘 한국장</div>
  <div class="col" style="top:90px;bottom:0">
    {title("오늘 장 <span style='color:#E8590C'>체크 3</span>", 76)}
    {stack(crow3(1, "반도체, 서명 예고 첫 반영", "중국 맞대응이 겹치면 반도체·소부장 부담 가능성", .5),
           crow3(2, "오늘이 배당 막차", "오늘까지 사야 12월 결산배당 · 내일 배당락", .95),
           crow3(3, "외국인이 돌아올까", "지난주 순매도 — 매수로 돌아서야 반등 힘", 1.4), gap=22)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 이슈온, 마켓잉크, 파이낸셜뉴스, 아시아경제, 서울파이낸스</div>
""", "#FFE1CC"))

# 6 ── 마무리: 이번 주 일정 + 팔로우
def dcard(when, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;height:250px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{when}</div><div style="font-size:42px;line-height:1.2;text-align:center">{t}</div></div>')
S[6] = (1, page(FX + f"""
{head("이번 주 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("올해 남은 장은 <span style='color:#E8590C'>사흘</span>", 70, L, .1)}
    {crow(dcard("12/28 월", "배당 막차<br>반도체 첫 반응", .25), dcard("12/30 수", "올해 폐장<br>밤 FOMC 의사록", .4, True), dcard("1/4 월", "새해 첫 거래<br>오전 10시", .55), gap=40)}
    {crow(chb("star", "happy", "wave", "", 230, .7, "a-sl", "hop"),
          rbub("내일 아침 8시에<br><b>또 톡할게요!</b>", .9, "t-left", "font-size:46px"),
          chb("owl", "happy", "wave", "", 230, .8, "a-sr", "squish"), gap=24)}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.1s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.2s">의사록 한국시간 31일 새벽 4시 · 출처: 파이낸셜뉴스, 더페어, SBS Biz<br>정보 제공용이며 투자 권유가 아닙니다</div>
""", "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.4, 1.5), 3: (4.4, 1.5), 4: (4.0, 1.5), 5: (4.0, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "msg", .6), (1, .1, "whoosh", .4), (1, .15, "shutter", .5), (1, .4, "thud", 1), (1, .55, "tension", .5), (1, .8, "boing", .6), (1, 1.2, "ding", .5),
 (2, .05, "whoosh", .5), (2, .1, "msg", .7), (2, .5, "pop", .6), (2, .9, "thud", .6), (2, 1.2, "msg", .7), (2, 1.8, "msg", .6), (2, 1.9, "ding", .4),
 (3, .05, "whoosh", .5), (3, .1, "msg", .7), (3, .6, "msg", .7), (3, 1.0, "pop", .6), (3, 1.4, "blip_down", .6), (3, 1.9, "msg", .6),
 (4, .05, "whoosh", .5), (4, .1, "thud", .7), (4, .4, "pop", .6), (4, .8, "question", .6), (4, 1.4, "boing", .5), (4, 1.6, "pop", .6),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .1, "thud", .5), (6, .25, "pop", .5), (6, .4, "pop", .5), (6, .55, "pop", .5), (6, .9, "msg", .7), (6, 1.1, "jingle", .9),
]
