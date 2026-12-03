"""2026-12-04 릴스 · 랭킹 카운트다운(ranking) v1 — 처음 만든 플롯, 장면 1 '시상대 TOP 3 — 스포트라이트 + 꽃가루 + 1위 왕관 + 1위 도장' (검수 전).
그날 상황: "AI가 암호를 위협한다는 경고, 시장은 어떻게 움직였을까?" — 비트코인 급락·보안주 급등(AI 암호 경고), 반도체지수 ▲3.90%(1만 선 위로),
          젠슨 황 상원 공개 청문회가 나란히 나온 밤. 첫 칸(큰 지표·급변: 3대 지수 ▼0.20~▲0.34%, 금리 결정 없음) 해당 없음, 표지가 '왜'를 묻지 않아 둘째 칸 아님,
          하나의 결과에 원인이 섞인 날이 아니라 이슈 셋이 따로 나란히 나온 날 → 넷째 칸 '이슈가 여러 개 나란히' 1순위 ranking(처음 사용, 최근 3일 12-01 clinic·12-02 recipe·12-03 detective).
흐름: 1 결론(반도체지수 ▲3.90%, '암호 경고에도 반도체는 웃었다', 시상대) → 2 3위 젠슨 황 청문회(밀수 '믿는다', 엔비디아 소폭 ▼)
      → 3 2위 AI 암호 경고: 비유 '자물쇠 따는 도구가 생길 수 있다는 경고' — 금고(비트코인) 주인은 불안 ▼, 자물쇠 가게(보안주)는 북적 ▲
      → 4 1위 반도체 ▲3.90% 1만 선, AMD 약 ▲7%, 나스닥 ▲0.34% · 다우 ▼0.20%(8거래일 만에) → 5 한국 식탁(3일 코스피 ▲3.17% 6거래일 연속) + 오늘 체크 3
      → 6 예고(오늘 밤 4일 고용보고서 · 8~9일 FOMC).
비유: 암호 = 자물쇠, AI 경고 = '자물쇠 따는 도구가 생길 수 있다' — 최근 14일 비유(울타리 구멍·단짠 디저트·구급상자·모임통장·우산·세일 매대 등)와 다름.
숫자·사실은 posts/2026-12-04 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes conf{0%{transform:translateY(-80px) rotate(0)}100%{transform:translateY(760px) rotate(540deg)}}
@keyframes beamsw{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(14deg)}}
@keyframes crown{0%,100%{transform:translateY(0) rotate(-6deg)}50%{transform:translateY(-16px) rotate(6deg)}}
@keyframes rise1{0%{transform:scaleY(.7)}100%{transform:scaleY(1)}}
@keyframes shake{0%,100%{transform:rotate(0)}25%{transform:rotate(-6deg)}75%{transform:rotate(6deg)}}
.conf{position:absolute;top:0;width:18px;height:26px;border:3px solid #3B2A20;border-radius:4px;animation:conf 1.6s linear infinite}
.beam{position:absolute;top:-40px;width:260px;height:820px;transform-origin:50% 0;background:linear-gradient(rgba(255,240,180,.55),rgba(255,240,180,0));clip-path:polygon(40% 0,60% 0,100% 100%,0 100%);animation:beamsw 1.8s ease-in-out infinite}
.crown{display:inline-block;animation:crown .7s ease-in-out infinite}
.shake{display:inline-block;transform-origin:50% 90%;animation:shake .4s ease-in-out infinite}
.num .v{white-space:nowrap}
.grow{transform-origin:50% 100%;animation:rise1 .5s cubic-bezier(.2,1.3,.4,1) var(--d,0s) both}
</style>"""

def confetti(n=16, seed=3, w=980):
    import random
    r = random.Random(seed); cols = ["#FFD84D", "#FF8A8F", "#8EC5FF", "#B6F09C", "#FFB27F"]
    return "".join(f'<div class="conf" style="left:{r.randint(10, w-30)}px;background:{cols[i % 5]};animation-delay:-{r.random()*1.6:.2f}s;animation-duration:{1.3+r.random()*.8:.2f}s"></div>' for i in range(n))

def podium(w=500, labels=("암호 경고", "반도체", "청문회")):
    """TOP 3 시상대(2위 왼쪽·1위 가운데·3위 오른쪽). 1위 위에 왕관."""
    l2, l1, l3 = labels
    blk = lambda x, y, h, c, n, lab, d: (f'<g class="grow" style="--d:{d}s"><rect x="{x}" y="{y}" width="150" height="{h}" rx="10" fill="{c}" stroke="{L}" stroke-width="6"/>'
        f'<text x="{x+75}" y="{y+82}" text-anchor="middle" font-size="76" font-family="Jua" fill="{L}">{n}</text>'
        f'<text x="{x+75}" y="{y+132}" text-anchor="middle" font-size="30" font-family="Jua" fill="{L}">{lab}</text></g>')
    crown = (f'<g transform="translate(205 40)"><g class="crown"><path d="M0 70 L8 10 L30 40 L45 0 L60 40 L82 10 L90 70 Z" fill="#FFD84D" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
             f'<circle cx="45" cy="52" r="8" fill="#FF8A8F" stroke="{L}" stroke-width="4"/></g></g>')
    return (f'<svg viewBox="0 0 500 430" width="{w}" height="{w*430/500:.0f}" overflow="visible">'
            f'{blk(20, 230, 200, "#D9E2F2", 2, l2, .05)}{blk(175, 140, 290, "#FFD84D", 1, l1, 0)}{blk(330, 290, 140, "#F2C9A8", 3, l3, .1)}{crown}</svg>')

def lock(s=140, open_=False):
    shackle = 'M30 50 V32 a20 20 0 0 1 40 0 V50' if not open_ else 'M30 50 V32 a20 20 0 0 1 40 0 V22'
    return (f'<svg viewBox="0 0 100 110" width="{s}" height="{s*1.1:.0f}" overflow="visible"><path d="{shackle}" fill="none" stroke="{L}" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="16" y="48" width="68" height="54" rx="10" fill="#FFD84D" stroke="{L}" stroke-width="6"/><circle cx="50" cy="70" r="8" fill="{L}"/><path d="M50 74 v14" stroke="{L}" stroke-width="7" stroke-linecap="round"/></svg>')

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 12px;color:{L}">{inner}</div>')

def rank_badge(n, text, d, color="#FFD84D"):
    return (f'<div class="a-stamp" style="--d:{d}s;--r:-4deg;display:flex;align-items:center;gap:18px;background:{color};border:6px solid {L};border-radius:999px;padding:6px 34px 6px 10px;box-shadow:0 6px 0 rgba(0,0,0,.2)">'
            f'<div style="width:92px;height:92px;border-radius:50%;background:{L};color:#FFF6EA;font-size:56px;line-height:92px;text-align:center">{n}위</div>'
            f'<div style="font-size:60px;color:{L}">{text}</div></div>')

# 1 ── 결론 먼저 (시상대): 0초에 숫자·결론·MC(클로즈업, 놀람)·시상대가 모두 보인다
#      0~1초: 숫자 펀치(0) → 스포트라이트 흔들림·꽃가루(상시) → 시상대 솟음(0~.5) → '1위!' 도장 쾅(.35) → '1만 선!'(.7) → MC 깡충(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 랭킹 · 12.04 FRI", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">🏆 어젯밤 1위 · 필라델피아 반도체지수</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:220px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲3.90%</span></div>
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">암호 경고에도 <span style="color:#FFE36E">반도체는 웃었다</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#2E2A52">
  <div class="beam" style="left:120px"></div><div class="beam" style="left:600px;animation-delay:-.9s"></div>
  {confetti()}
  <div class="col" style="top:40px;bottom:0">
    {crow(
      f'<div style="position:relative;width:500px;height:470px"><div class="abs" style="left:0;top:40px">{podium(500)}</div>'
      f'{stamp("1위!", 300, 0, .35, 10).replace('style="', 'style="font-size:64px;', 1)}</div>',
      f'<div style="width:330px;margin-bottom:10px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="hop">{mascot("bamtol", "surprised", "up")}</div>'
      f'{sfx("1만 선!", 10, -60, 76, .7, 8, "#FFE36E")}</div>', gap=40, align="flex-end")}
  </div>
</div>
''', "#262B55"))

# 2 ── 3위: 젠슨 황 상원 청문회
S[2] = (1, page(FX + f'''
{head("어젯밤 TOP 3 · 3위", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3A4080;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    {rank_badge(3, "젠슨 황 상원 청문회", .1, "#F2C9A8")}
    {card('<div style="font-size:40px;color:#6B5A50">🎤 공개 청문회 · 3일(현지)</div>'
          '<div style="font-size:62px;line-height:1.25;margin-top:8px">칩 든 컴퓨터 밀수,<br><span style="color:#E8590C">"있다고 믿는다"</span></div>', 820, .5, "#FFFDF2")}
    <div style="color:{L}">{crow(numbox("엔비디아", "▼ 소폭", (0, 300), 0, .9, BLUE),
          card('<div style="font-size:34px;color:#6B5A50">의원들은</div><div style="font-size:46px;line-height:1.2">진술 신뢰성<br>추궁</div>', 300, 1.05), gap=50)}</div>
    {crow(chb("owl", "worried", "hold", p_tablet(), 230, 1.3, "a-sl", "shiver"), rbub("파장은 있었지만<br><b>순위는 3위!</b>", 1.5, "t-left", "font-size:48px;color:" + L), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 2위: AI 암호 경고 (비유: 자물쇠 따는 도구가 생길 수 있다는 경고)
S[3] = (1, page(FX + f'''
{head("어젯밤 TOP 3 · 2위", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {rank_badge(2, "AI 암호 위협 경고", .1, "#D9E2F2")}
    <div class="a-pop" style="--d:.5s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:22px;padding:16px 26px;text-align:center">
      <div style="font-size:38px;color:#6B5A50">美 정부·빅테크</div>
      <div style="font-size:56px;line-height:1.25;margin-top:4px">AI가 <span style="color:#E8590C">자물쇠(암호)</span>를<br>딸 수도 있다는 경고</div></div>
    {crow(stack(f'<div class="a-pop shake" style="--d:.9s">{lock(130, True)}</div>',
                card('<div style="font-size:34px">금고 주인</div><div style="font-size:30px;color:#6B5A50">비트코인</div><div style="font-size:58px;color:' + BLUE + '">▼ 급락</div>', 300, 1.0), gap=12),
          stack(f'<div class="a-pop" style="--d:1.2s">{lock(130)}</div>',
                card('<div style="font-size:34px">자물쇠 가게</div><div style="font-size:30px;color:#6B5A50">보안주</div><div style="font-size:58px;color:' + RED + '">▲ 두 자릿수</div>', 300, 1.3), gap=12), gap=60)}
    {crow(chb("star", "surprised", "up", "", 210, 1.7, "a-sl", "hop"), rbub("새 자물쇠로 바꾸자!<br><b>양자내성암호</b>(더 튼튼한 암호)", 1.9, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 1위: 반도체지수 ▲3.90%, 1만 선 위로
S[4] = (1, page(FX + f'''
{head("어젯밤 TOP 3 · 1위", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {rank_badge(1, "반도체 급등", .1, "#FFD84D")}
    {stack('<div style="font-size:42px;line-height:1.1">필라델피아 반도체지수 · 10,002.29</div>',
           f'<div style="font-size:160px;line-height:.95"><span class="punch" style="--d:.4s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">▲3.90%</span></div>', gap=18)}
    {crow(numbox("AMD", "약 ▲7%", (0, 250), 0, .8, RED), numbox("나스닥", "▲0.34%", (0, 250), 0, .95, RED), numbox("다우", "▼0.20%", (0, 250), 0, 1.1, BLUE), gap=50)}
    {nar("메모리 반도체 기대에 매수세 · 다우는 <b>8거래일 만에</b> 하락", 0, 0, 1.4, "font-size:38px")}
    {crow(chb("bamtol", "happy", "up", "", 220, 1.7, "a-sl", "hop"), rbub("반도체가<br><b>1만 선 위로!</b>", 1.9, "t-left", "font-size:50px"), gap=40)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 식탁 + 오늘 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-drop" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:#E8590C;border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.15">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#5B5070;margin-top:4px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("한국 시상식 · 오늘의 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    <div class="a-pop" style="--d:.05s;width:840px;box-sizing:border-box;background:#E2F6EA;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:36px">🇰🇷 서울은 하루 먼저 · 3일 코스피</div>
      <div style="font-size:96px;line-height:1.05"><span class="punch" style="--d:.2s;color:{RED}">▲3.17%</span> <span style="font-size:44px">6거래일 연속</span></div></div>
    {stack(note(1, "반도체 대형주", "미국 반도체 급등이 이어지면 강세 가능성, 차익 실현은 변수", .6),
           note(2, "외국인 수급", "이어지면 힘이 될 가능성, 고용보고서 앞둔 경계감은 부담", 1.0),
           note(3, "보안·가상자산 관련주", "보안 업종엔 관심, 가상자산 관련은 약할 가능성", 1.4), gap=18)}
    {crow(chb("bamtol", "normal", "point", "", 190, 1.9, "a-sl", "squish"), rbub("오늘의 순위표,<br><b>꼭 챙겨요!</b>", 2.1, "t-left", "font-size:42px"), gap=36)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 서울신문, SBS Biz, 블록미디어, 뉴스1, 서울경제, 이데일리</div>
''', "#FFE1CC"))

# 6 ── 다음 랭킹 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:300px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 랭킹 · 다음 회차", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📅 다음 순위를 바꿀 일정 (현지)</div>
    {crow(daycard("오늘 밤", "12/4", "美 11월<br>고용보고서", .15, True), daycard("다음 주", "<span style='font-size:62px'>12/8~9</span>", "FOMC<br>금리 결정", .3), gap=70)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("고용보고서 결과는 내일 아침 8시,<br><b>밤사이 랭킹으로 정리해요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", "", 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 이투데이, 서울신문, SBS Biz, 블록미디어, 뉴스1, 지디넷코리아, 한국경제TV, 서울경제<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.6, 1.5), 3: (4.7, 1.6), 4: (4.0, 1.55), 5: (3.8, 1.5), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "drumroll", .5), (1, .05, "whoosh", .5), (1, .35, "thud", 1), (1, .7, "reveal", .8), (1, .9, "yay", .5),
 (2, .05, "whoosh", .5), (2, .1, "thud", .8), (2, .5, "pop", .6), (2, .9, "blip_down", .7), (2, 1.05, "pop", .6), (2, 1.3, "hmm", .5), (2, 1.5, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .8), (3, .5, "tension", .5), (3, .9, "slidedown", .7), (3, 1.2, "sparkle", .6), (3, 1.3, "pop", .6), (3, 1.7, "boing", .5), (3, 1.9, "ding", .7),
 (4, .05, "whoosh", .5), (4, .1, "drumroll", .5), (4, .4, "reveal", .9), (4, .8, "pop", .6), (4, .95, "pop", .6), (4, 1.1, "blip_down", .6), (4, 1.4, "tick", .8), (4, 1.7, "yay", .6), (4, 1.9, "pop", .8),
 (5, .05, "whoosh", .5), (5, .2, "sparkle", .8), (5, .6, "CHECK1", 1), (5, 1.0, "CHECK2", 1), (5, 1.4, "CHECK3", 1), (5, 1.9, "boing", .5), (5, 2.1, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
