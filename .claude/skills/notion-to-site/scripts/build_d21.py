"""더인 교육 21일차 빌드 (2026-12-04 추가). 데이터 분석·관리도·JMP 실습.
- 첨부 파일(example.csv)은 올리지 않고 파일 이름만 적는다.
- 노션의 마크다운 링크 1개는 빌드 뒤 <a>로 바꾼다."""
import sys, re
sys.path.insert(0, '.')
import build_d101112 as B
import build_generic as G
import notion2site as N
S = B.S

H2 = S(["머신러닝 알고리즘", "테이블에서 요약 눌러서 어떤걸 할 수 있는지 배운다.",
        "조건문을 이용해서 수율에 따라서 양품인지 불량인지 구분하는 연습을 해보자", "가설검정 이론 공부하기", "회귀 분석 "])
H3 = S(["(1) 수율", "(2) 불량", "(3) 장비 유의차", "(4) 최적화", "(1) 수집", "(2) 정제", "(3) 분석 및 시각화", "(4) 활용",
        "새 데이터 테이블 열기", "가설 검정의 오류", "가설 검정", "R\\^2 에 대해서 알아보자."])
# 슬라이드·화면 제목에서 따온 소제목 (사용자 필기 아님)
INS = [("@IMG2", "h2", "데이터 분석 프로세스"), ("@IMG3", "h2", "데이터의 종류와 분석 도구"), ("@IMG5", "h2", "분석 사례"),
       ("@IMG10", "h2", "박스 플롯"), ("@IMG12", "h2", "관리도 (SPC)"), ("@IMG26", "h3", "분포 분석과 이상치 제외"),
       ("@IMG47", "h3", "X로 Y 적합"), ("@IMG49", "h3", "그래프 빌더"), ("@IMG64", "h2", "t-검정과 ANOVA"),
       ("@IMG72", "h2", "산점도 행렬과 상관 분석")]
cm = {"001c5afce043": ["뭔가 ADsP 공부할 때 봤던 것 같은데..!"]}
caps = [
 "강의 슬라이드 — 데이터 분석 사례: 수율 · 불량 · 장비 유의차 · 최적화",
 "강의 슬라이드 — 데이터 분석 프로세스: 수집 · 정제 · 분석 및 시각화 · 활용",
 "강의 슬라이드 — Data의 유형: 이산형 Data와 연속형 Data",
 "강의 슬라이드 — 분석 도구: 엑셀 · JMP · Python",
 "강의 슬라이드 — 분석 사례: CMP 장비의 5zone Carrier와 Wafer별 데이터 표",
 "판서 — Wafer 반지름 150",
 "강의 슬라이드 — 압력과 두께, Deep learning Diagram, 결과(Eng’r Best · DoE Best)",
 "판서 — Wafer Edge 부분의 표면 형상",
 "Wafer별 RR · Zone · Y1~Y150 데이터 표",
 "강의 슬라이드 — Box-plot: Q1 · Median · Q3 · IQR · Outliers",
 "판서 — 정규분포와 박스 플롯의 산포 비교 (B &gt; A)",
 "강의 슬라이드 — 관리도란?",
 "강의 슬라이드 — 관리한계(CL · UCL · LCL)와 변동 원인(우연 원인 · 이상 원인)",
 "강의 슬라이드 — 관리도 판정: 관리 이탈, 연, 한계 가까이의 점, 경향과 주기성, 안정상태",
 "강의 슬라이드 — 관리도의 종류: 계량형 관리도와 계수형 관리도",
 "강의 슬라이드 — 관리도 차트 종류 표 (계량치 · 계수치)",
 "강의 슬라이드 — Sensor-1 관리도 (3-Sigma)",
 "강의 슬라이드 — 머신러닝 알고리즘: 지도학습 · 비지도 학습과 주요 신경망",
 "JMP — 열 목록 (공정a · pressure)",
 "JMP — 열 정보 창: 데이터 유형 · 모델링 유형",
 "JMP — 모델링 유형 선택 (연속형 · 순서형 · 명목형)",
 "JMP — 그냥 붙여넣어 열 이름이 1번 행에 들어간 상태",
 "JMP — 열 이름까지 제대로 붙여넣은 상태",
 "JMP — 도움말 → 샘플 데이터 폴더",
 "샘플 데이터 폴더",
 "JMP — 분석 → 분포 메뉴",
 "JMP — 분포 창 (Y, 열 지정)",
 "JMP — Sensor-1의 분포: 히스토그램 · 박스 플롯 · 분위수 · 요약 통계량",
 "JMP — Sensor-1 분포에서 이상치 선택",
 "JMP — 선택한 행 우클릭 → 제외/제외 해제",
 "JMP — 21개 행이 제외된 데이터 테이블",
 "JMP — 분석 → 분포 메뉴 다시 실행",
 "JMP — 분포 창에 Sensor-1 지정",
 "JMP — 이상치를 제외한 뒤의 Sensor-1 분포",
 "JMP — 분위수 (중앙값 3009.795)",
 "JMP — 요약 통계량 (평균 3007.9861)",
 "JMP — 요약 통계량 → 요약 통계량 사용자 정의",
 "JMP — 요약 통계량 옵션 목록",
 "JMP — Sensor-1의 빨간 세모 메뉴",
 "JMP — 가로 방향으로 본 Sensor-1 분포",
 "JMP — 행이 제외된 상태의 데이터 테이블",
 "JMP — 행 메뉴",
 "JMP — 행 번호 영역 왼쪽 위의 메뉴 버튼",
 "JMP — 행 메뉴 → 행 상태 지우기",
 "JMP — 분포 창에 Sensor-1 · Sensor-2 지정",
 "JMP — Sensor-1 · Sensor-2 분포",
 "JMP — 도구 모음의 X로 Y 적합 버튼",
 "JMP — X로 Y 적합 창 (좌측 하단의 분석 형태)",
 "JMP — 그래프 → 그래프 빌더 메뉴",
 "JMP — 그래프 빌더에 Sensor-1 드래그",
 "JMP — 막대 그래프로 바꾼 상태 (평균 Sensor-1)",
 "JMP — Lot을 x축에 놓은 상태 (평균 Sensor-1 대 Lot)",
 "JMP — 도움말 → 샘플 데이터 폴더",
 "샘플 데이터에서 Wafer 검색",
 "JMP — 테이블 → 요약 메뉴",
 "JMP — 요약 창",
 "JMP — 그룹에 Operator, 통계량에서 평균 선택",
 "JMP — 미리보기: Operator별 평균(Y)",
 "JMP — 열 우클릭 → 계산식",
 "JMP — 계산식 편집기의 조건(If)",
 "JMP — If 조건식: Y &gt; 75이면 \"good\", 아니면 \"bad\"",
 "JMP — 열 정보: 데이터 초기화 → 랜덤 → 랜덤 정규 (평균 0, 표준편차 1)",
 "JMP — 랜덤 정규로 만든 열의 분포",
 "JMP — 행을 제외한 뒤 분석 → X로 Y 적합",
 "JMP — X로 Y 적합 창: Y에 Y, X에 Operator (일원 분석)",
 "JMP — Y 대 Operator의 일원 분석 (A · B)",
 "JMP — 빨간 세모 → t-검정",
 "JMP — t-검정 결과 (A · B)",
 "JMP — 빨간 세모 → 평균/ANOVA",
 "JMP — 일원 ANOVA 결과 (A · B · C)",
 "강의 슬라이드 — 유의차 분석: 세 변수간 평균 차이 검정",
 "강의 슬라이드 — 산점도 행렬 (그래프 &gt; 산점도 행렬)",
 "JMP — 그래프 → 산점도 행렬 메뉴",
 "JMP — 산점도 행렬 창",
 "JMP — 산점도 행렬 결과",
 "JMP — 분석 → 다변량 방법 → 다변량",
 "JMP — 다변량 상관 행렬",
 "판서 — 상관계수 r = 1, r = −1, r이 0에 가까운 경우",
 "위키독스 화면",
 "위키독스 — Type I error (1종 오류)",
 "위키독스 — Type II error (2종 오류)",
 "위키독스 — 유의수준과 판단 기준",
 "판서 — 정규분포: 평균 170cm, 표준편차 3cm",
 "위키독스 — p-value란 무엇인가?",
 "위키독스 — 유의수준, 통계량, p-value 주의 사항",
 "JMP — t-검정 결과의 Prob 값",
 "강의 슬라이드 — 세 변수간 평균 차이 검정 (P-value = 0.0674)",
 "JMP — Sensor-3 대 Sensor-4의 이변량 적합 (산점도)",
 "JMP — 맨 우측 값을 지운 산점도",
 "JMP — 빨간 세모 → 선형 적합",
 "JMP — 선형 적합 결과",
 "JMP — 분석 → 다변량 방법 → 다변량",
 "JMP — Sensor-3 · Sensor-4의 상관(0.5131)과 산점도 행렬",
 "JMP — 다항식 적합(차수 2) 결과",
 "JMP — 모형 적합 창",
 "JMP — 모형 적합: Y에 yield, 모형 효과에 Sensor",
 "JMP — 반응 yield의 모형 적합 결과",
 "판서 — Y 예측식 ax + b와 가설 H0: a = 0, H1: a ≠ 0",
 "JMP — 잔차 대 예측값 그림",
 "JMP — 실제값 대 예측값 그림",
]
cap = {i + 1: c for i, c in enumerate(caps)}
DESC = ('더인 교육 21일차: 반도체 산업의 데이터 분석(수율·불량·장비 유의차·최적화), 박스 플롯·관리도(SPC), 머신러닝 분류, '
        'JMP 실습(분포·이상치 제외·그래프 빌더·t-검정·ANOVA·상관·회귀 분석), 가설 검정 정리 노트')

LINK_MD = "[1. 통계적 가설 검정의 오류](https://wikidocs.net/282000)"
LINK_HTML = '<a href="https://wikidocs.net/282000" target="_blank" rel="noopener">1. 통계적 가설 검정의 오류</a>'

def finish(pid):
    path = N.PROJ + pid + "/index.html"
    page = open(path, encoding="utf-8").read()
    page, n1 = re.subn(r'<file source="[^"]*name=example\.csv" />', "[첨부 파일: example.csv — 파일은 노션 원본에 있음]", page)
    assert n1 == 1 and page.count(LINK_MD) == 1, (n1, page.count(LINK_MD))
    page = page.replace(LINK_MD, LINK_HTML)
    open(path, "w", encoding="utf-8").write(page)

if __name__ == '__main__':
    G.build_page('d21', 'thein-day21', '더인 교육 21일차', '21일차', '2026-12-03', '교육', cm, cap, H2, H3, INS,
                 '들어가며', ('<b>들어가며</b>',), DESC)
    finish('thein-day21')
