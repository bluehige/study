# Game UI/UX Rules Skill

게임 UI·UX를 **감으로 꾸미는 작업**이 아니라, 플레이어의 의사결정·정보 계층·입력 방식·접근성·시각적 정체성·실제 사용 증거를 기준으로 설계하고 검수하기 위한 공개 Agent Skill 모음입니다.

이 저장소는 두 개의 재사용 가능한 스킬을 제공합니다.

- `game-ui-ux-director`: 게임 UI·UX의 조사, 화면 계약, 설계, 감사, 구현 계획, 검증을 수행합니다.
- `game-ui-ux-project-builder`: 범용 규칙을 복제하지 않고 특정 게임 저장소에 전용 UI·UX 스킬을 생성합니다.

## 핵심 구조

```text
범용 코어
  + 장르/플랫폼/화면 패턴 팩
  + 개별 게임 프로젝트 계약
  = 게임별 UI·UX 스킬
```

범용 스킬은 정답 디자인을 강요하지 않습니다. 대신 다음을 강제합니다.

1. 화면을 그리기 전에 플레이어의 질문과 핵심 결정을 정의합니다.
2. 의도한 게임 난이도와 UI가 만든 우발적 불편을 구분합니다.
3. 사용성 필수 조건(Hygiene Gate), 품질 점수(GUX-Q8), 증거 수준(E0~E4)을 분리합니다.
4. 자동 테스트 통과를 실제 사용자 UX 승인으로 오인하지 않습니다.
5. 프로젝트별 디자인 시스템과 구현 규칙은 각 게임 저장소의 전용 스킬로 관리합니다.

## 디렉터리

```text
.codex-plugin/plugin.json
skills/
  game-ui-ux-director/
  game-ui-ux-project-builder/
scripts/validate_repository.py
tests/
examples/
CITATIONS.md
```

## 사용

### Codex 또는 ChatGPT에서 직접 설치

`$skill-installer` 또는 스킬 설치 기능에서 이 GitHub 저장소를 지정합니다. 설치 후 다음처럼 명시적으로 호출할 수 있습니다.

```text
$game-ui-ux-director 이 게임의 배치 화면을 화면 계약부터 감사해줘.
$game-ui-ux-project-builder 현재 저장소용 UI·UX 전용 스킬을 만들어줘.
```

Codex 저장소 전용으로 사용하려면 필요한 스킬 폴더를 대상 저장소의 `.agents/skills/` 아래에 둘 수 있습니다.

### 로컬 검증

Python 3.10 이상에서 외부 패키지 없이 실행됩니다.

```bash
python scripts/validate_repository.py
python skills/game-ui-ux-director/scripts/score_audit.py examples/tactical-placement-audit.json --pretty
python skills/game-ui-ux-director/scripts/validate_contract.py examples/tactical-placement-contract.json
```

## GUX-Q8

총점은 8개 차원의 가중 점수로 계산하지만, 치명적 사용성 결함을 평균 점수로 상쇄하지 않습니다.

| 차원 | 가중치 |
|---|---:|
| 플레이어 의도와 전략적 관련성 | 18 |
| 정보 계층과 가독성 | 14 |
| 어포던스와 조작 매핑 | 12 |
| 피드백과 상태 가시성 | 14 |
| 인지·물리 부담 | 12 |
| 오류 예방과 복구 | 8 |
| 접근성·입력·반응형 대응 | 12 |
| 시각적 정체성과 몰입 | 10 |

구조적 합격 기본값은 `치명적 결함 0`, `총점 80 이상`, `모든 차원 3점 이상`입니다. 실제 UX 승인은 동일 빌드의 실제 사용자 테스트인 E4 증거가 있어야 합니다.

## 라이선스와 출처

- 코드와 문서는 MIT License로 배포합니다.
- 외부 원칙은 복제하지 않고 프로젝트 운영 규칙으로 재구성했습니다.
- 연구·표준·공식 문서의 출처는 [CITATIONS.md](CITATIONS.md)에 정리했습니다.

## 이전 저장소 내용

이 공개 저장소가 과거 개인 HTML 학습용으로 사용됐던 기록은 `legacy/2018-html-study/`에 보존했습니다.
