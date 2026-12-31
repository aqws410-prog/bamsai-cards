"""2027-01-01 릴스 · 밤사이 단톡방(chat) v12 — 장면 1 '주유소 가격판 스티커 — 단톡방에 올라온 주유소 기둥 간판의 숫자판이 한 칸씩 휙휙 뒤집혀 90.33으로 바뀌고 빨간 ▲ 화살표가 튀어 오름 + 급등 도장 + 쑥! + 놀란 별콩이' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "이란 공습설에 유가 7% 급등, 뉴욕 마지막 날은?" — 12/31(현지) NYT의 美 이란 추가 공습 검토 보도 → 브렌트유 ▲7.13%·WTI ▲5.91%, 10년물 5.20%,
          구리 관세 15% 발효(1/1)가 겹쳐 3대 지수 나흘째 하락(▼0.88~0.96%), 그래도 1년 S&P500 ▲6.1%.
          → 첫 칸(큰 지표 발표: 발표된 지표 없음) 해당 없음, 둘째 칸(표지가 '왜'가 아닌 '마지막 날은?') 아님,
            셋째 칸(원인 여러 개 섞인 결과: 유가·금리·구리 관세) 1순위 recipe(12-29)는 최근 3일 사용 → 2순위 chat(마지막 12-28, 최근 3일 12-29 recipe·12-30 ranking·12-31 news 미사용).
10-19(잠금화면 알림)·10-26(고정 투표판)·11-02(사진 공유)·11-09(채팅 목록)·11-16(위치 공유 지도)·11-23(그룹통화)·11-30(회비 요청 카드)·12-07(알람 카드)·12-14(신호등)·12-21(시소)·12-28(카드 패)와 다르게, 주유소 가격판 스티커 구도로 새로 짰다.
흐름: 1 결론(브렌트유 ▲7.13% + '뉴욕은 나흘째 하락') → 2 속보 공유(NYT 이란 추가 공습 검토, 결정 전, 브렌트 90.33·WTI 80.87)
      → 3 성적표(3대 지수 ▼, 나흘째, 1년 S&P500 ▲6.1%) → 4 비유(가격판이 바뀌면 줄줄이: 기름값 → 물가 걱정 → 금리 5.20% → 주식 부담)
      → 5 공지(서울은 휴장, 코스피 30일 5,177.80·1년 ▲22.9% + 새해 첫 거래 체크 3) → 6 마무리(1/4 한·미 새해 첫 거래, 새해 인사).
비유: 유가 = 주유소 가격판 — 가격판 숫자가 바뀌면 동네 물가표가 줄줄이 바뀌고(물가 걱정) 금리가 오르고 주식이 무거워진다.
      최근 14일 비유(봉인 회의록·열기구·커피·카드 패·풍향계·썰물·언박싱·쿠키 오븐·용수철·심전도·엘리베이터·시소·무지개·엑스레이)와 다름.
숫자·사실은 posts/2027-01-01 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes tileFlip{0%{transform:rotateX(90deg)}60%{transform:rotateX(-15deg)}100%{transform:rotateX(0)}}
@keyframes arrowUp{0%{transform:translateY(80px) scale(.4);opacity:0}60%{transform:translateY(-16px) scale(1.15);opacity:1}100%{transform:none;opacity:1}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes flash{0%{opacity:0}12%{opacity:.5}100%{opacity:0}}
.tile{display:inline-block;animation:tileFlip .32s ease-out var(--d,0s) both;transform-origin:50% 50%}
.arrowup{animation:arrowUp .45s cubic-bezier(.3,1.4,.5,1) var(--d,0s) both}
.arrowup>div{animation:bob .8s ease-in-out infinite}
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


def tiles(txt, d0=.1, step=.08, fs=78):
    """숫자판: 한 칸씩 뒤집히며 바뀐다."""
    out = []
    for i, c in enumerate(txt):
        if c == ".":
            out.append(f'<span style="font-size:{fs}px;color:#FFE36E;padding:0 2px">.</span>')
        else:
            out.append(f'<span class="tile" style="--d:{d0 + i * step:.2f}s;width:{int(fs * .72)}px;height:{int(fs * 1.12)}px;margin:0 3px;background:#1E2A22;'
                       f'border:4px solid {L};border-radius:10px;color:#FFE36E;font-size:{fs}px;line-height:{int(fs * 1.12) - 8}px;text-align:center">{c}</span>')
    return f'<div style="display:flex;align-items:center;justify-content:center;perspective:500px">{"".join(out)}</div>'


def pricesign(w=520):
    """주유소 기둥 간판: 숫자판(90.33)이 휙휙 뒤집히고 ▲가 튀어 오른다."""
    return (f'<div style="width:{w}px;display:flex;flex-direction:column;align-items:center">'
            f'<div style="width:{w}px;box-sizing:border-box;background:#2F8F5B;border:6px solid {L};border-radius:30px;padding:14px 18px 20px;'
            f'box-shadow:0 8px 0 rgba(0,0,0,.2);text-align:center;color:#fff">'
            f'<div style="font-size:40px;line-height:1.2">⛽ 오늘의 기름값</div>'
            f'<div style="margin-top:10px;background:#16301F;border:4px solid {L};border-radius:18px;padding:12px 8px">'
            f'<div style="font-size:30px;color:#CFE8D8;margin-bottom:8px">브렌트유 · 배럴당(달러)</div>'
            f'<div style="display:flex;align-items:center;justify-content:center;gap:14px">{tiles("90.33", .1, .08, 74)}'
            f'<div class="arrowup" style="--d:.45s"><div style="font-size:80px;line-height:1;color:{RED};-webkit-text-stroke:4px {L};paint-order:stroke fill">▲</div></div></div>'
            f'</div></div>'
            f'<div style="width:36px;height:70px;background:#8A7A6A;border:5px solid {L};border-top:none"></div></div>')


def chain(icon, t, d, bg="#fff"):
    return (f'<div class="a-pop" style="--d:{d}s;width:180px;height:220px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;color:{L}">'
            f'<div style="font-size:70px;line-height:1">{icon}</div><div style="font-size:34px;line-height:1.15;text-align:center">{t}</div></div>')


ARW = lambda d: f'<div class="a-fade" style="--d:{d}s;font-size:50px;color:{L}">→</div>'

# 1 ── 결론 먼저: 0초에 숫자·결론·가격판 스티커·놀란 별콩이(클로즈업)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 숫자판 휙휙(.1~.42) → 화면 번쩍(.2) → ▲ 튀어 오름(.45) → 도장 쾅(.55) → '쑥!'(.7) → 별콩이 통통(.85)
S[1] = (1, page(FX + f"""
{head("밤사이 단톡방 · 01.01 FRI", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">🛢 이란 공습설에 브렌트유</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF8A8F;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲7.13%</span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">뉴욕은 <span style="color:#7FB2FF">나흘째 하락</span> 마감</div>
</div>
<div class="chat" style="left:44px;top:660px;width:982px;height:730px">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {crow(
      f'<div style="position:relative;width:300px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div style="animation:hop .6s ease-out .85s 1 both">{mascot("star", "surprised", "up")}</div>'
      f'{sfx("쑥!", 10, -100, 76, .7, -10, "#FFE36E")}</div>',
      f'<div style="position:relative;width:520px">{pricesign(520)}'
      f'{stamp("급등", 360, 330, .55, -8).replace('style="', 'style="font-size:56px;', 1)}'
      f'</div>', gap=50, align="flex-end")}
  </div>
  <div class="abs" style="left:0;right:0;top:0;bottom:0;background:#fff;animation:flash .4s ease-out .2s both"></div>
</div>
""", "#262B55"))

# 2 ── 속보 공유: 이란 추가 공습 검토 보도
S[2] = (1, page(FX + f"""
{head("속보 공유 · 기름값이 왜?", 2, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("owl", "뉴욕타임스 보도 🚨<br>美, 이란 <b>추가 공습 검토</b>", .1, mood="worried")}
    {crow(nbox("브렌트유", '<span class="thump" style="--d:.9s">▲7.13%</span>', RED, .5, 400, 80),
          nbox("WTI", '<span class="thump" style="--d:1.0s">▲5.91%</span>', RED, .6, 400, 80), gap=40)}
    {fmsg("star", "그럼 진짜 공습하는 거야? 😨", 1.3, "r", "surprised")}
    {fmsg("bamtol", "<b>최종 결정은 아직</b>이래.<br>브렌트유는 배럴당 90.33달러!", 1.9)}
  </div>
</div>
""", "#2B3060"))

# 3 ── 성적표: 마지막 날 나흘째 하락, 그래도 1년은 플러스
S[3] = (1, page(FX + f"""
{head("뉴욕 마지막 날 성적표", 3, "#F6EEE4")}
<div class="chat a-pop" style="left:44px;top:200px;width:982px;height:1180px;--d:0s">
  <div class="top">💬 밤사이 단톡방 (4)</div>
  <div class="col" style="top:84px;bottom:0">
    {fmsg("star", "주식은 어떻게 끝났어?", .1, "r")}
    {crow(nbox("다우", "▼0.88%", BLUE, .4, 270, 62), nbox("S&amp;P500", "▼0.90%", BLUE, .55, 270, 62), nbox("나스닥", "▼0.96%", BLUE, .7, 270, 62), gap=24)}
    {fmsg("owl", "<b>나흘째 하락</b>으로 올해 끝!", 1.0, mood="teary")}
    {nbox("그래도 1년 동안 S&amp;P500", '<span class="punch" style="--d:1.6s">▲6.1%</span>', RED, 1.4, 640, 110)}
    {fmsg("bamtol", "2022년 이후 <b>가장 작은 상승</b>이야", 2.0)}
  </div>
</div>
""", "#3A3468"))

# 4 ── 비유: 가격판이 바뀌면 줄줄이
S[4] = (1, page(FX + f"""
{head("달떡이의 비유", 4, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("주유소 <span style='color:#2F8F5B'>가격판</span>이 바뀌면", 76)}
    {crow(chain("⛽", "기름값<br>▲", .4, "#E3F4EA"), ARW(.6), chain("🛒", "물가<br>걱정", .7, "#FFF3C4"), ARW(.9),
          chain("📈", "금리<br>5.20%", 1.0, "#FFE3E3"), ARW(1.2), chain("📉", "주식<br>부담", 1.3, "#E3ECFF"), gap=12)}
    {crow(chb("moon", "normal", "point", "", 220, 1.6, "a-sl", "squish"),
          rbub("美 10년물 금리는<br><b>10월 14일 이후 최고</b>였어요", 1.8, "t-left", "font-size:44px"), gap=30)}
  </div>
</div>
""", "#4A3E78"))

# 5 ── 공지: 서울은 휴장 + 새해 첫 거래 체크 3
def crow3(i, t, s, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:880px;height:150px;box-sizing:border-box;background:#fff;border:4px solid {L};border-radius:24px;'
            f'display:flex;align-items:center;gap:22px;padding:0 26px;box-shadow:0 5px 0 rgba(0,0,0,.12)">'
            f'<div style="flex:none;width:80px;height:80px;border-radius:50%;background:#FFB27F;border:4px solid {L};font-size:48px;display:flex;align-items:center;justify-content:center">{i}</div>'
            f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50;line-height:1.35">{s}</div></div></div>')
S[5] = (1, page(FX + f"""
{head("📌 단톡방 공지", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  <div class="abs" style="left:0;right:0;top:0;height:90px;background:#FFE36E;border-bottom:4px solid {L};font-size:40px;line-height:90px;padding-left:34px">📌 공지 · 밤톨이 · 서울은 휴장 중</div>
  <div class="col" style="top:90px;bottom:0">
    <div class="a-pop" style="--d:.2s;font-size:44px;line-height:1.3;text-align:center">코스피 30일 5,177.80 · 1년 <span style="color:{RED}">▲22.9%</span><br>새해 첫 거래 <span style="color:#E8590C">1월 4일 체크 3</span></div>
    {stack(crow3(1, "이란 공습, 결정 나올까", "실제 공습으로 이어지면 정유·항공 업종 희비 엇갈릴 가능성", .5),
           crow3(2, "美 10년물 5.20%", "금리 상승이 이어지면 기술·성장주 부담 가능성", .95),
           crow3(3, "칩 규제법 오늘 발효", "美 반도체 약세가 이어지면 지수 부담 가능성", 1.4), gap=22)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: AP, 뉴스핌, 이투데이, 비즈니스코리아, 한국경제TV</div>
""", "#FFE1CC"))

# 6 ── 마무리: 새해 첫 거래 일정 + 새해 인사
def dcard(when, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="--d:{d}s;width:300px;height:250px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{when}</div><div style="font-size:42px;line-height:1.2;text-align:center">{t}</div></div>')
S[6] = (1, page(FX + f"""
{head("새해 첫 거래 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1000px;background:#FFE9C2;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {title("오늘은 <span style='color:#E8590C'>한·미 모두 휴장</span>", 70, L, .1)}
    {crow(dcard("1/4 월 · 한국", "새해 첫 거래<br>오전 10시", .25, True), dcard("1/4 월 · 미국 현지", "뉴욕 새해<br>첫 거래", .4), gap=50)}
    {crow(chb("star", "happy", "wave", "", 230, .6, "a-sl", "hop"),
          rbub("새해 복 많이 받으세요!<br><b>내일 아침 8시에 또 톡!</b>", .8, "t-left", "font-size:44px"),
          chb("owl", "happy", "wave", "", 230, .7, "a-sr", "squish"), gap=24)}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1250px;--d:1.0s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.1s">출처: AP, 뉴스핌, 이데일리, MTN, 이투데이, 싱글리스트<br>정보 제공용이며 투자 권유가 아닙니다</div>
""", "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.5), 3: (4.4, 1.5), 4: (4.2, 1.5), 5: (4.0, 1.5), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "msg", .6), (1, .1, "typing", .5), (1, .2, "shutter", .5), (1, .45, "boing", .7), (1, .55, "thud", 1), (1, .7, "whoosh", .5), (1, .85, "boing", .5),
 (2, .05, "whoosh", .5), (2, .1, "msg", .7), (2, .5, "pop", .6), (2, .6, "pop", .6), (2, .9, "thud", .5), (2, 1.3, "msg", .7), (2, 1.9, "msg", .6),
 (3, .05, "whoosh", .5), (3, .1, "msg", .7), (3, .4, "blip_down", .6), (3, .55, "blip_down", .6), (3, .7, "blip_down", .6), (3, 1.0, "msg", .6), (3, 1.4, "pop", .6), (3, 1.6, "ding", .6), (3, 2.0, "msg", .6),
 (4, .05, "whoosh", .5), (4, .1, "thud", .7), (4, .4, "pop", .6), (4, .7, "pop", .6), (4, 1.1, "pop", .6), (4, 1.4, "slidedown", .6), (4, 1.6, "boing", .5), (4, 1.8, "pop", .6),
 (5, .05, "whoosh", .5), (5, .2, "pop", .6), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1),
 (6, .0, "sunrise", .8), (6, .1, "thud", .5), (6, .25, "pop", .5), (6, .4, "pop", .5), (6, .8, "msg", .7), (6, 1.0, "jingle", .9),
]
