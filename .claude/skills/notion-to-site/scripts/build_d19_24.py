"""더인 교육 19·20·21·22·24일차 빌드 (2026-12-07 추가).
- 노션 21일차(공정실습)는 새 페이지다. 예전 21일차(JMP)는 노션에서 23일차로 이름이 바뀌어 thein-day23으로 옮겼다.
- 마크다운 링크는 빌드 뒤 <a>로 바꾼다. 실행: NOTION_W=<원문 폴더>/ python build_d19_24.py [d19 d20 ...]"""
import sys, re, importlib.util, os
sys.path.insert(0, '.')
import build_d101112 as B
import build_generic as G
import notion2site as N
S = B.S

def caps(name):
    ns = {}; exec(open(B.W + name, encoding='utf-8').read(), ns)
    return {i + 1: c for i, c in enumerate(ns['caps'])}

LINK = re.compile(r'\[((?:(?!\]\().)+?)\]\((https?://[^)\s]+)\)')

def finish(pid, extra=None):
    path = N.PROJ + pid + "/index.html"
    page = open(path, encoding="utf-8").read()
    if extra: page = extra(page)
    page = LINK.sub(lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>', page)
    open(path, "w", encoding="utf-8").write(page)

# 2026-12-07 사용자 요청: 틀린 두 줄을 고치고, 수정 전 문장과 이유를 [수정 메모]로 남긴다(노션에도 같은 메모가 있음).
# 노션의 메모 줄은 원문(_raw)에서 빼고 여기서 .note.cmt 박스로 넣어, 사용자 필기 박스와 구분한다.
MEMO1 = ('<div class="note cmt"><b>[수정 메모]</b><p class="cmt-ctx">대상: “Cpu의 값이 cpl 값보다 작은건 …”</p>'
         '<p>수정 전: “Cpu의 값이 cpl 값보다 큰건 …” → 화면(Sensor-1 공정 능력)에서 Cpu는 0.859, Cpl은 0.987로 Cpu가 더 작아서 “큰건”을 “작은건”으로 고쳤다. (2026-12-07)</p></div>')
MEMO2 = ('<div class="note cmt"><b>[수정 메모]</b><p class="cmt-ctx">대상: 방법1 “… Cpk 자체는 커지게 된다.”</p>'
         '<p>수정 전: “… Cpk 자체는 작아지게 된다.” → Cpk = min{(USL − μ)/3σ, (μ − LSL)/3σ}라서 상한(USL)을 올리면 Cpu가 커지고 Cpk도 커진다(예: USL 3200 → 3300이면 Cpk 0.859 → 0.987). 그래서 “작아지게”를 “커지게”로 고쳤다. (2026-12-07)</p></div>')

MEMO3 = ('<div class="note cmt"><b>[수정 메모]</b><p class="cmt-ctx">대상: “완전 요인 실험이라고 한다면 2⁴으로 16번의 실험을 …”</p>'
         '<p>수정 전: “4²으로 16번의 실험” → 인자 4개(Gap·Pressure·C₂F₆ Gas·RF Power), 수준 2개라서 경우의 수는 수준^인자 = 2⁴ = 16이다. 값(16)은 같지만 식이 거꾸로 되어 있어서 “4²”를 “2⁴”로 고쳤다. (2026-12-07)</p></div>')
MEMO19 = ('<div class="note cmt"><b>[수정 메모]</b><p class="cmt-ctx">대상: “J 리드형은 안쪽으로 굽는 모양”</p>'
          '<p>수정 전: “JDD는 안쪽으로 굽는 모양” → 슬라이드(64M DRAM 사진 설명)에 “J 리드형”이라고 나와 있고, 리드가 J자처럼 패키지 안쪽으로 굽는 형태라서 “JDD”를 “J 리드형”으로 고쳤다. (2026-12-07)</p></div>')

def _after_box(pg, key, memo):
    a = pg.index(key); a = pg.index('</div>', a) + len('</div>')
    return pg[:a] + '\n      ' + memo + pg[a:]

def d19_fix_memos(pg):
    return _after_box(pg, 'J 리드형은 안쪽으로 굽는 모양', MEMO19)

def d24_fix_memos(pg):
    pg = _after_box(pg, '2⁴으로 16번의 실험', MEMO3)
    a = pg.index('Cpu의 값이 cpl 값보다 작은건'); a = pg.index('</div>', a) + len('</div>')
    pg = pg[:a] + '\n      ' + MEMO1 + pg[a:]
    b = pg.index('Cpk 자체는 커지게 된다.'); b = pg.index('</div>', b) + len('</div>')
    return pg[:b] + '\n      ' + MEMO2 + pg[b:]

PAGES = {
 'd19': dict(pid='thein-day19', title='더인 교육 19일차', side='19일차', date='2026-11-27', cap='cap19.py',
   H2=["들어가며", "AI 반도체 패키징 2.5D/3D"], H3=[], INS=[], first='들어가며', drop=('<b>들어가며</b>',),
   extra=d19_fix_memos,
   desc='더인 교육 19일차: 반도체 패키징 개요 — FOWLP, 2.5D/3D 패키징·하이브리드 본딩, 와이어 본딩·플립칩, 패키지 종류(DIP·TSOP), Back grinding, EMC 몰딩'),
 'd20': dict(pid='thein-day20', title='더인 교육 20일차', side='20일차', date='2026-11-30', cap=None,
   H2=["들어가며", "Flash memory의 한계"], H3=[], INS=[], first='들어가며', drop=('<b>들어가며</b>',),
   desc='더인 교육 20일차: 수업 일정, Flash memory의 한계(Clear 횟수 제한), draw.io 활용'),
 'd21p': dict(pid='thein-day21', title='더인 교육 21일차', side='21일차', date='2026-12-01', cap='cap21.py',
   H2=[], H3=["Run sheet", "SEM을 통해서 구리 배선확인", "SEM 내부 구조", "Cu의 확산방지막이 필요한 이유",
     "Hybrid Bonding (집가서 찾아보기!)", "특허 정리: Hybrid Bonding의 Cu 확산방지 (Intel, US11532558B2)",
     "Oxford PlasmaPro 80 RIE", "Dry Etcher의 필수 요소 - Pumping system, Gas flow system, RF system, Temperature control system",
     "Dry etch의 메커니즘", "진공", "진공에 대한 추가적인 이해 (Gas Flow Type) - 반도체공정1",
     "각 진공 영역대 별로 어떤 Pump를 사용하는지 정리", "Etch 식각 레시피", "MFC (Mass Flow Controller)", "APC",
     "Wafer Cooling", "Wafer Cooling이 필요한 이유", " ESC Chuck"],
   INS=[], first='실습 조 편성과 Run sheet', drop=(),
   desc='더인 교육 21일차: 반도체 공정실습(서울테크노파크) — OM·WSI·SEM 측정, Cu 확산방지막과 Hybrid Bonding 특허 정리, Dry Etching(ICP) 장비·진공·MFC·APC·Wafer Cooling·ESC, Sputter'),
 'd22': dict(pid='thein-day22', title='더인 교육 22일차', side='22일차', date='2026-12-02', cap='cap22.py',
   H2=[], H3=["PR Data에 대한 정보", "PR coating 진행", "PR의 점도", "Release Time", "Soft Bake", "Photo Mask",
     "I-Line (365nm) 광원 사용", "Developer", "Rinse & Dry", "Inspection", "Hard Bake", "Photo 공정을 진행할 때 필수와 선택"],
   INS=[], first='B.D', drop=('B.D',),
   desc='더인 교육 22일차: 반도체 공정실습 — Photolithography 단계별 진행(PR coating·Soft Bake·노광·현상·Inspection·Hard Bake)과 이론, 전해도금, Wet Etching'),
 'd24': dict(pid='thein-day24', title='더인 교육 24일차', side='24일차', date='2026-12-04', cap='cap24.py',
   H2=["공정능력", "의사결정 나무", "실험계획법 (DOE)", "오후 수업", "반응표면실험 ", "실습 1", "실습 2",
       "엑셀 데이터 통해서 관리도 확인해보기", "로지스틱회귀분석"],
   H3=["예시 샘플 가지고 공정 능력을 파악해보자", "교호작용에 대한 설명", "화공쪽에서 많이 사용하는 방법"],
   INS=[("@IMG11", "h2", "그래프 빌더로 웨이퍼 산포 보기"), ("@IMG20", "h2", "군집화 (K 평균·계층적)"),
        ("@IMG69", "h3", "부분 요인 실험")],
   first='공정능력', drop=('<b>공정능력</b>',),
   # 노션이 파일 이름을 자동 링크로 만든 것(http://SimulatedClusters.jmp)은 실제 주소가 아니라 글자만 남긴다.
   extra=lambda pg: d24_fix_memos(pg.replace('[<b>SimulatedClusters.jmp</b>](http://SimulatedClusters.jmp)', '<b>SimulatedClusters.jmp</b>')),
   desc='더인 교육 24일차: 공정능력(Cp·Cpk·Cpm), 그래프 빌더 웨이퍼 맵, 군집화, 의사결정 나무, 실험계획법(DOE)·완전/부분 요인 실험, 반응표면실험·혼합물 설계, JMP 실습, 로지스틱회귀분석'),
}

if __name__ == '__main__':
    import json
    for tag in (sys.argv[1:] or PAGES):
        p = PAGES[tag]
        cap = caps(p['cap']) if p['cap'] else {}
        if not p['cap'] and not os.path.exists(B.W + f'{tag}_meta.json'):
            json.dump([], open(B.W + f'{tag}_meta.json', 'w'))
        G.build_page(tag, p['pid'], p['title'], p['side'], p['date'], '교육', {}, cap, S(p['H2']), S(p['H3']), p['INS'],
                     p['first'], p['drop'], p['desc'])
        finish(p['pid'], p.get('extra'))
