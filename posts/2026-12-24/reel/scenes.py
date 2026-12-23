"""2026-12-24 릴스 · 뉴스 속보(news) v10 — '결론 먼저' 훅, 장면 1 '용수철 발사대 스튜디오 — 꾹 눌렸다 튀어 오르는 용수철 위 반도체 칩 + 솟구치는 ▲ + 뿅! + 반등 도장 + LIVE + 놀란 앵커 밤톨이 클로즈업' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "근원 물가 3년 만에 최고였는데, 뉴욕은 왜 올랐을까?" — 큰 지표 발표(美 11월 PCE 3.8%, 예상 3.7% 상회 · 근원 3.4% 2023년 11월 이후 최고)
          → 첫 칸(큰 지표 발표·급변) 1순위 news(마지막 12-16, 최근 3일 12-21 chat·12-22 detective·12-23 clinic 미사용).
흐름: 1 결론(엔비디아 ▲4.36%, '반도체, 하루 만에 반등', 용수철) → 2 현장 기자(뉴욕): 다우 ▲0.65%·S&P500 ▲0.82%·나스닥 ▲1.14%, 다우 5만 선 회복 50,106.46, 앤트로픽 ▲10.92%
      → 3 1분 해설: PCE 예상 3.7% → 실제 3.8%, 근원 3.4%(2023년 11월 이후 최고), 금리 인상 걱정
      → 4 왜 올랐나: 전날 꾹 눌렸던 반도체 = 용수철(엔비디아 ▲4.36%·브로드컴 ▲2.75%·AMD ▲2.52%), 트럼프 서명 여부는 아직 불투명
      → 5 시민 인터뷰(한국): 코스피 23일 5,223.44 ▲0.97%, 외국인 14거래일 만에 순매수 + 클로징 체크 3 → 6 예고(24일 현지 오후 1시 조기 폐장, 25일 성탄절 한·미 휴장).
비유: 전날 꾹 눌렸던 반도체가 용수철처럼 튀어 올랐다. 최근 14일 비유(심전도·엘리베이터·시소·무지개·엑스레이·높이뛰기·두 손·체온계·핫 차트·신호등·번지점프·공사 중단·반반 피자·한파)와 다름.
숫자·사실은 posts/2026-12-24 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"
GREEN = "#2FA36B"

FX = """<style>
@keyframes sprS{0%{transform:scaleY(1)}22%{transform:scaleY(.45)}45%{transform:scaleY(1.22)}68%{transform:scaleY(.94)}100%{transform:scaleY(1)}}
@keyframes sprC{0%{transform:translateY(0)}22%{transform:translateY(143px)}45%{transform:translateY(-57px)}68%{transform:translateY(16px)}100%{transform:translateY(0)}}
@keyframes sbobS{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.9)}}
@keyframes sbobC{0%,100%{transform:translateY(0)}50%{transform:translateY(26px)}}
@keyframes upfly{0%{opacity:0;transform:translateY(60px) scale(.6)}40%{opacity:1}100%{opacity:1;transform:translateY(-30px) scale(1)}}
@keyframes livebl{0%,49%{opacity:1}50%,100%{opacity:.25}}
.num .v{white-space:nowrap}
</style>"""


def spring_svg(w=200, h=260, col="#C9D3E6"):
    pts = " ".join(f"{(20 if i % 2 else w - 20)},{int(12 + i * (h - 24) / 10)}" for i in range(11))
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block">'
            f'<polyline points="{pts}" fill="none" stroke="{L}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/></svg>')


def launcher(scale=1.0, d=0.0, label="반도체"):
    """용수철 발사대: 꾹 눌렸다(d~d+.22) 튀어 오르고(d+.45) 출렁이며 멈춘 뒤 계속 살짝 통통."""
    W, H = int(300 * scale), int(560 * scale)
    sw, sh = int(200 * scale), int(260 * scale)
    cw = int(210 * scale)
    a1 = f"sprS 1s cubic-bezier(.3,.7,.4,1) {d}s both, sbobS 1.4s ease-in-out {d + 1}s infinite"
    a2 = f"sprC 1s cubic-bezier(.3,.7,.4,1) {d}s both, sbobC 1.4s ease-in-out {d + 1}s infinite"
    base = (f'<div class="abs" style="left:{(W - int(260 * scale)) // 2}px;bottom:0;width:{int(260 * scale)}px;height:{int(34 * scale)}px;'
            f'background:#8A6A52;border:5px solid {L};border-radius:12px"></div>')
    spr = (f'<div class="abs" style="left:{(W - sw) // 2}px;bottom:{int(30 * scale)}px;width:{sw}px;height:{sh}px;'
           f'transform-origin:50% 100%;animation:{a1}">{spring_svg(sw, sh)}</div>')
    ch_ = (f'<div class="abs" style="left:{(W - cw) // 2}px;top:{int(40 * scale)}px;width:{cw}px;animation:{a2}">'
           f'{chip("#8EC5FF", "happy")}'
           f'<div style="text-align:center;font-size:{int(34 * scale)}px;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill;margin-top:-6px">{label}</div></div>')
    return f'<div style="position:relative;width:{W}px;height:{H}px">{base}{spr}{ch_}</div>'


def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')


LIVE = (f'<div style="display:inline-flex;align-items:center;gap:12px;background:#E03131;color:#fff;border:5px solid {L};border-radius:14px;'
        f'padding:4px 22px;font-size:44px"><span style="width:22px;height:22px;border-radius:50%;background:#fff;animation:livebl .6s steps(1) infinite"></span>LIVE</div>')
MIC = (f'<svg viewBox="0 0 80 160" width="64"><rect x="22" y="4" width="36" height="56" rx="18" fill="#9AA3B8" stroke="{L}" stroke-width="5"/>'
       f'<rect x="34" y="60" width="12" height="90" rx="6" fill="#4A3838"/></svg>')

# 1 ── 결론 먼저 (용수철 발사대 스튜디오): 0초에 숫자·결론·앵커(클로즈업, 놀람)·용수철이 모두 보인다
#      0~1초: 숫자 펀치(0) → 용수철 꾹(0~.22) → 뿅!(.3) + 칩 튀어 오름(.45) → '반등!' 도장 쾅(.5) → ▲ 솟구침(.6) → LIVE 깜박(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 뉴스 · 12.24 THU", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8">🚨 근원 물가 3년 만에 최고인데…</div>
  {stack('<div style="font-size:44px;line-height:1;color:#D8E6FF">엔비디아</div>',
         f'<div style="line-height:.9"><span class="punch" style="--d:0s;font-size:230px;color:#FF6B6B;-webkit-text-stroke:11px {L};paint-order:stroke fill">▲4.36%</span></div>', gap=6)}
  <div style="font-size:76px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">반도체, <span style="color:#FFD84D">하루 만에 반등</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2E3570">
  <div class="col" style="top:0;bottom:0">
    {crow(LIVE, '<div style="font-size:44px;color:#FFE59A">🌙 밤사이 뉴스 속보</div>', gap=24)}
    {crow(
      f'<div style="position:relative">{launcher(1.0, 0)}'
      f'{sfx("뿅!", 200, 20, 80, .3, 10, "#FFD84D")}'
      f'<div class="abs" style="left:-30px;top:60px;font-size:90px;color:#FF6B6B;-webkit-text-stroke:6px {L};paint-order:stroke fill;animation:upfly .6s ease-out .6s both">▲</div>'
      f'{stamp("반등!", 10, 420, .5, -8).replace('style="', 'style="font-size:60px;white-space:nowrap;', 1)}</div>',
      f'<div style="width:420px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="squish">{mascot("bamtol", "surprised", "point")}</div></div>',
      gap=40, align="center")}
  </div>
</div>
''', "#262B55"))

# 2 ── 현장 연결: 솜부엉 기자, 뉴욕
S[2] = (1, page(FX + f'''
{head("현장 연결 · 뉴욕", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#E6F0FA;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "happy", "hold", p_tablet(), 230, .1, "a-sl", "squish"),
          rbub("뉴욕 3대 지수<br><b>모두 올랐어요!</b>", .3, "t-left", "font-size:50px"), gap=36)}
    <div style="color:{L}">{crow(numbox("다우", "▲0.65%", (0, 250), 0, .6, RED), numbox("S&amp;P500", "▲0.82%", (0, 250), 0, .75, RED), numbox("나스닥", "▲1.14%", (0, 250), 0, .9, RED), gap=40)}</div>
    {stack('<div style="font-size:46px;line-height:1.1">다우, 5만 선 회복</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.2s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">50,106.46</span></div>', gap=10)}
    {nar(f"나스닥에선 앤트로픽도 <b style='color:{RED}'>▲10.92%</b> 급등", 0, 0, 1.6, "font-size:42px;text-align:center")}
  </div>
</div>
''', "#2B3060"))

# 3 ── 1분 해설: 물가는 뜨거웠다
def vcard(k, v, d, bg, color, anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;--r:0deg;width:340px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:36px">{k}</div><div style="font-size:96px;line-height:1.1;color:{color}">{v}</div></div>')
S[3] = (1, page(FX + f'''
{head("1분 해설 · 물가 성적표", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#F3EEFF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("moon", "worried", "point", "", 220, .1, "a-sl", "squish"),
          rbub("물가 성적표(PCE)가<br><b>예상보다 뜨거웠어요</b>", .3, "t-left", "font-size:48px"), gap=30)}
    {crow(vcard("시장 예상", "3.7%", .6, "#fff", L), '<div class="a-fade" style="--d:.8s;font-size:70px">→</div>',
          vcard("실제 발표", "3.8%", .9, "#FFE3E3", RED, "a-stamp"), gap=30)}
    {stack('<div style="font-size:44px;line-height:1.1">근원 PCE · 2023년 11월 이후 최고</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.3s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">3.4%</span></div>', gap=10)}
    {nar("물가가 높으면 금리를 <b>더 올릴까</b> 걱정이 커져요", 0, 0, 1.7, "font-size:40px;text-align:center")}
  </div>
</div>
''', "#30366E"))

# 4 ── 그런데 왜 올랐나: 눌렸던 용수철
S[4] = (1, page(FX + f'''
{head("그런데 왜 올랐을까?", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("bamtol", "happy", "point", "", 210, .1, "a-sl", "squish"),
          rbub("전날 꾹 눌렸던 반도체가<br><b>용수철처럼 튀어 올랐어요</b>", .3, "t-left", "font-size:46px"), gap=30)}
    {crow(card('<div style="font-size:32px;color:#6B5A50">전날 누르던 짐</div><div style="font-size:44px;line-height:1.3">수출통제법<br>+ 신용등급 강등</div>', 340, .6, "#EEF4FF"),
          launcher(.62, .8, "반도체"), gap=50)}
    <div style="color:{L}">{crow(numbox("엔비디아", "▲4.36%", (0, 250), 0, 1.2, RED), numbox("브로드컴", "▲2.75%", (0, 250), 0, 1.35, RED), numbox("AMD", "▲2.52%", (0, 250), 0, 1.5, RED), gap=40)}</div>
    {nar("다만 트럼프의 <b>법안 서명 여부</b>는 아직 불투명해요", 0, 0, 1.8, "font-size:40px;text-align:center")}
  </div>
</div>
''', "#4A3E78"))

# 5 ── 시민 인터뷰(한국) + 클로징 체크 3
def note(n, title, sub, d):
    return (f'<div class="a-sl" style="--d:{d}s;width:840px;box-sizing:border-box;background:#FFFDF2;border:5px solid {L};border-radius:14px;padding:12px 26px;'
            f'display:flex;align-items:center;gap:22px;box-shadow:0 6px 0 rgba(0,0,0,.18)">'
            f'<div style="flex:none;width:68px;height:68px;box-sizing:border-box;border-radius:50%;background:{GREEN};border:5px solid {L};color:#fff;font-size:42px;line-height:58px;text-align:center">{n}</div>'
            f'<div><div style="font-size:42px;line-height:1.25">{title}</div>'
            f'<div style="font-family:Noto Sans CJK KR,sans-serif;font-size:26px;line-height:1.35;color:#5B5070;margin-top:8px">{sub}</div></div></div>')
S[5] = (1, page(FX + f'''
{head("시민 인터뷰 · 한국은요?", 5, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1060px;background:#5E6BB8;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("star", "happy", "up", "", 170, .05, "a-sl", "hop"), MIC, rbub("우리 코스피는요?", .2, "t-left", "font-size:46px"), gap=24)}
    <div class="a-pop" style="--d:.4s;width:840px;box-sizing:border-box;background:#EEF4FF;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:34px">하루 먼저 반등했어요 · 23일 5,223.44</div>
      <div style="font-size:88px;line-height:1.05"><span class="punch" style="--d:.5s;color:{RED}">▲0.97%</span></div>
      <div style="font-size:32px">외국인은 14거래일 만에 ‘사자’</div></div>
    {stack(note(1, "반도체 반등, 이어질까", "SK하이닉스 ADR ▲1.72%, 서명 소식에 변동성 커질 가능성", .9),
           note(2, "돌아온 외국인, 계속 살까", "매수가 이어지면 수급 부담이 줄어들 가능성", 1.25),
           note(3, "뜨거운 물가와 금리", "근원 PCE 3.4%, 인상 우려 커지면 성장주 부담 가능성", 1.6), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 파이낸셜뉴스, 서울파이낸스, 아주경제, 서울신문, 연합뉴스</div>
''', "#FFE1CC"))

# 6 ── 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:330px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:66px;line-height:1.2">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("다음 뉴스 예고", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#2F3E6E;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFE59A">📺 편성표</div>
    {crow(daycard("오늘 밤 · 현지 오후 1시", "조기 폐장", "크리스마스이브<br>짧은 미국장", .15, True), daycard("25일 성탄절", "12/25", "한·미 증시<br>모두 휴장", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#E3F5EA;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("짧은 이브 장 결과는 내일 아침 8시,<br><b>밤사이 뉴스에서 전해 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", "", 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("owl", "happy", "wave", "", 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 서울신문, 파이낸셜뉴스, 이투데이, 블록미디어, 연합뉴스, 한국경제<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.9, 1.5), 3: (4.0, 1.5), 4: (4.0, 1.5), 5: (3.9, 1.45), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .6), (1, .1, "boing", .8), (1, .3, "sparkle", .7), (1, .45, "whoosh", .6), (1, .5, "thud", 1), (1, .6, "ding", .6),
 (2, .05, "whoosh", .5), (2, .1, "boing", .5), (2, .3, "pop", .7), (2, .6, "pop", .6), (2, .75, "pop", .6), (2, .9, "pop", .7), (2, 1.2, "dundun", .7), (2, 1.6, "tick", .8),
 (3, .05, "whoosh", .5), (3, .1, "boing", .5), (3, .3, "pop", .8), (3, .6, "pop", .6), (3, .9, "thud", .8), (3, 1.3, "dundun", .8), (3, 1.7, "tick", .8),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "pop", .7), (4, .6, "pop", .6), (4, .8, "boing", .9), (4, 1.2, "pop", .6), (4, 1.35, "pop", .6), (4, 1.5, "pop", .7), (4, 1.8, "tick", .8),
 (5, .05, "question", .6), (5, .2, "pop", .7), (5, .5, "yay", .6), (5, .9, "CHECK1", 1), (5, 1.25, "CHECK2", 1), (5, 1.6, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
