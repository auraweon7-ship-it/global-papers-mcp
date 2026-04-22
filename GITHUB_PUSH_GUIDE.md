# GitHub 푸시 완벽 가이드

## 전제 조건

- GitHub 계정 (https://github.com)
- Git 설치됨
- 터미널/커맨드 라인 접근

---

## 방법 1: HTTPS를 사용한 푸시 (권장 - 초보자용)

### 1단계: GitHub에서 저장소 생성

1. https://github.com 로그인
2. 우측 상단 `+` 버튼 → `New repository` 클릭
3. 다음 정보 입력:
   - **Repository name**: `global-papers-mcp`
   - **Description**: `통합 해외 학술 논문 검색 MCP 서버 - OpenAlex, Semantic Scholar, CrossRef, arXiv`
   - **Public** 선택 (또는 Private - 본인만 접근)
   - **❌ Initialize this repository with a README** 체크 해제 (이미 있음)
   - **❌ Add .gitignore** 선택 안 함 (이미 있음)
   - **❌ Choose a license** 선택 안 함 (이미 있음)
4. `Create repository` 버튼 클릭

### 2단계: 로컬 저장소를 GitHub에 연결

저장소 생성 후 표시되는 페이지에서 "...or push an existing repository from the command line" 섹션의 명령어를 복사하거나, 다음 명령어를 실행:

```bash
cd /path/to/global-papers-mcp

# GitHub 저장소 URL 연결 (YOUR_USERNAME을 본인 GitHub 계정명으로 변경)
git remote add origin https://github.com/YOUR_USERNAME/global-papers-mcp.git

# 브랜치 이름 확인 (main이어야 함)
git branch

# main 브랜치로 푸시
git push -u origin main
```

### 3단계: GitHub 로그인 (HTTPS 사용 시)

첫 푸시 시 GitHub 로그인 창이 나타납니다:
- **Username**: GitHub 계정명 입력
- **Password**: GitHub Personal Access Token 입력 (비밀번호 아님!)

**Personal Access Token 발급 방법:**
1. GitHub → 우측 상단 프로필 사진 클릭 → `Settings`
2. 좌측 하단 `Developer settings` 클릭
3. `Personal access tokens` → `Tokens (classic)` 클릭
4. `Generate new token` → `Generate new token (classic)` 클릭
5. 다음 설정:
   - **Note**: `global-papers-mcp-push`
   - **Expiration**: 90 days (또는 원하는 기간)
   - **Select scopes**: `repo` 전체 체크
6. `Generate token` 버튼 클릭
7. **생성된 토큰 복사** (한 번만 표시되므로 반드시 저장!)

### 4단계: 푸시 성공 확인

```bash
# 푸시 결과 확인
git remote -v
```

출력:
```
origin  https://github.com/YOUR_USERNAME/global-papers-mcp.git (fetch)
origin  https://github.com/YOUR_USERNAME/global-papers-mcp.git (push)
```

GitHub 저장소 페이지를 새로고침하면 파일들이 표시됩니다!

---

## 방법 2: SSH를 사용한 푸시 (고급 사용자용)

### 1단계: SSH 키 생성 (없는 경우)

```bash
# SSH 키 생성
ssh-keygen -t ed25519 -C "your_email@example.com"

# Enter 3번 (기본 위치, 비밀번호 없음)
# 생성된 키 확인
cat ~/.ssh/id_ed25519.pub
```

### 2단계: GitHub에 SSH 키 등록

1. 위 명령어로 출력된 SSH 공개키 복사 (`ssh-ed25519 AAA...` 전체)
2. GitHub → Settings → SSH and GPG keys
3. `New SSH key` 클릭
4. Title: `My Computer` (원하는 이름)
5. Key: 복사한 공개키 붙여넣기
6. `Add SSH key` 클릭

### 3단계: SSH로 저장소 연결 및 푸시

```bash
cd /path/to/global-papers-mcp

# SSH URL로 연결
git remote add origin git@github.com:YOUR_USERNAME/global-papers-mcp.git

# 푸시
git push -u origin main
```

---

## 이후 코드 수정 및 푸시

### 일반적인 워크플로우

```bash
# 1. 파일 수정
# (server.py 등 파일 편집)

# 2. 변경사항 확인
git status

# 3. 변경된 파일 스테이징
git add .

# 4. 커밋 (변경사항 설명)
git commit -m "Add PubMed API support"

# 5. GitHub에 푸시
git push origin main
```

### 유용한 Git 명령어

```bash
# 현재 상태 확인
git status

# 변경사항 확인
git diff

# 커밋 히스토리 확인
git log --oneline

# 특정 파일만 추가
git add server.py

# 모든 파일 추가
git add .

# 마지막 커밋 메시지 수정
git commit --amend -m "New commit message"

# 원격 저장소 최신 상태 가져오기
git pull origin main
```

---

## 문제 해결

### 1. "fatal: remote origin already exists"

이미 origin이 설정되어 있는 경우:
```bash
# 기존 origin 제거
git remote remove origin

# 새로 추가
git remote add origin https://github.com/YOUR_USERNAME/global-papers-mcp.git
```

### 2. "Updates were rejected because the remote contains work"

원격 저장소에 로컬에 없는 커밋이 있는 경우:
```bash
# 원격 변경사항 먼저 가져오기
git pull origin main --rebase

# 그 다음 푸시
git push origin main
```

### 3. "Permission denied (publickey)" (SSH 사용 시)

SSH 키가 제대로 등록되지 않은 경우:
```bash
# SSH 연결 테스트
ssh -T git@github.com

# 출력: "Hi YOUR_USERNAME! You've successfully authenticated"
```

안 되면 SSH 키 재등록 필요.

### 4. "Authentication failed" (HTTPS 사용 시)

Personal Access Token이 잘못된 경우:
- 토큰 재발급 (위 방법 참고)
- Git 자격 증명 초기화:
```bash
# Mac
git credential-osxkeychain erase

# Windows
git credential-manager uninstall

# Linux
git config --global --unset credential.helper
```

---

## GitHub Actions 자동 배포 설정

푸시 후 자동으로 Fly.io에 배포되도록 설정:

### 1단계: Fly.io API 토큰 발급

```bash
flyctl auth token
```

토큰 복사

### 2단계: GitHub Secrets 설정

1. GitHub 저장소 → `Settings` 탭
2. 좌측 `Secrets and variables` → `Actions`
3. `New repository secret` 클릭
4. Name: `FLY_API_TOKEN`
5. Secret: (복사한 토큰 붙여넣기)
6. `Add secret` 클릭

### 3단계: 자동 배포 테스트

```bash
# 코드 수정 후
git add .
git commit -m "Test auto-deploy"
git push origin main
```

GitHub → Actions 탭에서 배포 진행 상황 확인!

---

## 협업 시나리오

### Fork하여 기여하기

```bash
# 1. GitHub에서 Fork 버튼 클릭
# 2. Fork한 저장소 클론
git clone https://github.com/YOUR_USERNAME/global-papers-mcp.git

# 3. 원본 저장소를 upstream으로 추가
git remote add upstream https://github.com/ORIGINAL_OWNER/global-papers-mcp.git

# 4. 새 브랜치 생성
git checkout -b feature/add-pubmed

# 5. 코드 수정 후 커밋
git add .
git commit -m "Add PubMed API"

# 6. 본인 Fork에 푸시
git push origin feature/add-pubmed

# 7. GitHub에서 Pull Request 생성
```

### Pull Request 받기

원본 저장소 소유자는:
1. GitHub → Pull requests 탭
2. 새 PR 확인 → `Files changed` 탭에서 코드 리뷰
3. `Merge pull request` 클릭

---

## 브랜치 전략

### 개발 브랜치 사용

```bash
# 개발 브랜치 생성
git checkout -b develop

# 기능 브랜치 생성
git checkout -b feature/new-api

# 작업 후 커밋
git add .
git commit -m "Implement new API"

# develop에 병합
git checkout develop
git merge feature/new-api

# main에 병합 (stable 버전)
git checkout main
git merge develop

# GitHub에 푸시
git push origin main
git push origin develop
```

---

## .gitignore 주의사항

다음 파일들은 절대 푸시하지 마세요:

```
.env                    # 환경 변수 (API 키 포함)
__pycache__/            # Python 캐시
venv/                   # 가상환경
*.pyc                   # 컴파일된 Python
.DS_Store               # Mac 파일
```

현재 `.gitignore`에 모두 포함되어 있습니다.

---

## 체크리스트

푸시 전 확인:
- [ ] `.env` 파일이 `.gitignore`에 포함되어 있는지 확인
- [ ] API 키가 코드에 하드코딩되지 않았는지 확인
- [ ] 테스트 실행 (`python test.py`)
- [ ] README.md에 본인 GitHub 계정명 업데이트
- [ ] 커밋 메시지가 명확한지 확인

---

## 다음 단계

✅ GitHub 푸시 완료  
✅ [DEPLOYMENT.md](DEPLOYMENT.md) 참고하여 Fly.io 배포  
✅ Claude.ai에 MCP 연결  
✅ 첫 논문 검색 테스트!

---

## 유용한 리소스

- [Git 공식 문서](https://git-scm.com/doc)
- [GitHub 가이드](https://guides.github.com)
- [GitHub CLI](https://cli.github.com) - 터미널에서 GitHub 작업
- [GitHub Desktop](https://desktop.github.com) - GUI 앱 (초보자용)
