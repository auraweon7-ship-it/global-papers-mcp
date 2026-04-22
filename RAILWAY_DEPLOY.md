# 🚂 Railway로 MCP 서버 배포하기

**GitHub 푸시 → Railway 자동 배포 → Claude.ai 연결 (5분)**

---

## ⚡ 전체 프로세스 (5분)

```
1. GitHub에 푸시 (2분)
   ↓
2. Railway에서 저장소 연결 (2분)
   ↓
3. 자동 배포 완료
   ↓
4. MCP URL 복사 → Claude.ai 연결 (1분)
```

---

## 📦 1단계: GitHub에 푸시

### 방법 A: 새 저장소 생성

```bash
# 1. 압축 해제
unzip global-papers-mcp.zip
cd global-papers-mcp

# 2. Git 초기화
git init
git branch -M main

# 3. 사용자 정보 설정
git config user.email "your_email@example.com"
git config user.name "YOUR_USERNAME"

# 4. 모든 파일 추가
git add .

# 5. 커밋
git commit -m "Initial commit: Global Papers MCP Server"

# 6. GitHub 저장소 연결 (YOUR_USERNAME을 본인 계정명으로 변경!)
git remote add origin https://github.com/YOUR_USERNAME/global-papers-mcp.git

# 7. 푸시
git push -u origin main
```

**인증:**
- Username: GitHub 계정명
- Password: Personal Access Token

**Token 발급:** https://github.com/settings/tokens
- repo 권한 체크
- 생성된 토큰 복사하여 비밀번호란에 입력

### 방법 B: 기존 저장소 사용

이미 `auraweon7-ship-it/global-papers-mcp` 저장소가 있다면:

```bash
cd global-papers-mcp
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/auraweon7-ship-it/global-papers-mcp.git
git push -u origin main --force
```

---

## 🚂 2단계: Railway 가입 및 설정

### 1. Railway 가입

1. https://railway.app 접속
2. **Sign in with GitHub** 클릭
3. GitHub 계정으로 로그인
4. Railway에 GitHub 접근 권한 부여

**✅ 무료 크레딧 $5 제공 (약 한 달 사용 가능)**

### 2. 새 프로젝트 생성

Dashboard에서:
1. **New Project** 버튼 클릭
2. **Deploy from GitHub repo** 선택
3. `global-papers-mcp` 저장소 찾기
   - 안 보이면 **Configure GitHub App** 클릭하여 저장소 권한 추가
4. 저장소 선택 → **Deploy Now** 클릭

### 3. 자동 배포 시작

Railway가 자동으로:
- ✅ Dockerfile 감지
- ✅ Docker 이미지 빌드
- ✅ 서버 배포
- ✅ URL 생성

**배포 상태:** Deploying... → Building... → Deployed ✅

(약 2-3분 소요)

---

## ⚙️ 3단계: Railway 설정

### 1. 환경 변수 설정 (선택사항)

**Semantic Scholar API 키가 있는 경우:**

1. 프로젝트 클릭
2. **Variables** 탭 클릭
3. **New Variable** 클릭
4. 추가:
   ```
   SEMANTIC_SCHOLAR_API_KEY=your_api_key_here
   ```
5. **Add** 클릭

**없어도 작동합니다!** (나중에 추가 가능)

### 2. 도메인 생성

1. **Settings** 탭 클릭
2. **Networking** 섹션에서 **Generate Domain** 클릭
3. 도메인 자동 생성됨:
   ```
   https://global-papers-mcp-production.up.railway.app
   ```

**이 URL을 복사하세요!**

---

## 🔗 4단계: Claude.ai 연결

### 1. MCP URL 확인

Railway 도메인 끝에 `/mcp` 추가:

```
https://global-papers-mcp-production.up.railway.app/mcp
```

### 2. Claude.ai 커넥터 추가

#### 웹/모바일 (Claude.ai)

1. https://claude.ai 로그인
2. **좌측 하단 프로필** → **Settings**
3. **Connectors** (또는 **Integrations**) 클릭
4. **Add Connector** 클릭
5. 입력:
   - **이름**: `Global Papers`
   - **원격 MCP 서버 URL**: `https://global-papers-mcp-production.up.railway.app/mcp`
6. **추가** 또는 **Connect** 클릭

#### Claude Desktop (데스크톱 앱)

설정 파일 위치:
- **Mac**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

파일 내용:
```json
{
  "mcpServers": {
    "global-papers": {
      "url": "https://global-papers-mcp-production.up.railway.app/mcp"
    }
  }
}
```

Claude Desktop 재시작!

---

## ✅ 5단계: 연결 확인 및 테스트

### 연결 확인

**Claude.ai:**
- Settings → Connectors
- "Global Papers" 상태 확인
- 🟢 Connected = 성공!

**Claude Desktop:**
- 새 대화 시작
- 다음 입력:
  ```
  "연결된 도구를 보여줘"
  ```

### 기능 테스트

**기본 검색:**
```
"OpenAlex에서 machine learning 관련 논문 5개 검색해줘"
```

**DOI 조회:**
```
"CrossRef에서 이 DOI의 논문을 조회해줘: 10.1038/s41586-021-03819-2"
```

**arXiv 검색:**
```
"arXiv에서 cs.AI 카테고리의 최신 논문 10개 보여줘"
```

**결과가 나오면 성공!** 🎉

---

## 🔄 자동 재배포 (GitHub 푸시 시)

### 코드 수정 후

```bash
# 파일 수정 후
git add .
git commit -m "Update: 기능 추가"
git push origin main
```

**Railway가 자동으로:**
1. GitHub webhook 감지
2. 새 코드 pull
3. 자동 재빌드
4. 자동 재배포

**아무 것도 할 필요 없음!** Railway가 모두 자동 처리합니다.

---

## 📊 Railway 대시보드

### 유용한 정보

**Deployments 탭:**
- 배포 이력
- 빌드 로그
- 에러 확인

**Metrics 탭:**
- CPU 사용량
- 메모리 사용량
- 네트워크 트래픽

**Logs 탭:**
- 실시간 서버 로그
- 에러 메시지 확인

**Settings 탭:**
- 환경 변수
- 도메인 설정
- 프로젝트 삭제

---

## 💰 비용 (무료 크레딧)

### 무료 $5 크레딧

- ✅ 월 $5 무료 크레딧 제공
- ✅ 이 MCP 서버는 월 $2-3 정도 사용
- ✅ 무료 크레딧으로 충분!

### 크레딧 소진 시

1. **옵션 1**: 신용카드 등록 (무료 크레딧 계속 제공)
2. **옵션 2**: Fly.io로 이전
3. **옵션 3**: 다른 Railway 계정 생성

**신용카드 등록해도 무료 $5는 계속 제공됩니다!**

---

## ⚠️ 문제 해결

### "Build Failed" 오류

**확인 사항:**
1. `Dockerfile`이 저장소에 있는지 확인
2. `requirements.txt`가 있는지 확인
3. Railway 로그에서 에러 메시지 확인

**해결:**
```bash
# 파일 확인
ls -la

# 누락된 파일이 있으면 다시 푸시
git add Dockerfile requirements.txt
git commit -m "Add missing files"
git push origin main
```

### "Service Unavailable" 오류

**원인:** 서버가 아직 시작 중

**해결:** 2-3분 대기 후 재시도

### 도메인이 생성되지 않음

**해결:**
1. Settings → Networking
2. **Generate Domain** 클릭
3. 도메인 수동 생성

### Claude.ai 연결 안 됨

**확인:**
1. URL 끝에 `/mcp` 포함되었는지 확인
   - ✅ `https://xxx.up.railway.app/mcp`
   - ❌ `https://xxx.up.railway.app`
2. Railway 서버가 실행 중인지 확인
3. 브라우저에서 직접 URL 접속하여 확인

---

## 🆚 Railway vs Fly.io 비교

| 항목 | Railway | Fly.io |
|------|---------|--------|
| **가입** | GitHub만 | 이메일 필요 |
| **무료 티어** | $5/월 크레딧 | 3개 앱 무료 |
| **배포 방법** | GitHub 자동 | CLI 명령어 |
| **재배포** | Git 푸시 시 자동 | 수동 또는 GitHub Actions |
| **UI** | ⭐⭐⭐⭐⭐ 직관적 | ⭐⭐⭐ CLI 중심 |
| **속도** | 빠름 | 매우 빠름 (Tokyo 리전) |
| **추천** | ⭐⭐⭐⭐⭐ 초보자 | ⭐⭐⭐⭐ 개발자 |

**결론: 둘 다 좋습니다! Railway가 조금 더 쉽습니다.**

---

## 🎯 완벽한 워크플로우

```
┌─────────────────────────────────────────────┐
│ 1. 로컬에서 코드 수정                        │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│ 2. GitHub에 푸시                             │
│    git push origin main                      │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│ 3. Railway 자동 배포 (2-3분)                 │
│    - 자동 빌드                               │
│    - 자동 배포                               │
│    - 이전 버전 자동 교체                     │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│ 4. Claude.ai에서 즉시 사용 가능              │
│    아무 것도 할 필요 없음!                   │
└─────────────────────────────────────────────┘
```

---

## 📚 추가 리소스

**Railway 공식 문서:**
- https://docs.railway.app

**GitHub 가이드:**
- [GITHUB_PUSH_GUIDE.md](GITHUB_PUSH_GUIDE.md)

**문제 해결:**
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**API 사용법:**
- [EXAMPLES.md](EXAMPLES.md)

---

## 🎉 완료!

**축하합니다!** 이제:

1. ✅ GitHub에 코드 푸시
2. ✅ Railway 자동 배포
3. ✅ Claude.ai MCP 연결
4. ✅ 전 세계 5억+ 논문 검색 가능!

**Git 푸시만 하면 자동으로 배포됩니다!** 🚀

---

## 💡 Pro Tips

### 1. Railway 계정 여러 개 만들기
- GitHub 계정별로 Railway 계정 생성
- 각 계정마다 무료 $5 크레딧

### 2. 커스텀 도메인 연결
- Settings → Custom Domain
- 본인 도메인 연결 가능

### 3. 로그 모니터링
- Railway CLI 설치:
  ```bash
  npm i -g @railway/cli
  railway login
  railway logs
  ```

---

**Railway로 쉽게 시작하세요!** 🚂
