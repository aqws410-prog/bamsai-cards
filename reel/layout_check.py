"""장면별 마지막 화면에서 글자 요소의 위치를 재서 잘림·안전영역·겹침을 검사한다.
사용: python3 reel/layout_check.py posts/<오늘>   (문제가 있으면 끝 줄 '총 N 건'이 0이 아님 → 고쳐서 다시)"""
import importlib.util, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright

folder = pathlib.Path(sys.argv[1])
src = folder / "reel" / "scenes.py" if (folder / "reel" / "scenes.py").exists() else folder / "scenes.py"
spec = importlib.util.spec_from_file_location("s", src); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
JS = """() => {
 const out=[]; const all=[...document.querySelectorAll('.stage *')];
 for (const el of all) {
   const own=[...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim());
   if(!own) continue;
   const rg=document.createRange(); rg.selectNodeContents(el); let b=rg.getBoundingClientRect(); if(b.width===0) continue;
   // 흐르는 자막처럼 overflow:hidden 상자에 잘려 보이는 글자는 보이는 부분만 잰다
   let r={left:b.left,top:b.top,right:b.right,bottom:b.bottom}; let a=el.parentElement;
   while(a && !a.classList.contains('stage')){ const cs2=getComputedStyle(a); if(cs2.overflow!=='visible'){ const c=a.getBoundingClientRect();
       r={left:Math.max(r.left,c.left),top:Math.max(r.top,c.top),right:Math.min(r.right,c.right),bottom:Math.min(r.bottom,c.bottom)}; } a=a.parentElement; }
   if(r.right-r.left<2||r.bottom-r.top<2) continue;
   const cs=getComputedStyle(el);
   if(parseFloat(cs.opacity)===0) continue;
   out.push({t:[...el.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent.trim()).join(' ').slice(0,24),
     el:all.indexOf(el), x0:r.left,y0:r.top,x1:r.right,y1:r.bottom, ov: el.scrollWidth>el.clientWidth+2 && cs.overflow!=='visible'});
 }
 out.forEach(o=>{o.anc=[]; let e=all[o.el].parentElement; while(e){o.anc.push(all.indexOf(e)); e=e.parentElement;}}); return out;}"""
tmp = pathlib.Path(tempfile.mkdtemp()); bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for n in sorted(m.S):
        dur, k = m.PLAN[n]; f = tmp / f"{n}.html"; f.write_text(m.S[n][1])
        pg.goto(f.as_uri()); pg.wait_for_load_state("load"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(120); pg.evaluate(f"seek({(dur-.1)*k})")
        els = pg.evaluate(JS); issues = []
        for e in els:
            w = []
            if e["x0"] < 55: w.append("왼쪽 여백<60")
            if e["x1"] > 1025: w.append("오른쪽 여백<60")
            if e["y0"] < 235: w.append("상단바 침범")
            if e["y1"] > 1555: w.append("캡션 침범")
            if e["x1"] > 915 and e["y1"] > 1110 and e["y0"] < 1680: w.append("버튼 자리 침범")
            if e["ov"]: w.append("넘침")
            if w: issues.append(f'  "{e["t"]}" ({e["x0"]:.0f},{e["y0"]:.0f})-({e["x1"]:.0f},{e["y1"]:.0f}): {", ".join(w)}')
        for i, a in enumerate(els):
            for c in els[i+1:]:
                ix = min(a["x1"], c["x1"]) - max(a["x0"], c["x0"]); iy = min(a["y1"], c["y1"]) - max(a["y0"], c["y0"])
                inside = (a["x0"] <= c["x0"] and a["x1"] >= c["x1"] and a["y0"] <= c["y0"] and a["y1"] >= c["y1"]) or \
                         (c["x0"] <= a["x0"] and c["x1"] >= a["x1"] and c["y0"] <= a["y0"] and c["y1"] >= a["y1"])
                rel = a['el'] in c['anc'] or c['el'] in a['anc']
                if ix > 6 and iy > 6 and not inside and not rel:
                    issues.append(f'  겹침: "{a["t"]}" ↔ "{c["t"]}"')
        print(f"장면 {n}: " + ("OK" if not issues else f"{len(issues)}건")); print("\n".join(issues)) if issues else None
        bad += len(issues)
    b.close()
print("총", bad, "건")
