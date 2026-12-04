"""2026-12-05 릴스 · 토크쇼(talkshow) v6 — 장면 1 '긴급 생방송 무대 — 흔들리는 스튜디오 모니터(나스닥 ▼2.37%) + 깜박이는 ON AIR + 긴급 출연 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "서울을 덮친 오픈AI 충격, 뉴욕은 피했을까?" — WSJ 오픈AI 4분기 매출 목표 미달 보도 + 엔비디아 10-Q 지연 보도에 AI·반도체주 급락(나스닥 ▼2.37%),
          美 11월 고용 6천 개 감소(예상 9만 개 증가). 서울은 하루 먼저 ▼5.01%. → 첫 칸 '큰 지표 발표·급변' 해당.
          같은 칸 직전 사용이 11-25 news(1순위)라 이번엔 2순위 talkshow(마지막 11-24, 최근 3일 12-02 recipe·12-03 detective·12-04 ranking 미사용).
흐름: 1 결론(나스닥 ▼2.37%, '뉴욕도 못 피했다') → 2 게스트 'AI 반도체 가게 사장'(달떡이, 역할극): 제일 큰 단골손님(오픈AI)이 매출 목표를 못 맞출 것 같대요
      → 3 쉬운 해설: 손님 지갑이 얇아지면 주문(AI 투자)이 줄까 걱정 → 브로드컴·AMD 약 ▼8%, 엔비디아는 '숙제(분기보고서) 제출 지연' 보도로 ▼7% 넘게
      → 4 방청객 질문: 한국은? 서울은 하루 먼저 ▼5.01%, 사이드카(뜻 풀이), 삼성전자·SK하이닉스 ▼6%대 → 5 MC 큐카드: 고용 ▼6천(예상 +9만), 금리 인상 확률 약 95% + 월요일 체크 3
      → 6 다음 회 예고(내일 주간 성적표 · 8~9일 FOMC).
비유: 오픈AI = AI 반도체 가게들의 제일 큰 단골손님, 손님 지갑 사정 = 매출 목표 — 최근 14일 비유(자물쇠·울타리 구멍·단짠 디저트·구급상자·모임통장·우산·세일 매대 등)와 다름.
게스트 대사는 기사로 확인된 사실을 쉬운 말로 옮긴 역할극이다(실제 발언 인용 아님). 숫자·사실은 posts/2026-12-05 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes neon{0%,100%{opacity:1}48%{opacity:1}50%{opacity:.3}52%{opacity:1}}
@keyframes wob{0%,100%{transform:rotate(-2.5deg)}50%{transform:rotate(2.5deg)}}
@keyframes sweepL{0%,100%{transform:rotate(-24deg)}50%{transform:rotate(-6deg)}}
@keyframes sweepR{0%,100%{transform:rotate(24deg)}50%{transform:rotate(6deg)}}
@keyframes drawl{from{stroke-dashoffset:900}to{stroke-dashoffset:0}}
@keyframes flash{0%{opacity:0}20%{opacity:.75}100%{opacity:0}}
@keyframes wallet{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.82)}}
.neon{animation:neon 1s steps(1) infinite}
.wob{transform-origin:50% 100%;animation:wob .5s ease-in-out infinite}
.beamL{position:absolute;top:-10px;width:0;height:0;border-left:90px solid transparent;border-right:90px solid transparent;border-top:620px solid rgba(255,236,170,.22);margin-left:-90px;transform-origin:50% 0;animation:sweepL 1.3s ease-in-out infinite}
.beamR{position:absolute;top:-10px;width:0;height:0;border-left:90px solid transparent;border-right:90px solid transparent;border-top:620px solid rgba(255,236,170,.22);margin-left:-90px;transform-origin:50% 0;animation:sweepR 1.3s ease-in-out infinite}
.drawl{stroke-dasharray:900;animation:drawl .8s ease-out var(--d,0s) both}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.wallet{display:inline-block;animation:wallet .6s ease-in-out infinite}
</style>"""

def p_mic():
    return (f'<path d="M204 222 L188 266" stroke="{L}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M204 222 L188 266" stroke="#2F2F3A" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="192" y="212" width="26" height="12" rx="3" fill="#E03131" stroke="{L}" stroke-width="3" transform="rotate(20 205 218)"/>'
            f'<circle cx="212" cy="196" r="19" fill="#3A3A48" stroke="{L}" stroke-width="5"/>'
            f'<path d="M200 190 h24 M198 198 h28 M202 206 h20" stroke="#8C92AE" stroke-width="2.5"/>')

def monitor(w=420, d=.1):
    """스튜디오 모니터: 나스닥 차트가 위에서 아래로 꺾이며 그려짐."""
    return (f'<div class="wob" style="width:{w}px"><svg viewBox="0 0 420 330" width="{w}" height="{w*330/420:.0f}" overflow="visible">'
            f'<rect x="10" y="10" width="400" height="250" rx="18" fill="#1B2240" stroke="{L}" stroke-width="7"/>'
            f'<rect x="30" y="30" width="360" height="210" rx="8" fill="#0E1630"/>'
            f'<path d="M190 262 L170 315 M230 262 L250 315 M150 318 h120" stroke="{L}" stroke-width="8" stroke-linecap="round"/>'
            f'<text x="50" y="72" font-size="30" font-family="Jua" fill="#C9CFDA">나스닥</text>'
            f'<path class="drawl" style="--d:{d}s" d="M45 110 L100 100 L150 116 L195 104 L240 150 L285 140 L330 200 L370 214" fill="none" stroke="#5AA9FF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</svg></div>')

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')

def nameplate(role, name, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:760px;box-sizing:border-box;background:#FFF8E1;border:5px solid {L};border-radius:22px;text-align:center;padding:10px 0;box-shadow:0 6px 0 rgba(0,0,0,.2);color:{L}">'
            f'<div style="font-size:34px;color:#8A5A3B">{role}</div><div style="font-size:60px;line-height:1.15">{name}</div></div>')

# 1 ── 결론 먼저 (긴급 생방송 무대): 0초에 숫자·결론·MC(클로즈업, 놀람)·모니터·ON AIR가 모두 보인다
#      0~1초: 숫자 펀치(0) → 플래시(.05) → 모니터 차트 꺾여 그려짐(.1~.9)·흔들(상시) → '긴급 출연' 도장 쾅(.35) → '헉!'(.7) → MC 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 토크쇼 · 12.05 SAT", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8"><span class="neon" style="color:#FF8FD0">●</span> 생방송 · 4일(현지) 나스닥</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#7DB0FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼2.37%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">오픈AI 충격, <span style="color:#FFE36E">뉴욕도 못 피했다</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2C2450">
  <div class="beamL" style="left:250px"></div><div class="beamR" style="left:730px;animation-delay:-.6s"></div>
  <div class="abs" style="left:0;right:0;bottom:0;height:120px;background:#7A4E2E;border-top:6px solid {L}"></div>
  <div class="col" style="top:20px;bottom:0">
    {crow(
      f'<div style="width:420px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mic())}</div></div>',
      f'<div style="position:relative;width:400px;height:520px"><div class="abs" style="left:0;top:0;width:190px;text-align:center;background:#E03131;color:#fff;border:5px solid {L};border-radius:14px;font-size:40px;padding:4px 0"><span class="neon">● ON AIR</span></div>'
      f'<div class="abs" style="left:-10px;top:90px">{monitor(400)}</div>'
      f'{sfx("헉!", 250, -20, 100, .7, 8, "#FFE36E")}'
      f'{stamp("긴급 출연", 90, 420, .35, -8).replace('style="', 'style="font-size:50px;', 1)}</div>', gap=30, align="center")}
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 게스트 소개: 'AI 반도체 가게 사장'(달떡이, 역할극) — 단골손님 오픈AI 소식
S[2] = (1, page(FX + f'''
{head("오늘의 게스트", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3E3570;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {nameplate("오늘의 게스트 (역: 달떡이)", "AI 반도체 <span style='color:#E8590C'>가게 사장님</span>", .1)}
    {crow(chb("moon", "teary", "down", "", 280, .4, "a-sl", "shiver"),
          rbub("제일 큰 <b>단골손님 오픈AI</b>가<br>4분기 매출 목표를<br>못 맞출 것 같대요…", .7, "t-left", "font-size:46px"), gap=36)}
    {card('<div style="font-size:36px;color:#6B5A50">📰 WSJ 보도 · 4일(현지)</div><div style="font-size:54px;line-height:1.25;margin-top:6px">오픈AI, 4분기<br><span style="color:#E8590C">내부 매출 목표 달성 어려움</span></div>', 820, 1.2, "#FFFDF2")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 쉬운 해설: 손님 지갑 → 가게 주문 걱정 (+ 엔비디아 숙제 지연)
S[3] = (1, page(FX + f'''
{head("1분 해설", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {card('<div style="font-size:52px;line-height:1.3">단골손님 지갑이 <span class="wallet">👛</span> 얇아지면<br><span style="color:#E8590C">AI 칩 주문이 줄까?</span> 걱정</div>', 860, .1, "#FFFDF2")}
    {crow(numbox("브로드컴", "약 ▼8%", (0, 260), 0, .6, BLUE), numbox("AMD", "약 ▼8%", (0, 260), 0, .8, BLUE), numbox("엔비디아", "▼7%<span style='font-size:.6em'> 넘게</span>", (0, 260), 0, 1.0, BLUE), gap=44)}
    {card('<div style="font-size:38px;color:#6B5A50">엔비디아는 하나 더</div><div style="font-size:50px;line-height:1.25">숙제(분기보고서 10-Q)<br>제출이 <span style="color:' + BLUE + '">늦어질 거라는</span> 보도</div>', 820, 1.4)}
    {crow(chb("owl", "worried", "hold", p_tablet(), 220, 1.8, "a-sl", "squish"), rbub("악재 두 개가 겹쳐<br><b>나스닥 ▼2.37%</b>", 2.0, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 방청객 질문: 한국은?
S[4] = (1, page(FX + f'''
{head("방청객 질문 · 한국은?", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("star", "surprised", "up", "", 220, .1, "a-sl", "hop"), rbub("한국 증시는요?", .3, "t-left", "font-size:52px"), gap=36)}
    {stack('<div style="font-size:44px;line-height:1.1">🇰🇷 서울은 하루 먼저 · 4일 코스피</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.6s;color:{BLUE};-webkit-text-stroke:6px {L};paint-order:stroke fill">▼5.01%</span></div>', gap=18)}
    {crow(numbox("삼성전자", "▼6.07%", (0, 300), 0, 1.0, BLUE), numbox("SK하이닉스", "▼6.28%", (0, 300), 0, 1.15, BLUE), gap=50)}
    {nar("매도 <b>사이드카</b>(급락 때 프로그램 매도 5분 멈춤) 발동", 0, 0, 1.4, "font-size:38px")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── MC 큐카드: 고용 쇼크 + 월요일 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("MC 큐카드 · 월요일 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div class="a-pop" style="--d:.05s;width:840px;box-sizing:border-box;background:#E2F6EA;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:36px">🇺🇸 11월 일자리 (예상은 9만 개 증가)</div>
      <div style="font-size:92px;line-height:1.05"><span class="punch" style="--d:.2s;color:{BLUE}">▼6천 개</span></div></div>
    {stack(note(1, "반도체 대형주", "미국 AI·반도체 급락이 월요일 부담이 될 가능성", .6),
           note(2, "외국인 수급", "순매도로 돌아선 외국인, 매도가 이어지면 회복이 더딜 가능성", 1.0),
           note(3, "다음 주 FOMC 금리", "고용 부진에도 인상 확률 약 95%(CME)", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", "", 190, 1.9, "a-sl", "squish"), rbub("월요일 전에<br><b>꼭 챙겨요!</b>", 2.1, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 연합뉴스, 이투데이, 한국경제, 블록미디어, 서울신문</div>
''', "#FFE1CC"))

# 6 ── 다음 회 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 토크쇼 · 다음 회", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📅 다음 회 출연 예정</div>
    {crow(daycard("내일 · 일", "12/6", "이번 주<br>성적표", .15, True), daycard("다음 주(현지)", "<span style='font-size:62px'>12/8~9</span>", "FOMC<br>금리 결정", .3), gap=70)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("한 주 성적표는 내일 아침 8시,<br><b>밤사이 토크쇼에서 만나요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", "", 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("moon", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 연합뉴스, 이투데이, 한국경제, 블록미디어, 파이낸셜뉴스, 서울신문<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.7, 1.3), 2: (3.8, 1.5), 3: (4.7, 1.6), 4: (3.9, 1.5), 5: (4.0, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .5), (1, .05, "shutter", .6), (1, .1, "slidedown", .6), (1, .35, "thud", 1), (1, .7, "boing", .6), (1, .9, "hmm", .5),
 (2, .05, "whoosh", .5), (2, .1, "pop", .6), (2, .4, "sad", .6), (2, .7, "pop", .8), (2, 1.2, "news", .6),
 (3, .05, "whoosh", .5), (3, .1, "pop", .7), (3, .6, "blip_down", .6), (3, .8, "blip_down", .6), (3, 1.0, "blip_down", .7), (3, 1.4, "thud", .7), (3, 1.8, "boing", .5), (3, 2.0, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "question", .7), (4, .3, "pop", .7), (4, .6, "slidedown", .8), (4, 1.0, "blip_down", .6), (4, 1.15, "blip_down", .6), (4, 1.4, "tick", .8),
 (5, .05, "whoosh", .5), (5, .2, "thud", .8), (5, .6, "CHECK1", 1), (5, 1.0, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 1.9, "boing", .5), (5, 2.1, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
