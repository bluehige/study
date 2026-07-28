# Core, packs, and project profiles

## Layer 1 — Core

모든 게임에 공통으로 적용한다.

- 화면 계약
- 정보 계층
- 상호작용과 피드백
- 접근성·입력
- Hygiene Gate
- GUX-Q8
- E0~E4 증거

## Layer 2 — Packs

반복되는 차이를 모듈화한다.

### 장르 팩 예시

- tactical-strategy
- tower-defense
- action-rpg
- roguelike
- management-simulation
- visual-novel
- rhythm

### 플랫폼 팩 예시

- pc-mouse-keyboard
- pc-controller
- mobile-touch
- console-ten-foot
- vr-spatial

### 화면 패턴 팩 예시

- combat-hud
- placement-board
- inventory
- skill-tree
- dialogue
- result-screen
- tutorial

## Layer 3 — Project

게임 저장소 안에 둔다.

- 핵심 루프와 감정 목표
- 지원 플랫폼·입력·해상도
- 화면별 계약
- 디자인 토큰
- 엔진·코드 구조
- 테스트 명령
- 브랜치·릴리스·검수 정책
- 현재 기준 SHA와 handoff 읽기 규칙

## 상속 우선순위

```text
프로젝트 명시 규칙 > 활성 팩 > 범용 코어
```

프로젝트 규칙이 접근성·진행 가능성 같은 필수 게이트를 약화해서는 안 된다. 충돌하면 이유와 대체 검증을 기록한다.

## 복제 금지

게임별 스킬에 범용 코어 전체를 복사하지 않는다. 필요한 프로젝트 차이와 적용 규칙만 둔다. 코어 버전을 기록하고 변경 시 영향 검토를 수행한다.
