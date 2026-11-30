/* 반도체 자료 영역과 주제 목록 (ref 주제는 여기에서 관리한다). */
window.SITE.areas.push({
      id: "ref",
      name: "반도체 자료",
      desc: "업체 기술 자료(MicroChemicals Application Notes)를 다시 정리한 lithography 노트, 공정 순서대로"
    });
window.SITE.topics.push(
    {
      id: "ref-composition",
      area: "ref",
      title: "포토레지스트의 구성과 성질",
      short: "PR 구성",
      category: "재료",
      summary: "Resin·PAC·Solvent의 역할, 광반응과 용해 속도, 열·화학·광학적 성질.",
      tags: ["PR", "Novolac", "DNQ", "PAC", "PGMEA", "Resin", "Solvent", "흡수 스펙트럼", "점도"],
      updated: "2026-11-29"
    },
    {
      id: "ref-selection",
      area: "ref",
      title: "PR 선택 기준",
      short: "선택 기준",
      category: "재료",
      summary: "Resist mode, coating 방식, 용도, 해상도, 노광, 두께로 PR 고르기.",
      tags: ["PR 선택", "막 두께", "Lift-off", "도금", "식각"],
      updated: "2026-11-30"
    },
    {
      id: "ref-storage",
      area: "ref",
      title: "PR의 보관과 취급",
      short: "보관과 취급",
      category: "재료",
      summary: "유효기간, 보관 온도와 조명, 덜어 담기·희석, PR과 현상액의 노화.",
      tags: ["보관", "노화", "Yellow light", "희석", "습도"],
      updated: "2026-11-30"
    },
    {
      id: "ref-pretreatment",
      area: "ref",
      title: "기판 전처리",
      short: "전처리",
      category: "전처리",
      summary: "세정, dehydration bake, HMDS·TI Prime, 접착이 문제되는 경우와 contact angle.",
      tags: ["전처리", "HMDS", "Adhesion promoter", "TI Prime", "Piranha", "RCA", "Contact angle"],
      updated: "2026-11-30"
    },
    {
      id: "ref-spin-coating",
      area: "ref",
      title: "Spin coating",
      short: "Spin coating",
      category: "도포",
      summary: "원리와 두께 조절, edge bead와 도포 결함, 후막 도포.",
      tags: ["Spin coating", "rpm", "Edge bead", "Comet", "기포", "후막", "다중 코팅"],
      updated: "2026-11-29"
    },
    {
      id: "ref-spray-coating",
      area: "ref",
      title: "Spray coating",
      short: "Spray coating",
      category: "도포",
      summary: "분무 coating의 원리, edge coverage와 거칠기의 절충.",
      tags: ["Spray coating", "Edge coverage", "Droplet", "Solvent"],
      updated: "2026-11-30"
    },
    {
      id: "ref-dip-coating",
      area: "ref",
      title: "Dip coating",
      short: "Dip coating",
      category: "도포",
      summary: "끌어올림 coating의 원리, 인상 속도, tank와 장비 요건.",
      tags: ["Dip coating", "인상 속도", "Tank", "Solvent"],
      updated: "2026-11-30"
    },
    {
      id: "ref-softbake",
      area: "ref",
      title: "Softbake",
      short: "Softbake",
      category: "Bake",
      summary: "Solvent를 얼마나, 어떻게 빼는가. 덜 굽거나 더 구웠을 때와 장비·기판의 영향.",
      tags: ["Softbake", "Prebake", "Solvent", "Dark erosion", "Hotplate", "Oven"],
      updated: "2026-11-30"
    },
    {
      id: "ref-rehydration",
      area: "ref",
      title: "Rehydration",
      short: "Rehydration",
      category: "노광 준비",
      summary: "노광 전 PR 막의 물 흡수: 필요한 이유, 시간·습도·온도, 후막의 문제.",
      tags: ["Rehydration", "습도", "DNQ", "후막", "Development rate"],
      updated: "2026-11-30"
    },
    {
      id: "ref-arc",
      area: "ref",
      title: "Anti-reflective coating (TARC·BARC)",
      short: "ARC",
      category: "노광",
      summary: "반사광 간섭이 만드는 swing curve와 standing wave, TARC와 BARC.",
      tags: ["ARC", "TARC", "BARC", "Swing curve", "Standing wave", "간섭", "AZ Aquatar", "AZ Barli"],
      updated: "2026-11-30"
    },
    {
      id: "ref-exposure",
      area: "ref",
      title: "Exposure",
      short: "Exposure",
      category: "노광",
      summary: "광반응, 노광 장비와 광원, dose, bleaching, contrast, 회절, grey-tone, N₂ 발생.",
      tags: ["Exposure", "g-line", "h-line", "i-line", "Stepper", "Mask aligner", "Contrast", "Bleaching", "회절", "Grey-tone"],
      updated: "2026-11-29"
    },
    {
      id: "ref-optical",
      area: "ref",
      title: "PR의 광학 parameter",
      short: "광학 parameter",
      category: "노광",
      summary: "흡수 계수, Cauchy 상수, Dill parameter의 수식과 PR별 수치.",
      tags: ["흡수 계수", "Cauchy", "Dill", "굴절률", "Penetration depth"],
      updated: "2026-11-30"
    },
    {
      id: "ref-peb",
      area: "ref",
      title: "Post Exposure Bake",
      short: "PEB",
      category: "Bake",
      summary: "화학증폭형, image reversal, negative, 반사 기판에서 PEB를 하는 이유와 조건.",
      tags: ["PEB", "Post Exposure Bake", "화학증폭형", "Image reversal", "Cross-linking", "Standing wave"],
      updated: "2026-11-30"
    },
    {
      id: "ref-development",
      area: "ref",
      title: "Development",
      short: "Development",
      category: "현상",
      summary: "현상액의 종류와 선택, 분자 수준의 현상, 농도·온도·소모와 exposure dose의 영향.",
      tags: ["Development", "TMAH", "KOH", "MIF", "Selectivity", "Dark erosion", "T-topping"],
      updated: "2026-11-29"
    },
    {
      id: "ref-hardbake",
      area: "ref",
      title: "Hardbake, Reflow, DUV 경화",
      short: "Hardbake",
      category: "Bake",
      summary: "현상 후 가열이 패턴에 하는 일: 가교, 취성, reflow, deep UV 경화.",
      tags: ["Hardbake", "Reflow", "Deep UV", "가교", "연화 온도"],
      updated: "2026-11-29"
    },
    {
      id: "ref-removal",
      area: "ref",
      title: "PR 제거",
      short: "PR 제거",
      category: "제거",
      summary: "안 지워지는 원인, solvent·alkali·전용 stripper, O₂ plasma.",
      tags: ["Stripping", "Remover", "NMP", "DMSO", "Ashing"],
      updated: "2026-11-30"
    },
    {
      id: "ref-image-reversal",
      area: "ref",
      title: "Image reversal 공정",
      short: "Image reversal",
      category: "특수 공정",
      summary: "Image reversal bake와 flood exposure, undercut과 lift-off, 제품 선택.",
      tags: ["Image reversal", "Undercut", "Lift-off", "Flood exposure", "AZ 5214E"],
      updated: "2026-11-30"
    },
    {
      id: "ref-negative",
      area: "ref",
      title: "Negative resist 공정",
      short: "Negative",
      category: "특수 공정",
      summary: "가교형 negative PR의 노광·PEB·현상·제거와 제품별 용도.",
      tags: ["Negative", "Cross-linking", "PEB", "Lift-off", "nLOF", "nXT"],
      updated: "2026-11-30"
    },
    {
      id: "ref-wet-etch",
      area: "ref",
      title: "Wet etching의 기초",
      short: "Wet 식각 기초",
      category: "식각",
      summary: "산·염기, buffer, 착물, 식각 단계와 PR mask의 안정성.",
      tags: ["pH", "pKs", "Buffer", "Complex", "Under-etching", "HF"],
      updated: "2026-11-30"
    },
    {
      id: "ref-metal-etch",
      area: "ref",
      title: "금속의 wet etching",
      short: "금속 식각",
      category: "식각",
      summary: "Al, Cr, Au, Cu, Ni, Ag, Ti의 식각액과 반응식, 선택성.",
      tags: ["Al", "Cr", "Au", "Aqua regia", "Ti"],
      updated: "2026-11-30"
    },
    {
      id: "ref-si-etch",
      area: "ref",
      title: "Si와 SiO₂의 wet etching",
      short: "Si·SiO₂ 식각",
      category: "식각",
      summary: "KOH·TMAH 이방성 식각, HF/HNO₃, HF·BHF.",
      tags: ["KOH", "TMAH", "이방성", "HF", "BHF", "선택비"],
      updated: "2026-11-30"
    },
    {
      id: "ref-dry-etch",
      area: "ref",
      title: "Dry etching",
      short: "Dry 식각",
      category: "식각",
      summary: "물리·화학적 식각, CF₄ plasma 반응, Bosch process, PR 요건.",
      tags: ["Plasma", "RIE", "CF₄", "Bosch", "선택비"],
      updated: "2026-11-30"
    },
    {
      id: "ref-lift-off",
      area: "ref",
      title: "Lift-off",
      short: "Lift-off",
      category: "패턴 형성",
      summary: "PR 선택, 증착 조건, flood exposure, 용액과 fence 대책.",
      tags: ["Lift-off", "Undercut", "Evaporation", "Sputtering"],
      updated: "2026-11-30"
    },
    {
      id: "ref-ion-implant",
      area: "ref",
      title: "Ion implantation",
      short: "Ion implantation",
      category: "도핑",
      summary: "가속 전압과 ion 속도, 충돌과 range 분포, PR mask의 두께와 제거.",
      tags: ["Ion implantation", "Dopant", "Range", "Channelling"],
      updated: "2026-11-30"
    },
    {
      id: "ref-plating-basics",
      area: "ref",
      title: "전기도금의 기초",
      short: "도금 기초",
      category: "도금",
      summary: "Nernst 식, 표준 전위, galvanic cell, 전기분해, 전극 과정과 막 성장.",
      tags: ["전기도금", "Nernst", "표준 전위", "Overvoltage", "Helmholtz"],
      updated: "2026-11-30"
    },
    {
      id: "ref-plating-metals",
      area: "ref",
      title: "Au·Ni·Sn·Cu·Ag 전기도금",
      short: "금속별 도금",
      category: "도금",
      summary: "금속별 전해액과 전극 반응, 도금 mask용 PR 공정, micro switch 응용.",
      tags: ["Au", "Ni", "Cu", "Ag", "전해액", "도금 mask"],
      updated: "2026-11-30"
    },
    {
      id: "ref-solvents",
      area: "ref",
      title: "유기 solvent와 용해도",
      short: "유기 Solvent",
      category: "재료",
      summary: "분자 사이 상호작용, 용해 조건, Hansen diagram, 증기압·안전 지표, 물성표.",
      tags: ["Solvent", "용해도", "Hansen", "증기압", "인화점"],
      updated: "2026-11-30"
    },
    {
      id: "ref-troubleshooting",
      area: "ref",
      title: "Lithography 문제 해결",
      short: "문제 해결",
      category: "문제 해결",
      summary: "도포·노광·현상·접착·식각·도금·lift-off·제거의 증상별 원인과 대책.",
      tags: ["Trouble-shooting", "Edge bead", "Dark erosion", "접착", "기포"],
      updated: "2026-11-30"
    },
    {
      id: "ref-si-ingot",
      area: "ref",
      title: "Silicon ingot 생산",
      short: "Si ingot",
      category: "웨이퍼",
      summary: "Quartz 환원, Siemens 정제, Czochralski와 float-zone 단결정 성장.",
      tags: ["Si", "Czochralski", "Float-zone", "Siemens", "trichlorosilane"],
      updated: "2026-11-30"
    },
    {
      id: "ref-si-wafer",
      area: "ref",
      title: "Silicon wafer 생산과 사양",
      short: "Si wafer",
      category: "웨이퍼",
      summary: "Slicing부터 polishing까지와 flat, 비저항, 두께, TTV·bow·warp 규격.",
      tags: ["Wafer", "Wire saw", "Flat", "TTV", "비저항"],
      updated: "2026-11-30"
    },
    {
      id: "ref-wafer-films",
      area: "ref",
      title: "Wafer의 산화·박막·SOI",
      short: "산화·박막",
      category: "웨이퍼",
      summary: "열산화, PECVD·LPCVD, 금속화, epitaxy, SOI, dicing.",
      tags: ["SiO₂", "Si₃N₄", "Epitaxy", "SOI"],
      updated: "2026-11-30"
    },
    {
      id: "ref-si-crystal",
      area: "ref",
      title: "Silicon 결정학",
      short: "Si 결정학",
      category: "웨이퍼",
      summary: "Diamond lattice, 방향과 면의 표기, 주 결정면과 이방성 식각.",
      tags: ["Diamond lattice", "{100}", "{111}", "이방성"],
      updated: "2026-11-30"
    },
    {
      id: "ref-quartz",
      area: "ref",
      title: "Quartz wafer: 성장, 결정학, 사양",
      short: "Quartz",
      category: "웨이퍼",
      summary: "Hydrothermal 합성, 나선 구조, 결정면, α-β 전이, wafer 사양.",
      tags: ["Quartz", "SiO₂", "X-cut", "압전"],
      updated: "2026-11-30"
    },
    {
      id: "ref-fused-silica",
      area: "ref",
      title: "Fused silica wafer",
      short: "Fused silica",
      category: "웨이퍼",
      summary: "Amorphous SiO₂, 합성 방법, JGS1~3 등급.",
      tags: ["Fused silica", "JGS", "UV 투과"],
      updated: "2026-11-30"
    },
    {
      id: "ref-glass",
      area: "ref",
      title: "Borosilicate glass wafer",
      short: "Borosilicate",
      category: "웨이퍼",
      summary: "조성, float process, 사양과 세 재료의 물성 비교.",
      tags: ["Borosilicate", "Float process", "유리"],
      updated: "2026-11-30"
    }
);
