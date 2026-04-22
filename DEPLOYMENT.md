# 배포 및 설정 가이드

## GitHub에 푸시하기

### 1. GitHub 저장소 생성

1. GitHub (https://github.com) 로그인
2. 우측 상단 `+` 버튼 → `New repository` 클릭
3. 저장소 이름: `global-papers-mcp`
4. Description: `통합 해외 학술 논문 검색 MCP 서버 - OpenAlex, Semantic Scholar, CrossRef, arXiv`
5. Public 또는 Private 선택
6. **README, .gitignore, license는 추가하지 않음** (이미 생성됨)
7. `Create repository` 클릭

### 2. 로컬 저장소를 GitHub에 연결 및 푸시

```bash
cd /path/to/global-papers-mcp

# GitHub 저장소 연결 (YOUR_USERNAME을 실제 GitHub 계정명으로 변경)
git remote add origin https://github.com/YOUR_USERNAME/global-papers-mcp.git

# 푸시
git push -u origin main
```

**SSH를 사용하는 경우:**
```bash
git remote add origin git@github.com:YOUR_USERNAME/global-papers-mcp.git
git push -u origin main
```

---

## Fly.io 배포하기

### 1. Fly.io 계정 생성 및 CLI 설치

```bash
# Fly.io CLI 설치 (Linux/Mac)
curl -L https://fly.io/install.sh | sh

# Windows (PowerShell)
pwsh -Command "iwr https://fly.io/install.ps1 -useb | iex"
```

### 2. Fly.io 로그인

```bash
flyctl auth login
```

브라우저가 열리면 로그인 진행

### 3. 앱 생성 (도쿄 리전으로 latency 최소화)

```bash
cd /path/to/global-papers-mcp

# 앱 생성 (배포는 하지 않음)
flyctl launch --no-deploy

# 앱 이름 입력 (예: global-papers-mcp-yourname)
# 리전 선택 → Tokyo (nrt) 선택
```

**중요: fly.toml 파일이 이미 존재하므로, 덮어쓸지 물어보면 `No` 선택**

### 4. 리전을 Tokyo(nrt)로 명시적 설정

```bash
flyctl regions set nrt
```

### 5. 배포

```bash
flyctl deploy
```

배포가 완료되면 다음과 같은 URL이 생성됩니다:
```
https://global-papers-mcp-yourname.fly.dev
```

### 6. MCP 엔드포인트 확인

```bash
flyctl info
```

MCP 엔드포인트:
```
https://global-papers-mcp-yourname.fly.dev/mcp
```

---

## Semantic Scholar API 키 설정 (선택사항)

Semantic Scholar는 API 키 없이도 사용 가능하나, API 키를 설정하면 rate limit이 완화됩니다.

### 1. API 키 발급

1. https://www.semanticscholar.org/product/api 방문
2. "Get API Key" 클릭
3. 이메일 입력 후 무료 API 키 발급

### 2. Fly.io에 API 키 설정

```bash
flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_actual_api_key_here
```

설정 후 자동으로 재배포됩니다.

---

## Claude.ai에 MCP 연결하기

### 방법 1: Claude.ai 웹 인터페이스에서 연결

1. Claude.ai 로그인
2. 좌측 하단 프로필 → `Settings` 클릭
3. `Connectors` 또는 `Integrations` 메뉴 선택
4. `Add Connector` 클릭
5. 다음 정보 입력:
   - Name: `Global Papers`
   - URL: `https://global-papers-mcp-yourname.fly.dev/mcp`
6. `Connect` 클릭

### 방법 2: Claude Desktop 설정 파일 수정 (로컬 사용자)

**Mac/Linux:**
```bash
nano ~/.config/claude/claude_desktop_config.json
```

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

**설정 파일 내용:**
```json
{
  "mcpServers": {
    "global-papers": {
      "url": "https://global-papers-mcp-yourname.fly.dev/mcp"
    }
  }
}
```

저장 후 Claude Desktop 재시작

---

## 로컬에서 테스트하기 (배포 전 테스트)

### 1. Python 가상환경 생성 및 의존성 설치

```bash
cd /path/to/global-papers-mcp

# 가상환경 생성
python3 -m venv venv

# 가상환경 활성화
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. 로컬 서버 실행

```bash
python server.py
```

서버가 `http://0.0.0.0:8000`에서 실행됩니다.

### 3. 테스트 요청 보내기

```bash
# 다른 터미널에서 실행
curl -X POST http://localhost:8000/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "method": "tools/call",
    "params": {
      "name": "openalex_search_papers",
      "arguments": {
        "query": "machine learning",
        "limit": 5
      }
    }
  }'
```

### 4. Claude Desktop에서 로컬 MCP 연결

`claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "global-papers-local": {
      "command": "python",
      "args": ["/absolute/path/to/global-papers-mcp/server.py"]
    }
  }
}
```

---

## GitHub Actions CI/CD 설정 (자동 배포)

### 1. Fly.io API 토큰 발급

```bash
flyctl auth token
```

토큰이 출력되면 복사

### 2. GitHub 저장소에 Secret 등록

1. GitHub 저장소 페이지 → `Settings` 탭
2. 좌측 메뉴 → `Secrets and variables` → `Actions`
3. `New repository secret` 클릭
4. Name: `FLY_API_TOKEN`
5. Secret: (위에서 복사한 토큰 붙여넣기)
6. `Add secret` 클릭

### 3. 자동 배포 테스트

이제 `main` 브랜치에 푸시하면 자동으로 Fly.io에 배포됩니다:

```bash
git add .
git commit -m "Update feature"
git push origin main
```

GitHub Actions 탭에서 배포 진행 상황 확인 가능

---

## 문제 해결

### 1. Fly.io 배포 시 메모리 부족 오류

`fly.toml`에서 메모리 증가:
```toml
[[vm]]
  memory = '2gb'  # 1gb → 2gb로 변경
```

### 2. API 타임아웃 오류

`server.py`에서 타임아웃 시간 증가:
```python
async with httpx.AsyncClient(timeout=60.0) as client:  # 30.0 → 60.0
```

### 3. Rate Limit 오류

- Semantic Scholar API 키 설정
- 요청 간격 조정
- 동시 요청 수 제한

### 4. 로그 확인

```bash
# Fly.io 로그 실시간 모니터링
flyctl logs

# 최근 100줄 로그 확인
flyctl logs --lines 100
```

---

## 업데이트 및 유지보수

### 코드 수정 후 재배포

```bash
git add .
git commit -m "Update: 설명"
git push origin main

# 또는 수동 배포
flyctl deploy
```

### 서버 상태 확인

```bash
flyctl status
```

### 서버 재시작

```bash
flyctl apps restart global-papers-mcp-yourname
```

---

## 참고 자료

- [Fly.io 문서](https://fly.io/docs)
- [FastMCP 문서](https://github.com/jlowin/fastmcp)
- [OpenAlex API 문서](https://docs.openalex.org)
- [Semantic Scholar API 문서](https://api.semanticscholar.org/api-docs)
- [CrossRef API 문서](https://api.crossref.org)
- [arXiv API 문서](https://info.arxiv.org/help/api/index.html)
