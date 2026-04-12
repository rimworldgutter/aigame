# 🛸 RimWorld Survivors (림월드 서바이버)

이 프로젝트는 타이난 실베스터의 **RimWorld**를 모티브로 한 **뱀파이어 서바이버(Vampire Survivors)** 스타일의 HTML5 Canvas 로그라이크 액션 게임입니다. 순수 JavaScript와 Canvas API만을 사용하여 개발되었습니다.

오픈소스이므로 혹시 개발에 활용하고 싶으신분들이 계시다면 자유롭게 사용하셔도 됩니다


## 📁 프로젝트 구조 (Directory Structure)

본 프로젝트는 유지보수와 배포를 위해 다음과 같이 정규화된 자산 관리 구조를 따릅니다.

- **`/`**: 루트 디렉토리
  - `index.html`: 게임의 메인 로직, 렌더링 엔진, 데이터 정의가 포함된 핵심 파일입니다.
  - `Evolution_CheatSheet.html`: 조합 아이템 정보를 제공하는 가이드 페이지입니다.
  - `README.md`: 프로젝트 설명 문서.
- **`assets/`**: 게임 리소스 폴더
  - **`images/`**: 모든 캐릭터 스프라이트, 무기 아이콘, 배경화면 및 시각 효과 이미지.
  - **`audio/`**: 배경음악(BGM) 및 효과음(SFX) 파일 (.mp3).
- **`tools/`**: 개발 및 변환용 유틸리티 스크립트.

## ⚙️ 작동 원리 (Core Mechanics)

### 1. 렌더링 방식 (Canvas Engine)
- **HTML5 Canvas API**: `requestAnimationFrame`을 사용하여 60FPS의 부드러운 게임 루프를 유지합니다.
- **카메라 시스템**: 플레이어를 중심으로 월드가 이동하는 카메라 트래킹 로직이 `cam.x`, `cam.y` 변수를 통해 제어됩니다.
- **파티클 시스템**: 공격 적중, 캐릭터 사망, 부활 등의 연출을 위해 경량화된 파티클 엔진이 구현되어 있습니다.

### 2. 게임 상태 관리 (State Machine)
게임은 `gstate` 변수를 통해 다음과 같은 상태를 전환하며 작동합니다:
- `menu`: 타이틀 화면 및 시작.
- `playing`: 실제 게임 플레이 루프.
- `levelup`: 레벨업 선택지 팝업 트리거.
- `dead` / `ending`: 게임 완료 및 결과 출력.

### 3. 아이템 및 조합 시스템 (Evolution System)
- **WDEFS (Weapon Definitions)**: 모든 무기의 레벨별 데미지, 범위, 쿨타임 데이터가 상수로 정의되어 있습니다.
- **조합 메커니즘**: 특정 무기와 장신구가 모두 최대 레벨(Max Level)에 도달하면 레벨업 선택지에 '진화 무기'가 등장합니다.
- **파일 참조**: 모든 리소스는 `assets/images/` 및 `assets/audio/` 경로를 통해 `mkImg()` 함수 및 `new Audio()` 객체로 로드됩니다.

### 4. 진행도 저장 (Persistent Storage)
- **Web Storage API**: 플레이어의 골드, 해금된 캐릭터, 수집품(Collection) 정보는 브라우저의 `localStorage`를 통해 영구적으로 저장됩니다.

## 🚀 시작하기

1. 이 저장소를 클론(Clone)하거나 다운로드합니다.
2. 브라우저(Chrome, Edge, Firefox 등)에서 `index.html` 파일을 엽니다.
3. 별도의 서버 환경 없이 로컬 파일로 즉시 실행 가능합니다.

## 🛠️ 개발 도구
- **JavaScript (Vanilla JS)**
- **Canvas API**
- **HTML5 / CSS3**

---
© 2024 RimWorld Survivors Development. Inspired by RimWorld (Ludeon Studios).
