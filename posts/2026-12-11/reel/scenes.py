"""2026-12-11 릴스 · 토크쇼(talkshow) v7 — 장면 1 '공사장 생중계 무대 — 멈춰 선 타워크레인(흔들리다 멈춤) + 깜박이는 공사 중단 경광등 + STOP 표지판 쾅 + 긴급 토크 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "다우 3.13% 급락, 어젯밤 무엇이 겹쳤을까?" — 11월 CPI 3.7%(큰 지표 발표) + 3대 지수 3% 안팎 급락(급변).
          첫 칸 '큰 지표 발표·급변' → 1순위 news는 12-10 사용(최근 3일) → 2순위 talkshow(마지막 12-05, 최근 3일 12-08 detective·12-09 clinic·12-10 news 미사용).
흐름: 1 결론(다우 ▼3.13%, '물가+AI 돈줄 걱정 겹쳤다') → 2 게스트 'AI 데이터센터 공사 소장님'(달떡이, 역할극): 돈이 다 안 모여 공사를 잠깐 멈췄어요(엔스케일, 앤트로픽용)
      → 3 쉬운 해설: 건물 공사가 멈추면 벽돌·철근 가게(반도체)가 주문 걱정 → 반도체지수 ▼4.69%, 엔비디아 ▼5.46%, 마이크론 ▼3.97%
      → 4 두 번째 걱정: 물가 성적표 3.7%(목표 2%) → 1월에 또 올릴까 → 3대 지수 ▼3.13·▼2.91·▼3.03
      → 5 방청객 질문 한국은? SK하이닉스 ADR ▼6.85% · 어제 코스피 ▲1.71% + MC 큐카드 체크 3 → 6 다음 회 예고(오늘 밤 금요일 장 · 내일 토요일판).
비유: AI 데이터센터 = 짓고 있던 큰 건물, 투자금 = 공사비, 반도체 회사 = 벽돌·철근 가게 — 최근 14일 비유(번지점프·깁스·편의점·한집살림·소나기·단골손님·자물쇠·울타리·단짠 디저트·구급상자·모임통장·우산·세일 매대·점도표 가격표)와 다름.
게스트 대사는 기사로 확인된 사실을 쉬운 말로 옮긴 역할극이다(실제 발언 인용 아님). 숫자·사실은 posts/2026-12-11 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes swing{0%{transform:rotate(-7deg)}25%{transform:rotate(6deg)}50%{transform:rotate(-4deg)}75%{transform:rotate(2deg)}100%{transform:rotate(0)}}
@keyframes hook{0%{transform:translateY(-60px)}60%{transform:translateY(14px)}100%{transform:translateY(0)}}
@keyframes beacon{0%,49%{opacity:1}50%,100%{opacity:.15}}
@keyframes sweepL{0%,100%{transform:rotate(-24deg)}50%{transform:rotate(-6deg)}}
@keyframes sweepR{0%,100%{transform:rotate(24deg)}50%{transform:rotate(6deg)}}
@keyframes flash{0%{opacity:0}20%{opacity:.75}100%{opacity:0}}
@keyframes drop{0%{transform:translateY(-260px) rotate(-20deg)}70%{transform:translateY(10px) rotate(4deg)}100%{transform:translateY(0) rotate(-6deg)}}
.swing{transform-origin:50% 0;animation:swing 1s ease-out .05s both}
.hookdrop{animation:hook .7s cubic-bezier(.3,1.4,.5,1) .05s both}
.beacon{animation:beacon .5s steps(1) infinite}
.beamL{position:absolute;top:-10px;width:0;height:0;border-left:90px solid transparent;border-right:90px solid transparent;border-top:620px solid rgba(255,236,170,.2);margin-left:-90px;transform-origin:50% 0;animation:sweepL 1.3s ease-in-out infinite}
.beamR{position:absolute;top:-10px;width:0;height:0;border-left:90px solid transparent;border-right:90px solid transparent;border-top:620px solid rgba(255,236,170,.2);margin-left:-90px;transform-origin:50% 0;animation:sweepR 1.3s ease-in-out infinite}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.stopdrop{animation:drop .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
</style>"""

def p_mic():
    return (f'<path d="M204 222 L188 266" stroke="{L}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M204 222 L188 266" stroke="#2F2F3A" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="192" y="212" width="26" height="12" rx="3" fill="#E03131" stroke="{L}" stroke-width="3" transform="rotate(20 205 218)"/>'
            f'<circle cx="212" cy="196" r="19" fill="#3A3A48" stroke="{L}" stroke-width="5"/>'
            f'<path d="M200 190 h24 M198 198 h28 M202 206 h20" stroke="#8C92AE" stroke-width="2.5"/>')

def p_helmet():
    """안전모 (머리 위)."""
    return (f'<path d="M94 116 Q150 46 206 116 Z" fill="#FFC83D" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M150 66 V112" stroke="#E0A52A" stroke-width="8"/>'
            f'<rect x="80" y="110" width="140" height="14" rx="7" fill="#FFC83D" stroke="{L}" stroke-width="6"/>')

def crane(w=400):
    """멈춰 선 타워크레인 + 짓다 만 건물(층 3개만, 위는 철골). 지브가 흔들리다 멈춘다."""
    h = int(w * 1.15)
    return (f'<svg viewBox="0 0 400 460" width="{w}" height="{h}" overflow="visible">'
            # 짓다 만 건물
            f'<rect x="200" y="300" width="170" height="160" fill="#C9B8A6" stroke="{L}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="34" height="30" fill="#5B6A9A" stroke="{L}" stroke-width="4"/>' for x in (220, 268, 316) for y in (320, 380))
            + f'<path d="M200 300 V220 M285 300 V220 M370 300 V220 M200 220 H370 M200 260 H370" stroke="#8C6A50" stroke-width="8" stroke-linecap="round"/>'
            # 크레인 기둥
            f'<rect x="70" y="90" width="34" height="370" fill="#FFC83D" stroke="{L}" stroke-width="6"/>'
            + "".join(f'<path d="M72 {y} L102 {y+40} M102 {y} L72 {y+40}" stroke="{L}" stroke-width="4"/>' for y in range(100, 440, 40))
            # 지브(흔들림)
            + f'<g class="swing" style="transform-box:fill-box;transform-origin:20% 50%">'
            f'<rect x="10" y="70" width="380" height="26" fill="#FFC83D" stroke="{L}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} 72 L{x+30} 94" stroke="{L}" stroke-width="4"/>' for x in range(20, 380, 34))
            + f'<rect x="64" y="40" width="46" height="36" fill="#E8590C" stroke="{L}" stroke-width="5"/>'
            f'<path d="M330 96 V150" stroke="{L}" stroke-width="5"/>'
            f'<g class="hookdrop"><path d="M318 150 h24 v18 a12 12 0 1 1 -12 12" fill="none" stroke="{L}" stroke-width="7" stroke-linecap="round"/></g>'
            f'</g>'
            # 경광등
            f'<circle cx="87" cy="30" r="18" fill="#FF5A5F" stroke="{L}" stroke-width="5" class="beacon"/>'
            f'</svg>')

def stopsign(d=.4):
    return (f'<div class="stopdrop" style="--d:{d}s;width:210px;height:210px;box-sizing:border-box;background:#E03131;border:8px solid {L};'
            f'clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff">'
            f'<div style="font-size:54px;line-height:1.1;margin-bottom:6px">STOP</div><div style="font-size:34px;line-height:1.2">공사 중단</div></div>')

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')

def nameplate(role, name, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:780px;box-sizing:border-box;background:#FFF8E1;border:5px solid {L};border-radius:22px;text-align:center;padding:10px 0;box-shadow:0 6px 0 rgba(0,0,0,.2);color:{L}">'
            f'<div style="font-size:34px;color:#8A5A3B">{role}</div><div style="font-size:58px;line-height:1.15">{name}</div></div>')

def shop(icon, label, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:230px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:22px;text-align:center;padding:10px 6px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:64px;line-height:1.1">{icon}</div><div style="font-size:34px;line-height:1.2">{label}</div></div>')

# 1 ── 결론 먼저 (공사장 생중계 토크 무대): 0초에 숫자·결론·MC(클로즈업, 놀람)·크레인·경광등이 모두 보인다
#      0~1초: 숫자 펀치(0) → 플래시(.05) → 크레인 지브 흔들·고리 출렁(.05~1.0) → STOP 표지판 쾅(.4) → '긴급 토크' 도장(.6) → '헉!'(.8) → MC 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 토크쇼 · 12.11 FRI", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8"><span class="beacon" style="color:#FF8F8F">●</span> 생방송 · 10일(현지) 다우</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#7DB0FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼3.13%</span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">물가+AI 돈줄 <span style="color:#FFE36E">걱정 겹쳤다</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2C2450">
  <div class="beamL" style="left:250px"></div><div class="beamR" style="left:730px;animation-delay:-.6s"></div>
  <div class="abs" style="left:0;right:0;bottom:0;height:110px;background:#7A4E2E;border-top:6px solid {L}"></div>
  <div class="col" style="top:20px;bottom:0">
    {crow(
      f'<div style="width:400px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mic())}</div></div>',
      f'<div style="position:relative;width:420px;height:560px">'
      f'<div class="abs" style="left:10px;top:40px">{crane(400)}</div>'
      f'<div class="abs" style="left:0;top:330px">{stopsign(.4)}</div>'
      f'{sfx("헉!", 300, -10, 96, .8, 8, "#FFE36E")}'
      f'{stamp("긴급 토크", 0, 20, .6, -8).replace('style="', 'style="font-size:50px;white-space:nowrap;', 1)}</div>', gap=20, align="center")}
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 게스트: 'AI 데이터센터 공사 소장님'(달떡이, 역할극)
S[2] = (1, page(FX + f'''
{head("오늘의 게스트", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3E3570;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {nameplate("오늘의 게스트 (역: 달떡이)", "AI 데이터센터 <span style='color:#E8590C'>공사 소장님</span>", .1)}
    {crow(chb("moon", "teary", "hold", p_helmet(), 280, .4, "a-sl", "shiver"),
          rbub("공사비가 다 안 모여서<br><b>공사를 잠깐 멈췄어요…</b>", .7, "t-left", "font-size:46px"), gap=36)}
    {card('<div style="font-size:36px;color:#6B5A50">📰 10일(현지) 소식</div><div style="font-size:50px;line-height:1.3;margin-top:6px">엔비디아가 투자한 <span style="color:#E8590C">엔스케일</span>,<br>앤트로픽용 데이터센터<br><span style="color:' + BLUE + '">공사 일시 중단</span></div>', 820, 1.2, "#FFFDF2")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 쉬운 해설: 공사가 멈추면 벽돌·철근 가게(반도체)가 걱정
S[3] = (1, page(FX + f'''
{head("1분 해설", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {card('<div style="font-size:50px;line-height:1.3">큰 건물 공사가 멈추면<br><span style="color:#E8590C">벽돌·철근 가게</span>는 주문 걱정</div>', 860, .1, "#FFFDF2")}
    {crow(shop("🏗️", "AI 데이터센터<br>= 건물", .4), '<div class="a-pop" style="--d:.6s;font-size:80px">➜</div>', shop("🧱", "반도체<br>= 벽돌 가게", .8), gap=30)}
    {stack('<div style="font-size:42px;line-height:1.1;color:#4B4F75">필라델피아 반도체지수</div>',
           f'<div style="font-size:150px;line-height:.95;-webkit-text-stroke:7px {L};paint-order:stroke fill"><span class="thump" style="--d:1.1s;color:#5B8DEF">▼4.69%</span></div>', gap=10)}
    {crow(numbox("엔비디아", "▼5.46%", (0, 300), 0, 1.4, BLUE), numbox("마이크론", "▼3.97%", (0, 300), 0, 1.6, BLUE), gap=50)}
  </div>
</div>
''', "#30366E"))

# 4 ── 두 번째 걱정: 물가 성적표
S[4] = (1, page(FX + f'''
{head("두 번째 걱정 · 물가", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "worried", "hold", p_tablet(), 220, .1, "a-sl", "squish"), rbub("11월 물가 성적표<br><b>나왔어요!</b>", .3, "t-left", "font-size:48px"), gap=36)}
    {stack('<div style="font-size:44px;line-height:1.1">🇺🇸 11월 소비자물가(1년 전보다)</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.6s;color:#E8590C;-webkit-text-stroke:6px {L};paint-order:stroke fill">3.7%</span></div>',
           '<div style="font-size:40px">목표는 <b>2%</b> · 휘발유 <span style="color:' + BLUE + '">▼8.6%</span>에도 아직 높다</div>', gap=14)}
    {crow(numbox("다우", "▼3.13%", (0, 260), 0, 1.1, BLUE), numbox("S&amp;P500", "▼2.91%", (0, 260), 0, 1.25, BLUE), numbox("나스닥", "▼3.03%", (0, 260), 0, 1.4, BLUE), gap=40)}
    {nar("금리를 <b>1월에 또 올릴 수도</b> 있다는 걱정까지", 0, 0, 1.7, "font-size:40px")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 방청객 질문 한국은? + MC 큐카드 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.25">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;line-height:1.35;color:#5B5070;margin-top:8px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("방청객 질문 · 한국은?", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("star", "surprised", "up", "", 180, .05, "a-sl", "hop"), rbub("한국 반도체는요?", .2, "t-left", "font-size:46px"), gap=30)}
    <div class="a-pop" style="--d:.4s;width:840px;box-sizing:border-box;background:#E2F6EA;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:34px">SK하이닉스 ADR (10일 현지)</div>
      <div style="font-size:88px;line-height:1.05"><span class="punch" style="--d:.5s;color:{BLUE}">▼6.85%</span></div>
      <div style="font-size:32px">어제(10일) 코스피는 <span style="color:{RED}">▲1.71%</span> · 하루 먼저 올랐어요</div></div>
    {stack(note(1, "반도체 대형주", "어제 오른 반도체주가 되밀릴 가능성", .9),
           note(2, "외국인 수급·환율", "금리 인상 우려에 매도·환율 오름세 이어질 가능성", 1.25),
           note(3, "AI 설비 관련 업종", "전력·냉각 업종 변동성이 커질 가능성", 1.6), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.0s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 연합뉴스, 뉴스핌, MTN, 서울신문, 파이낸셜뉴스, 서울경제</div>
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
    {crow(daycard("오늘 밤 · 금(현지)", "12/11", "이번 주<br>마지막 거래일", .15, True), daycard("내일 아침 · 토", "12/12", "급락 뒤<br>한 주 정리", .3), gap=70)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("한 주 마무리는 내일 아침 8시,<br><b>밤사이 토크쇼에서 만나요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", "", 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("moon", "happy", "wave", p_helmet(), 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: AP, 연합뉴스, 서울경제, 이투데이, MTN, 서울신문, 뉴스핌, 파이낸셜뉴스<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.7, 1.3), 2: (3.8, 1.5), 3: (4.3, 1.55), 4: (4.2, 1.55), 5: (3.9, 1.5), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .5), (1, .05, "shutter", .6), (1, .05, "whoosh", .6), (1, .4, "thud", 1), (1, .6, "thud", .7), (1, .8, "boing", .6), (1, 1.0, "hmm", .5),
 (2, .05, "whoosh", .5), (2, .1, "pop", .6), (2, .4, "sad", .6), (2, .7, "pop", .8), (2, 1.2, "news", .6),
 (3, .05, "whoosh", .5), (3, .1, "pop", .7), (3, .4, "pop", .5), (3, .6, "whoosh", .4), (3, .8, "pop", .5), (3, 1.1, "slidedown", .7), (3, 1.4, "blip_down", .6), (3, 1.6, "blip_down", .6),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "pop", .7), (4, .6, "thud", .9), (4, 1.1, "blip_down", .6), (4, 1.25, "blip_down", .6), (4, 1.4, "blip_down", .6), (4, 1.7, "tick", .8),
 (5, .05, "whoosh", .5), (5, .2, "question", .7), (5, .5, "blip_down", .8), (5, .9, "CHECK1", 1), (5, 1.25, "CHECK2", 1), (5, 1.6, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
