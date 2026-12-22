"""2026-12-23 릴스 · 병원 진료(clinic) v4 — '결론 먼저' 훅, 장면 1 '응급실 심전도 모니터 — 그려지다 뚝 꺾이는 반도체 환자의 심전도 선 + 깜박이는 빨간 경보등 + 삐삐! + 겹악재 도장 + 놀란 의사 밤톨이 클로즈업' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "반도체 4.57% 급락한 밤, 무엇이 두 번 때렸을까?" — 원인 찾기가 핵심(美 하원 칩 수출통제법 331대 0 통과 + S&P글로벌의 엔비디아 신용등급 강등이 겹쳐 반도체지수 ▼4.57%).
          첫 칸(큰 지표 발표·급변: 소비자신뢰지수 정도, 3대 지수 ▼0.04~1.08%) 해당 없음 → 둘째 칸 '원인 찾기' 1순위 detective는 12-22 사용(최근 3일 12-20 weather·12-21 chat·12-22 detective)
          → 2순위 clinic(마지막 12-19, 최근 3일 미사용).
흐름: 1 결론(반도체지수 ▼4.57%, '악재 두 방에 급락', 심전도 뚝) → 2 접수·증상: 환자 반도체, 엔비디아 ▼4.6%·AMD ▼5.8%·SK하이닉스 ADR ▼4.59%, 나스닥 ▼1.08%
      → 3 진단: 감기에 몸살까지(감기=칩 수출통제법 하원 331대 0·대통령 서명만 남음, 몸살=엔비디아 신용등급 AA→AA-)
      → 4 검사 결과지: 다우 ▼0.04 · S&P500 ▼0.42(5거래일 만에 하락) · 나스닥 ▼1.08 · 브렌트유 ▲3.6%(중동 유조선 공격) · 소비자신뢰지수 92.2(▼10.2p)
      → 5 한국 환자 코스피: 22일 5,173.41 ▼2.21% · 외국인 13거래일 연속 순매도 + 처방전 체크 3 → 6 다음 진료 예약(오늘 밤 10:30 PCE·GDP, 24일 조기 폐장·25일 휴장).
비유: 반도체 환자가 감기(수출통제법)에 몸살(신용등급 강등)까지 겹쳐 앓아누웠다. 최근 14일 비유(엘리베이터·시소·무지개·엑스레이·높이뛰기·두 손·체온계·핫 차트·신호등·번지점프·공사 중단·반반 피자·한파)와 다름.
숫자·사실은 posts/2026-12-23 카드·sources.md에 있는 것만 쓴다. 원인은 출처들이 공통으로 꼽은 두 가지(법안·등급 강등)만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"
GREEN = "#2FA36B"

FX = """<style>
@keyframes ecg{from{stroke-dashoffset:var(--len)}to{stroke-dashoffset:0}}
@keyframes alarm{0%,49%{background:#FF4D4D;box-shadow:0 0 30px rgba(255,77,77,.95)}50%,100%{background:#5A1E1E;box-shadow:none}}
@keyframes beat{0%,100%{transform:scale(1)}15%{transform:scale(1.12)}30%{transform:scale(1)}}
@keyframes sway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
.alarm{animation:alarm .4s steps(1) infinite}
.beat{display:inline-block;animation:beat .8s ease-out infinite}
.sway{display:inline-block;animation:sway 1.2s ease-in-out infinite}
.num .v{white-space:nowrap}
</style>"""

# 청진기·머리 거울 (캐릭터 좌표계 소품)
STETH = (f'<path d="M80 236 Q150 286 220 236" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M80 236 Q74 224 82 216 M220 236 Q226 224 218 216" fill="none" stroke="#5B6B8C" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M196 254 Q206 266 204 276" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="204" cy="284" r="12" fill="#C9D3E6" stroke="{L}" stroke-width="4"/>')
MIRROR = f'<circle cx="150" cy="118" r="20" fill="#E8F1FF" stroke="{L}" stroke-width="4"/><circle cx="150" cy="118" r="7" fill="#9FB7E0"/>'
DOC = STETH + MIRROR


def monitor():
    """심전도 모니터: 0.1~0.75초 선이 그려지다 끝에서 뚝 꺾임, 빨간 경보등 상시 깜박."""
    ln = 900
    path = "M10 120 L60 120 L75 70 L90 170 L105 120 L150 120 L165 70 L180 170 L195 120 L240 120 L255 80 L268 120 L290 120 L330 236 L390 244"
    return (f'<div style="position:relative;width:500px;height:540px;box-sizing:border-box;background:#3A4458;border:7px solid {L};border-radius:26px;padding:20px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;height:50px">'
            f'<div style="font-size:36px;color:#D8E6FF">반도체 환자</div><div class="alarm" style="width:44px;height:44px;border-radius:50%;border:4px solid {L}"></div></div>'
            f'<div style="margin-top:14px;height:340px;background:#0C1A14;border:5px solid {L};border-radius:16px;overflow:hidden">'
            f'<svg viewBox="0 0 400 270" width="100%" height="100%">'
            f'<path d="M0 67 H400 M0 135 H400 M0 202 H400 M100 0 V270 M200 0 V270 M300 0 V270" stroke="#1E3A2C" stroke-width="2"/>'
            f'<path d="{path}" fill="none" stroke="#5CFF9D" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" '
            f'style="stroke-dasharray:{ln};--len:{ln};stroke-dashoffset:{ln};animation:ecg .65s linear .1s both"/>'
            f'</svg></div>'
            f'<div style="margin-top:14px;text-align:center;font-size:40px;color:#8EC5FF">필라델피아 반도체지수</div></div>')


def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')


def patient(w=230, d=0):
    """앓는 반도체 칩 환자 + 얼음주머니(상자 안에 소품 포함)."""
    bag = (f'<div class="abs" style="left:{int(w*.30)}px;top:30px;width:{int(w*.42)}px;height:{int(w*.16)}px;background:#BFE3FF;'
           f'border:4px solid {L};border-radius:30px"></div>')
    return (f'<div class="a-sl" style="--d:{d}s;position:relative;width:{w}px;padding-top:24px">'
            f'<div class="shiver">{chip("#8EC5FF", "tired")}</div>{bag}</div>')


# 1 ── 결론 먼저 (응급실 심전도 모니터): 0초에 숫자·결론·의사(클로즈업, 놀람)·모니터가 모두 보인다
#      0~1초: 숫자 펀치(0) → 심전도 선 그려짐(.1~.75) + 경보등 깜박(상시) → '삐삐!'(.4) → 선 뚝 꺾임(.6~.75) → '겹악재!' 도장 쾅(.7) → 의사 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 병원 · 12.23 WED", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">🚨 美 칩 수출통제법 + 엔비디아 등급 강등</div>
  <div style="line-height:.9"><span class="punch" style="--d:0s;font-size:230px;color:#6FA8FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼4.57%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">반도체, <span style="color:#FFD84D">악재 두 방</span>에 급락</div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#1E2A3E">
  <div class="col" style="top:0;bottom:0">
    {crow(
      f'<div style="position:relative">{monitor()}'
      f'{sfx("삐삐!", 300, -30, 72, .4, 10, "#FF6B6B")}'
      f'{stamp("겹악재!", 40, 230, .7, -8).replace('style="', 'style="font-size:56px;white-space:nowrap;', 1)}</div>',
      f'<div style="width:410px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "point", DOC)}</div></div>',
      gap=20, align="center")}
  </div>
</div>
''', "#262B55"))

# 2 ── 접수·증상: 환자 반도체
S[2] = (1, page(FX + f'''
{head("응급 접수 · 증상", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E6F0FA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {card('<div style="font-size:34px;color:#6B5A50">진료 차트 · 22일(현지) 접수</div><div style="font-size:58px;line-height:1.2">환자: <span style="color:#2F6BD8">반도체</span></div>', 760, .1, "#FFFDF6")}
    {crow(patient(220, .3), rbub("온몸이<br><b>으슬으슬해요…</b>", .5, "t-left", "font-size:50px"), gap=40)}
    <div style="color:{L}">{crow(numbox("엔비디아", "▼4.6%", (0, 250), 0, .8, BLUE), numbox("AMD", "▼5.8%", (0, 250), 0, .95, BLUE), numbox("SK하이닉스<br>ADR", "▼4.59%", (0, 250), 0, 1.1, BLUE), gap=40)}</div>
    {stack('<div style="font-size:44px;line-height:1.1">열이 번져 나스닥까지</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.4s;color:{BLUE};-webkit-text-stroke:6px {L};paint-order:stroke fill">▼1.08%</span></div>', gap=10)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 진단: 감기에 몸살까지
def ill(tag, name, l1, l2, d, color):
    return (f'<div class="a-pop" style="--d:{d}s;width:410px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:18px 10px;color:{L}">'
            f'<div style="display:inline-block;background:{color};color:#fff;border:4px solid {L};border-radius:999px;padding:2px 24px;font-size:36px">{tag}</div>'
            f'<div style="font-size:54px;line-height:1.2;margin-top:10px">{name}</div>'
            f'<div style="font-size:32px;line-height:1.3;color:#6B5A50;margin-top:6px">{l1}<br>{l2}</div></div>')
S[3] = (1, page(FX + f'''
{head("진단 · 두 가지 병이 겹쳤다", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("bamtol", "worried", "point", DOC, 230, .1, "a-sl", "squish"),
          rbub("감기에 몸살까지<br><b>겹쳤네요!</b>", .3, "t-left", "font-size:50px"), gap=30)}
    {crow(ill("감기", "칩 수출통제법", "美 하원 331대 0 통과", "대통령 서명만 남아", .7, "#5B8DEF"),
          ill("몸살", "신용등급 강등", "S&amp;P글로벌, 엔비디아", "AA → AA-", 1.0, "#E8590C"), gap=40)}
    {stack('<div style="font-size:46px;line-height:1.1">두 악재가 한꺼번에</div>',
           f'<div style="font-size:140px;line-height:1.05"><span class="punch" style="--d:1.4s;color:#E8590C;-webkit-text-stroke:6px {L};paint-order:stroke fill">겹악재</span></div>', gap=10)}
    {nar("법안은 <b>대통령이 서명하면 발효</b>돼요", 0, 0, 1.8, "font-size:40px;text-align:center")}
  </div>
</div>
''', "#30366E"))

# 4 ── 검사 결과지
S[4] = (1, page(FX + f'''
{head("검사 결과지 · 22일(현지)", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "worried", "hold", p_tablet(), 210, .1, "a-sl", "squish"), rbub("S&amp;P500은<br><b>5거래일 만에 하락</b>", .3, "t-left", "font-size:48px"), gap=36)}
    <div style="color:{L}">{crow(numbox("다우", "▼0.04%", (0, 250), 0, .6, BLUE), numbox("S&amp;P500", "▼0.42%", (0, 250), 0, .75, BLUE), numbox("나스닥", "▼1.08%", (0, 250), 0, .9, BLUE), gap=40)}</div>
    {card(f'<div style="font-size:36px;color:#6B5A50">중동 유조선 공격 · 브렌트유</div><div style="font-size:60px;line-height:1.25"><span style="color:{RED}">▲3.6%</span> 93.90달러</div>', 840, 1.2, "#FFFDF2")}
    {stack('<div style="font-size:44px;line-height:1.1">美 소비자신뢰지수 · 한 달 새 10.2p 하락</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.6s;color:{BLUE}">92.2</span></div>', gap=10)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 환자 코스피 + 처방전 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:{GREEN};border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.25">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;line-height:1.35;color:#5B5070;margin-top:8px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("한국 환자 · 코스피 처방전", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("star", "surprised", "up", "", 180, .05, "a-sl", "hop"), rbub("우리 코스피는요?", .2, "t-left", "font-size:46px"), gap=30)}
    <div class="a-pop" style="--d:.4s;width:840px;box-sizing:border-box;background:#EEF4FF;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:34px">하루 먼저 앓았어요 · 22일 5,173.41</div>
      <div style="font-size:88px;line-height:1.05"><span class="punch" style="--d:.5s;color:{BLUE}">▼2.21%</span></div>
      <div style="font-size:32px">외국인은 13거래일 연속 순매도</div></div>
    {stack(note(1, "반도체, 하루 더 흔들릴까", "SK하이닉스 ADR ▼4.59%, 서명 소식에 변동성 커질 가능성", .9),
           note(2, "외국인 14거래일째?", "매도가 이어지면 환율과 지수에 부담이 될 가능성", 1.25),
           note(3, "유가 급등과 PCE", "물가가 예상(3.7%)보다 높으면 금리 부담이 커질 가능성", 1.6), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 뉴스핌, 서울신문, 파이낸셜뉴스, 이데일리, AP, 이투데이</div>
''', "#FFE1CC"))

# 6 ── 다음 진료 예약 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:330px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:70px;line-height:1.15">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 진료 예약", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#2F4A5E;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#9FE6C0">＋ 예약 안내</div>
    {crow(daycard("오늘 밤 10:30", "PCE", "11월 미국 물가<br>+ 3분기 GDP", .15, True), daycard("24일 조기 폐장", "12/25", "성탄절<br>한·미 증시 휴장", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#E3F5EA;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("PCE 결과는 내일 아침 8시,<br><b>밤사이 병원에서 알려 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", DOC, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: AP, 이데일리, 서울신문, 블록미디어, 한국경제, 지디넷코리아<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.5), 3: (4.0, 1.5), 4: (3.9, 1.5), 5: (3.9, 1.45), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "tension", .5), (1, .1, "tick", .5), (1, .3, "tick", .5), (1, .4, "wrong", .7), (1, .6, "slidedown", .7), (1, .7, "thud", 1), (1, .8, "blip_down", .5),
 (2, .05, "whoosh", .5), (2, .1, "pop", .7), (2, .3, "boing", .5), (2, .5, "sad", .6), (2, .8, "blip_down", .6), (2, .95, "blip_down", .6), (2, 1.1, "blip_down", .6), (2, 1.4, "slidedown", .7),
 (3, .05, "whoosh", .5), (3, .1, "boing", .5), (3, .3, "pop", .8), (3, .7, "pop", .7), (3, 1.0, "pop", .8), (3, 1.4, "dundun", .8), (3, 1.8, "tick", .8),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "pop", .7), (4, .6, "pop", .6), (4, .75, "pop", .7), (4, .9, "pop", .8), (4, 1.2, "pop", .7), (4, 1.6, "blip_down", .7),
 (5, .05, "question", .6), (5, .2, "pop", .7), (5, .5, "thud", .7), (5, .9, "CHECK1", 1), (5, 1.25, "CHECK2", 1), (5, 1.6, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
