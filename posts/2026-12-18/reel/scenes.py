"""2026-12-18 릴스 · 토크쇼(talkshow) v8 — 장면 1 '높이뛰기 경기장 생중계 — 바를 훌쩍 넘는 달떡이(마이크론 역) + 흔들리는 바 + 깜박이는 ON AIR + 신기록 도장 쾅 + 어라? 시간외 ▼ 팻말' 새 구도, col·crow 정렬 (검수 전).
그날 상황: "나스닥 4% 뛴 밤, 마이크론 성적표는 어땠을까?" — 반도체지수 ▲8.65%·나스닥 ▲4.14%(급변) + 장 마감 뒤 마이크론 사상 최대 매출에도 시간외 약세.
          첫 칸 '큰 지표 발표·급변' → 1순위 news는 12-16 사용(최근 3일 12-15 ranking·12-16 news·12-17 detective) → 2순위 talkshow(마지막 12-11, 최근 3일 미사용).
흐름: 1 결론(분기 매출 636억달러, '사상 최대인데 시간외 약세') → 2 게스트 '마이크론'(달떡이, 역할극): 분기 매출 636억달러 사상 최대 · 1년 전의 4배 넘게 · 예상 상회
      → 3 쉬운 해설(높이뛰기): 관중이 점프 전에 미리 환호(정규장 ▲7.24%) → 신기록에도 착지 뒤 박수가 작다(시간외 약세) — 기대가 워낙 컸다
      → 4 그 전 정규장: 반도체지수 ▲8.65% · 3대 지수 ▲2.21/3.19/4.14 · 엔비디아 ▲11%대(앤트로픽 칩 170억달러 구매 추진 보도)
      → 5 방청객 질문 한국은? 어제 코스피 ▲2.26% 5,153.66 + MC 큐카드 체크 3 → 6 다음 회 예고(오늘 밤 18일 현지 뉴욕장 · 12/18 한국장).
비유: 높이뛰기 신기록 — 관중이 점프 전에 미리 환호해 버려서 착지 뒤 박수가 작다. 최근 14일 비유(번지점프·공사 중단·반반 피자·한파·신호등·핫 차트·체온계·두 손 등)와 다름.
게스트 대사는 기사로 확인된 사실을 쉬운 말로 옮긴 역할극이다(실제 발언 인용 아님). 숫자·사실은 posts/2026-12-18 카드·sources.md에 있는 것만 쓴다.
"""
from lib import *

S = {}
RED, BLUE = "#E03131", "#2F6BD8"

FX = """<style>
@keyframes jumpover{0%{transform:translate(-170px,150px) rotate(-30deg)}45%{transform:translate(0,-40px) rotate(0deg)}100%{transform:translate(170px,150px) rotate(25deg)}}
@keyframes barshake{0%,100%{transform:rotate(0)}20%{transform:rotate(-4deg)}40%{transform:rotate(3deg)}60%{transform:rotate(-2deg)}80%{transform:rotate(1deg)}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.2}}
@keyframes flash{0%{opacity:0}20%{opacity:.7}100%{opacity:0}}
@keyframes cheer{0%,100%{transform:translateY(0)}50%{transform:translateY(-16px)}}
@keyframes sagdown{0%{transform:translateY(0)}100%{transform:translateY(30px)}}
.jumper{animation:jumpover 1.1s cubic-bezier(.35,.1,.65,1) 0s both}
.barshake{transform-origin:50% 50%;animation:barshake .6s ease-out .45s both}
.blink{animation:blink .6s steps(1) infinite}
.flash{animation:flash .35s ease-out both;animation-delay:var(--d,0s)}
.cheer{animation:cheer .5s ease-in-out infinite}
.cheer2{animation:cheer .5s ease-in-out .25s infinite}
.num .v{white-space:nowrap}
</style>"""

def p_mic():
    return (f'<path d="M204 222 L188 266" stroke="{L}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M204 222 L188 266" stroke="#2F2F3A" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="192" y="212" width="26" height="12" rx="3" fill="#E03131" stroke="{L}" stroke-width="3" transform="rotate(20 205 218)"/>'
            f'<circle cx="212" cy="196" r="19" fill="#3A3A48" stroke="{L}" stroke-width="5"/>'
            f'<path d="M200 190 h24 M198 198 h28 M202 206 h20" stroke="#8C92AE" stroke-width="2.5"/>')

def p_bib():
    """달떡이 배번표(마이크론)."""
    return (f'<rect x="108" y="214" width="84" height="56" rx="8" fill="#fff" stroke="{L}" stroke-width="4"/>'
            f'<text x="150" y="252" text-anchor="middle" font-size="28" fill="#E8590C" font-family="Jua">MU</text>')

def highjump(w=470):
    """높이뛰기 세트: 기둥 둘 + 흔들리는 바 + 매트. (배경 장식 아님, 소품)"""
    return (f'<svg viewBox="0 0 470 330" width="{w}" height="{int(w*330/470)}" overflow="visible">'
            f'<rect x="20" y="250" width="430" height="70" rx="18" fill="#5B8DEF" stroke="{L}" stroke-width="6"/>'
            f'<path d="M40 268 H430" stroke="#8EB2FF" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="50" y="90" width="22" height="170" fill="#FFF6EA" stroke="{L}" stroke-width="5"/>'
            f'<rect x="398" y="90" width="22" height="170" fill="#FFF6EA" stroke="{L}" stroke-width="5"/>'
            f'<g class="barshake"><rect x="40" y="96" width="390" height="16" rx="8" fill="#FFD84D" stroke="{L}" stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="98" width="22" height="12" fill="#E8590C"/>' for x in (90, 160, 230, 300, 370))
            + f'</g></svg>')

def card(inner, w, d, bg="#fff", anim="a-pop"):
    return (f'<div class="{anim}" style="--d:{d}s;width:{w}px;box-sizing:border-box;background:{bg};border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:16px 14px;color:{L}">{inner}</div>')

def nameplate(role, name, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:780px;box-sizing:border-box;background:#FFF8E1;border:5px solid {L};border-radius:22px;text-align:center;padding:10px 0;box-shadow:0 6px 0 rgba(0,0,0,.2);color:{L}">'
            f'<div style="font-size:34px;color:#8A5A3B">{role}</div><div style="font-size:58px;line-height:1.15">{name}</div></div>')

# 1 ── 결론 먼저 (높이뛰기 경기장 생중계): 0초에 숫자·결론·MC(클로즈업, 놀람)·높이뛰기 세트·달떡이가 모두 보인다
#      0~1초: 숫자 펀치(0) → 달떡이 점프(0~1.1, 바 위 .5) → 플래시(.05) → 바 흔들림(.45) → '신기록!' 도장(.45) → '어라?' + 시간외 ▼ 팻말(.8) → ON AIR 깜박·MC 떨림(상시)
S[1] = (1, page(FX + f'''
{head("밤사이 토크쇼 · 12.18 FRI", 1, "#F6EEE4")}
<div class="col" style="top:170px;height:480px">
  <div style="font-size:46px;line-height:1.1;color:#FFE9A8"><span class="blink" style="color:#FF8F8F">●</span> ON AIR · 마이크론 분기 매출</div>
  <div style="line-height:.9"><span class="punch" style="--d:0s;font-size:210px;color:#FFD84D;-webkit-text-stroke:11px {L};paint-order:stroke fill">636억달러</span></div>
  <div style="font-size:74px;line-height:1.1;color:#fff;-webkit-text-stroke:5px {L};paint-order:stroke fill">사상 최대인데 <span style="color:#8EC5FF">시간외 약세</span></div>
</div>
<div class="panel" style="left:44px;top:660px;width:982px;height:730px;background:#2C2450">
  <div class="abs" style="left:0;right:0;bottom:0;height:110px;background:#3E7A4A;border-top:6px solid {L}"></div>
  <div class="col" style="top:20px;bottom:0">
    {crow(
      f'<div style="width:360px;animation:zoomIn .6s cubic-bezier(.2,.9,.3,1) both"><div class="shiver">{mascot("bamtol", "surprised", "hold", p_mic())}</div></div>',
      f'<div style="position:relative;width:480px;height:560px">'
      f'<div class="abs" style="left:5px;top:230px">{highjump(470)}</div>'
      f'<div class="abs jumper" style="left:150px;top:60px;width:180px">{mascot("moon", "happy", "up", p_bib())}</div>'
      f'{stamp("신기록!", 20, 0, .45, -8).replace('style="', 'style="font-size:58px;white-space:nowrap;', 1)}'
      f'<div class="abs a-stamp" style="left:270px;top:40px;--d:.8s;--r:8deg;background:#fff;border:5px solid {L};border-radius:18px;padding:6px 16px;font-size:44px;color:{BLUE};white-space:nowrap">시간외 ▼</div>'
      f'{sfx("어라?", 300, 130, 80, .8, 8, "#FFE36E")}</div>', gap=10, align="center")}
  </div>
  <div class="abs flash" style="left:0;right:0;top:0;bottom:0;background:#fff;--d:.05s"></div>
</div>
''', "#262B55"))

# 2 ── 게스트: '마이크론'(달떡이, 역할극)
S[2] = (1, page(FX + f'''
{head("오늘의 게스트", 2, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#3E3570;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {nameplate("오늘의 게스트 (역: 달떡이)", "메모리 반도체 <span style='color:#E8590C'>마이크론</span>", .1)}
    {crow(chb("moon", "happy", "up", p_bib(), 260, .4, "a-sl", "hop"),
          rbub("분기 매출<br><b>사상 최대 기록!</b>", .7, "t-left", "font-size:50px"), gap=36)}
    {stack('<div style="font-size:44px;line-height:1.1;color:#E8E0F2">17일(현지) 장 마감 뒤 발표</div>',
           f'<div style="font-size:150px;line-height:1"><span class="punch" style="--d:1.0s;color:#FFD84D;-webkit-text-stroke:7px {L};paint-order:stroke fill">636억달러</span></div>', gap=10)}
    {crow(card('<div style="font-size:34px;color:#6B5A50">1년 전보다</div><div style="font-size:58px;line-height:1.2">4배 넘게</div>', 360, 1.4, "#FFFDF2"),
          card('<div style="font-size:34px;color:#6B5A50">시장 예상보다</div><div style="font-size:58px;line-height:1.2;color:#E8590C">더 많이</div>', 360, 1.55, "#FFFDF2"), gap=50)}
  </div>
</div>
''', "#2B3060"))

# 3 ── 쉬운 해설: 높이뛰기 — 미리 환호해 버린 관중
def step(no, title, big_html, d):
    return (f'<div class="a-pop" style="--d:{d}s;width:400px;box-sizing:border-box;background:#fff;border:5px solid {L};border-radius:26px;'
            f'box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 10px;color:{L}">'
            f'<div style="font-size:34px;color:#8A5A3B">{no}</div><div style="font-size:40px;line-height:1.25">{title}</div>'
            f'<div style="font-size:72px;line-height:1.15;margin-top:4px">{big_html}</div></div>')
S[3] = (1, page(FX + f'''
{head("1분 해설 · 높이뛰기", 3, "#EDEAF8")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#EEF0FF;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {card('<div style="font-size:52px;line-height:1.3">신기록을 세웠는데<br><span style="color:#E8590C">왜 박수가 작을까?</span></div>', 860, .1, "#FFFDF2")}
    {crow(step("① 점프 전 (정규장)", "관중이 미리 환호", f'<span class="thump" style="--d:.6s;color:{RED}">▲7.24%</span>', .4),
          '<div class="a-pop" style="--d:.7s;font-size:80px">➜</div>',
          step("② 착지 뒤 (시간외)", "박수가 잦아들었다", f'<span style="color:{BLUE}">약세 ▼</span>', .9), gap=20)}
    {crow('<div class="a-pop" style="--d:1.3s;width:150px"><div class="cheer">' + mini("#FFD9BD", "happy") + '</div></div>',
          '<div class="a-pop" style="--d:1.35s;width:150px"><div class="cheer2">' + mini("#CDE7FF", "meh") + '</div></div>',
          rbub("기대가 워낙 커서<br><b>‘조금 더’로는 부족</b>", 1.5, "t-left", "font-size:46px"), gap=24)}
    {nar("다음 분기 매출 전망도 예상보다 <b>조금</b> 높았어요", 0, 0, 1.9, "font-size:38px;text-align:center")}
  </div>
</div>
''', "#30366E"))

# 4 ── 그 전 정규장: 반도체 급등
S[4] = (1, page(FX + f'''
{head("그 전 정규장 · 반도체 급등", 4, "#F6EEE4")}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:1180px;background:#FFF1D6;--d:0s">
  <div class="col" style="top:0;bottom:0">
    {crow(chb("owl", "happy", "hold", p_tablet(), 220, .1, "a-sl", "squish"), rbub("발표 전 정규장은<br><b>반도체 축제였어요!</b>", .3, "t-left", "font-size:46px"), gap=36)}
    {stack('<div style="font-size:44px;line-height:1.1">필라델피아 반도체지수 · 17일(현지)</div>',
           f'<div style="font-size:170px;line-height:.95"><span class="punch" style="--d:.6s;color:{RED};-webkit-text-stroke:6px {L};paint-order:stroke fill">▲8.65%</span></div>',
           f'<div style="font-size:40px">엔비디아 <span style="color:{RED}">▲11%대</span></div>', gap=14)}
    {crow(numbox("다우", "▲2.21%", (0, 260), 0, 1.0, RED), numbox("S&amp;P500", "▲3.19%", (0, 260), 0, 1.15, RED), numbox("나스닥", "▲4.14%", (0, 260), 0, 1.3, RED), gap=40)}
    {nar("앤트로픽이 엔비디아 칩<br><b>170억달러</b>어치 구매 추진 보도도", 0, 0, 1.6, "font-size:38px;text-align:center")}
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
    <div class="a-pop" style="--d:.4s;width:840px;box-sizing:border-box;background:#FFF0F0;border:5px solid {L};border-radius:22px;padding:10px 0;text-align:center;color:{L}">
      <div style="font-size:34px">어제(17일) 코스피 5,153.66</div>
      <div style="font-size:88px;line-height:1.05"><span class="punch" style="--d:.5s;color:{RED}">▲2.26%</span></div>
      <div style="font-size:32px">외국인은 10거래일 연속 순매도</div></div>
    {stack(note(1, "반도체 강세 이어질까", "필라델피아 반도체 ▲8.65%, 반도체 업종 강한 출발 가능성", .9),
           note(2, "마이크론 시간외 약세", "기대가 컸던 만큼 메모리 업종 오르내림이 커질 가능성", 1.25),
           note(3, "외국인 매도 멈출까", "매도가 멈추면 지수 부담이 덜해질 가능성", 1.6), gap=16)}
  </div>
</div>
<div class="src a-fade" style="top:1290px;color:#6B5A50;--d:1.9s">투자 권유 아님 · 판단과 책임은 본인에게<br>출처: 한국경제, 파이낸셜뉴스, 서울경제, 서울신문, CBC뉴스</div>
''', "#FFE1CC"))

# 6 ── 다음 회 예고 · 마무리
def daycard(day, date, t, d, hi=False):
    bg = "#FFD84D" if hi else "#fff"
    return (f'<div class="a-pop" style="width:330px;height:270px;box-sizing:border-box;--d:{d}s;background:{bg};border:5px solid {L};'
            f'border-radius:26px;box-shadow:0 6px 0 rgba(0,0,0,.15);text-align:center;padding:14px 8px;color:{L}">'
            f'<div style="font-size:32px;color:#6B5A50">{day}</div><div style="font-size:70px;line-height:1.15">{date}</div>'
            f'<div style="font-size:32px;line-height:1.2;margin-top:6px">{t}</div></div>')
S[6] = (1, page(FX + f'''
{head("밤사이 토크쇼 · 다음 회", 6, L)}
<div class="panel a-pop" style="left:44px;top:200px;width:982px;height:440px;background:#3A3460;--d:0s;color:#FFF6EA">
  <div class="col" style="top:0;bottom:0">
    <div style="font-size:42px;color:#FFC08A">📺 다음 회 예고</div>
    {crow(daycard("오늘 밤 · 18일(현지)", "뉴욕장", "마이크론 실적 뒤<br>첫 정규장", .15, True), daycard("금요일 · 한국장", "12/18", "반도체 급등 뒤<br>첫 장", .3), gap=60)}
  </div>
</div>
<div class="panel a-pop" style="left:44px;top:680px;width:982px;height:540px;background:#FFE9C2;--d:.15s">
  <div class="col" style="top:0;bottom:0;justify-content:space-around">
    {rbub("뉴욕의 반응은 내일 아침 8시,<br><b>토크쇼에서 정리해 드릴게요!</b>", .55, "t-down", "font-size:42px;text-align:center")}
    {crow(chb("bamtol", "happy", "wave", p_mic(), 250, .3, "a-sl", "hop"), '<div style="width:360px"></div>', chb("moon", "happy", "wave", p_bib(), 250, .4, "a-sr", "squish"), gap=0, align="flex-end")}
  </div>
</div>
<div class="abs a-pop" style="left:0;right:0;top:1260px;--d:.8s;text-align:center"><span style="display:inline-block;background:#FFB27F;border:5px solid {L};box-shadow:0 6px 0 rgba(0,0,0,.18);border-radius:999px;padding:14px 46px;font-size:52px">팔로우 @bamsai.daily</span></div>
<div class="src a-fade" style="top:1385px;color:#6B5A50;--d:.9s">출처: 이투데이, 서울신문, 이데일리, CBC뉴스, 야후파이낸스, TipRanks, 미디어펜<br>정보 제공용이며 투자 권유가 아닙니다</div>
''', "#FFF6EA"))

PLAN = {1: (2.6, 1.3), 2: (3.9, 1.5), 3: (4.2, 1.5), 4: (4.0, 1.55), 5: (3.9, 1.45), 6: (3.3, 1.3)}
CUES = [
 (1, .0, "dundun", 1), (1, .0, "news", .5), (1, .05, "whoosh", .6), (1, .45, "thud", 1), (1, .5, "boing", .6), (1, .8, "question", .7), (1, .85, "blip_down", .5),
 (2, .05, "whoosh", .5), (2, .1, "pop", .7), (2, .4, "boing", .5), (2, .7, "pop", .8), (2, 1.0, "dundun", .7), (2, 1.4, "pop", .6), (2, 1.55, "sparkle", .6),
 (3, .05, "whoosh", .5), (3, .1, "pop", .6), (3, .4, "yay", .6), (3, .7, "whoosh", .4), (3, .9, "blip_down", .7), (3, 1.3, "hmm", .5), (3, 1.5, "pop", .8), (3, 1.9, "tick", .8),
 (4, .05, "whoosh", .5), (4, .1, "boing", .5), (4, .3, "pop", .8), (4, .6, "dundun", .8), (4, 1.0, "pop", .6), (4, 1.15, "pop", .7), (4, 1.3, "pop", .8), (4, 1.6, "tick", .8),
 (5, .05, "question", .6), (5, .2, "pop", .7), (5, .5, "thud", .7), (5, .9, "CHECK1", 1), (5, 1.25, "CHECK2", 1), (5, 1.6, "CHECK3", 1),
 (6, .0, "pop", .6), (6, .05, "sunrise", .8), (6, .15, "pop", .5), (6, .3, "pop", .5), (6, .55, "pop", .6), (6, .8, "jingle", .9),
]
