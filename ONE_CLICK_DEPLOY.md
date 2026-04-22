# 🚀 원클릭 배포 가이드

Global Papers MCP를 **단 1개 명령어**로 Fly.io에 배포하는 방법입니다.

---

## ⚡ 초간단 배포 (1분)

### Mac/Linux 사용자

```bash
# 1. 압축 해제한 폴더로 이동
cd global-papers-mcp

# 2. 배포 스크립트 실행 (이것만 하면 끝!)
./deploy.sh
```

### Windows 사용자

```cmd
# 1. 압축 해제한 폴더로 이동
cd global-papers-mcp

# 2. 배포 스크립트 실행 (이것만 하면 끝!)
deploy.bat
```

**그게 전부입니다!** 🎉

스크립트가 자동으로:
1. ✅ Fly.io CLI 설치 확인 (Mac/Linux는 자동 설치)
2. ✅ Fly.io 로그인 (브라우저 자동 열림)
3. ✅ 앱 이름 입력 받기
4. ✅ 앱 생성
5. ✅ Tokyo 리전 설정
6. ✅ API 키 설정 (선택사항)
7. ✅ 배포 실행
8. ✅ MCP URL 출력

---

## 📋 사전 준비

### 필수
- ✅ Fly.io 계정 (무료: https://fly.io/app/sign-up)

### 선택사항
- Semantic Scholar API 키 (무료: https://www.semanticscholar.org/product/api)

---

## 🎯 배포 과정

### 1단계: 스크립트 실행

**Mac/Linux:**
```bash
./deploy.sh
```

**Windows:**
```cmd
deploy.bat
```

### 2단계: 대화형 프롬프트 응답

**로그인 (처음만):**
```
브라우저가 열립니다. Fly.io에 로그인해주세요...
```
→ 브라우저에서 로그인

**앱 이름 입력:**
```
앱 이름을 입력하세요 (기본값: global-papers-mcp): 
```
→ Enter (기본값 사용) 또는 원하는 이름 입력

**API 키 (선택):**
```
Semantic Scholar API 키가 있습니까? (y/n): 
```
→ `n` (나중에 설정 가능) 또는 `y` 입력 후 키 입력

### 3단계: 완료!

```
🎉 배포 완료!
================================================

📍 MCP URL:
   https://global-papers-mcp.fly.dev/mcp

🔗 Claude.ai에서 이 URL을 커넥터로 추가하세요!
```

---

## 🔧 수동 배포 (스크립트 없이)

스크립트를 사용하지 않으려면:

```bash
# 1. Fly.io CLI 설치 (Mac/Linux)
curl -L https://fly.io/install.sh | sh

# Windows는 https://fly.io/docs/hands-on/install-flyctl/ 참고

# 2. 로그인
flyctl auth login

# 3. 앱 생성
flyctl apps create global-papers-mcp --org personal

# 4. 리전 설정
flyctl regions set nrt -a global-papers-mcp

# 5. 배포
flyctl deploy -a global-papers-mcp

# 6. MCP URL 확인
flyctl info -a global-papers-mcp
```

---

## 🌐 Claude.ai에 연결

### 방법 1: 웹/모바일

1. https://claude.ai 접속
2. Settings → Connectors
3. Add Connector
4. Name: `Global Papers`
5. URL: `https://your-app-name.fly.dev/mcp`
6. Save

### 방법 2: Claude Desktop

`claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "global-papers": {
      "url": "https://your-app-name.fly.dev/mcp"
    }
  }
}
```

---

## ✅ 연결 테스트

Claude.ai에서:
```
"OpenAlex에서 machine learning 관련 논문 5개 검색해줘"
```

결과가 나오면 성공! 🎉

---

## 🔑 API 키 나중에 추가하기

배포 후 Semantic Scholar API 키 추가:

```bash
flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_key_here -a global-papers-mcp
```

---

## 📊 배포 후 관리

### 상태 확인
```bash
flyctl status -a global-papers-mcp
```

### 로그 확인
```bash
flyctl logs -a global-papers-mcp
```

### 재배포 (코드 수정 후)
```bash
flyctl deploy -a global-papers-mcp
```

### 앱 재시작
```bash
flyctl apps restart global-papers-mcp
```

### 앱 삭제
```bash
flyctl apps destroy global-papers-mcp
```

---

## ⚠️ 문제 해결

### "flyctl: command not found" (Mac/Linux)

```bash
# PATH 추가
export FLYCTL_INSTALL="/home/$USER/.fly"
export PATH="$FLYCTL_INSTALL/bin:$PATH"

# 또는 재설치
curl -L https://fly.io/install.sh | sh
```

### "flyctl: command not found" (Windows)

https://fly.io/docs/hands-on/install-flyctl/ 에서 설치

### "App name already taken"

다른 이름으로 시도:
```bash
./deploy.sh
# 앱 이름 입력 시: global-papers-mcp-yourname
```

### 배포는 되었는데 접속 안 됨

```bash
# 상태 확인
flyctl status -a global-papers-mcp

# 앱이 중지되어 있으면
flyctl apps restart global-papers-mcp
```

### "Out of memory"

`fly.toml` 수정:
```toml
[[vm]]
  memory = '2gb'  # 1gb → 2gb
```

재배포:
```bash
flyctl deploy -a global-papers-mcp
```

---

## 💰 비용

**무료 티어로 충분합니다!**

Fly.io 무료 티어:
- 3개 앱
- 256MB RAM per app
- 3GB storage

이 MCP는 무료 티어에서 완벽하게 작동합니다.

---

## 🎓 다음 단계

1. ✅ 배포 완료
2. 🔗 Claude.ai 연결 → [README.md](README.md)
3. 📚 사용법 학습 → [EXAMPLES.md](EXAMPLES.md)
4. 🎓 첫 논문 검색!

---

## 📚 추가 문서

- [DEPLOYMENT.md](DEPLOYMENT.md) - 상세 배포 가이드
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - 문제 해결
- [FAQ.md](FAQ.md) - 자주 묻는 질문
- [README.md](README.md) - 전체 문서

---

**배포 스크립트로 1분 만에 시작하세요! 🚀**
