# chaek.org 번역 용어집

학술 번역에 쓰는 영한 및 한영 용어집이다.

## 한영 표 형식

각 용어집 파일(.tsv)은 탭 구분 형식을 따른다.

```
#en	ko
term	번역어
```

- `#` 이후는 주석 (줄 시작, 줄 중간 모두 가능)
- `;`로 후보 구분 (공백 없이, 앞쪽이 권장)

## 한영 표 목록

- glossary/metadata/author-names.tsv — 저자명 표기
- glossary/metadata/publishing-terms.tsv — 출판 용어
- glossary/biosciences/bioinformatics.tsv — 생명정보학
- glossary/biosciences/molecular-biology.tsv — 분자생물학
- glossary/biosciences/neuroscience.tsv — 신경과학
- glossary/chemistry/general-chemistry.tsv — 일반 화학
- glossary/chemistry/organic-chemistry.tsv — 유기화학
- glossary/physics/general-physics.tsv — 일반 물리
- glossary/physics/quantum-mechanics.tsv — 양자역학
- glossary/mathematics/general-mathematics.tsv — 일반 수학
- glossary/mathematics/statistics.tsv — 통계학
- glossary/computer-science/machine-learning.tsv — 기계학습
- glossary/computer-science/general-terms.tsv — 컴퓨터과학 일반
- glossary/general/research-methodology.tsv — 연구 방법론
- glossary/general/academic-expressions.tsv — 학술 표현

## 영한 교재 번역 규칙

영문 교재의 한국어판을 만들 때 아래 표에서 분야를 찾아 표기를 확인한다. 대분류와 중분류는 폴더, 소분류는 파일이다. 예를 들어 생명과학 → 생명정보학 → 시퀀싱과 정렬은 [sequencing.tsv](glossary/biosciences/bioinformatics/sequencing.tsv)에 있다.

```tsv
#en	ko	mode
long-read sequencing	롱리드 시퀀싱	translate
genome	genome	keep
```

- `translate`는 두 번째 열에 적은 표기를 쓴다. `keep`은 원문 철자와 대소문자를 유지한다.
- 세 열짜리 규칙은 영한 번역에만 쓴다. 같은 표제어가 두 열짜리 파일에도 있으면 영한 번역에서는 세 열짜리 규칙이 우선한다. 한영 번역에서는 기존 두 열짜리 파일을 쓴다.
- 여러 단어가 겹치면 긴 표현을 먼저 읽는다. `ultra-rare variant`는 ‘극희귀변이’로 쓰고 `rare variant`는 영어로 둔다.
- 실험에서 분리하는 과정은 ‘인산화 펩타이드 농축’, 통계적 검정은 ‘enrichment 검정’으로 구별한다. 암에서 관찰한 패턴을 일컫는 signature는 ‘시그니처’로 쓴다.
- reference allele과 alternate allele은 영어로 쓰고 처음 나올 때 각각 기준 서열에 있는 allele과 그와 다른 allele이라고 풀이한다. variant와 mutation은 구분해 원문을 쓴다. read depth와 coverage는 영어로 쓴다. read depth가 한 위치를 덮는 read 수인지, 여러 위치에서 구한 평균인지 본문에서 밝힌다.
- DNA에 염기서열이 추가되거나 빠지는 사건은 각각 insertion과 deletion으로 쓰고 두 종류를 통틀어 indel로 쓴다. 일반 문서의 편집 용어와 구별하도록 자동번역용 표에는 DNA insertion과 DNA deletion으로 등록한다.
- 유전적 관계의 단계와 한국의 촌수는 다르다. 예를 들어 사촌은 유전적으로 3단계 친족이다.
- 단순 무방향 그래프의 degree는 직접 연결된 서로 다른 이웃 수이고 strength는 그 노드에 연결된 가중치의 합이다. 둘 다 영어로 쓴다. 다른 분야에서 쓰는 일반어와 구별하려고 자동번역용 표에는 node degree와 node strength로 등록한다.
- effect allele은 영어로 쓰고 처음 나올 때 회귀계수를 추정할 때 개수를 세는 allele이라고 풀이한다.
- 새 용어를 제안할 때는 해당 소분류 파일에 탭으로 구분한 한 줄을 추가한다. 뜻이 여러 개인 단어는 문맥을 알 수 있는 구로 쓴다. 다른 표기가 필요하면 기존 행의 변경 이유를 PR에 적는다.
- 저장소 루트에서 `python3 check.py`로 중복과 형식을 검사한다. `python3 check.py chapter.md`로 원고에 등장하는 표제어를 찾는다. 검색 결과에는 코드와 링크도 포함되므로 본문 문맥을 대조한다.

### 교재에서 뜻을 구분하는 표제어

- prevalence의 분모가 누구인지 확인한다. 질환을 조사한 집단에는 유병률, 환자군과 대조군으로 구성한 연구 표본에는 표본 내 환자군 비율, 이진 분류 자료에는 실제 표지가 positive인 사례의 비율을 쓴다.
- exposure는 약물이나 환경에 노출된 경우와 사건이 생길 기회, 시그니처 기여도를 문맥으로 구분한다.
- fold change는 두 값의 비다. 20에서 40으로 늘면 배수 변화는 2이고 log2 fold change는 1이다.
- 염색체 부위인 centromere는 ‘동원체’, 그 위에 조립되는 단백질 복합체인 kinetochore는 ‘동원체판’으로 쓴다. 기존 한국어 문장의 ‘동원체’는 가리키는 구조를 확인한 뒤 옮긴다.
- hybridization capture, hybrid capture, hybrid-capture는 같은 방법을 가리키므로 ‘혼합 캡처’로 쓴다. 탐침과 상보적인 서열이 결합하는 반응은 ‘혼성화’로 설명한다.
- genotype과 genotype call은 각각 ‘유전형’과 ‘유전형 판정’으로 쓴다. 서열에서 변이를 찾는 variant calling은 ‘변이 검출’로 쓴다. 한영 표의 ‘변이 탐지’도 ‘변이 검출’로 맞췄다.
- allele count는 특정 allele의 개수이고 allele number는 해당 위치에서 집계한 allele의 전체 개수다.
- GO enrichment와 pathway enrichment는 영어를 유지한다. 특정 범주나 경로의 유전자가 예상보다 많이 포함됐는지 묻는 검정과 유전변이의 연관 분석을 구분한다.
- perturbation은 영어를 유지한다. 실험이나 모형에서 무엇을 바꿨는지 설명하고, 관찰 연구에서의 교란(confounding)과 구분한다.
- precision은 반복 측정에서 측정값끼리 얼마나 가까운지 나타낼 때도 쓰고, 분류에서는 특정 범주로 예측한 사례 가운데 실제로 그 범주에 속하는 비율을 뜻한다. 표에는 분류를 명시한 classification precision을 싣는다.
- empirical Bayes shrinkage는 ‘경험적 베이즈 수축’으로 쓴다. 분산 추정값을 공통 기준 쪽으로 조정할 때 기준보다 작은 값은 커질 수도 있다.
- standard error는 통계에서 ‘표준오차’다. 프로그램에서 오류 메시지를 내보내는 standard error stream은 구 전체를 먼저 찾는다.
- CADD는 컴퓨터 기반 신약 설계와 유전변이의 기능 예측 점수에 모두 쓰인다. E-value도 역학과 서열 검색에서 뜻이 다르다. 두 표현은 원어만으로 번역을 정하지 않는다.

### 같은 원어를 문맥에 따라 다르게 옮길 때

다음 다섯 단어는 앞뒤 문장을 읽고 뜻을 결정한다. 영한 표에는 뜻을 구별할 수 있는 구만 등록했다. 원어만 나오면 한 가지 번역을 강제하지 않는다.

| 원문 | 첫 번째 용법 | 두 번째 용법 |
|---|---|---|
| therapeutic window | 약물 농도 범위는 [치료창](glossary/biosciences/clinical-genetics/epidemiology.tsv#L42) | 치료를 시작할 수 있는 때는 [치료 개입 가능 시기](glossary/biosciences/clinical-genetics/epidemiology.tsv#L43) |
| systematic error | 추정값이 한쪽으로 치우치면 [계통 오차](glossary/mathematics/statistics/models.tsv#L28) | 같은 조건에서 판독을 반복해 틀리면 [체계적 오류](glossary/biosciences/bioinformatics/sequencing.tsv#L104) |
| autozygosity | 같은 선대에서 유래한 구간을 부모 양쪽에서 물려받은 상태는 [자가접합성](glossary/biosciences/bioinformatics/population-genetics.tsv#L104) | 그 구간이 유전체에서 차지하는 비율은 [자가접합도](glossary/biosciences/bioinformatics/population-genetics.tsv#L105) |
| sample sheet | 시퀀싱에 쓰는 인덱스 목록은 [표본 명세서](glossary/biosciences/bioinformatics/sequencing.tsv#L105) | 시료별 실험 정보를 기록한 표는 [시료 정보표](glossary/biosciences/bioinformatics/omics.tsv#L62) |
| epigenetics | 현상은 [후성유전](glossary/biosciences/molecular-biology/expression.tsv#L154) | 학문은 [후성유전학](glossary/biosciences/molecular-biology/expression.tsv#L153) |

공간오믹스에서 포획 영역을 뜻하는 spot은 ‘[스폿](glossary/biosciences/bioinformatics/single-cell.tsv#L59)’, 표적 핵산에 결합하는 probe는 ‘[탐침](glossary/biosciences/molecular-biology/experiments.tsv#L75)’, 신경전달물질인 glutamate는 ‘[글루타메이트](glossary/biosciences/neuroscience/cells.tsv#L69)’로 쓴다. 이 세 표기도 해당 문맥에 한정한다.

Pearson correlation은 수치 r을 가리킬 때 ‘피어슨 상관계수’로 쓴다. clustering은 ‘군집화’, cluster analysis는 ‘군집 분석’으로 구별한다.

### 영한 표 1,684개 표제어

| 대분류 | 중분류 | 소분류 | 표제어 수 |
|---|---|---|---:|
| 생명과학 | 대사체학 | [질량분석](glossary/biosciences/metabolomics/mass-spectrometry.tsv) | 19 |
| 생명과학 | 대사체학 | [화합물 확인](glossary/biosciences/metabolomics/identification.tsv) | 8 |
| 생명과학 | 분자생물학 | [면역학](glossary/biosciences/molecular-biology/immunology.tsv) | 25 |
| 생명과학 | 분자생물학 | [생물물리학](glossary/biosciences/molecular-biology/biophysics.tsv) | 16 |
| 생명과학 | 분자생물학 | [실험 기법](glossary/biosciences/molecular-biology/experiments.tsv) | 75 |
| 생명과학 | 분자생물학 | [유전자 발현과 조절](glossary/biosciences/molecular-biology/expression.tsv) | 163 |
| 생명과학 | 생명정보학 | [단일세포와 공간 분석](glossary/biosciences/bioinformatics/single-cell.tsv) | 58 |
| 생명과학 | 생명정보학 | [시퀀싱과 정렬](glossary/biosciences/bioinformatics/sequencing.tsv) | 107 |
| 생명과학 | 생명정보학 | [오믹스 비교 분석](glossary/biosciences/bioinformatics/omics.tsv) | 64 |
| 생명과학 | 생명정보학 | [유전 연관 분석](glossary/biosciences/bioinformatics/association.tsv) | 29 |
| 생명과학 | 생명정보학 | [유전변이](glossary/biosciences/bioinformatics/variants.tsv) | 109 |
| 생명과학 | 생명정보학 | [유전자 네트워크와 경로](glossary/biosciences/bioinformatics/networks.tsv) | 36 |
| 생명과학 | 생명정보학 | [종양 유전체](glossary/biosciences/bioinformatics/cancer.tsv) | 26 |
| 생명과학 | 생명정보학 | [집단유전학](glossary/biosciences/bioinformatics/population-genetics.tsv) | 105 |
| 생명과학 | 신경과학 | [신경발달](glossary/biosciences/neuroscience/neurodevelopment.tsv) | 29 |
| 생명과학 | 신경과학 | [신경세포와 교세포](glossary/biosciences/neuroscience/cells.tsv) | 72 |
| 생명과학 | 신경과학 | [신경해부학](glossary/biosciences/neuroscience/anatomy.tsv) | 52 |
| 생명과학 | 임상유전학 | [역학과 임상 연구](glossary/biosciences/clinical-genetics/epidemiology.tsv) | 42 |
| 생명과학 | 임상유전학 | [진단과 가계](glossary/biosciences/clinical-genetics/diagnosis.tsv) | 48 |
| 수학 | 대수학 | [벡터와 행렬, 그래프](glossary/mathematics/algebra/linear-algebra.tsv) | 13 |
| 수학 | 통계학 | [가설 검정](glossary/mathematics/statistics/hypothesis-testing.tsv) | 34 |
| 수학 | 통계학 | [분포와 확률](glossary/mathematics/statistics/distributions.tsv) | 16 |
| 수학 | 통계학 | [통계 모형과 추정](glossary/mathematics/statistics/models.tsv) | 122 |
| 일반 | 연구 방법론 | [논문과 출판](glossary/general/research-methodology/publishing.tsv) | 22 |
| 일반 | 연구 방법론 | [연구 설계와 분석](glossary/general/research-methodology/studies.tsv) | 29 |
| 컴퓨터과학 | 기계학습 | [모형과 평가](glossary/computer-science/machine-learning/models.tsv) | 155 |
| 컴퓨터과학 | 기계학습 | [언어와 말소리](glossary/computer-science/machine-learning/language.tsv) | 25 |
| 컴퓨터과학 | 기계학습 | [표현과 차원 축소](glossary/computer-science/machine-learning/representations.tsv) | 25 |
| 컴퓨터과학 | 컴퓨터 시스템 | [네트워크](glossary/computer-science/systems/networking.tsv) | 5 |
| 컴퓨터과학 | 컴퓨터 시스템 | [운영체제](glossary/computer-science/systems/operating-systems.tsv) | 17 |
| 컴퓨터과학 | 컴퓨터 시스템 | [클라우드 컴퓨팅](glossary/computer-science/systems/cloud.tsv) | 37 |
| 컴퓨터과학 | 프로그래밍 | [자료와 파일](glossary/computer-science/programming/data.tsv) | 43 |
| 컴퓨터과학 | 프로그래밍 | [프로그래밍 언어](glossary/computer-science/programming/languages.tsv) | 34 |
| 화학 | 일반화학 | [분자 구조와 반응](glossary/chemistry/general-chemistry/structure.tsv) | 24 |
