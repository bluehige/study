# Sources and adaptation notes

이 저장소는 아래 자료의 원칙을 요약·재구성해 게임 UI·UX 작업 절차로 사용합니다. 원문을 복제하지 않으며, 각 프로젝트의 장르·플랫폼·사용자 테스트에 맞춰 적용해야 합니다.

## Agent Skill 패키징

- OpenAI, **Build skills**  
  https://learn.chatgpt.com/docs/build-skills  
  `SKILL.md`, 선택적 `scripts/`, `references/`, `assets/`, `agents/openai.yaml` 구조와 저장소 범위 `.agents/skills` 규칙에 사용.

- OpenAI, **Package your plugin**  
  https://developers.openai.com/plugins/build/plugins  
  `.codex-plugin/plugin.json`과 `skills/` 배포 구조에 사용.

## 사용성과 게임 UX

- Nielsen Norman Group, **10 Usability Heuristics for User Interface Design**  
  https://www.nngroup.com/articles/ten-usability-heuristics/

- Nielsen Norman Group, **Usability Heuristics Applied to Video Games**  
  https://www.nngroup.com/articles/usability-heuristics-applied-video-games/

- Celia Hodent, **UX practices at Epic Games**  
  https://celiahodent.com/ux-practices-epic-games/

- Desurvire, Caplan, Toth, **Using heuristics to evaluate the playability of games**  
  https://dl.acm.org/doi/10.1145/985921.986102

- Desurvire & Wiberg, **Game Usability Heuristics (PLAY)**  
  https://dl.digra.org/index.php/dl/article/view/712

- Korhonen & Koivisto, **Playability heuristics for mobile games**  
  https://dl.acm.org/doi/10.1145/1152215.1152218

## 접근성·입력·수치 기준

- Microsoft, **Xbox Accessibility Guidelines**  
  https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/

- W3C, **Web Content Accessibility Guidelines 2.2**  
  https://www.w3.org/TR/WCAG22/

- Apple, **Design tips**  
  https://developer.apple.com/design/tips/

- Fitts, **The information capacity of the human motor system in controlling the amplitude of movement**  
  https://doi.org/10.1037/h0055392

- Hick, **On the rate of gain of information**  
  https://doi.org/10.1080/17470215208416600

## 비규범적 레퍼런스 탐색

다음 사이트는 규칙의 근거가 아니라, 같은 장르·플랫폼·입력 방식·화면 목적을 비교하는 레퍼런스 탐색용입니다.

- Game UI Database — https://www.gameuidatabase.com/
- Interface In Game — https://interfaceingame.com/
- Gamedexy — https://gamedexy.com/

## 적용 원칙

- 표준 수치를 맥락 없이 기계적으로 적용하지 않습니다.
- 일반 앱의 마찰 제거 원칙이 게임의 의도된 도전까지 제거하지 않도록 구분합니다.
- 레퍼런스의 외형을 복제하지 않고 해결한 문제와 정보 구조만 분석합니다.
- 휴리스틱 검사는 실제 사용자 연구를 대체하지 않습니다.
