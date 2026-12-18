"""2026-12-19 릴스 · 병원 진료(clinic) v3 — 장면 1 '엑스레이 판독실 — 깜박이며 켜지는 판독 라이트박스 속 금 간 반도체 다리뼈(마이크론 ▼6%대) + 놀란 의사 밤톨이 클로즈업 + 삐끗! + 걸을 수 있음 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "마이크론 6% 넘게 빠진 밤, 나스닥은 왜 올랐을까?" — 원인 찾기가 핵심(마이크론 급락에도 대형 기술주·소비재 등 S&P500 11개 업종 모두 상승, 3대 지수 사흘 연속 ▲).
          첫 칸(큰 지표·급변: 소비심리 지표 정도, 3대 지수 ▲1.23~1.92%) 해당 없음 → 둘째 칸 '원인 찾기' 1순위 detective는 12-17 사용(최근 3일 12-16 news·12-17 detective·12-18 talkshow)
          → 2순위 clinic(마지막 12-09, 최근 3일 미사용).
흐름: 1 결론(나스닥 ▲1.92%, '다른 업종이 받쳐 줬다') → 2 접수·증상: 환자 나스닥, 반도체 다리 삐끗(마이크론 ▼6%대 · 실적은 예상 상회, 이번 분기 전망이 기대를 겨우 넘음 · 수출 통제·중국 약세 걱정)
      → 3 진단: 다른 근육이 받쳐 걸었다(대형 기술주·소비재·사이버보안) → S&P500 11개 업종 모두 ▲
      → 4 검사 결과지: 다우 ▲1.23 · S&P ▲1.46 · 나스닥 ▲1.92, 사흘 연속 · 반도체지수 앞선 이틀 ▲15.2% 뒤 보합권 · 소비심리 56.4 10개월 최고
      → 5 한국 환자 코스피: 18일 5,150.48 ▼0.06% · 외국인 11거래일 연속 순매도 + 처방전 체크 3 → 6 다음 진료 예약(내일 주간 성적표 · 23일 현지 PCE).
비유: 한쪽 다리(반도체)를 삐끗했는데 다른 근육(다른 업종)이 받쳐 줘서 걸어 나간 환자. 최근 14일 비유(번지점프·공사 중단·반반 피자·한파·신호등·핫 차트·체온계·두 손·높이뛰기)와 다름.
숫자·사실은 posts/2026-12-19 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"
GREEN = "#2FA36B"

FX = """<style>
@keyframes flick{0%{opacity:.35}10%{opacity:1}18%{opacity:.5}28%,100%{opacity:1}}
@keyframes flash{0%{opacity:0}20%{opacity:.6}100%{opacity:0}}
@keyframes crack{from{stroke-dashoffset:var(--len)}to{stroke-dashoffset:0}}
@keyframes flex{0%,100%{transform:scale(1)}50%{transform:scale(1.1)}}
@keyframes beat{0%,100%{transform:scale(1)}15%{transform:scale(1.12)}30%{transform:scale(1)}}
.flick{animation:flick .5s steps(1) both}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.flex{display:inline-block;animation:flex .7s ease-in-out infinite}
.beat{display:inline-block;animation:beat .8s ease-out infinite}
.num .v{white-space:nowrap}
</style>"""

# 청진기·머리 거울 (캐릭터 좌표계 소품, clinic 예시에서 가져옴)
STETH = (f'<path d="M80 236 Q150 286 220 236" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M80 236 Q74 224 82 216 M220 236 Q226 224 218 216" fill="none" stroke="#5B6B8C" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M196 254 Q206 266 204 276" fill="none" stroke="#5B6B8C" stroke-width="7" stroke-linecap="round"/>'
         f'<circle cx="204" cy="284" r="12" fill="#C9D3E6" stroke="{L}" stroke-width="4"/>')
MIRROR = f'<circle cx="150" cy="118" r="20" fill="#E8F1FF" stroke="{L}" stroke-width="4"/><circle cx="150" cy="118" r="7" fill="#9FB7E0"/>'
DOC = STETH + MIRROR
# 환자 팔찌(나스닥)
BAND = (f'<rect x="96" y="226" width="108" height="40" rx="10" fill="#fff" stroke="{L}" stroke-width="4"/>'
        f'<text x="150" y="254" text-anchor="middle" font-size="22" fill="#7B6FD6" font-family="Jua">나스닥</text>')

def bone(w=300, d=.3):
    """엑스레이 속 다리뼈 + 금(파랑). 소품."""
    ln = 150
    return (f'<svg viewBox="0 0 200 420" width="{w}" height="{int(w*2.1)}" overflow="visible">'
            f'<path d="M70 40 a30 30 0 1 1 30 -10 a30 30 0 1 1 30 10 L118 380 a30 30 0 1 1 -18 25 a30 30 0 1 1 -18 -25 Z" '
            f'fill="#E7F0FF" stroke="#BFD3F2" stroke-width="6" stroke-linejoin="round" transform="translate(0 0)"/>'
            f'<path d="M78 200 L98 186 L92 214 L116 200 L108 226 L126 214" fill="none" stroke="#3B7BFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" '
            f'style="stroke-dasharray:{ln};--len:{ln};stroke-dashoffset:{ln};animation:crack .35s ease-out {d}s both"/></svg>')

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')

# 1 ── 결론 먼저 (엑스레이 판독실): 0초에 숫자·결론·의사(클로즈업, 놀람)·라이트박스(뼈)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 라이트박스 깜박 켜짐(0~.5) + 플래시(.05) → 금 그어짐·'삐끗!'(.3) → '걸을 수 있음' 도장(.6) → 의사 떨림·환자 통통(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 병원 · 12.19 SAT", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">마이크론 6% 넘게 빠진 밤, 나스닥</div>
  <div style="line-height:.9"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲1.92%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">다른 업종이 <span style="color:#FFD84D">받쳐 줬다</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#22304A">
  <div class="col" style="top:0;bottom:0">
    {crow(
      f'<div style="width:380px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "point", DOC)}</div></div>',
      f'<div style="position:relative;width:460px;height:600px">'
      f'<div class="abs flick" style="left:20px;top:20px;width:420px;height:560px;box-sizing:border-box;background:#0E1A2A;border:8px solid #C9D3E6;border-radius:22px;box-shadow:0 0 40px rgba(170,210,255,.45)">'
      f'<div class="abs" style="left:0;right:0;top:14px;text-align:center;font-size:36px;color:#BFD3F2">반도체 다리 · 엑스레이</div>'
      f'<div class="abs" style="left:140px;top:96px">{bone(140, .3)}</div>'
      f'<div class="abs" style="left:0;right:0;bottom:16px;text-align:center;font-size:44px;color:#8EC5FF">마이크론 ▼6%대</div></div>'
      f'{sfx("삐끗!", 250, 150, 70, .3, 10, "#8EC5FF")}'
      f'{stamp("걸을 수 있음!", 30, 300, .6, -8).replace('style="', 'style="font-size:52px;white-space:nowrap;', 1)}</div>', gap=0, align="center")}
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 접수·증상: 환자 나스닥, 반도체 다리 삐끗
S[2] = (1, page(FX + f'''
{head("접수 · 증상", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E6F0FA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {card('<div style="font-size:34px;color:#6B5A50">진료 차트 · 18일(현지) 접수</div><div style="font-size:58px;line-height:1.2">환자: <span style="color:#7B6FD6">나스닥</span></div>', 760, .1, "#FFFDF6")}
    {crow(chb("moon", "worried", "down", BAND, 240, .3, "a-sl", "shiver"),
          rbub("반도체 다리를<br><b>삐끗했어요</b>", .5, "t-left", "font-size:50px"), gap=36)}
    {stack('<div style="font-size:44px;line-height:1.1">증상 · 마이크론 18일 정규장</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.8s;color:{BLUE};-webkit-text-stroke:6px {L};paint-order:stroke fill">▼6%대</span></div>', gap=12)}
    {crow(card('<div style="font-size:34px;color:#6B5A50">지난 분기 실적</div><div style="font-size:52px;line-height:1.2;color:{RED}">예상 웃돎</div>'.replace("{RED}", RED), 380, 1.2, "#FFFDF2"),
          card('<div style="font-size:34px;color:#6B5A50">이번 분기 매출 전망</div><div style="font-size:52px;line-height:1.2;color:{BLUE}">기대 겨우 넘어</div>'.replace("{BLUE}", BLUE), 380, 1.4, "#FFFDF2"), gap=40)}
    {nar("미국 수출 통제·중국 약세도 <b>걱정거리</b>로 꼽았어요", 0, 0, 1.8, "font-size:38px;text-align:center")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 진단: 다른 근육이 받쳐 걸었다
def muscle(name, sub, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 8px;color:{L}">'
            f'<div style="font-size:64px;line-height:1"><span class="flex" style="color:{RED}">▲</span></div>'
            f'<div style="font-size:44px;line-height:1.2;margin-top:6px">{name}</div><div style="font-size:30px;line-height:1.25;color:#6B5A50;margin-top:4px">{sub}</div></div>')
S[3] = (1, page(FX + f'''
{head("진단 · 다른 근육이 받쳤다", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("bamtol", "happy", "point", DOC, 230, .1, "a-sl", "squish"),
          rbub("다리를 삐끗했는데<br><b>어떻게 걸었을까?</b>", .3, "t-left", "font-size:48px"), gap=30)}
    {crow(muscle("대형 기술주", "빅테크", .7), muscle("소비재", "소비 관련주", .85), muscle("사이버보안", "보안 관련주", 1.0), gap=40)}
    {stack('<div style="font-size:46px;line-height:1.1">S&amp;P500 11개 업종</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.3s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">모두 ▲</span></div>', gap=12)}
    {nar("반도체 빈자리를 <b>다른 업종</b>이 채웠어요", 0, 0, 1.7, "font-size:40px;text-align:center")}
  </div>
</div>
''', "#30366E"))

# 4 ── 검사 결과지
S[4] = (1, page(FX + f'''
{head("검사 결과지 · 18일(현지)", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "happy", "hold", p_tablet(), 210, .1, "a-sl", "squish"), rbub("3대 지수<br><b>사흘 연속 상승!</b>", .3, "t-left", "font-size:48px"), gap=36)}
    {crow(numbox("다우", "▲1.23%", (0, 260), 0, .6, RED), numbox("S&amp;P500", "▲1.46%", (0, 260), 0, .75, RED), numbox("나스닥", "▲1.92%", (0, 260), 0, .9, RED), gap=40)}
    {card(f'<div style="font-size:36px;color:#6B5A50">필라델피아 반도체지수</div><div style="font-size:54px;line-height:1.25">앞선 이틀 <span style="color:{RED}">▲15.2%</span> 뒤 <b>보합권</b></div>', 860, 1.2, "#FFFDF2")}
    {stack('<div style="font-size:44px;line-height:1.1">미시간대 소비심리 · 10개월 만에 최고</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.6s;color:{L}">56.4</span></div>', gap=10)}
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
      <div style="font-size:34px">그 전날(18일) 코스피 5,150.48</div>
      <div style="font-size:88px;line-height:1.05"><span class="punch" style="--d:.5s;color:{BLUE}">▼0.06%</span></div>
      <div style="font-size:32px">외국인은 11거래일 연속 순매도</div></div>
    {stack(note(1, "메모리 부담 이어질까", "마이크론 ▼6%대, 메모리 업종엔 부담이 남을 가능성", .9),
           note(2, "다른 업종으로 손 바뀜", "반도체 밖 업종으로 돈이 옮겨 가면 업종별로 엇갈릴 가능성", 1.25),
           note(3, "외국인 매도 멈출까", "매도가 멈추면 지수 부담이 덜해질 가능성", 1.6), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 한국경제, 서울경제, 뉴스1, 이데일리, 뉴스핌</div>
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
    {crow(daycard("내일 · 일요일", "12/20", "이번 주<br>주간 성적표", .15, True), daycard("23일(현지)", "PCE", "11월 미국<br>물가 지표", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#E3F5EA;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("이번 주 성적표는 내일 아침 8시,<br><b>밤사이 병원에서 알려 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", DOC, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("moon", "happy", "wave", BAND, 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 이데일리, 뉴스핌, 로이터, 이투데이, 머니투데이방송, 블록미디어<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.5), 3: (3.9, 1.5), 4: (3.9, 1.5), 5: (3.9, 1.45), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "tension", .5), (1, .05, "shutter", .6), (1, .3, "thud", 1), (1, .35, "blip_down", .5), (1, .6, "thud", .8), (1, .65, "sparkle", .6),
 (2, .05, "whoosh", .5), (2, .1, "pop", .7), (2, .3, "boing", .5), (2, .5, "pop", .8), (2, .8, "slidedown", .7), (2, 1.2, "pop", .6), (2, 1.4, "pop", .6), (2, 1.8, "tick", .8),
 (3, .05, "whoosh", .5), (3, .1, "boing", .5), (3, .3, "question", .7), (3, .7, "pop", .6), (3, .85, "pop", .7), (3, 1.0, "pop", .8), (3, 1.3, "ding", .9), (3, 1.7, "tick", .8),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "yay", .6), (4, .6, "pop", .6), (4, .75, "pop", .7), (4, .9, "pop", .8), (4, 1.2, "pop", .7), (4, 1.6, "dundun", .7),
 (5, .05, "question", .6), (5, .2, "pop", .7), (5, .5, "thud", .7), (5, .9, "CHECK1", 1), (5, 1.25, "CHECK2", 1), (5, 1.6, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
