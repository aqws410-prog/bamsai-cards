"""2026-12-10 릴스 · 뉴스 속보(news) v8 — '결론 먼저' 훅, 장면 1 '번지점프 현장 생중계 — 점프대에서 뚝 떨어졌다 줄에 튕겨 출발선으로 돌아오는 S&P500 공 + 출발선 점선 + LIVE 카메라 + 보합 마감 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "금리 올리자 1.4% 밀린 S&P500, 마감은 어땠을까?" — 연준 0.25%p 인상(4.00~4.25%)·내년 두 차례 추가 인상 시사(점도표 4.6%) = 금리 결정(큰 지표·급변).
          첫 칸 '큰 지표 발표·급변(금리 결정)' → 같은 칸 직전 12-05 talkshow(2순위) 다음이라 1순위 news 차례(마지막 11-25, 최근 3일 12-07 chat·12-08 detective·12-09 clinic 미사용).
흐름: 1 결론(장중 ▼1.4% → 다 되찾고 제자리, 번지점프) → 2 현장 기자: 연준 발표(4.00~4.25%, 12명 만장일치, 내년 말 4.1%→4.6%)
      → 3 전문가 해설: 번지 줄 = 장기 국채금리 하락(4.96%)·"물가 더 나빠지진 않았다" → 3대 지수 보합 → 4 한국은요? 반도체 점프(▲3.29%, 마이크론 ▲11.11%, SK하이닉스 ADR ▲4.73%) · 어제 코스피 ▼1.27%
      → 5 클로징 체크 3 → 6 예고(오늘 밤 11월 CPI)·인사.
비유: 번지점프 — 금리 발표에 쑥 떨어졌다가 줄(장기금리 하락·워시 발언)에 튕겨 출발선(보합)으로 복귀. 최근 14일 비유(깁스·편의점·한집살림·소나기·단골손님·자물쇠·울타리·단짠 디저트·구급상자·모임통장·우산·세일 매대·점도표 가격표)와 다름.
숫자·사실은 posts/2026-12-10 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes cord{0%{height:40px}28%{height:300px}50%{height:70px}68%{height:150px}84%{height:95px}100%{height:110px}}
@keyframes jump{0%{top:70px}28%{top:330px}50%{top:100px}68%{top:180px}84%{top:125px}100%{top:140px}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.2}}
.cord{animation:cord 1.3s cubic-bezier(.4,0,.4,1) .05s both}
.jump{animation:jump 1.3s cubic-bezier(.4,0,.4,1) .05s both}
.rec{animation:blink .8s steps(1) infinite}
.num .v{white-space:nowrap}
</style>"""

def ball(label, col="#FFD84D", s=110, fs=34):
    return (f'<div style="width:{s}px;height:{s}px;box-sizing:border-box;border-radius:50%;background:{col};border:6px solid {L};'
            f'display:flex;align-items:center;justify-content:center;font-size:{fs}px;line-height:1;box-shadow:0 6px 0 rgba(0,0,0,.2)">{label}</div>')

def bungee(w=470, h=470):
    """번지점프대: 왼쪽 탑 + 발판, 줄 끝에 S&P500 공이 뚝 떨어졌다 튕겨 출발선 근처로 돌아온다."""
    return (f'<div style="position:relative;width:{w}px;height:{h}px">'
            # 탑
            f'<div class="abs" style="left:20px;top:40px;width:150px;height:28px;background:#C9A27A;border:5px solid {L};border-radius:10px"></div>'
            f'<div class="abs" style="left:40px;top:68px;width:14px;height:{h-68}px;background:#8C6A50;border:4px solid {L};border-top:0"></div>'
            f'<div class="abs" style="left:126px;top:68px;width:14px;height:{h-68}px;background:#8C6A50;border:4px solid {L};border-top:0"></div>'
            f'<svg class="abs" style="left:40px;top:68px" width="104" height="{h-68}" overflow="visible">'
            + "".join(f'<path d="M8 {y} L96 {y+70} M96 {y} L8 {y+70}" stroke="{L}" stroke-width="5"/>' for y in (20, 120, 220, 320) if y + 70 < h - 68)
            + '</svg>'
            # 출발선(점선)
            f'<div class="abs" style="left:150px;right:0;top:190px;border-top:6px dashed #FFE36E"></div>'
            f'<div class="abs" style="right:0;top:146px;font-size:30px;color:#FFE36E">출발선</div>'
            # 줄 + 공
            f'<div class="abs cord" style="left:226px;top:36px;width:8px;background:#FF8A3D;border:3px solid {L};border-radius:4px"></div>'
            f'<div class="abs jump" style="left:175px">{ball("S&amp;P")}</div>'
            # 바닥 표시
            f'<div class="abs a-stamp" style="left:292px;top:360px;--d:.4s;--r:-6deg;font-size:42px;color:#7DBBFF;-webkit-text-stroke:3px {L};paint-order:stroke fill;white-space:nowrap">장중 ▼1.4%</div>'
            f'</div>')

# 1 ── 결론 먼저 (번지점프 현장 생중계): 0초에 숫자·결론·앵커(클로즈업, 놀람)·점프대가 모두 보인다
#      0~1초: 숫자 펀치(0) → 공이 뚝 떨어짐(.05~.4) → 바닥 '장중 ▼1.4%' 쾅(.4) → 줄에 튕겨 올라옴(.65) → '보합 마감' 도장(.8) → 앵커 통통(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 뉴스 · 12.10 THU", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#C9D6FF">📺 S&amp;P500 · 금리 인상 직후 장중</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:230px;color:#7DBBFF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼1.4%</span></div>
  <div style="font-size:80px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">다 되찾고 <span style="color:#FFE36E">제자리!</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#3C4485">
  <div class="abs" style="left:28px;top:22px;font-size:34px;color:#fff;display:flex;align-items:center;gap:12px"><span class="rec" style="display:inline-block;width:24px;height:24px;border-radius:50%;background:#FF5A5F;border:3px solid {L}"></span>LIVE · 번지점프 현장</div>
  <div class="col" style="top:70px;bottom:20px">
    {crow(
      f'<div style="position:relative;width:480px;height:480px">{bungee()}{stamp("보합 마감!", 296, 236, .8, 8).replace('style="', 'style="font-size:44px;white-space:nowrap;', 1)}</div>',
      f'<div style="position:relative;width:360px;height:520px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both">'
      f'<div class="abs hop" style="left:20px;top:150px;width:330px">{mascot("bamtol", "surprised", "point")}</div>'
      f'{sfx("띠용!", 120, 30, 84, .65, 8, "#FFE36E")}</div>', gap=20)}
  </div>
</div>
''', "#262B55"))

# 2 ── 현장 연결: 연준 발표 (솜부엉 기자)
S[2] = (1, page(FX + f'''
{head("현장 연결 · 워싱턴", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:72px;line-height:1.1"><span class="punch" style="--d:.1s">연준, 금리 <span style="color:#FF8A8F">0.25%p ▲</span></span></div>
    {stack('<div style="font-size:42px;line-height:1.1;color:#C9D6FF">미국 기준금리 (9일 현지)</div>',
           f'<div style="font-size:140px;line-height:.95;-webkit-text-stroke:7px {L};paint-order:stroke fill"><span class="thump" style="--d:.5s;color:#FFE36E">4.00~4.25%</span></div>',
           '<div style="font-size:40px;color:#FFF6EA">투표권 위원 12명 <span style="color:#FFE36E">모두 찬성</span></div>', gap=14)}
    <div class="a-pop" style="--d:1.1s;width:820px;box-sizing:border-box;background:#FFF8E1;color:{L};border:4px solid {L};border-radius:24px;text-align:center;padding:16px 0;font-size:44px;line-height:1.3">
      내년 말 금리 전망(점도표) <span style="color:{RED}">4.1% → 4.6%</span><br>= 내년 <span style="color:{RED}">두 번 더</span> 올릴 수도</div>
    {crow(chb("owl", "surprised", "hold", p_tablet(), 240, 1.5, "a-sl", "squish"), rbub("발표 직후<br><b>증시가 쑥 빠졌어요!</b>", 1.7, "t-left", "font-size:50px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 1분 해설: 번지 줄이 당겨 줬다
def why(icon, t, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:400px;height:220px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'text-align:center;padding:16px 10px;box-shadow:0 6px 0 rgba(0,0,0,.15)"><div style="font-size:64px;line-height:1.1">{icon}</div>'
            f'<div style="font-size:36px;line-height:1.3">{t}</div></div>')
S[3] = (1, page(FX + f'''
{head("1분 해설 · 번지 줄", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:70px;line-height:1.1"><span class="punch" style="--d:.1s">번지 <span style="color:#E8590C">줄</span>이 당겨 줬어요</span></div>
    {crow(why("📉", "장기 국채금리 ↓<br>10년물 4.96%", .4), why("🎙️", "워시 의장<br>“물가 더 나빠지진 않아”", .7), gap=50)}
    {crow(numbox("다우", "▼0.01%", (0, 250), 0, 1.1, BLUE), numbox("S&amp;P500", "▲0.01%", (0, 250), 0, 1.25, RED), numbox("나스닥", "▲0.16%", (0, 250), 0, 1.4, RED), gap=50)}
    {crow(chb("moon", "happy", "point", "", 230, 1.7, "a-sl", "squish"), rbub("떨어졌다 튕겨서<br><b>출발선으로 쏙!</b>", 1.9, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#30366E"))

# 4 ── 한국은요? 반도체 점프
S[4] = (1, page(FX + f'''
{head("한국은요?", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E2F6EA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("star", "surprised", "up", "", 220, .1, "a-sl", "hop"), rbub("한국 반도체는요?<br><b>어제 빠졌던데…</b>", .3, "t-left", "font-size:46px"), gap=36)}
    {stack('<div style="font-size:44px;line-height:1.1;color:#3B5A48">밤사이 미국 반도체지수</div>',
           f'<div style="font-size:160px;line-height:.95;-webkit-text-stroke:7px {L};paint-order:stroke fill"><span class="thump" style="--d:.8s;color:#FF6B6B">▲3.29%</span></div>', gap=10)}
    {crow(numbox("마이크론", "▲11.11%", (0, 300), 0, 1.1, RED), numbox("SK하이닉스 ADR", "▲4.73%", (0, 300), 0, 1.3, RED), gap=50)}
    <div class="a-drop" style="--d:1.6s;width:820px;box-sizing:border-box;background:#FFF8E1;border:4px solid {L};border-radius:22px;text-align:center;padding:14px 0;font-size:40px;line-height:1.35">
      어제(9일) 코스피 <span style="color:{BLUE}">▼1.27%</span> · 금리 결정 앞 경계감<br>밤사이 반도체 급등은 <span style="color:#E8590C">한국에 호재</span></div>
  </div>
</div>
''', "#4A3E78"))

# 5 ── 클로징 · 오늘 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:860px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:22px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#FFB27F;border:5px solid {L};font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:44px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("클로징 · 오늘의 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFF8E1;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("bamtol", "normal", "point", "", 200, .1, "a-sl", "squish"), rbub("오늘 한국장은<br>딱 <b>세 가지</b>만!", .3, "t-left", "font-size:48px"), gap=36)}
    {stack(note(1, "반도체 대형주", "미국 반도체 ▲3.29% · 어제 내린 반도체주 반등 시도 가능성", .6),
           note(2, "원/달러 환율", "한미 금리차 1.00%p(상단) · 외국인 수급과 함께 흔들릴 가능성", 1.05),
           note(3, "선물·옵션 동시 만기", "오늘(10일) · 장 막판 변동성이 커질 가능성", 1.5), gap=22)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: AP, 뉴스핌, 이투데이, 서울신문, 뉴스1, EBN, 파이낸셜뉴스</div>
''', "#FFE1CC"))

# 6 ── 예고·사인오프
S[6] = (1, page(FX + f'''
{head("밤사이 뉴스 · 마침", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📅 오늘 밤 (미국 10일)</div>
    <div style="font-size:84px;line-height:1.1"><span class="thump" style="--d:.3s">美 11월 물가(CPI)</span></div>
    <div class="a-rise" style="--d:.35s;font-size:44px">결과는 <span style="color:#FFC08A">내일 아침 8시</span>, 밤사이에서</div>
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("이상, <b>밤사이 뉴스</b>였습니다!", .65, "t-down", "font-size:46px;text-align:center")}
    {crow(chb("owl", "happy", "hold", p_tablet(), 250, .3, "a-sl", "squish"), '<div style="width:360px"></div>', chb("bamtol", "happy", "wave", "", 250, .4, "a-sr", "hop"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: AP, 뉴스핌, 이투데이, 서울신문, 이데일리, 뉴스1, EBN, 아시아경제<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.5), 3: (4.3, 1.5), 4: (3.9, 1.5), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .7), (1, .05, "whoosh", .7), (1, .4, "thud", 1), (1, .65, "boing", .9), (1, .8, "thud", .7), (1, 1.0, "ding", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .5, "sparkle", .6), (2, 1.1, "tick", .8), (2, 1.5, "boing", .5), (2, 1.7, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .7), (3, .4, "pop", .6), (3, .7, "pop", .7), (3, 1.1, "blip_down", .5), (3, 1.25, "pop", .6), (3, 1.4, "pop", .7), (3, 1.7, "boing", .5), (3, 1.9, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "question", .7), (4, .8, "sparkle", .8), (4, 1.1, "pop", .6), (4, 1.3, "pop", .7), (4, 1.6, "tick", .8),
 (5, .05, "news", .5), (5, .1, "whoosh", .5), (5, .3, "pop", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .3, "boing", .5), (6, .65, "pop", .8), (6, .9, "jingle", .9),
]
