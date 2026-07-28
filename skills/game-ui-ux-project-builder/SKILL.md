---
name: game-ui-ux-project-builder
description: Create or update a repository-scoped UI/UX skill for a specific video game by combining the Game UI/UX Rules core with the game's genre, platform, screen contracts, design system, engine architecture, and validation policy. Use when starting a new game project or formalizing project-specific UI/UX rules. Do not duplicate the entire universal core into the project skill.
---

# Game UI/UX Project Skill Builder

범용 `game-ui-ux-director`를 기반으로 개별 게임 저장소에 전용 스킬을 만든다. 목표는 공통 원칙의 복제가 아니라, **이 게임에서 공통 원칙을 어떻게 적용할지**를 고정하는 것이다.

## 기본 출력 위치

```text
$REPO_ROOT/.agents/skills/<project>-ui-ux/
```

최소 구조:

```text
SKILL.md
agents/openai.yaml
references/project-profile.md
references/screen-contracts.md
references/design-system.md
references/implementation-rules.md
references/validation-matrix.md
assets/templates/ui-review-report.md
```

## 1. 먼저 읽을 자료

- 저장소 작업 지침
- 최신 handoff 또는 현재 상태 문서
- 게임 개요와 핵심 루프
- 화면 목록과 씬 전환
- UI 구현 코드·테마·데이터 출처
- 지원 플랫폼, 입력, 해상도
- 관련 테스트와 캡처 도구
- 현재 사용자 피드백
- 브랜치·릴리스·검수 정책

확인되지 않은 정보는 임의로 확정하지 말고 `가정`, `PENDING`, `프로젝트 소유자 결정 필요` 중 하나로 표시한다.

## 2. 프로젝트 프로필

다음을 명시한다.

- 게임명, 엔진, 장르
- 핵심 플레이 루프
- 플레이어가 느껴야 하는 감정
- 의도된 난이도
- UI가 만들면 안 되는 마찰
- 활성 장르·플랫폼·화면 패턴 팩
- 지원 입력·해상도
- 현재 기준 문서·브랜치·SHA를 찾는 방법
- 범용 코어 버전

현재 SHA를 영구 규칙처럼 하드코딩하지 않는다. 특정 후보를 검수하는 경우에만 증거 식별자로 기록하고, 최신 handoff를 다시 읽도록 지시한다.

## 3. 화면 계약

각 실제 화면에 대해 다음을 작성한다.

- 화면 ID와 진입·이탈 조건
- 플레이어 질문
- 핵심 결정과 확정 행동
- P0~P3 정보
- 입력 방식별 조작
- 기본·hover·focus·selected·disabled·error·success 상태
- 빈 상태·로딩·실패·재시도
- 의도된 도전과 금지 마찰
- 실제 데이터 출처
- 검증 방법

게임 기획에 없는 화면이나 기능을 임의로 추가하지 않는다.

## 4. 디자인 시스템

기존 토큰과 자산을 먼저 조사한다. 다음을 프로젝트 역할명으로 기록한다.

- 색상 역할
- 타이포 역할과 최소값
- 여백·간격·패널 규칙
- 버튼·카드·슬롯·아이콘 상태
- 경고·선택·성공·실패 표현
- 애니메이션·오디오·햅틱 원칙
- 세계관 장식과 기능 요소 구분

현재 값은 `baseline`, 절대 불변 규칙은 `contract`로 구분한다.

## 5. 구현 규칙

- 엔진 버전과 UI 시스템
- scene/prefab/component 책임
- 테마와 토큰 적용 위치
- 데이터 단일 출처
- 입력·포커스·hit test 규칙
- 반응형·현지화 규칙
- UI 변경과 게임 규칙 변경의 경계
- 자산 출처와 최종 자산 처리
- 저장·호환성 영향

## 6. 검증 매트릭스

프로젝트가 실제 지원하는 범위만 사용한다.

| 수준 | 예시 |
|---|---|
| E0 | 문서·코드 계약 검사 |
| E1 | 상태별 캡처 |
| E2 | 엔진 실제 데이터 렌더 |
| E3 | 입력별 완주·포커스·오류 복구 |
| E4 | 무설명 초회 사용자 테스트 |

자동 테스트가 증명하는 범위를 정확히 적고, 실제 사용자 판단을 대신하지 않도록 한다.

## 7. 상속과 충돌

우선순위:

```text
저장소 작업 규칙 > 프로젝트 UI·UX 계약 > 활성 팩 > 범용 코어
```

단, 프로젝트 규칙이 진행 가능성·접근성·정보 정확성을 약화하면 충돌을 보고하고 대체안을 제시한다.

## 8. 저장소 변경

- 대상 저장소의 브랜치·PR·handoff 규칙을 따른다.
- 전용 스킬 추가만 요청받았으면 런타임 코드·데이터·씬·밸런스·자산을 변경하지 않는다.
- 관련 문서 구조 검사만 수행하고 전체 게임 회귀는 저장소 규칙 또는 명시 요청에 따른다.
- 변경 후 스킬 경로, 기준 코어 버전, 검증 결과, PR/commit을 보고한다.

## 9. 품질 확인

완료 전에 확인한다.

- `SKILL.md`에 `name`과 명확한 trigger description이 있는가
- 게임별 결정만 있고 범용 교과서가 중복되지 않았는가
- 실제 화면 ID와 게임 루프를 사용했는가
- 디자인 토큰과 구현 파일의 출처를 연결했는가
- 자동 검수와 사용자 승인을 분리했는가
- 지원하지 않는 플랫폼을 합격 처리하지 않았는가
- 최신 handoff를 다시 읽는 규칙이 있는가
- 변경 범위와 검증 범위를 과장하지 않았는가

## 참고

- `references/project-skill-template.md`
- `references/inheritance-contract.md`
- 범용 스킬의 `references/packs.md`
