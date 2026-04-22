# 🚀 Quick Start Guide

**5분 만에 Global Papers MCP를 시작하세요!**

---

## ⚡ 자동 배포 (5분 - 추천!)

### 1단계: 파일 준비

다운로드한 파일 압축 해제:

```bash
# Windows: 우클릭 → "압축 풀기"

# Mac/Linux
unzip global-papers-mcp.zip
cd global-papers-mcp
```

### 2단계: 자동 배포 스크립트 실행

**Mac/Linux:**
```bash
./deploy.sh
```

**Windows:**
```cmd
deploy.bat
```

스크립트가 자동으로:
- ✅ Fly.io CLI 확인 (Mac/Linux는 자동 설치)
- ✅ Fly.io 로그인 (브라우저 자동 열림)
- ✅ 앱 생성 및 Tokyo 리전 설정
- ✅ 배포 실행
- ✅ MCP URL 출력

### 3단계: MCP URL 복사

배포 완료 후:
```
🎉 배포 완료!

📍 MCP URL:
   https://your-app-name.fly.dev/mcp
```

**이 URL을 복사하세요!**

### 4단계: Claude.ai 연결

1. https://claude.ai 접속
2. Settings → Connectors → Add Connector
3. 이름: `Global Papers`
4. URL: **(복사한 URL 붙여넣기)**
5. 저장

### 5단계: 테스트

```
"OpenAlex에서 machine learning 관련 논문 5개 검색해줘"
```

**완료! 이제 전 세계 5억+ 논문을 검색하세요!** 🎉

---

## 🔧 로컬 실행 (배포 없이)

### 1단계: 저장소 클론
```bash
git clone https://github.com/YOUR_USERNAME/global-papers-mcp.git
cd global-papers-mcp
```

### 2단계: Fly.io 배포
```bash
# Fly.io CLI 설치 (한 번만)
curl -L https://fly.io/install.sh | sh

# 로그인
flyctl auth login

# 배포 (도쿄 리전 자동 설정됨)
flyctl launch
flyctl deploy
```

### 3단계: MCP URL 확인
```bash
flyctl info
```

출력 예시:
```
Hostname = global-papers-mcp.fly.dev
```

**MCP 엔드포인트:** `https://global-papers-mcp.fly.dev/mcp`

### 4단계: Claude.ai에 연결

1. Claude.ai → Settings → Connectors
2. Add Connector 클릭
3. URL 입력: `https://global-papers-mcp.fly.dev/mcp`
4. 완료!

---

## Option 2: 로컬 실행

### 1단계: 의존성 설치
```bash
cd global-papers-mcp
pip install -r requirements.txt
```

### 2단계: 서버 실행
```bash
python server.py
```

### 3단계: Claude Desktop 연결

`~/.config/claude/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "global-papers": {
      "command": "python",
      "args": ["/absolute/path/to/global-papers-mcp/server.py"]
    }
  }
}
```

---

## 첫 번째 쿼리 테스트

Claude.ai에서 다음과 같이 입력:

```
"OpenAlex에서 artificial intelligence 관련 논문 5개 검색해줘"
```

또는

```
"Semantic Scholar에서 transformer architecture 최신 논문을 찾아줘"
```

---

## 선택사항: Semantic Scholar API 키 설정

더 높은 rate limit을 위해:

1. https://www.semanticscholar.org/product/api 에서 API 키 발급
2. Fly.io에 설정:
```bash
flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_key_here
```

---

## 문제 해결

### 서버가 시작되지 않음
```bash
# 의존성 재설치
pip install -r requirements.txt --force-reinstall
```

### Fly.io 배포 실패
```bash
# 로그 확인
flyctl logs

# 상태 확인
flyctl status
```

### Claude.ai 연결 안 됨
- MCP URL이 정확한지 확인 (`/mcp` 엔드포인트 포함)
- 서버가 실행 중인지 확인: `flyctl status`

---

## 다음 단계

✅ [EXAMPLES.md](EXAMPLES.md) - 다양한 사용 예시 확인  
✅ [DEPLOYMENT.md](DEPLOYMENT.md) - 상세 배포 가이드  
✅ [README.md](README.md) - 전체 문서  

---

## 지원 API

| API | 도구 수 | 특징 |
|-----|---------|------|
| **OpenAlex** | 4개 | 전 분야 2억+ 논문 |
| **Semantic Scholar** | 4개 | AI/ML 특화, 인용 관계 |
| **CrossRef** | 3개 | DOI 기반 메타데이터 |
| **arXiv** | 2개 | 최신 프리프린트 |

**총 13개 도구로 포괄적인 학술 검색!**
