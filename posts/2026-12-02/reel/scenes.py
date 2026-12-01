"""2026-12-02 릴스 · 요리 레시피(recipe) v3 — '결론 먼저' 훅, 장면 1 '디저트 쇼케이스 — 칩을 얹은 케이크(▲ 촛불) 위로 소금통이 흔들리며 소금이 쏟아짐 + 단짠 주의 도장' 새 구도 (검수 전).
그날 상황: "반도체가 4.71% 뛴 밤, 마냥 웃을 수 없는 이유는?" — '정부 지분' 보도에 반도체지수 ▲4.71%(달콤) + 호르무즈 유조선 피격에 WTI ▲4.87%·미 국채 10년물 다시 5% 위(짭짤)가 섞인 결과.
          첫 칸(큰 지표 발표·급변: 3대 지수 ▲0.22~1.31%, 금리 결정 없음) 해당 없음 → 표지가 원인을 찾는 질문이 아니라 둘째 칸 해당 없음
          → 셋째 칸 '원인 여러 개가 섞인 결과' 1순위 recipe(마지막 11-26, 최근 3일 11-29 weather·11-30 chat·12-01 clinic 미사용).
흐름: 1 결론(반도체지수 ▲4.71%, '달콤한데 짭짤하다!') → 2 재료 ① 설탕(정부 지분 보도 · 반도체지수·마이크론·SK하이닉스 ADR · 엔비디아 ▲2.70%)
      → 3 재료 ② 소금 두 숟갈(WTI ▲4.87% 호르무즈 유조선 3척 · 미 국채 10년물 5% 위 · 다음 주 연준 인상 전망) → 4 완성 접시(3대 지수, 3거래일 연속 ▲)
      → 5 한국 식탁 체크 3(어제 코스피 ▲1.21%, 4거래일 연속) → 6 다음 메뉴(3일 젠슨 황 공개 청문회 · 4일 고용 · 8~9일 FOMC).
비유: 단짠 디저트(달콤한 반도체 + 짭짤한 유가·금리) — 최근 14일(11-26 냄비·찬물) 비유와 다름.
숫자·사실은 posts/2026-12-02 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes shake{0%,100%{transform:rotate(-25deg)}50%{transform:rotate(-45deg)}}
@keyframes fall{0%{transform:translateY(-10px);opacity:0}15%{opacity:1}100%{transform:translateY(190px);opacity:0}}
@keyframes flick{0%,100%{transform:scaleY(1) rotate(-3deg)}50%{transform:scaleY(.82) rotate(3deg)}}
@keyframes intoBowl{0%{opacity:0;transform:translate(0,-80px) rotate(-12deg)}60%{opacity:1;transform:translate(0,10px) rotate(5deg)}100%{opacity:1;transform:none}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.25}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
.shaker{transform-origin:50% 90%;animation:shake .22s ease-in-out infinite}
.grain{animation:fall .7s linear infinite}
.flick{transform-box:fill-box;transform-origin:50% 100%;animation:flick .3s ease-in-out infinite}
.into{animation:intoBowl .5s cubic-bezier(.3,1.3,.5,1) var(--d,0s) both}
.blink{animation:blink .7s steps(1) infinite}
</style>"""

# 셰프 모자 (밤톨이 좌표계)
HAT = (f'<rect x="102" y="70" width="96" height="34" rx="8" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="114" cy="56" r="26" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="186" cy="56" r="26" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<circle cx="150" cy="40" r="32" fill="#fff" stroke="{L}" stroke-width="3.6"/>'
       f'<rect x="105" y="72" width="90" height="22" fill="#fff"/>')

def cake(w=460):
    """칩을 얹은 2단 케이크 + ▲ 촛불."""
    return (f'<svg viewBox="0 0 400 380" width="{w}" height="{w*380/400:.0f}" overflow="visible">'
            f'<ellipse cx="200" cy="350" rx="190" ry="26" fill="#E8E2F5" stroke="{L}" stroke-width="6"/>'
            f'<path d="M40 230 h320 v100 q0 18 -18 18 h-284 q-18 0 -18 -18 z" fill="#FFB8C8" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M40 238 q40 34 80 0 q40 34 80 0 q40 34 80 0 q40 34 80 0" fill="#FFF6EA" stroke="{L}" stroke-width="5"/>'
            f'<path d="M90 140 h220 v92 h-220 z" fill="#FFE3A8" stroke="{L}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M90 148 q27 26 55 0 q27 26 55 0 q27 26 55 0 q27 26 55 0" fill="#fff" stroke="{L}" stroke-width="5"/>'
            f'<rect x="150" y="82" width="100" height="64" rx="12" fill="#BFD3FF" stroke="{L}" stroke-width="5"/>'
            f'<path d="M166 72v10M184 72v10M202 72v10M220 72v10M234 72v10" stroke="{L}" stroke-width="5" stroke-linecap="round"/>'
            f'<text x="200" y="126" text-anchor="middle" font-size="30" font-family="Jua" fill="{L}">칩</text>'
            f'<rect x="270" y="40" width="22" height="100" rx="6" fill="#FF6B6B" stroke="{L}" stroke-width="5"/>'
            f'<path class="flick" d="M281 38 C296 22 290 6 281 -8 C272 6 266 22 281 38 Z" fill="#FFD84D" stroke="{L}" stroke-width="4"/>'
            f'<text x="200" y="300" text-anchor="middle" font-size="40" font-family="Jua" fill="{L}">반도체 ▲</text></svg>')

def shaker(w=170, label="유가·금리"):
    grains = "".join(f'<div class="abs grain" style="left:{x}px;top:{170}px;width:12px;height:12px;border-radius:3px;background:#fff;border:3px solid {L};animation-delay:{dl}s"></div>'
                     for x, dl in ((20, 0), (50, .25), (80, .1), (35, .45), (95, .55), (65, .35)))
    return (f'<div class="abs" style="width:{w}px;height:260px">{grains}<div class="shaker" style="position:relative">'
            f'<svg viewBox="0 0 120 170" width="{w}" overflow="visible"><path d="M22 40 h76 l8 120 q0 8 -8 8 h-76 q-8 0 -8 -8 z" fill="#F4F4F8" stroke="{L}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M24 40 q36 -40 72 0 z" fill="#B8C0D6" stroke="{L}" stroke-width="5"/>'
            f'<circle cx="48" cy="26" r="3.5" fill="{L}"/><circle cx="60" cy="22" r="3.5" fill="{L}"/><circle cx="72" cy="26" r="3.5" fill="{L}"/>'
            f'<rect x="22" y="86" width="84" height="42" rx="8" fill="#fff" stroke="{L}" stroke-width="4"/>'
            f'<text x="64" y="116" text-anchor="middle" font-size="22" font-family="Jua" fill="{L}">{label}</text></svg></div></div>')

def bar(text, right=""):
    return (f'<div class="abs" style="left:0;right:0;top:0;height:88px;background:#FFD9A8;border-bottom:4px solid {L};font-size:40px;line-height:88px;padding-left:30px">{text}'
            f'<span style="position:absolute;right:30px;font-size:32px">{right}</span></div>')

def tag(text, x, y, d, bg, size=44):
    return (f'<div class="abs into" style="left:{x}px;top:{y}px;--d:{d}s;background:{bg};border:5px solid {L};border-radius:20px;'
            f'padding:8px 22px;font-size:{size}px;box-shadow:0 6px 0 rgba(0,0,0,.18)">{text}</div>')

# 1 ── 결론 먼저 (디저트 쇼케이스): 0초에 숫자·결론·케이크·소금통·놀란 셰프 밤톨이(클로즈업)가 모두 보인다
#      0~1초: 숫자 펀치(0) → 소금통 흔들림·소금 쏟아짐(상시) → '단짠 주의!' 도장 쾅(.35) → '짭짤!' 쾅(.7) → 셰프 떨림(상시)
S[1] = (1, page(FX + f'''
{stars(14, 1202, 0, 180)}
{head("오늘의 요리 · 12.02 WED", 1, "#F6EEE4")}
<div class="abs" style="left:0;width:1080px;top:190px;text-align:center;font-size:46px;color:#FFE36E">🍰 필라델피아 반도체지수 · 1일</div>
<div class="abs" style="left:0;width:1080px;top:250px;text-align:center"><span class="punch" style="--d:0s;font-size:222px;line-height:1;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲4.71%</span></div>
<div class="abs" style="left:0;width:1080px;top:500px;text-align:center;font-size:80px;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">달콤한데 <span style="color:#FFE36E">짭짤하다!</span></div>
<div class="panel" style="left:44px;top:640px;width:982px;height:750px;background:#FFF3E2">
  <div class="abs" style="left:0;right:0;top:0;height:86px;background:repeating-linear-gradient(90deg,#FF9FB4 0 60px,#FFF6EA 60px 120px);border-bottom:5px solid {L}"></div>
  <div class="abs" style="left:{P}px;top:110px;font-size:38px;color:#7A5A44">🧁 밤사이 디저트 가게 · 오늘의 메뉴</div>
  <div class="abs" style="left:30px;top:250px">{cake(470)}</div>
  <div class="abs" style="left:330px;top:150px">{shaker(160)}</div>
  {stamp("단짠 주의!", 40, 600, .35, -7)}
  <div class="abs" style="left:540px;top:300px;width:420px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "up", HAT)}</div></div>
  {sfx("짭짤!", 640, 160, 110, .7, 8, "#BFD3FF")}
</div>
''', "#262B55"))

# 2 ── 재료 ① 달콤한 설탕: '정부 지분' 보도 → 반도체주 급등
S[2] = (1, page(FX + f'''
{head("재료 ① 달콤한 설탕", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFFDF6;--d:0s">
  {bar("🍬 재료 ① 설탕 듬뿍", '<span class="blink" style="color:#E8484A">● 반도체</span>')}
  <div class="abs" style="left:0;right:0;top:120px;text-align:center;font-size:84px"><span class="punch" style="--d:.1s">'<span style="color:#E8590C">정부 지분</span>' 보도</span></div>
  {nar("트럼프 대통령이 미 정부의 <b>엔비디아 지분 보유</b>를 거론했대요", P, 250, .4, f"font-size:38px;width:{IW}px;box-sizing:border-box;text-align:center")}
  {tag("🍬 설탕", 120, 380, .7, "#FFD3E0")}
  {tag("🍬 설탕", 400, 380, .85, "#FFD3E0")}
  {tag("🍬 설탕", 680, 380, 1.0, "#FFD3E0")}
  {numbox("반도체지수", "▲4.71%", COL3[0], 520, 1.2, RED)}
  {numbox("마이크론", "▲5.96%", COL3[1], 520, 1.35, RED)}
  {numbox("SK하이닉스", "▲5.12%", COL3[2], 520, 1.5, RED)}
  <div class="abs a-fade" style="left:{COL3[2][0]}px;width:250px;top:668px;text-align:center;--d:1.5s;font-family:Noto Sans CJK KR,sans-serif;font-size:26px;color:#6B5A50">미국 상장 ADR</div>
  {ch(mascot("star", "happy", "up"), P, 780, 260, 1.9, "a-sl", "hop")}
  {bub("엔비디아도<br><b>▲2.70%</b> 달콤!", 340, 830, 2.1, "t-left", style="font-size:48px")}
</div>
''', "#2B3060"))

# 3 ── 재료 ② 짠 소금 두 숟갈: 유가 + 금리
def saltcard(col, icon, title, big, sub, d):
    x, w = col
    return (f'<div class="abs a-pop" style="left:{x}px;top:400px;width:{w}px;height:330px;box-sizing:border-box;--d:{d}s;background:#fff;border:5px solid {L};'
            f'border-radius:28px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding-top:18px">'
            f'<div style="font-size:40px">{icon} {title}</div><div style="font-size:96px;line-height:1.15;color:{RED}">{big}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:27px;color:#6B5A50;line-height:1.4;margin-top:6px">{sub}</div></div>')
S[3] = (1, page(FX + f'''
{head("재료 ② 짠 소금", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  {bar("🧂 재료 ② 소금 두 숟갈")}
  <div class="abs" style="left:0;right:0;top:120px;text-align:center;font-size:80px"><span class="punch" style="--d:.1s">유가·금리도 <span style="color:#E8590C">같이 뛰었다</span></span></div>
  <div class="abs" style="left:780px;top:220px">{shaker(120, "소금")}</div>
  {saltcard(COL2[0], "🛢", "WTI", "▲4.87%", "호르무즈 해협에서<br>유조선 3척이 기뢰에 폭발", .4)}
  {saltcard(COL2[1], "📈", "미 국채 10년물", "5% 위", "다시 5%를 넘었어요", .8)}
  {nar("다음 주(8~9일) 연준 <b>금리 인상</b> 전망이 우세해요", P, 780, 1.3, f"font-size:38px;width:{IW}px;box-sizing:border-box;text-align:center")}
  {ch(mascot("owl", "worried", "hold", p_tablet()), P, 880, 240, 1.8, "a-sl", "shiver")}
  {bub("물가·금리 걱정이<br><b>같이 커졌어요</b>", 320, 920, 2.0, "t-left", style="font-size:46px")}
</div>
''', "#30366E"))

# 4 ── 완성 접시: 3대 지수, 3거래일 연속 ▲
def plate(name, v, col, d):
    x, w = col
    return (f'<div class="abs a-pop" style="left:{x}px;top:330px;width:{w}px;--d:{d}s;text-align:center">'
            f'<div style="width:{w}px;height:{w}px;border-radius:50%;background:#fff;border:5px solid {L};box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 0 rgba(0,0,0,.15)">'
            f'<div style="font-size:36px">{name}</div><div style="font-size:54px;color:{RED}">{v}</div></div></div>')
S[4] = (1, page(FX + f'''
{head("완성 접시", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E2F6EA;--d:0s">
  {bar("🍽 완성! 12월 첫 거래일")}
  <div class="abs" style="left:0;right:0;top:120px;text-align:center;font-size:82px"><span class="punch" style="--d:.1s">3거래일 연속 <span style="color:{RED}">▲</span></span></div>
  {plate("다우", "▲0.22%", COL3[0], .4)}
  {plate("S&amp;P500", "▲0.81%", COL3[1], .55)}
  {plate("나스닥", "▲1.31%", COL3[2], .7)}
  <div class="abs a-pop" style="left:{P}px;top:650px;--d:1.1s;width:{IW}px;box-sizing:border-box;background:#FFF8E1;border:4px solid {L};border-radius:24px;text-align:center;padding:14px 0;font-size:46px">AI·반도체주가 <span style="color:{RED}">끌어올렸어요</span></div>
  {ch(mascot("moon", "happy", "point"), 620, 800, 230, 1.5, "a-sr", "squish")}
  {bub("맛은 <b>달콤</b>,<br>뒷맛은 <b>짭짤</b>!", 200, 850, 1.7, "t-right", style="font-size:52px")}
</div>
''', "#4A3E78"))

# 5 ── 한국 식탁 체크 3 (복숭아빛)
checks = [("반도체 대형주", "미국 반도체 급등이 반영될지"),
          ("원/달러 환율·외국인", "미 금리 5% 위 · 연준 인상 전망"),
          ("유가 민감 업종", "정유는 우호적, 항공·화학은 비용 부담")]
rows = "".join(
    f'<div class="abs a-sl" style="left:{P}px;top:{300+i*170}px;width:{IW}px;height:150px;box-sizing:border-box;--d:{.6+i*.45:.2f}s;background:#fff;border:4px solid {L};border-radius:24px;display:flex;align-items:center;gap:22px;padding:0 26px">'
    f'<div style="flex:none;width:76px;height:76px;border-radius:14px;background:#FFF6EA;border:4px solid {L};font-size:54px;line-height:70px;text-align:center;color:{RED}">✔</div>'
    f'<div><div style="font-size:48px">{t}</div><div style="font-family:Noto Sans CJK KR,sans-serif;font-size:28px;color:#6B5A50">{s}</div></div></div>'
    for i, (t, s) in enumerate(checks))
S[5] = (1, page(FX + f'''
<div class="abs" style="right:-170px;top:-170px;width:520px;height:520px;border-radius:50%;background:#FFC6A0"></div>
{head("한국 식탁 · 오늘의 체크", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#FFFDF6;--d:0s">
  {bar("🇰🇷 한국 식탁, 세 가지만")}
  <div class="abs" style="left:0;right:0;top:120px;text-align:center;font-size:44px;color:#6B5A50">어제 코스피 5,284.58 · 4거래일 연속 상승</div>
  <div class="abs" style="left:0;right:0;top:180px;text-align:center;font-size:96px;line-height:1"><span class="punch" style="--d:.1s;color:{RED}">▲1.21%</span></div>
  {rows}
  {ch(mascot("bamtol", "happy", "point", HAT), 60, 842, 180, 2.0, "a-sl", "squish")}
  {bub("오늘은 <b>이 셋</b>만 보면 돼요!", 280, 890, 2.2, "t-left", style="font-size:42px")}
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:2.2s">특정 종목 매수·매도 권유가 아닙니다 · 판단과 책임은 본인에게<br>출처: 아시아경제, EBN, 베타뉴스, 서울신문, 뉴스1, 블록미디어, MTN, AP</div>
''', "#FFE1CC"))

# 6 ── 다음 메뉴 · 마무리
def daycard(day, date, t, col, d, hi=False):
    x, w = col
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="abs a-pop" style="left:{x}px;top:110px;width:{w}px;height:280px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:80px;line-height:1.1">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 메뉴 · 마무리", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="abs" style="left:{P}px;top:30px;font-size:42px;color:#FFC08A">다음 메뉴 나오는 날 (현지)</div>
  {daycard("목요일", "12/3", "젠슨 황<br>공개 청문회", COL3[0], .15, True)}
  {daycard("금요일", "12/4", "美 11월<br>고용보고서", COL3[1], .3)}
  {daycard("다음 주", "<span style='font-size:58px'>12/8~9</span>", "FOMC<br>금리 결정", COL3[2], .45)}
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="abs" style="left:300px;top:320px;width:380px;height:380px;border-radius:50%;background:#FFC46B;border:5px solid {L};animation:sunrise 1s cubic-bezier(.2,.9,.3,1) both"></div>
  {ch(mascot("bamtol", "happy", "wave", HAT), 40, 230, 260, .3, "a-sl", "hop")}
  {ch(mascot("star", "happy", "wave"), 680, 230, 260, .4, "a-sr", "squish")}
  {bub("청문회 결과는 4일 아침 8시,<br><b>또 차려 드릴게요!</b>", 260, 40, .65, "t-down", "50%", "font-size:42px")}
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.9s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:1.0s">출처: 서울신문, 이투데이, 뉴스1, 블록미디어, MTN, 뉴스핌, 파이낸셜뉴스, AP, 아시아경제<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (4.2, 1.55), 3: (4.6, 1.6), 4: (3.8, 1.55), 5: (3.6, 1.45), 6: (3.0, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "sizzle", 1), (1, .2, "boing", .6), (1, .35, "thud", .9), (1, .7, "thud", .8), (1, .9, "ding", .6),
 (2, .05, "whoosh", .5), (2, .1, "thud", .7), (2, .4, "tick", .8), (2, .7, "pop", .7), (2, .85, "pop", .7), (2, 1.0, "pop", .7), (2, 1.2, "sparkle", .7), (2, 1.35, "pop", .6), (2, 1.5, "pop", .6), (2, 1.9, "boing", .5), (2, 2.1, "pop", .8),
 (3, .05, "whoosh", .5), (3, .1, "thud", .7), (3, .4, "pop", .8), (3, .8, "pop", .8), (3, 1.3, "tick", .8), (3, 1.8, "hmm", .6), (3, 2.0, "pop", .8),
 (4, .05, "whoosh", .5), (4, .1, "sparkle", .7), (4, .4, "pop", .6), (4, .55, "pop", .6), (4, .7, "pop", .6), (4, 1.1, "ding", .6), (4, 1.5, "boing", .5), (4, 1.7, "pop", .8),
 (5, .05, "whoosh", .5), (5, .1, "thud", .7), (5, .6, "CHECK1", 1), (5, 1.05, "CHECK2", 1), (5, 1.5, "CHECK3", 1), (5, 2.0, "boing", .5), (5, 2.2, "pop", .7),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .45, "pop", .6), (6, .65, "pop", .5), (6, .9, "jingle", .9),
]
