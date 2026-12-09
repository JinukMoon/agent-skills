---
name: paper-figure-craft
description: >
  How to DESIGN a Nature Catalysis-grade paper figure - story, panel gridding (where a, b, c, d go),
  atomic-structure rendering and placement, graph drawing, workflow/schematic drawing, combining
  computed and experimental panels, text hierarchy and near-zero white space - learned from 41
  hand-picked reference figures (Núria López group, Seokhyun Choung, Nature Catal/Chem/Nanotech/ChemEng,
  CatBench). Load it together with paper-figure-pptx whenever a paper/SI/rebuttal figure is planned,
  laid out, restyled or critiqued - "논문 figure 그려줘", "figure 구성 어떻게 하지", "nat catal 스타일로",
  "López 스타일", "레이아웃 다시 짜줘", "패널 배치", "공백 줄여줘", "workflow 그림", "구조 그림 어떻게
  넣지", "figure 리뷰해줘", "make it look like a Nature Catalysis figure". paper-figure-pptx owns the
  build pipeline (matplotlib ink -> editable PPTX -> PNG/SVG); this skill owns what the figure should
  look like. Not for slide decks or posters.
---

# 논문 figure 설계법 (손으로 고른 참고 figure 41장에서 학습)

**만드는 방법**(matplotlib 잉크 → PPTX 텍스트 → PNG/SVG)은 `paper-figure-pptx` 스킬이 맡는다.
이 스킬은 **무엇을 어떻게 배치하고 그릴지**를 맡는다. 둘을 같이 로드한다.

전문: [`references/FIGURE_CRAFT.md`](references/FIGURE_CRAFT.md).
- 격자 7종 ASCII, 렌더 양식 5종, 그래프 종류별 요령, workflow 화풍 3종, 25단계 체크리스트가 있다.
- figure를 설계하거나 고치기 전에 해당 절을 읽는다.

근거 figure 번호표: [`references/REFERENCE_FIGURES.md`](references/REFERENCE_FIGURES.md)
- 규칙 끝의 `[NN]`마다 DOI와 Fig. 번호가 있다. 그림 파일은 저작권 때문에 레포에 넣지 않았으니, 근거를 직접 보려면 DOI로 원문을 연다.

## 필요한 것

- `paper-figure-pptx` 스킬 (같은 레포). 공백 측정 도구 `figure_density.py`가 그 스킬의 `scripts/`에 있다.
- `numpy`, `Pillow`가 있는 파이썬 — `paper-figure-pptx` first-run setup의 `{PY}`를 그대로 쓴다.

## 핵심 10가지 (전문의 요약)

1. **한 figure = 한 이야기.** 패널끼리 색, 번호, x 정렬, 확대선으로 서로를 가리킨다. 그리기 전에 메시지 한 문장, hero 패널, 읽는 순서, 연결 장치, 빈 곳 채울 것을 정한다.
2. **격자는 일곱 가지 중 고른다.**
   - G1: 개념 띠 + 데이터 줄
   - G2: hero 왼쪽 + 오른쪽 세로 스택
   - G3: 그림 행렬 + 데이터 열
   - G4: 같은 단위 반복
   - G5: 세로 이야기
   - G6: 동일 2x2
   - G7: jigsaw
   - 패널 글자 순서는 배치 논리를 따른다.
3. **공백이 거의 없다** (실측). 가로 빈 띠는 가장 넓은 곳 1.3%, 합 2.9%, 세로 빈 띠 합은 0.6%가 참고 그림 중앙값이다. `figure_density.py`로 잰다.
4. **같은 x를 공유하는 strip은 틈 없이 쌓는다.** x 눈금 숫자는 맨 아래에만, y 제목은 열에 하나만 둔다. 단위가 제각각이면 눈금 대신 scale bar를 쓴다.
5. **범례 대신 계열색 직접 라벨**을 쓴다. 값(장벽, 피크, 평균 ± 오차)은 그림 안에 계열색 숫자로 쓴다.
6. **계열색표 하나를 논문 전체에** 쓴다. 테두리, 마커, 선, 글자, 행 태그 모두 같은 색이고, 하위 범주는 같은 색의 명암으로 나눈다.
7. **구조 렌더는 역할별 양식을 고정**한다(R1 원근 클로즈업 / R2 평광 top view / R3 어두운 배경 ball-stick / R4 2-D 공 / R5 큰 계). 주인공 원자만 강조하고 나머지는 ghost 처리한다.
8. **구조와 데이터를 잇는다.** 원형 inset을 그래프 빈 구석에, 색 테두리 타일을 x 위치 아래에 둔다. 확대 cone, leader 선 + 점, 같은 site 코드를 쓴다.
9. **workflow는 S2를 기본으로** 한다. 연한 색 띠 + 실제 렌더 + 얇은 회청색 꺾은 화살표 + 객체 아래 두 줄 설명 + 진행 축 하나(긴 그라데이션 화살표)로 구성한다. ML 아이콘은 렌더보다 작게 둔다.
10. **그래프 기본**: 사방 닫힌 틀, 바깥 눈금 4~6개, 격자선 없음, 눈금 숫자와 축 제목 같은 크기, 큰 마커에 진한 테두리, 강조 구간은 옅은 단색 띠로 그린다.

## 패널 제목

- **개념·workflow·모식도 figure는 짧은 패널 제목을 달아도 된다** ("Explicit Solvation", "Training phase", 카드 위 가운데 제목).
- 데이터 패널(그래프·스펙트럼·맵)에는 여전히 제목을 달지 않는다. 그림 안 설명 문장은 어디서나 금지다(`paper-figure-pptx` 정책).
- 색: `paper-figure-pptx` 기본 팔레트는 계열 5개용이다. 논문에 이미 정한 계열색표가 있으면 그걸 끝까지 쓴다.

## 일하는 순서

1. FIGURE_CRAFT.md §1~2를 보고 격자를 고른다. ASCII 스케치를 사용자에게 **말로 먼저** 보인다.
   - 이미 있는 figure를 크게 뒤엎는 제안은 거절당하기 쉽다. 말로 먼저 합의한다.
   - 기존 figure를 바꾸기 전에는 백업한다.
2. §3~6으로 구조, 그래프, 모식도를 그린다. 그리는 과정은 `paper-figure-pptx` 파이프라인을 따른다.
3. 마지막에 `{PY} ~/.claude/skills/paper-figure-pptx/scripts/figure_density.py <figure>_final.png`를 돌린다(경로는 절대경로로 풀어 쓴다).
   - 참고 그림의 90% 지점을 넘으면 `OVER p90`이 뜬다. 그 거터를 줄이거나 채운다.
   - 의도한 행 간격이면 그대로 둔다.
4. §9 체크리스트를 훑고, 180 mm 실제 크기에서 글자를 확인한다.

## 참고 figure를 바꾸려면

자기 분야의 참고 figure로 바꾸고 싶으면 figure를 새로 골라 그림마다 관찰 노트를 쓰고, 그 노트로 FIGURE_CRAFT.md의 규칙과 `[NN]` 근거, REFERENCE_FIGURES.md를 고친다.
공백 기준값을 바꾸려면 새 참고 figure에 `figure_density.py`를 돌려 그 중앙값·90% 지점으로 스크립트의 `REF`·`P90`을 바꾼다.
