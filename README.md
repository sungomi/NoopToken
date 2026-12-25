<p align="center">
  <img src="assets/icon.png" width="84" height="84" alt="NoopToken 아이콘" />
</p>

<h1 align="center">NoopToken</h1>

<p align="center">
  <strong>Antigravity · Claude · Cursor · ChatGPT (Codex)</strong><br />
  AI 코딩 도구 4개의 남은 한도를 바탕화면에서 한눈에 확인하는 데스크톱 위젯
</p>

<p align="center">
  <a href="https://github.com/sungomi/NoopToken/releases/latest">
    <img src="https://img.shields.io/github/v/release/sungomi/NoopToken?color=5b67f5&label=Latest&style=flat-square" alt="최신 버전" />
  </a>
  <img src="https://img.shields.io/badge/Platform-macOS%20%7C%20Windows-0f172a?style=flat-square" alt="macOS와 Windows 지원" />
  <img src="https://img.shields.io/badge/License-MIT-10b981?style=flat-square" alt="MIT 라이선스" />
</p>

<p align="center">
  <img src="assets/screenshot.png" width="820" alt="네 가지 AI 도구의 한도를 모아 보여주는 NoopToken 대시보드" />
</p>

<p align="center"><sub>이 문서의 화면 속 수치와 계정은 예시입니다.</sub></p>

AI 코딩 도구를 여러 개 쓰면 어디에 얼마나 남았는지 매번 따로 확인해야 합니다. NoopToken은 5시간·주간·월간 한도와 리셋까지 남은 시간을 한 화면에 모아 줍니다.

[다운로드](#다운로드) · [볼 수 있는 한도](#볼-수-있는-한도) · [기능](#기능) · [계정 연동 방법](#계정-연동-방법) · [처음 실행할 때](#처음-실행할-때) · [자주 묻는 질문](#자주-묻는-질문)

---

## 다운로드

파이썬 설치 없이 파일 하나만 받으면 됩니다.

| 운영체제 | 받기 | 실행 방법 |
| :--- | :--- | :--- |
| **Windows** | [**NoopToken-Windows.exe**](https://github.com/sungomi/NoopToken/releases/latest/download/NoopToken-Windows.exe) | 더블클릭하면 바로 실행됩니다. |
| **macOS** | [**NoopToken-macOS.dmg**](https://github.com/sungomi/NoopToken/releases/latest/download/NoopToken-macOS.dmg) | 열어서 `NoopToken.app`을 `응용 프로그램` 폴더로 옮긴 뒤 실행합니다. |

경고 창이 뜨면 [처음 실행할 때](#처음-실행할-때)를 보세요. 이전 버전은 [Releases](https://github.com/sungomi/NoopToken/releases)에 있습니다.

---

## 볼 수 있는 한도

| 도구 | 표시하는 한도 |
| :--- | :--- |
| **Antigravity** | Gemini 모델, Claude·GPT 모델 그룹별 5시간·주간 한도 |
| **Claude** | 5시간·주간 한도. 계정에 따라 Opus·Sonnet 주간 한도 추가 |
| **Cursor** | 이번 달 Fast Requests 사용률과 남은 횟수 |
| **ChatGPT / Codex** | 5시간·주간 한도 |

- 한도는 각 서비스가 돌려주는 값 그대로입니다. 비율로만 제공되는 한도는 실제 토큰 개수와 다를 수 있습니다.
- Antigravity가 Gemini 주간 한도를 주지 않는 계정에서는 `주간 한도 · Google에서 별도 수치 미제공`이라고 표시합니다.

---

## 기능

### 대시보드

연동한 도구가 카드로 나타납니다.

- **맨 위 요약 줄**: 지금 실행 중인 도구, 가장 많이 쓴 도구, 가장 먼저 돌아오는 리셋 시간을 보여줍니다.
- **원형 게이지**: 그 모델 그룹에서 가장 빠듯한 한도입니다.
- **막대**: 5시간·주간 한도의 비율과 리셋까지 남은 시간입니다.
- **색**: 50% 이상 남으면 초록, 20% 이상이면 노랑, 그 밑이면 빨강입니다.
- **초록 점**: 그 도구가 지금 이 컴퓨터에서 실행 중이라는 뜻입니다.
- **순서와 접기**: 카드와 모델 그룹의 제목 줄을 끌면 순서가 바뀌고, 누르면 접힙니다. 순서는 저장됩니다.
- **새로고침**: 화면은 15초마다 저절로 갱신됩니다. 오른쪽 위 버튼은 전체를, 카드의 `↻`는 그 도구만 바로 갱신합니다. 한 번 누르면 5초 뒤에 다시 누를 수 있습니다.

### 사용량과 잔여량 바꿔 보기

오른쪽 위 `사용량` 버튼을 누르면 `잔여량`으로 바뀌고, 모든 게이지가 "얼마나 남았는지" 기준으로 다시 그려집니다.

<p align="center">
  <img src="assets/screenshots/remaining-mode.png" width="740" alt="잔여량 기준으로 바꾼 대시보드" />
</p>

### 미니 위젯과 항상 위 고정

왼쪽 아래 `미니 위젯`을 누르면 420×560 크기의 작은 창으로 줄어듭니다. 코딩 화면 옆에 띄워 두기 좋습니다.

- **압정 버튼**: 다른 창 위에 항상 떠 있게 합니다. 전체 창과 미니 위젯 어디서든 누를 수 있고, 다시 켜도 유지됩니다.
- **확장**: 전체 창으로 돌아갑니다.

<p align="center">
  <img src="assets/screenshots/mini-widget.png" width="400" alt="미니 위젯" />
</p>

### 모델과 계정 자세히 보기

- 모델 그룹 이름이나 원형 게이지를 누르면 **그 한도를 함께 쓰는 모델 목록**이 나옵니다.
- 도구 이름을 누르면 **로그인 계정, 플랜, 실행 상태, 다음 리셋**이 나옵니다.

| 모델 목록 | 계정 정보 |
| :---: | :---: |
| <img src="assets/screenshots/models.png" width="420" alt="모델 그룹에 포함된 모델 목록" /> | <img src="assets/screenshots/account-info.png" width="420" alt="연동한 계정의 상세 정보" /> |

### 라이트와 다크

처음에는 라이트로 시작합니다. 왼쪽 아래 달 모양 버튼이나 `설정`에서 바꾸면 Windows에서는 창 제목 표시줄 색도 같이 바뀝니다.

<p align="center">
  <img src="assets/screenshots/dark-mode.png" width="740" alt="다크 모드 대시보드" />
</p>

### 알림과 업데이트

- **한도 알림**: 사용량이 80%, 90%에 도달하거나 한도가 리셋되면 데스크톱 알림을 보냅니다. `설정`에서 끌 수 있습니다.
- **업데이트**: 새 버전이 나오면 위쪽에 알림 줄이 뜹니다. `자동 업데이트`를 누르면 다운로드부터 교체, 재시작까지 끝납니다. 직접 확인하려면 `설정 → 업데이트 확인`을 누르세요.

<p align="center">
  <img src="assets/screenshots/settings.png" width="740" alt="테마, 표시 기준, 알림, 업데이트 설정" />
</p>

---

## 계정 연동 방법

`계정 연동` 탭에서 쓰는 도구만 연결하면 됩니다. Chrome이 설치되어 있으면 Chrome에서 로그인 창이 열립니다.

<p align="center">
  <img src="assets/screenshots/accounts.png" width="740" alt="계정 연동 탭" />
</p>

| 도구 | 방법 |
| :--- | :--- |
| **Antigravity** | `Google 계정으로 로그인`을 누르고 로그인하면 끝입니다. |
| **ChatGPT / Codex** | `ChatGPT / Codex 공식 로그인`을 누르고 로그인하면 끝입니다. |
| **Claude** | `Claude 공식 로그인`을 누르고 승인한 뒤, 화면에 나온 인증코드를 앱에 붙여넣고 `연동`을 누릅니다. |
| **Cursor** | Cursor 앱에 로그인되어 있으면 자동으로 연동됩니다. 안 되면 `Cursor 로그인`을 누르고 `WorkosCursorSessionToken` 값을 붙여넣습니다. |

**로그인 정보는 내 컴퓨터에만 저장됩니다.** 사용자 폴더의 `.nooptoken.json`에 설정과 함께 보관되므로 업데이트해도 다시 로그인할 필요가 없습니다. 이 파일에는 로그인 토큰이 암호화되지 않은 채 들어 있으니 다른 사람에게 보내지 마세요. `연동 해제`를 누르면 그 도구의 토큰이 지워집니다.

---

## 처음 실행할 때

개인이 배포하는 앱이라 처음 한 번 경고가 뜰 수 있습니다.

**Windows**

`Windows의 PC 보호` 창이 뜨면 **`추가 정보` → `실행`** 을 누릅니다.

**macOS**

1. `NoopToken.app`을 `응용 프로그램` 폴더로 옮깁니다.
2. 열리지 않으면 **`시스템 설정 → 개인정보 보호 및 보안`** 아래쪽에서 **`확인 없이 열기`** 를 누릅니다.
3. 그래도 안 되면 터미널에서 아래 명령을 한 번 실행합니다.

```bash
xattr -dr com.apple.quarantine "/Applications/NoopToken.app"
```

---

## 자주 묻는 질문

| 증상 | 해결 |
| :--- | :--- |
| 대시보드가 비어 있어요 | `계정 연동` 탭에서 쓰는 도구를 먼저 연결하세요. |
| 숫자가 바로 안 바뀌어요 | 서비스에 너무 자주 묻지 않도록 잠시 보관한 값을 씁니다(Claude 45초, Cursor·Codex 15초, Antigravity 10초). 바로 보려면 새로고침을 누르세요. |
| 숫자가 오래 그대로예요 | 서비스가 응답하지 않으면 마지막으로 받은 값을 보여줍니다. 계속되면 `계정 연동 → 재연동`을 누르세요. |
| Claude 인증에 실패해요 | 코드를 빠짐없이 복사했는지 확인하고, `Claude 공식 로그인`부터 다시 해 보세요. |

---

## 소스로 실행하기

Python 3.9 이상이 필요합니다.

```bash
git clone https://github.com/sungomi/NoopToken.git
cd NoopToken
pip install -r requirements.txt
python widget.py
```

창 없이 터미널에서 한도만 보려면 `python widget.py --cli`를 실행합니다.

---

## 다운로드한 파일 확인하기 (선택)

릴리스마다 파일 지문이 적힌 `SHA256SUMS`가 함께 올라갑니다.
받은 파일의 지문이 거기 적힌 값과 같으면 원본입니다.

- Mac: `shasum -a 256 받은파일이름`
- Windows (명령 프롬프트): `certutil -hashfile 받은파일이름 SHA256`

---

## 제작자

**sungomi** · [github.com/sungomi](https://github.com/sungomi)

각 서비스와 관계없는 개인 프로젝트입니다. 라이선스: [MIT License](LICENSE)
