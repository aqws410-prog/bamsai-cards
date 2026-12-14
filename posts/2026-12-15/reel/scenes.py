"""2026-12-15 릴스 · 랭킹 카운트다운(ranking) v2 — 장면 1 '밤사이 핫 차트 순위판 — 뒤집히며 들어오는 3줄(1위 NEW 오라클 ▲80%·2위 반도체 ▼·3위 은행주 ▼) + 깜박이는 ON AIR + 헤드폰 MC 밤톨이 + 들썩이는 NEW 배지·이퀄라이저' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "반도체 3% 빠진 밤, 오라클 성적표는 어땠을까?" — 낮 장은 AI 투자 자금 걱정에 3대 지수 ▼1.01~1.18%·반도체지수 ▼3.07%, 은행주 약세(JP모건 ▼2.91%),
          장 마감 뒤 오라클 실적 예상 상회(매출 221억달러 vs 예상 213억달러, 클라우드 ▲80%). 첫 칸(큰 지표·급변: 지표 발표 없음, 지수 1%대) 해당 없음,
          표지가 '왜'를 묻지 않아 둘째 칸 아님, 하나의 결과에 원인이 섞인 날이 아니라 이슈 셋(반도체·오라클·은행주)이 나란히 나온 날
          → 넷째 칸 '이슈가 여러 개 나란히' 1순위 ranking(마지막 12-04, 최근 3일 12-12 recipe·12-13 weather·12-14 chat 미사용).
흐름: 1 결론(클라우드 ▲80%, '오라클은 예상보다 잘 벌었다', 핫 차트 순위판) → 2 3위 은행주 약세(JP모건 ▼2.91%, 다우 ▼1.01%)
      → 3 2위 AI 반도체 흔들(반도체지수 ▼3.07%, 엔비디아 ▼3.07%, 나스닥 ▼1.18% — 지난주 엔스케일 공사 중단 뒤 자금 걱정)
      → 4 1위 오라클(매출 221억달러 vs 예상 213억달러, 클라우드 ▲80%, 비유: 클라우드 인프라 = AI 컴퓨터 렌털 가게 ▲146%, 시간외 상승)
      → 5 한국(14일 코스피 ▲1.32% 5,131.24) + 오늘 체크 3 → 6 예고(오늘 밤 PPI·트럼프·시진핑 만찬, 18일 마이크론).
비유: 클라우드 인프라 = AI 컴퓨터 렌털 가게(손님이 몰려 매출 146% 증가), 이슈 순위 = 음원 핫 차트 — 최근 14일 비유(반반 피자·한파·신호등·공사 중단 건물·번지점프·깁스·한집살림·편의점 등)와 다름.
숫자·사실은 posts/2026-12-15 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes flipIn{0%{transform:perspective(600px) rotateX(-35deg)}60%{transform:perspective(600px) rotateX(20deg)}100%{transform:perspective(600px) rotateX(0)}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes eq{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}
@keyframes flash{0%{opacity:0}20%{opacity:.7}100%{opacity:0}}
@keyframes newb{0%,100%{transform:scale(1) rotate(-6deg)}50%{transform:scale(1.15) rotate(6deg)}}
.flip{transform-origin:50% 0;animation:flipIn .45s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
.blink{animation:blink .6s steps(1) infinite}
.eq i{display:inline-block;width:14px;margin:0 3px;background:#FFD84D;border:3px solid #3B2A20;border-radius:4px;height:60px;transform-origin:50% 100%;animation:eq .5s ease-in-out infinite}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.newb{display:inline-block;animation:newb .5s ease-in-out infinite}
</style>"""

# 헤드폰 (밤톨이 좌표계에 얹는 소품)
PHONES = (f'<path d="M78 150 Q78 40 150 40 Q222 40 222 150" fill="none" stroke="{L}" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M78 150 Q78 40 150 40 Q222 40 222 150" fill="none" stroke="#FF8A8F" stroke-width="6" stroke-linecap="round"/>'
          f'<rect x="58" y="128" width="38" height="58" rx="14" fill="#FF8A8F" stroke="{L}" stroke-width="5"/>'
          f'<rect x="204" y="128" width="38" height="58" rx="14" fill="#FF8A8F" stroke="{L}" stroke-width="5"/>')

def chart_row(n, name, v, color, d, new=False, w=540):
    badge = (f'<span class="newb" style="margin-left:10px;background:#FF5A5F;color:#fff;border:4px solid {L};border-radius:12px;padding:0 10px;font-size:30px">NEW</span>' if new else "")
    bg = "#FFF6C8" if n == 1 else "#fff"
    return (f'<div class="flip" style="--d:{d}s;width:{w}px;height:112px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:20px;'
            f'display:flex;align-items:center;gap:16px;padding:0 20px;box-shadow:0 5px 0 rgba(0,0,0,.18);color:{L}">'
            f'<div style="flex:none;width:72px;height:72px;border-radius:50%;background:{L};color:#FFF6EA;font-size:44px;line-height:72px;text-align:center">{n}</div>'
            f'<div style="flex:1;font-size:44px;white-space:nowrap">{name}{badge}</div>'
            f'<div style="font-size:48px;color:{color};white-space:nowrap">{v}</div></div>')

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 12px;color:{L}">{inner}</div>')

def rank_badge(n, text, d, color="#FFD84D"):
    return (f'<div class="a-stamp" style="--d:{d}s;--r:-4deg;display:flex;align-items:center;gap:18px;background:{color};border:6px solid {L};border-radius:999px;padding:6px 34px 6px 10px;box-shadow:0 6px 0 rgba(0,0,0,.2)">'
            f'<div style="width:92px;height:92px;border-radius:50%;background:{L};color:#FFF6EA;font-size:56px;line-height:92px;text-align:center">{n}위</div>'
            f'<div style="font-size:60px;color:{L}">{text}</div></div>')

# 1 ── 결론 먼저 (핫 차트 순위판): 0초에 숫자·결론·순위판·헤드폰 MC(클로즈업, 놀람)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 플래시(.05) → 순위판 3줄 뒤집힘(0~.45, 처음부터 보임) → NEW 배지 들썩(상시) → '짠!'(.7) → ON AIR 깜박·이퀄라이저(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 핫 차트 · 12.15 TUE", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">🎧 오라클 클라우드 매출 · 14일(현지)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲80%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">오라클은 <span style="color:#FFE36E">예상보다 잘 벌었다</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#2A2250">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:#3B2F6B;border-bottom:5px solid {L}"></div>
  <div class="col" style="top:0;bottom:0">
    {crow('<div style="font-size:40px;color:#FFE9A8">🎵 밤사이 핫 차트 TOP 3</div>',
          f'<div class="blink" style="background:#FF5A5F;color:#fff;border:4px solid {L};border-radius:12px;padding:2px 14px;font-size:32px">● ON AIR</div>', gap=30)}
    {crow(
      f'<div style="position:relative;width:540px;display:flex;flex-direction:column;gap:18px">'
      f'{chart_row(1, "오라클", "▲80%", RED, 0, True)}{chart_row(2, "반도체", "▼3.07%", BLUE, .1)}{chart_row(3, "은행주", "▼2.91%", BLUE, .2)}</div>',
      f'<div style="width:330px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", PHONES)}</div>'
      f'{sfx("짠!", 200, 0, 80, .7, 10, "#FFE36E")}</div>', gap=40, align="flex-end")}
    <div class="eq">{"".join(f'<i style="animation-delay:-{i*.13:.2f}s"></i>' for i in range(14))}</div>
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 3위: 은행주도 약세
S[2] = (1, page(FX + f'''
{head("어젯밤 TOP 3 · 3위", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    {rank_badge(3, "은행주도 약세", .1, "#F2C9A8")}
    {stack('<div style="font-size:44px;line-height:1.1">🏦 JP모건 · 14일(현지)</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.4s;color:#7DB0FF;-webkit-text-stroke:7px {L};paint-order:stroke fill">▼2.91%</span></div>', gap=14)}
    {card('<div style="font-size:40px;color:#6B5A50">기술주뿐 아니라 금융주까지</div>'
          f'<div style="font-size:60px;line-height:1.25;margin-top:6px">다우 <span style="color:{BLUE}">▼1.01%</span></div>', 760, .8, "#FFFDF2")}
    {crow(chb("owl", "worried", "hold", p_tablet(), 230, 1.1, "a-sl", "shiver"), rbub("은행주가<br><b>3위로 진입!</b>", 1.3, "t-left", "font-size:48px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 2위: AI 반도체 흔들
S[3] = (1, page(FX + f'''
{head("어젯밤 TOP 3 · 2위", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {rank_badge(2, "AI 반도체 흔들", .1, "#D9E2F2")}
    {stack('<div style="font-size:42px;line-height:1.1">필라델피아 반도체지수</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.4s;color:{BLUE};-webkit-text-stroke:7px {L};paint-order:stroke fill">▼3.07%</span></div>', gap=14)}
    {crow(numbox("엔비디아", "▼3.07%", (0, 300), 0, .8, BLUE), numbox("나스닥", "▼1.18%", (0, 300), 0, .95, BLUE), gap=50)}
    {nar("지난주 <b>엔스케일 데이터센터 공사 중단</b> 뒤<br>AI 투자 자금 걱정이 이어졌어요", 0, 0, 1.2, "font-size:38px;text-align:center")}
    {crow(chb("star", "teary", "down", "", 210, 1.5, "a-sl", "shiver"), rbub("오라클 발표 전이라<br><b>다들 조심조심</b>", 1.7, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 1위: 오라클 (비유: 클라우드 인프라 = AI 컴퓨터 렌털 가게)
S[4] = (1, page(FX + f'''
{head("어젯밤 TOP 3 · 1위", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {rank_badge(1, "오라클 실적", .1, "#FFD84D")}
    {crow(numbox("매출", "221억달러", (0, 330), 0, .4, RED), numbox("예상", "213억달러", (0, 330), 0, .55, L), gap=50)}
    {card('<div style="font-size:40px;color:#6B5A50">🖥 클라우드 인프라 = <b style="color:#E8590C">AI 컴퓨터 렌털 가게</b></div>'
          f'<div style="font-size:42px;line-height:1.3;margin-top:6px">빌리러 온 손님이 몰려 매출</div>'
          f'<div style="font-size:120px;line-height:1.05"><span class="punch" style="--d:1.0s;color:{RED}">▲146%</span></div>', 860, .8, "#FFFDF2")}
    {crow(chb("moon", "happy", "hold", p_card("AI 컴퓨터", "렌털"), 220, 1.4, "a-sl", "hop"), rbub("클라우드 전체 <b style='color:#E03131'>▲80%</b><br>시간외 주가도 올랐어요", 1.6, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 + 오늘 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("한국 차트 · 오늘의 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div class="a-pop" style="--d:.05s;width:840px;box-sizing:border-box;background:#E2F6EA;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:36px">🇰🇷 서울은 하루 먼저 · 14일 코스피 5,131.24</div>
      <div style="font-size:96px;line-height:1.05"><span class="punch" style="--d:.2s;color:{RED}">▲1.32%</span></div></div>
    {stack(note(1, "반도체 약세 부담", "반도체지수 ▼3.07%, 반도체 업종 약한 출발 가능성", .6),
           note(2, "오라클 성적표의 힘", "AI 투자 걱정이 누그러지면 낙폭을 줄일 가능성", 1.0),
           note(3, "외국인 매도 멈출까", "14일에도 9,652억원 순매도", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", PHONES, 190, 1.9, "a-sl", "squish"), rbub("오늘의 차트,<br><b>이 셋만 체크!</b>", 2.1, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 서울신문, 뉴스핌, 이투데이, 이데일리, 뉴스1, 폴리뉴스</div>
''', "#FFE1CC"))

# 6 ── 다음 차트 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 핫 차트 · 다음 회차", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📅 다음 차트를 바꿀 일정</div>
    {crow(daycard("오늘 밤 · 15일(현지)", "PPI", "美 생산자물가<br>트럼프·시진핑 만찬", .15, True), daycard("한국시간", "12/18", "마이크론<br>실적", .3), gap=70)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("PPI 결과는 내일 아침 8시,<br><b>밤사이 차트로 정리해요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", PHONES, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 이투데이, 서울신문, 뉴스핌, 이데일리, 오라클 보도자료, 벤징가, 뉴스1, 폴리뉴스<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.5), 3: (4.1, 1.55), 4: (4.2, 1.55), 5: (3.8, 1.5), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "drumroll", .5), (1, .05, "whoosh", .5), (1, .1, "tick", .6), (1, .2, "tick", .6), (1, .7, "reveal", .8), (1, .9, "yay", .5),
 (2, .05, "whoosh", .5), (2, .1, "thud", .8), (2, .4, "blip_down", .7), (2, .8, "pop", .6), (2, 1.1, "hmm", .5), (2, 1.3, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .8), (3, .4, "slidedown", .7), (3, .8, "pop", .6), (3, .95, "pop", .6), (3, 1.2, "tick", .8), (3, 1.5, "sad", .5), (3, 1.7, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "drumroll", .5), (4, .4, "pop", .6), (4, .55, "pop", .6), (4, .8, "pop", .6), (4, 1.0, "reveal", .9), (4, 1.4, "yay", .6), (4, 1.6, "pop", .8),
 (5, .05, "whoosh", .5), (5, .2, "sparkle", .8), (5, .6, "CHECK1", 1), (5, 1.0, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 1.9, "boing", .5), (5, 2.1, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
