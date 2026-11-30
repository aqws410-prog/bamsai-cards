"""2026-12-01 릴스 · 병원 진료(clinic) v4 — '결론 먼저' 훅, 장면 1 '응급실 심박 모니터 — 심전도가 크게 솟구치는 화면 + 환자 팔찌(코스피) + 깜빡이는 경보등 + 맥박 급상승 도장' 새 구도 (검수 전).
그날 상황: "코스피가 6% 뛰어오른 날, 미국 증시는 어떻게 마쳤을까?" — 30일 코스피 ▲6.21%(5,221.17) 급등이 주인공, 미국은 마지막 날 반등(나스닥 ▲1.45%)했지만 11월은 마이너스.
          첫 칸(큰 지표·급변) 해당 없음 → 표지가 원인을 묻지 않아 원인 찾기·원인 섞임 칸 해당 없음 → 이슈 나란히·개념·발언·해외 전파 칸 아님
          → '한국장이 주인공(급등)' 1순위 clinic(마지막 11-14, 최근 3일 11-28 detective·11-29 weather·11-30 chat 미사용).
흐름: 1 결론(코스피 ▲6.21% '하루 만에 5,200선!', 심박 모니터) → 2 증상 차트(5,221.17 ▲305.49p · 삼성전자 ▲7.04% · SK하이닉스 ▲11.44% · 코스닥 ▲3.89% · 사이드카)
      → 3 진단: 비유 '병원 구급상자에 약(증안펀드 10조7,600억원)을 실제로 채우기 시작 — 언제 꺼내 쓸지는 아직' + 미국 반도체 반등 + 외국인 3조1,736억원
      → 4 밤사이 미국 검진(나스닥 ▲1.45%, 3대 지수 상승, 그래도 11월은 나스닥 약 4%↓) → 5 처방전(오늘 체크 3) → 6 다음 진료 예약(젠슨 황 하원 출석 결과 내일 8시).
숫자·사실은 posts/2026-12-01 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE, GREEN = "#E03131", "#2F6BD8", "#2FA36B"

STETH = (f'<path d="M80 236 Q150 286 220 236" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M80 236 Q74 224 82 216 M220 236 Q226 224 218 216" fill="none" stroke="#5B6B8C" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M196 254 Q206 266 204 276" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="204" cy="284" r="12" fill="#C9D3E6" stroke="{L}" stroke-width="4"/>')
MIRROR = f'<circle cx="150" cy="118" r="20" fill="#E8F1FF" stroke="{L}" stroke-width="4"/><circle cx="150" cy="118" r="7" fill="#9FB7E0"/>'

FX = """<style>
@keyframes alarm{0%,49%{background:#FF4D4F;box-shadow:0 0 40px #FF4D4F}50%,100%{background:#7A2A2E;box-shadow:none}}
@keyframes blinkdot{0%,49%{opacity:1}50%,100%{opacity:.2}}
@keyframes lidopen{0%{transform:rotate(0)}100%{transform:rotate(-10deg)}}
@keyframes fillup{from{height:0}to{height:var(--h)}}
@keyframes dropin{0%{opacity:0;transform:translateY(-120px)}70%{opacity:1;transform:translateY(8px)}100%{opacity:1;transform:none}}
.alarm{animation:alarm .5s steps(1) infinite}
.blinkdot{animation:blinkdot .8s steps(1) infinite}
.ecg path.go{animation:draw .9s linear both;animation-delay:var(--d,0s)}
.lid{transform-origin:0 100%;animation:lidopen .5s ease-out both;animation-delay:var(--d,0s)}
.fill{animation:fillup .9s ease-out both;animation-delay:var(--d,0s)}
.dropin{animation:dropin .5s ease-out both;animation-delay:var(--d,0s)}
</style>"""

def ecg(w, h, d=0.05):
    """잔잔하다가 오른쪽 끝에서 크게 솟구치는 심전도 (초록 모니터 선)."""
    pts, x, base = [], 10, h * .62
    for i in range(4):
        pts += [(x, base), (x + 40, base), (x + 52, base - 30), (x + 62, base + 22), (x + 74, base), (x + 110, base)]
        x += 110
    pts += [(x, base), (x + 30, base), (x + 46, h * .06), (x + 64, h * .9), (x + 80, base - 10), (w - 10, h * .12)]
    s = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    ln = 2600
    return (f'<svg class="ecg" width="{w}" height="{h}" style="position:absolute;left:0;top:0;overflow:visible">'
            + "".join(f'<path d="M0 {h*k:.0f} H{w}" stroke="rgba(90,255,170,.12)" stroke-width="2"/>' for k in (.2, .4, .6, .8))
            + "".join(f'<path d="M{w*k:.0f} 0 V{h}" stroke="rgba(90,255,170,.12)" stroke-width="2"/>' for k in (.2, .4, .6, .8))
            + f'<path class="go" d="M{s.replace(" ", " L")}" fill="none" stroke="#5CFFAE" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" '
            f'style="stroke-dasharray:{ln};--len:{ln};stroke-dashoffset:{ln};--d:{d}s;filter:drop-shadow(0 0 8px #5CFFAE)"/></svg>')

# 1 ── 결론 먼저 (응급실 심박 모니터): 0초에 숫자·결론·의사(클로즈업, 놀람)·모니터·팔찌가 모두 보인다
#      0~1초: 숫자 펀치(0) → 경보등 깜빡(상시) → 심전도 그리기(.05~.95, 끝에서 솟구침) → 말풍선(.2) → '맥박 급상승' 도장(.45) → '두근!'(.7) → 의사 떨림(상시)
MW, MH = 560, 330
S[1] = (1, page(FX + f'''
{stars(12, 1201, 0, 180)}
{head("밤사이 병원 · 12.01 TUE", 1, "#F6EEE4")}
<div class="abs" style="left:0;width:1080px;top:196px;text-align:center;font-size:46px;color:#C9D6FF">30일 서울 · 코스피</div>
<div class="abs" style="left:0;width:1080px;top:252px;text-align:center"><span class="punch" style="--d:0s;font-size:236px;line-height:1;color:#FF6B6B;-webkit-text-stroke:10px {L};paint-order:stroke fill">▲6.21%</span></div>
<div class="abs" style="left:0;width:1080px;top:506px;text-align:center;font-size:80px;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">하루 만에 <span style="color:#FFE36E">5,200선!</span></div>
<div class="panel" style="left:44px;top:640px;width:982px;height:780px;background:#2B3A4A">
  <div class="abs" style="left:0;right:0;top:0;height:70px;background:#21303D;border-bottom:5px solid {L}"></div>
  <div class="abs" style="left:{P}px;top:14px;font-size:34px;color:#BFF5DA">✚ 응급실 · 3번 침대</div>
  <div class="abs alarm" style="right:{P}px;top:12px;width:46px;height:46px;border-radius:50%;border:4px solid {L}"></div>
  <div class="abs" style="left:{P}px;top:100px;width:{MW}px;height:{MH + 70}px;box-sizing:border-box;background:#0B1A14;border:7px solid #8FA3B5;border-radius:22px;overflow:hidden">
    <div class="abs" style="left:18px;top:10px;font-size:30px;color:#5CFFAE"><span class="blinkdot">●</span> 맥박 모니터 · 환자 코스피</div>
    <div class="abs" style="left:10px;top:56px;width:{MW - 34}px;height:{MH - 20}px">{ecg(MW - 34, MH - 20)}</div>
  </div>
  <div class="abs" style="left:{P}px;top:{100 + MH + 90}px;background:#FFF6EA;border:5px solid {L};border-radius:40px;padding:6px 26px;font-size:36px;transform:rotate(-3deg)">🏷 환자: <b style="color:#E8590C;font-weight:400">코스피</b> · 30일</div>
  <div class="abs" style="left:{P + MW - 180}px;top:{100 + MH + 170}px"><div class="stamp a-stamp" style="position:relative;--d:.45s;--r:-8deg;font-size:62px;white-space:nowrap">맥박 급상승!</div></div>
  <div class="abs" style="left:560px;top:150px;width:430px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "point", STETH + MIRROR)}</div></div>
  {bub("이렇게 <b>펄쩍</b>?!", 600, 90, .2, "t-down", "40%", "font-size:44px;padding:14px 26px")}
  {sfx("두근!", 200, 190, 100, .7, 10, "#FF6B6B")}
</div>
''', "#262B55"))

# 2 ── 증상 기록 (진료 차트 클립보드)
S[2] = (1, page(FX + f'''
{head("증상 기록 · 30일 서울", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1200px;background:#3A4080;--d:0s">
  <div class="abs" style="left:{P}px;top:40px;width:{IW}px;height:760px;box-sizing:border-box;background:#FFFDF5;border:5px solid {L};border-radius:24px">
    <div class="abs" style="left:331px;top:-26px;width:240px;height:56px;background:#9AA3B8;border:5px solid {L};border-radius:14px"></div>
    <div class="abs" style="left:0;right:0;top:50px;text-align:center;font-size:40px;color:#6B5A50">📋 진료 차트 · 코스피</div>
    <div class="abs" style="left:0;right:0;top:110px;text-align:center;font-size:130px;line-height:1.1"><span class="punch" style="--d:.15s">5,221.17</span></div>
    <div class="abs a-pop" style="left:0;right:0;top:270px;text-align:center;font-size:64px;color:{RED};--d:.4s">▲305.49p</div>
    {numbox("삼성전자", "▲7.04%", (P, 391), 390, .7, RED)}
    {numbox("SK하이닉스", "▲11.44%", (P + 391 + 40, 391), 390, .9, RED)}
    {numbox("코스닥", "▲3.89%", (P, 391), 560, 1.1, RED)}
    <div class="abs a-stamp" style="left:{P + 431}px;top:575px;--d:1.3s;--r:-6deg;background:#FFE36E;border:5px solid {L};border-radius:18px;padding:8px 18px;font-size:38px;text-align:center;width:391px;box-sizing:border-box">매수 사이드카<br>발동!</div>
  </div>
  {ch(mascot("star", "surprised", "up"), P, 860, 250, 1.6, "a-sl", "hop")}
  {bub("왜 이렇게<br><b>펄쩍 뛰었어요?</b>", 330, 900, 1.8, "t-left", style="font-size:48px")}
</div>
''', "#2B3060"))

# 3 ── 진단: 구급상자(증안펀드)에 약을 채우기 시작 + 미국 반도체 반등 + 외국인
def kit(d):
    pills = "".join(f'<div class="abs dropin" style="left:{40 + i*80}px;top:120px;width:60px;height:60px;border-radius:50%;background:{c};border:4px solid {L};--d:{d + .3 + i*.12:.2f}s"></div>'
                    for i, c in enumerate(["#FFB27F", "#BFD3FF", "#FFE59A", "#A8E6C1", "#FFB27F"]))
    return (f'<div class="abs a-pop" style="left:{P}px;top:180px;width:470px;height:300px;--d:{d}s">'
            f'<div class="abs" style="left:0;top:90px;width:470px;height:210px;box-sizing:border-box;background:#fff;border:6px solid {L};border-radius:24px;overflow:hidden">'
            f'<div class="abs fill" style="left:0;right:0;bottom:0;--h:60%;--d:{d + .3}s;background:#FFE3E3"></div>'
            f'<div class="abs" style="left:175px;top:40px;width:120px;height:120px;font-size:120px;line-height:120px;text-align:center;color:{RED}">✚</div></div>'
            f'<div class="abs lid" style="left:0;top:50px;width:470px;height:44px;background:#E8484A;border:6px solid {L};border-radius:18px;box-sizing:border-box;--d:{d + .15}s"></div>'
            f'{pills}</div>')
S[3] = (1, page(FX + f'''
{head("진단 · 왜 뛰었나", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1200px;background:#F3EEFF;--d:0s">
  <div class="abs" style="left:{P}px;top:36px;font-size:50px">① <span style="color:#E8590C">증안펀드</span> = 병원 구급상자</div>
  {kit(.1)}
  {ch(mascot("moon", "happy", "hold", p_card("증안펀드", "10조7,600억")), 560, 130, 330, .4, "a-sr", "squish")}
  {nar("약(돈)을 <b>실제로 채우기 시작</b> · 언제 꺼내 쓸지는 아직", P, 520, 1.0, f"font-size:38px;width:{IW}px;box-sizing:border-box;text-align:center")}
  <div class="abs a-sl" style="left:{P}px;top:640px;width:{IW}px;height:170px;box-sizing:border-box;--d:1.6s;background:#fff;border:5px solid {L};border-radius:24px;padding:22px 30px">
    <div style="font-size:48px">② 금요일 밤 <span style="color:{RED}">미국 반도체 반등</span></div>
    <div style="font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#5B5070;margin-top:8px">서울 장이 끝난 뒤의 소식이 월요일에 반영</div></div>
  <div class="abs a-sl" style="left:{P}px;top:850px;width:{IW}px;height:170px;box-sizing:border-box;--d:2.1s;background:#fff;border:5px solid {L};border-radius:24px;padding:22px 30px">
    <div style="font-size:48px">③ 외국인 <span class="thump" style="--d:2.5s;color:{RED}">3조1,736억원</span> 순매수</div>
    <div style="font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#5B5070;margin-top:8px">외국인 투자자가 판 것보다 산 게 훨씬 많았어요</div></div>
  {ch(mascot("bamtol", "happy", "point", STETH + MIRROR), P, 1000, 200, 2.6, "a-sl", "squish")}
  {bub("세 가지가 <b>한꺼번에!</b>", 290, 1050, 2.8, "t-left", style="font-size:42px;padding:12px 24px")}
</div>
''', "#30366E"))

# 4 ── 밤사이 미국 검진: 마지막 날은 올랐지만 11월은 마이너스
S[4] = (1, page(FX + f'''
{head("밤사이 미국 검진", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1200px;background:#E2F6EA;--d:0s">
  <div class="abs" style="left:0;right:0;top:36px;text-align:center;font-size:44px">🇺🇸 30일(현지) · 11월 마지막 날 나스닥</div>
  <div class="abs" style="left:0;right:0;top:100px;text-align:center;font-size:190px;line-height:1"><span class="punch" style="--d:.15s;color:{RED};-webkit-text-stroke:7px {L};paint-order:stroke fill">▲1.45%</span></div>
  {numbox("다우", "▲0.10%", COL3[0], 330, .5, RED)}
  {numbox("S&amp;P500", "▲0.65%", COL3[1], 330, .65, RED)}
  {numbox("나스닥", "▲1.45%", COL3[2], 330, .8, RED)}
  <div class="abs a-fade" style="left:0;right:0;top:500px;text-align:center;font-size:38px;color:#2F4A3A;--d:1.0s">AI주가 반등을 이끌었어요</div>
  {ch(mascot("owl", "worried", "hold", p_tablet()), P, 600, 260, 1.4, "a-sl", "squish")}
  {bub("그래도 <b>11월 한 달</b>은<br>3대 지수 모두 ▼", 330, 630, 1.6, "t-left", style="font-size:44px")}
  <div class="abs a-pop" style="left:{P}px;top:900px;width:{IW}px;height:200px;box-sizing:border-box;--d:2.1s;background:#3A3460;color:#FFF6EA;border:5px solid {L};border-radius:26px;text-align:center;padding-top:22px">
    <div style="font-size:38px;color:#FFC08A">📉 11월 성적표 · 나스닥</div>
    <div style="font-size:64px;margin-top:6px">약 4% <span class="thump" style="--d:2.4s;color:#8EC5FF">▼</span></div></div>
</div>
''', "#4A3E78"))

# 5 ── 처방전 (오늘 체크 3)
PILL = lambda c: f'<svg viewBox="0 0 80 80" width="76"><g transform="rotate(-35 40 40)"><rect x="8" y="26" width="64" height="28" rx="14" fill="#fff" stroke="{L}" stroke-width="4"/><path d="M40 26 h18 a14 14 0 0 1 0 28 h-18z" fill="{c}" stroke="{L}" stroke-width="4"/></g></svg>'
items = [(PILL("#BFD3FF"), "오전 9시 11월 수출", "반도체 수출 흐름 확인"),
         (PILL("#FFE59A"), "젠슨 황 美 하원 출석", "오늘(현지) 비공개 조사"),
         (PILL("#FFB27F"), "증안펀드 얼마나 키울까", "증액 규모는 아직 미정")]
cards = "".join(
    f'<div class="panel a-sl" style="left:44px;top:{580+i*230}px;width:982px;height:200px;background:#fff;--d:{.5+i*.45:.2f}s;display:flex;align-items:center;gap:22px;padding:0 30px;box-sizing:border-box">'
    f'<div style="flex:none;width:84px;height:84px;border-radius:50%;background:#FFB27F;border:5px solid {L};font-size:52px;display:flex;align-items:center;justify-content:center">{i+1}</div>'
    f'<div style="flex:none">{ic}</div>'
    f'<div><div style="font-size:54px">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:30px;color:#6B5A50;margin-top:4px">{d}</div></div></div>'
    for i, (ic, t, d) in enumerate(items))
S[5] = (1, page(FX + f'''
<div class="abs" style="right:-170px;top:-170px;width:520px;height:520px;border-radius:50%;background:#FFC6A0"></div>
{head("처방전 · 오늘 한국장", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:340px;background:#FFFDF6;--d:0s">
  <div class="abs" style="left:{P}px;top:34px;font-size:96px;color:{GREEN}">℞ 처방전</div>
  <div class="abs" style="left:{P}px;top:160px;font-size:52px">오늘은 이 <span style="color:#E8590C">3가지</span>!</div>
  {ch(mascot("bamtol", "happy", "point", STETH + MIRROR), 640, 40, 280, .15, "a-sr", "squish")}
</div>
{cards}
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.8s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 로이터, 재경일보, 이데일리, 경향신문, 데일리한국, 뉴시스, 아시아경제</div>
''', "#FFE1CC"))

# 6 ── 다음 진료 예약
S[6] = (1, page(FX + f'''
{head("밤사이 병원 · 마침", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:420px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="abs" style="left:44px;top:40px;font-size:40px;color:#FFC08A">다음 진료 예약</div>
  <div class="abs" style="left:44px;top:100px;font-size:72px;line-height:1.2">젠슨 황 하원 출석<br>내일 아침 8시</div>
  <div class="abs a-rise" style="left:44px;top:300px;--d:.3s;font-size:42px">3일(현지)엔 <span style="color:#FFC08A">상원 공개 청문회</span></div>
</div>
<div class="panel a-pop" style="left:44px;top:660px;width:982px;height:560px;background:#FFE9C2;--d:.15s">
  <div class="abs" style="left:300px;top:330px;width:380px;height:380px;border-radius:50%;background:#FFC46B;border:5px solid {L};animation:sunrise 1s cubic-bezier(.2,.9,.3,1) both"></div>
  {ch(mascot("star", "happy", "wave"), 40, 250, 250, .3, "a-sl", "hop")}
  {ch(mascot("bamtol", "happy", "wave", STETH), 640, 210, 290, .4, "a-sr", "squish")}
  {bub("오늘도 건강하게!<br><b>밤사이 병원</b>이었습니다", 290, 30, .65, "t-down", "60%", "font-size:42px")}
</div>
<div class="abs a-pop" style="left:0;right:0;top:1270px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1410px;color:#6B5A50;--d:1.0s">출처: 뉴스핌, 파이낸셜뉴스, MTN, 폭스비즈니스, 이투데이, 로이터, 경향신문 · 정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.6), 3: (4.4, 1.6), 4: (3.9, 1.6), 5: (4.1, 1.6), 6: (3.2, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "beep", .9), (1, .05, "scan", .5), (1, .2, "pop", .9), (1, .45, "thud", 1), (1, .7, "boing", .7), (1, .8, "beep", .7), (1, 1.4, "beep", .5),
 (2, .05, "whoosh", .5), (2, .15, "thud", .8), (2, .4, "sparkle", .7), (2, .7, "pop", .6), (2, .9, "pop", .6), (2, 1.1, "pop", .6), (2, 1.3, "thud", .8), (2, 1.6, "boing", .6), (2, 1.8, "question", .8),
 (3, .05, "whoosh", .5), (3, .1, "pop", .6), (3, .3, "sparkle", .6), (3, .4, "boing", .6), (3, 1.0, "tick", .8), (3, 1.6, "whoosh", .5), (3, 2.1, "whoosh", .5), (3, 2.5, "chaching", .6), (3, 2.8, "ding", .8),
 (4, .05, "whoosh", .5), (4, .15, "sparkle", .8), (4, .5, "pop", .6), (4, .65, "pop", .6), (4, .8, "pop", .6), (4, 1.0, "tick", .7), (4, 1.6, "hmm", .6), (4, 2.1, "slidedown", .6),
 (5, .05, "whoosh", .5), (5, .15, "pop", .7), (5, .5, "CHECK1", 1), (5, .95, "CHECK2", 1), (5, 1.4, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .3, "whoosh", .5), (6, .4, "boing", .7), (6, .65, "pop", .8), (6, .9, "jingle", .9),
]
