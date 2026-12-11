"""2026-12-12 릴스 · 요리 레시피(recipe) v4 — 장면 1 '피자 화덕 앞 — 반은 빨강(반도체 토핑 ▲) 반은 파랑(▼)인 반반 피자가 빙글 돌며 등장 + 깜박이는 화덕 불 + 반반 주문 도장' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "코스피 5% 무너진 밤, 뉴욕 반도체는 일어섰을까?" — 반도체 저가 매수(▲) + 유가 6% 급락(나스닥엔 ▲, 에너지주엔 ▼)이 섞여 나스닥 ▲1.09% · 다우 ▼0.31% 혼조.
          첫 칸(큰 지표·급변: 3대 지수 ▼0.31~▲1.09%, 지표 발표 없음) 해당 없음, 표지가 원인을 묻지 않아 둘째 칸 아님
          → 셋째 칸 '원인 여러 개가 섞인 결과' 1순위 recipe(마지막 12-02, 최근 3일 12-09 clinic·12-10 news·12-11 talkshow 미사용).
흐름: 1 결론(나스닥 ▲1.09%, '반도체가 먼저 일어섰다') → 2 재료 ① 반도체 토핑(저가 매수: 브로드컴 ▲8%대·마이크론 ▲6.62%·엔비디아 ▲1.45%)
      → 3 재료 ② 화덕 연료값 뚝(유가: 브렌트 ▼6.00% 84.77달러 — 이스라엘 총리 교체·美 하원 이란 전쟁 제동)
      → 4 완성: 반반 피자(나스닥 ▲1.09%·S&P ▲0.28% / 다우 ▼0.31% 에너지주 약세) + 탄 조각(코어위브 ▼7.24%)
      → 5 한국 식탁: 11일 코스피 ▼5.36% + 월요일 체크 3 → 6 다음 메뉴(내일 주간 성적표 · 14일 오라클 · 17일 마이크론, 현지).
비유: 혼조 장 = 반반 피자(한쪽은 빨강 ▲, 한쪽은 파랑 ▼), 유가 = 화덕 연료값 — 최근 14일 비유(공사 중단 건물·번지점프·깁스·한집살림·편의점·소나기·단골손님·자물쇠·울타리·단짠 디저트·구급상자·모임통장·우산)와 다름.
숫자·사실은 posts/2026-12-12 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes spinIn{0%{transform:rotate(-200deg) scale(.6)}70%{transform:rotate(12deg) scale(1.05)}100%{transform:rotate(0) scale(1)}}
@keyframes flame{0%,100%{transform:scaleY(1) rotate(-4deg)}50%{transform:scaleY(.78) rotate(4deg)}}
@keyframes steam{0%{transform:translateY(0);opacity:0}30%{opacity:.85}100%{transform:translateY(-70px);opacity:0}}
@keyframes flash{0%{opacity:0}20%{opacity:.7}100%{opacity:0}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes sink{0%{transform:translateY(-30px)}100%{transform:translateY(40px)}}
.spinin{animation:spinIn .8s cubic-bezier(.3,1.2,.5,1) .05s both}
.flame{transform-box:fill-box;transform-origin:50% 100%;animation:flame .28s ease-in-out infinite}
.steam{animation:steam 1s ease-out infinite}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.blink{animation:blink .6s steps(1) infinite}
</style>"""

# 셰프 모자 (밤톨이 좌표계)
HAT = (f'<rect x="102" y="70" width="96" height="34" rx="8" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="114" cy="56" r="26" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="186" cy="56" r="26" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="150" cy="40" r="32" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<rect x="105" y="72" width="90" height="22" fill="#fff"/>')

def pizza(w=380, left="▲", right="▼", burnt=False):
    """반반 피자: 왼쪽 반 빨강(칩 토핑 ▲), 오른쪽 반 파랑(▼)."""
    chips = "".join(f'<rect x="{x}" y="{y}" width="38" height="30" rx="6" fill="#BFD3FF" stroke="{L}" stroke-width="4"/>'
                    f'<path d="M{x+8} {y-6}v6M{x+19} {y-6}v6M{x+30} {y-6}v6" stroke="{L}" stroke-width="3.5" stroke-linecap="round"/>'
                    for x, y in ((92, 120), (70, 200), (120, 270)))
    drops = "".join(f'<path d="M{x} {y} q-16 22 0 30 q16 -8 0 -30 z" fill="#2B2B3A" stroke="{L}" stroke-width="3"/>'
                    for x, y in ((262, 120), (290, 200), (250, 270)))
    burn = (f'<path d="M200 200 L330 120 A160 160 0 0 1 356 200 Z" fill="#5A3A2A" stroke="{L}" stroke-width="5"/>'
            f'<path d="M300 150 q10 -14 22 -4 M320 176 q8 -10 18 -2" stroke="#2A1A14" stroke-width="5" fill="none" stroke-linecap="round"/>') if burnt else ""
    return (f'<svg viewBox="0 0 400 400" width="{w}" height="{w}" overflow="visible">'
            f'<circle cx="200" cy="200" r="184" fill="#F2B866" stroke="{L}" stroke-width="7"/>'
            f'<path d="M200 40 A160 160 0 0 0 200 360 Z" fill="#FF6B6B" stroke="{L}" stroke-width="5"/>'
            f'<path d="M200 40 A160 160 0 0 1 200 360 Z" fill="#7DB0FF" stroke="{L}" stroke-width="5"/>'
            f'{burn}{chips}{drops}'
            f'<path d="M200 22 V378" stroke="{L}" stroke-width="7" stroke-dasharray="20 12"/>'
            f'<text x="130" y="186" text-anchor="middle" font-size="74" font-family="Jua" fill="#fff" stroke="{L}" stroke-width="5" paint-order="stroke">{left}</text>'
            f'<text x="272" y="186" text-anchor="middle" font-size="74" font-family="Jua" fill="#fff" stroke="{L}" stroke-width="5" paint-order="stroke">{right}</text>'
            f'</svg>')

def oven(w=300):
    """화덕(아치 입구 + 흔들리는 불꽃)."""
    return (f'<svg viewBox="0 0 300 260" width="{w}" height="{w*260/300:.0f}" overflow="visible">'
            f'<path d="M20 250 V120 Q150 -10 280 120 V250 Z" fill="#C97B5A" stroke="{L}" stroke-width="7" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} {y} h44" stroke="#A35C40" stroke-width="5" stroke-linecap="round"/>' for x, y in ((50, 120), (200, 120), (40, 180), (220, 180), (120, 70)))
            + f'<path d="M80 250 V180 Q150 110 220 180 V250 Z" fill="#2A1A20" stroke="{L}" stroke-width="6"/>'
            f'<path class="flame" d="M150 248 C110 230 118 192 140 176 C138 200 152 204 156 188 C164 206 186 214 178 236 C174 246 162 250 150 248 Z" fill="#FF9F43" stroke="{L}" stroke-width="4"/>'
            f'<path class="flame" style="animation-delay:-.12s" d="M120 248 C104 238 108 220 118 212 C120 226 128 228 130 220 C136 232 138 244 120 248 Z" fill="#FFD84D" stroke="{L}" stroke-width="3.5"/>'
            f'<path class="flame" style="animation-delay:-.2s" d="M182 248 C170 238 172 222 182 214 C184 228 192 230 194 222 C200 236 198 246 182 248 Z" fill="#FFD84D" stroke="{L}" stroke-width="3.5"/>'
            f'</svg>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#FFD9A8;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def topping(icon, name, v, d, color=RED):
    return (f'<div class="a-pop" style="--d:{d}s;width:250px;height:250px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:28px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px">'
            f'<div style="font-size:56px;line-height:1">{icon}</div><div style="font-size:34px;line-height:1.15;text-align:center">{name}</div>'
            f'<div style="font-size:62px;line-height:1.05;color:{color}">{v}</div></div>')

# 1 ── 결론 먼저 (피자 화덕 앞): 0초에 숫자·결론·피자·화덕·놀란 셰프 밤톨이가 모두 보인다
#      0~1초: 숫자 펀치(0) → 플래시(.05) → 반반 피자 빙글 회전 등장(.05~.85, 처음부터 보임) → '반반 주문!' 도장(.35) → '짠!'(.7) → 화덕 불꽃·김(상시)
S[1] = (1, page(FX + f'''
{head("오늘의 요리 · 12.12 SAT", 1, "#F6EEE4")}
<div class="col" style="top:175px;height:470px">
  <div style="font-size:46px;line-height:1.1;color:#FFE36E">🍕 나스닥 · 11일(현지)</div>
  <div style="line-height:.86"><span class="punch" style="--d:0s;font-size:220px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲1.09%</span></div>
  <div style="font-size:80px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">반도체가 <span style="color:#FFE36E">먼저 일어섰다</span></div>
</div>
<div class="panel" style="left:44px;top:650px;width:982px;height:740px;background:#FFF3E2">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:repeating-linear-gradient(90deg,#E8484A 0 60px,#FFF6EA 60px 120px);border-bottom:5px solid {L}"></div>
  <div class="col" style="top:86px;bottom:0">
    <div style="font-size:38px;color:#7A5A44">🍕 밤사이 피자 가게 · 오늘의 메뉴</div>
    {crow(
      f'<div style="width:420px;height:470px">'
      f'<div class="abs" style="left:20px;top:0;opacity:.95">{oven(380)}</div>'
      f'<div class="abs steam" style="left:250px;top:70px;font-size:60px">♨</div>'
      f'<div class="abs" style="left:40px;top:120px"><div class="spinin">{pizza(340)}</div></div>'
      f'{stamp("반반 주문!", -30, 10, .35, -8).replace('style="', 'style="font-size:46px;white-space:nowrap;', 1)}</div>',
      f'<div style="width:340px;margin-bottom:6px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", HAT)}</div>'
      f'{sfx("짠!", 200, 0, 80, .7, 10, "#FFE36E")}</div>', gap=40, align="flex-end")}
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 재료 ① 반도체 토핑 (저가 매수)
S[2] = (1, page(FX + f'''
{head("재료 ① 반도체 토핑", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("🧀 재료 ① 반도체 토핑 듬뿍", '<span class="blink" style="color:#E8484A">● 11일(현지)</span>')}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:80px;line-height:1.15;text-align:center"><span class="punch" style="--d:.1s">급락 하루 만에<br><span style="color:{RED}">다시 담았다</span></span></div>
    {nar("전날 <b>너무 많이 내렸다</b>는 판단에 반도체를 다시 샀어요", 0, 0, .4, "font-size:38px")}
    {crow(topping("📡", "브로드컴", "▲8%대", .7), topping("💾", "마이크론", "▲6.62%", .85), topping("🟩", "엔비디아", "▲1.45%", 1.0), gap=40)}
    {crow(chb("star", "happy", "up", "", 240, 1.4, "a-sl", "hop"), rbub("토핑이 <b>빨갛게</b><br>다시 올라왔다!", 1.6, "t-left", "font-size:48px"), gap=40)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 재료 ② 화덕 연료값 뚝 (유가 급락)
def why(icon, t, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:400px;height:200px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center">'
            f'<div style="font-size:54px;line-height:1">{icon}</div><div style="font-size:38px;line-height:1.25">{t}</div></div>')
S[3] = (1, page(FX + f'''
{head("재료 ② 화덕 연료값", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("🔥 재료 ② 연료값이 뚝")}
  <div class="col" style="top:88px;bottom:0">
    {stack('<div style="font-size:44px;line-height:1.1">🛢 브렌트유 · 배럴당 84.77달러</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.1s;color:{BLUE};-webkit-text-stroke:7px {L};paint-order:stroke fill">▼6.00%</span></div>', gap=12)}
    {crow(why("🇮🇱", "이스라엘<br>총리 교체", .5), why("🇺🇸", "美 하원<br>이란 전쟁 제동", .7), gap=40)}
    {nar("중동 전쟁이 <b>잦아들 수 있다</b>는 기대에 기름값이 내렸어요", 0, 0, 1.0, "font-size:38px")}
    {crow(chb("owl", "happy", "hold", p_tablet(), 230, 1.4, "a-sl", "squish"), rbub("연료값이 내리자<br><b>가게 분위기</b>도 풀렸어요", 1.6, "t-left", "font-size:44px"), gap=36)}
  </div>
</div>
''', "#30366E"))

# 4 ── 완성: 반반 피자
def plate(name, v, d, color):
    return (f'<div class="a-pop" style="--d:{d}s;width:230px;height:230px;border-radius:50%;background:#fff;border:5px solid {L};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:36px">{name}</div><div style="font-size:52px;color:{color}">{v}</div></div>')
S[4] = (1, page(FX + f'''
{head("완성 · 반반 피자", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E2F6EA;--d:0s">
  {bar("🍽 완성! 반반 피자")}
  <div class="col" style="top:88px;bottom:0">
    <div style="font-size:80px;line-height:1.1"><span class="punch" style="--d:.1s">반은 <span style="color:{RED}">▲</span>, 반은 <span style="color:{BLUE}">▼</span></span></div>
    {crow(plate("나스닥", "▲1.09%", .4, RED), plate("S&amp;P500", "▲0.28%", .55, RED), plate("다우", "▼0.31%", .7, BLUE), gap=40)}
    <div class="a-pop" style="--d:1.0s;width:820px;box-sizing:border-box;background:#FFF8E1;border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:42px;line-height:1.35">다우는 유가 급락에 <span style="color:{BLUE}">에너지주가 빠져</span> 약세</div>
    {crow(chb("moon", "worried", "point", "", 220, 1.4, "a-sl", "squish"), rbub(f"탄 조각도 있어요!<br>AI 클라우드 코어위브 <b style='color:{BLUE}'>▼7.24%</b>", 1.6, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 한국 식탁 · 월요일 체크 3
checks = [("반도체 반등 이어받을까", "서울 마감 뒤 마이크론 ▲6.62% 등 반등"),
          ("외국인 매도 멈출까", "11일 2조6,918억원 순매도"),
          ("유가 급락의 명암", "기름값 부담 큰 업종 vs 정유 업종")]
rows = "".join(
    f'<div class="a-sl" style="width:820px;height:132px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:72px;height:72px;box-sizing:border-box;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:50px;line-height:64px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:46px;line-height:1.15">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
{head("한국 식탁 · 월요일 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 월요일 한국 식탁, 세 가지만")}
  <div class="col" style="top:88px;bottom:0">
    <div class="stack" style="gap:14px">
      <div style="font-size:44px;line-height:1.1;color:#6B5A50">어제(11일) 코스피 5,064.32 · 서울은 먼저 급락</div>
      <div style="font-size:92px;line-height:.95"><span class="punch" style="--d:.1s;color:{BLUE}">▼5.36%</span></div>
    </div>
    <div class="stack" style="gap:18px">{rows}</div>
    {crow(chb("bamtol", "happy", "point", HAT, 180, 2.0, "a-sl", "squish"), rbub("월요일엔 <b>이 셋</b>만 보면 돼요!", 2.2, "t-left", "font-size:42px"), gap=30)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 이데일리, 파이낸셜뉴스, 이투데이, 서울신문, 시사저널e, 뉴스1</div>
''', "#FFE1CC"))

# 6 ── 다음 메뉴 · 마무리 (해·달 등 배경 장식은 하늘이 그리므로 넣지 않는다)
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:250px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 메뉴 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">다음 메뉴 나오는 날</div>
    {crow(daycard("내일 · 일", "12/13", "이번 주<br>성적표", .15, True), daycard("월(현지)", "12/14", "오라클<br>실적", .3),
          daycard("목(현지)", "12/17", "마이크론<br>실적", .45), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("이번 주 성적표는 내일 아침 8시,<br><b>또 차려 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", HAT, 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("star", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 이데일리, 파이낸셜뉴스, 이투데이, 미디어펜, 로이터, 뉴스핌, 서울신문, 시사저널e<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.0, 1.55), 3: (4.2, 1.55), 4: (4.0, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "sizzle", 1), (1, .05, "whoosh", .7), (1, .35, "thud", .9), (1, .7, "thud", .8), (1, .85, "ding", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "tick", .8), (2, .7, "pop", .7), (2, .85, "pop", .7), (2, 1.0, "pop", .7), (2, 1.4, "boing", .5), (2, 1.6, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "blip_down", .8), (3, .5, "pop", .7), (3, .7, "pop", .7), (3, 1.0, "tick", .8), (3, 1.4, "boing", .5), (3, 1.6, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "sparkle", .7), (4, .4, "pop", .6), (4, .55, "pop", .6), (4, .7, "blip_down", .6), (4, 1.0, "tick", .7), (4, 1.4, "boing", .5), (4, 1.6, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .45, "pop", .6), (6, .55, "pop", .5), (6, .8, "jingle", .9),
]
