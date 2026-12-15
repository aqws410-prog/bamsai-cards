"""2026-12-16 릴스 · 뉴스 속보(news) v9 — '결론 먼저' 훅, 장면 1 '물가 체온계 경보 — 예상 0.2% 눈금을 뚫고 0.4%까지 치솟는 대형 체온계 + 피어오르는 김 + 회전 경광등 + LIVE + 놀란 앵커 밤톨이 + 과열 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "오라클은 날았는데 다우는 왜 주저앉았을까?" — 11월 근원 PPI 전월비 0.4%(예상 0.2%) + 뉴욕 연은 총재 추가 긴축 시사 → 1월 인상 확률 82.7%,
          다우 ▼1.62%(올해 오른 몫 모두 반납) = 큰 지표 발표·급변. 첫 칸 1순위 news(마지막 12-10, 최근 3일 12-13 weather·12-14 chat·12-15 ranking 미사용),
          같은 칸 직전 12-11 talkshow(2순위) 다음이라 1순위 차례.
흐름: 1 결론(다우 ▼1.62%, '올해 오른 몫 다 반납', 물가 체온계 0.4%) → 2 현장 기자: 도매물가 성적표(근원 PPI 0.4% vs 예상 0.2%, 비유: 도매가 = 가게가 물건 떼 오는 값)
      → 3 전문가 해설: 1월 금리 인상 확률 82.7%(일주일 전 약 67%) + 뉴욕 연은 총재 추가 긴축 → 3대 지수 ▼ → 4 엇갈린 AI 두 주인공(오라클 10% 가까이 ▲ vs 엔비디아 ▼3.5%대, 올해 최저가)
      → 5 시민 인터뷰(한국): 15일 코스피 ▼2.36% 5,010.04·외국인 2조8천억원 넘게 순매도 + 클로징 체크 3 → 6 예고(오늘 밤 소매판매, 18일 마이크론)·인사.
비유: 도매물가 = 가게 주인이 물건을 떼 오는 값(오르면 손님 가격도 따라 오를 수 있음), 물가 체온계 과열 — 최근 14일 비유(핫 차트·신호등·한파·반반 피자·공사 중단·번지점프·깁스·한집살림 등)와 다름.
숫자·사실은 posts/2026-12-16 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes merc{0%{height:150px}55%{height:330px}75%{height:310px}100%{height:322px}}
@keyframes steam{0%{transform:translateY(0) scale(.7);opacity:0}30%{opacity:.9}100%{transform:translateY(-90px) scale(1.3);opacity:0}}
@keyframes siren{0%{transform:rotate(-14deg)}50%{transform:rotate(14deg)}100%{transform:rotate(-14deg)}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes flash{0%{opacity:0}20%{opacity:.6}100%{opacity:0}}
@keyframes seesaw{0%{transform:rotate(0)}100%{transform:rotate(-9deg)}}
.merc{animation:merc .8s cubic-bezier(.3,1.2,.5,1) both}
.steam{animation:steam .9s ease-out infinite}
.siren{display:inline-block;animation:siren .3s ease-in-out infinite}
.blink{animation:blink .6s steps(1) infinite}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.seesaw{transform-origin:50% 100%;animation:seesaw .6s cubic-bezier(.3,1.4,.5,1) var(--d,0s) both}
</style>"""

def thermo(d_steam=0):
    """물가 체온계: 예상 0.2% 눈금을 뚫고 0.4%까지 치솟는 수은."""
    steam = "".join(f'<div class="steam abs" style="left:{30+i*34}px;top:-10px;width:34px;height:34px;border-radius:50%;background:#fff;opacity:0;animation-delay:{i*.25:.2f}s"></div>' for i in range(3))
    return (f'<div style="position:relative;width:300px;height:470px">'
            f'<div class="abs" style="left:40px;top:0;width:44px;height:36px">{steam}</div>'
            f'<div class="abs" style="left:40px;top:20px;width:64px;height:370px;background:#fff;border:6px solid {L};border-radius:34px;box-sizing:border-box"></div>'
            f'<div class="abs merc" style="left:57px;bottom:64px;width:30px;background:#FF5A5F;border-radius:15px"></div>'
            f'<div class="abs" style="left:18px;top:350px;width:108px;height:108px;border-radius:50%;background:#FF5A5F;border:6px solid {L};box-sizing:border-box"></div>'
            # 눈금: 0.4%(위) · 예상 0.2%(가운데, 점선)
            f'<div class="abs" style="left:112px;top:46px;white-space:nowrap;font-size:56px;color:#FF6B6B;-webkit-text-stroke:3px {L};paint-order:stroke fill">0.4%</div>'
            f'<div class="abs" style="left:30px;top:226px;width:110px;border-top:5px dashed {L}"></div>'
            f'<div class="abs" style="left:146px;top:200px;white-space:nowrap;font-size:34px;line-height:1.1;color:#fff;-webkit-text-stroke:2px {L};paint-order:stroke fill">예상<br>0.2%</div>'
            f'</div>')

# 1 ── 결론 먼저 (물가 체온계 경보): 0초에 숫자·결론·체온계·놀란 앵커가 모두 보인다
#      0~1초: 숫자 펀치(0) → 플래시(.05) → 수은 치솟음(0~.8) → 경광등 회전(상시) → '과열!' 도장(.5) → 앵커 떨림
S[1] = (1, page(FX + f'''
{head("밤사이 속보 · 12.16 WED", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">📉 다우 · 15일(현지)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:240px;color:#7DB0FF;-webkit-text-stroke:11px {L};paint-order:stroke fill">▼1.62%</span></div>
  <div style="font-size:78px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">다우, <span style="color:#FFE36E">올해 오른 몫 다 반납</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#2C2552">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:#3B2F6B;border-bottom:5px solid {L}"></div>
  <div class="col" style="top:0;bottom:0">
    {crow('<div style="font-size:40px;color:#FFE9A8"><span class="siren">🚨</span> 물가 체온계 경보</div>',
          f'<div class="blink" style="background:#FF5A5F;color:#fff;border:4px solid {L};border-radius:12px;padding:2px 14px;font-size:32px">● LIVE</div>', gap=30)}
    {crow(stack('<div style="font-size:36px;color:#FFF6EA">11월 근원 도매물가</div>', thermo(), gap=44),
          f'<div style="width:340px;position:relative;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up")}</div>'
          f'{sfx("과열!", 150, -10, 84, .5, 10, "#FF8A8F")}</div>', gap=50, align="flex-end")}
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 현장 기자: 도매물가 성적표 (비유: 도매가 = 가게가 물건 떼 오는 값)
S[2] = (1, page(FX + f'''
{head("현장 연결 · 도매물가 성적표", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:48px;line-height:1.2;text-align:center">🎤 11월 근원 생산자물가(PPI)<br><span style="font-size:36px;color:#FFE9A8">한 달 새 상승률</span></div>
    {crow(numbox("실제", "0.4%", (0, 330), 0, .3, RED), numbox("예상", "0.2%", (0, 330), 0, .45, L), gap=50)}
    <div class="a-stamp" style="--d:.8s;--r:-5deg;background:#FFD84D;color:{L};border:6px solid {L};border-radius:999px;padding:6px 40px;font-size:64px;box-shadow:0 6px 0 rgba(0,0,0,.2)">예상의 <span class="thump">두 배</span>!</div>
    <div class="a-pop" style="--d:1.1s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:26px;padding:16px 20px;text-align:center;color:{L}">
      <div style="font-size:40px;color:#6B5A50">🏪 도매물가 = <b style="color:#E8590C">가게가 물건 떼 오는 값</b></div>
      <div style="font-size:42px;line-height:1.3;margin-top:6px">떼 오는 값이 오르면<br>손님 가격도 오를 수 있어요</div></div>
    {crow(chb("owl", "surprised", "hold", p_tablet(), 220, 1.5, "a-sl", "shiver"), rbub("현장입니다,<br><b>물가가 뜨거워요!</b>", 1.7, "t-left", "font-size:46px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 전문가 해설: 금리 인상 걱정 → 3대 지수 하락
S[3] = (1, page(FX + f'''
{head("전문가 1분 해설 · 금리", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {stack('<div style="font-size:44px;line-height:1.1">1월 금리 인상 확률 (CME 페드워치)</div>',
           f'<div style="font-size:180px;line-height:.95"><span class="punch" style="--d:.3s;color:{RED};-webkit-text-stroke:7px {L};paint-order:stroke fill">82.7%</span></div>',
           '<div style="font-size:38px;color:#5B5070">일주일 전 약 67%에서 껑충</div>', gap=14)}
    {nar("뉴욕 연은 총재도 <b>“내년 추가 긴축”</b>을 시사했어요", 0, 0, .8, "font-size:38px;text-align:center")}
    {crow(numbox("다우", "▼1.62%", (0, 270), 0, 1.1, BLUE), numbox("S&amp;P500", "▼1.30%", (0, 270), 0, 1.2, BLUE), numbox("나스닥", "▼0.87%", (0, 270), 0, 1.3, BLUE), gap=24)}
    {crow(chb("moon", "worried", "point", "", 210, 1.5, "a-sl", "squish"), rbub("금리가 오르면<br><b>주식엔 부담이에요</b>", 1.7, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 엇갈린 AI 두 주인공: 오라클 ▲ vs 엔비디아 ▼
def duel(name, v, sub, color, d, bg):
    return (f'<div class="a-pop" style="--d:{d}s;width:400px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:18px 10px;color:{L}">'
            f'<div style="font-size:48px">{name}</div>'
            f'<div style="font-size:92px;line-height:1.1"><span class="punch" style="--d:{d+.2:.2f}s;color:{color}">{v}</span></div>'
            f'<div style="font-size:34px;color:#6B5A50;line-height:1.25">{sub}</div></div>')
S[4] = (1, page(FX + f'''
{head("AI 주식은 엇갈렸다", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:56px;line-height:1.2;text-align:center">같은 AI인데<br><b style="color:#E8590C">하루 표정이 정반대</b></div>
    {crow(duel("오라클", "▲약10%", "급등<br>실적·전망 예상 위", RED, .3, "#FFE4E1"),
          duel("엔비디아", "▼3.5%대", "올해 최저가<br>AI 투자 걱정", BLUE, .6, "#E3ECFF"), gap=40)}
    {nar("오라클 하나로는 <b>시장 전체를 받치지 못했어요</b>", 0, 0, 1.1, "font-size:38px;text-align:center")}
    {crow(chb("star", "surprised", "up", "", 210, 1.4, "a-sl", "shiver"), rbub("한쪽은 웃고<br><b>한쪽은 울고!</b>", 1.6, "t-left", "font-size:46px"), gap=36)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 시민 인터뷰(한국) + 클로징 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("한국은요? · 클로징 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div class="a-pop" style="--d:.05s;width:840px;box-sizing:border-box;background:#E3ECFF;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:36px">🇰🇷 서울은 하루 먼저 · 15일 코스피 5,010.04</div>
      <div style="font-size:96px;line-height:1.05"><span class="punch" style="--d:.2s;color:{BLUE}">▼2.36%</span></div>
      <div style="font-size:32px;color:#5B5070">외국인 2조8천억원 넘게 순매도</div></div>
    {stack(note(1, "반도체 약세 이어질까", "엔비디아 올해 최저가, 반도체 업종 약한 출발 가능성", .6),
           note(2, "금리 인상 확률 82.7%", "1월 인상 걱정이 커지면 외국인 수급에 부담 가능성", 1.0),
           note(3, "환율 1,344.4원", "하루 새 ▲22.1원, 달러 강세가 이어질지", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", "", 190, 1.9, "a-sl", "squish"), rbub("오늘은<br><b>이 셋만 체크!</b>", 2.1, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 이데일리, 이투데이, AP, Invezz, 한국경제, 중앙이코노미뉴스</div>
''', "#FFE1CC"))

# 6 ── 다음 뉴스 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:72px;line-height:1.15">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 뉴스 · 다음 소식", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📅 다음 뉴스를 바꿀 일정</div>
    {crow(daycard("오늘 밤 · 16일(현지)", "소매판매", "美 11월<br>소비 성적표", .15, True), daycard("한국시간", "12/18", "마이크론<br>실적", .3), gap=70)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("소매판매 결과는 내일 아침 8시,<br><b>밤사이 뉴스로 전해 드려요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", "", 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("owl", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: AP, 이투데이, 이데일리, 서울신문, 서울경제, 뉴스1, 한국경제, 뉴스핌<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.55), 3: (4.0, 1.55), 4: (3.8, 1.5), 5: (3.8, 1.5), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .6), (1, .05, "whoosh", .5), (1, .1, "boing", .5), (1, .5, "thud", .9), (1, .7, "tension", .5),
 (2, .05, "whoosh", .5), (2, .3, "pop", .6), (2, .45, "pop", .6), (2, .8, "thud", .8), (2, 1.1, "ding", .7), (2, 1.5, "hmm", .4), (2, 1.7, "pop", .8),
 (3, .05, "whoosh", .5), (3, .3, "dundun", .7), (3, .8, "tick", .8), (3, 1.1, "blip_down", .6), (3, 1.2, "blip_down", .6), (3, 1.3, "blip_down", .6), (3, 1.7, "pop", .8),
 (4, .05, "whoosh", .5), (4, .3, "sparkle", .8), (4, .6, "slidedown", .7), (4, 1.1, "tick", .8), (4, 1.4, "boing", .5), (4, 1.6, "pop", .8),
 (5, .05, "whoosh", .5), (5, .2, "blip_down", .8), (5, .6, "CHECK1", 1), (5, 1.0, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 1.9, "boing", .5), (5, 2.1, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
