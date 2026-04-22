# 문제 해결 가이드 (Troubleshooting)

이 문서는 Global Papers MCP 사용 중 발생할 수 있는 문제와 해결 방법을 다룹니다.

---

## 📋 목차

1. [설치 및 배포 문제](#설치-및-배포-문제)
2. [API 오류](#api-오류)
3. [성능 문제](#성능-문제)
4. [Claude.ai 연결 문제](#claudeai-연결-문제)
5. [데이터 문제](#데이터-문제)
6. [기타 문제](#기타-문제)

---

## 설치 및 배포 문제

### ❌ Python 의존성 설치 실패

**증상:**
```
ERROR: Could not find a version that satisfies the requirement fastmcp>=0.3.0
```

**원인:** Python 버전이 너무 낮음

**해결:**
```bash
# Python 버전 확인 (3.11 이상 필요)
python --version

# Python 업그레이드 (Mac - Homebrew)
brew upgrade python

# Python 업그레이드 (Ubuntu)
sudo apt update
sudo apt install python3.11

# 가상환경 재생성
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### ❌ Fly.io 배포 실패 - "App already exists"

**증상:**
```
Error: app name already taken
```

**원인:** 앱 이름 중복

**해결:**
```bash
# fly.toml에서 앱 이름 변경
app = "global-papers-mcp-yourname"

# 또는 배포 시 새 이름 지정
flyctl launch --name global-papers-mcp-yourname
```

---

### ❌ Fly.io 배포 실패 - "Out of memory"

**증상:**
```
Error: Allocation failed - not enough memory
```

**원인:** 메모리 부족

**해결:**

`fly.toml` 수정:
```toml
[[vm]]
  memory = '2gb'  # 1gb → 2gb로 증가
  cpu_kind = 'shared'
  cpus = 1
```

재배포:
```bash
flyctl deploy
```

---

### ❌ GitHub 푸시 실패 - "Permission denied"

**증상:**
```
ERROR: Permission to YOUR_USERNAME/global-papers-mcp.git denied
```

**원인:** 인증 실패

**해결:**

**HTTPS 사용 시:**
```bash
# Personal Access Token 재발급
# GitHub → Settings → Developer settings → Personal access tokens

# Git 자격 증명 초기화
git config --global --unset credential.helper

# 다시 푸시 (토큰 입력 요청됨)
git push -u origin main
```

**SSH 사용 시:**
```bash
# SSH 키 생성
ssh-keygen -t ed25519 -C "your_email@example.com"

# 공개키 확인
cat ~/.ssh/id_ed25519.pub

# GitHub → Settings → SSH keys에 공개키 등록

# SSH 연결 테스트
ssh -T git@github.com
```

---

### ❌ Docker 빌드 실패

**증상:**
```
ERROR: failed to solve: process "/bin/sh -c pip install..." did not complete successfully
```

**원인:** 네트워크 또는 의존성 문제

**해결:**
```bash
# 로컬에서 Docker 빌드 테스트
docker build -t global-papers-mcp .

# 캐시 없이 재빌드
docker build --no-cache -t global-papers-mcp .

# 빌드 성공 시 Fly.io 재배포
flyctl deploy
```

---

## API 오류

### ❌ "API timeout" 오류

**증상:**
```json
{
  "error": "Request timeout after 30 seconds"
}
```

**원인:** API 응답 시간 초과

**해결:**

**1. 검색 조건 완화**
```
# limit 줄이기
limit: 10 → 5

# 필터 제거
filter_options: None
```

**2. 타임아웃 시간 증가**

`server.py` 수정:
```python
# 30.0 → 60.0으로 변경
async with httpx.AsyncClient(timeout=60.0) as client:
```

재배포:
```bash
flyctl deploy
```

---

### ❌ "Rate limit exceeded" 오류

**증상:**
```json
{
  "error": "Rate limit exceeded. Please try again later."
}
```

**원인:** API 호출 제한 초과

**해결:**

**Semantic Scholar:**
```bash
# API 키 발급
# https://www.semanticscholar.org/product/api

# Fly.io에 설정
flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_key_here
```

**arXiv:**
```
# 검색 간격 유지 (최소 3초)
# 동시 요청 줄이기
```

**일반적인 해결:**
- 검색 횟수 줄이기
- 시간 간격 두고 재시도
- 캐싱 활용 (같은 쿼리 반복 방지)

---

### ❌ "Not found" 오류

**증상:**
```json
{
  "error": "Paper not found"
}
```

**원인:** 논문 ID가 잘못되었거나 존재하지 않음

**해결:**

1. **ID 형식 확인**
   - OpenAlex: `W2741809807` (W로 시작)
   - Semantic Scholar: `649def34f8be52c8b66281af98ae884c09aef38b`
   - DOI: `10.1038/nature12345`
   - arXiv: `2301.07041`

2. **다른 API로 시도**
   ```
   OpenAlex에서 못 찾으면 → Semantic Scholar 시도
   Semantic Scholar에서 못 찾으면 → CrossRef 시도
   ```

3. **검색으로 먼저 찾기**
   ```
   논문 제목으로 검색 → ID 확인 → 상세 조회
   ```

---

### ❌ "Invalid parameter" 오류

**증상:**
```json
{
  "error": "Invalid filter_options format"
}
```

**원인:** 잘못된 파라미터 형식

**해결:**

**올바른 필터 형식:**

OpenAlex:
```
filter_options: "publication_year:2020-2024"
filter_options: "type:article"
filter_options: "open_access.is_oa:true"
```

CrossRef:
```
filter_options: "from-pub-date:2020,until-pub-date:2024"
filter_options: "type:journal-article"
```

Semantic Scholar:
```
year_range: "2020-2024"  # filter_options 아님!
```

---

## 성능 문제

### ❌ 응답이 너무 느림

**증상:** 응답 시간이 5초 이상

**원인:** 여러 가지 (네트워크, API 응답 지연, 큰 데이터)

**해결:**

**1. 리전 확인 (가장 중요)**
```bash
# 현재 리전 확인
flyctl regions list

# Tokyo(nrt) 리전으로 변경
flyctl regions set nrt

# 재배포
flyctl deploy
```

**2. 요청 크기 줄이기**
```
limit: 100 → 10
fields: "all" → "title,authors,year"
```

**3. 동시 요청 최적화**
- 한 번에 1개 API만 호출
- 필요한 정보만 요청

**4. 로그 확인**
```bash
flyctl logs
```

---

### ❌ 메모리 부족 오류

**증상:**
```
Error: Out of memory
```

**원인:** 큰 데이터 처리 또는 메모리 누수

**해결:**

**1. 메모리 증가**

`fly.toml`:
```toml
[[vm]]
  memory = '2gb'  # 또는 4gb
```

**2. 데이터 스트리밍**
```python
# 큰 결과를 한 번에 로드하지 않고 스트리밍
```

**3. 재시작**
```bash
flyctl apps restart
```

---

## Claude.ai 연결 문제

### ❌ MCP 서버가 Claude.ai에서 보이지 않음

**증상:** Connectors 목록에 없음

**원인:** 연결 실패 또는 URL 오류

**해결:**

**1. URL 확인**
```
올바른 형식: https://your-app.fly.dev/mcp
틀린 형식: https://your-app.fly.dev (엔드포인트 누락)
```

**2. 서버 상태 확인**
```bash
flyctl status

# 출력 확인:
# Status: running
```

**3. 수동 테스트**
```bash
curl https://your-app.fly.dev/mcp
```

정상 응답:
```json
{
  "protocol": "mcp",
  "tools": [...]
}
```

**4. Claude.ai 재로그인**

---

### ❌ 도구가 실행되지 않음

**증상:** Claude가 도구를 호출하지 않음

**원인:** 도구 이름 또는 파라미터 오류

**해결:**

**1. 정확한 도구 이름 사용**
```
✅ "OpenAlex에서 검색해줘"
❌ "openalex_search_papers 실행해줘"
```

**2. 자연어로 명확하게 요청**
```
✅ "machine learning 관련 논문을 OpenAlex에서 10개 검색해줘"
❌ "검색해줘"
```

**3. 로그 확인**
```bash
flyctl logs
```

---

### ❌ "Tool execution failed" 오류

**증상:**
```
Error: Tool execution failed
```

**원인:** 서버 오류 또는 API 문제

**해결:**

**1. 로그 확인**
```bash
flyctl logs --lines 100
```

**2. 수동 테스트**
```bash
python test.py https://your-app.fly.dev/mcp
```

**3. 서버 재시작**
```bash
flyctl apps restart
```

---

## 데이터 문제

### ❌ 검색 결과가 없음

**증상:**
```json
{
  "results": [],
  "total": 0
}
```

**원인:** 검색어 또는 필터 문제

**해결:**

**1. 검색어 변경**
```
❌ "딥러닝" → ✅ "deep learning"
❌ "ㅁㄴㅇㄹ" → ✅ "machine learning"
```

**2. 필터 제거**
```
filter_options 제거하고 다시 시도
```

**3. 다른 API 시도**
```
OpenAlex 안 되면 → Semantic Scholar 시도
```

**4. 쿼리 단순화**
```
❌ "deep learning in medical imaging with transformers"
✅ "deep learning medical imaging"
```

---

### ❌ 초록이 비어 있음

**증상:**
```json
{
  "abstract": null
}
```

**원인:** API에 초록 데이터 없음

**해결:**

**1. 다른 API 시도**
```
OpenAlex → Semantic Scholar → CrossRef 순서로 시도
```

**2. 전문 확인**
```
arXiv는 PDF 링크 제공
DOI로 원문 접근
```

**3. 출판 상태 확인**
```
프리프린트는 초록이 없을 수 있음
```

---

### ❌ 인용 횟수가 0

**증상:**
```json
{
  "citationCount": 0
}
```

**원인:** 최신 논문 또는 데이터 미반영

**해결:**

**1. 다른 API에서 확인**
```
Semantic Scholar → CrossRef → OpenAlex 순서로 확인
```

**2. 출판일 확인**
```
최근 논문(1-2개월)은 인용 데이터 없을 수 있음
```

**3. 인용 관계 직접 조회**
```
semantic_get_citations로 확인
```

---

## 기타 문제

### ❌ 로그가 보이지 않음

**증상:** `flyctl logs` 실행 시 빈 화면

**원인:** 로그 생성 안 됨 또는 설정 문제

**해결:**
```bash
# 최근 100줄 로그
flyctl logs --lines 100

# 실시간 로그
flyctl logs --follow

# 특정 앱의 로그
flyctl logs -a your-app-name
```

---

### ❌ 환경 변수가 적용되지 않음

**증상:** API 키 설정했는데 rate limit 오류

**원인:** 환경 변수 미적용

**해결:**
```bash
# 환경 변수 확인
flyctl config show

# API 키 재설정
flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_key

# 자동 재배포 확인
flyctl status
```

---

### ❌ Git 커밋 오류

**증상:**
```
error: pathspec 'file.py' did not match any files
```

**원인:** 파일이 스테이징되지 않음

**해결:**
```bash
# 변경사항 확인
git status

# 모든 파일 추가
git add .

# 특정 파일만 추가
git add server.py

# 커밋
git commit -m "Update"
```

---

## 📞 추가 지원

### 위 방법으로도 해결되지 않으면

**1. 로그 수집**
```bash
flyctl logs --lines 200 > logs.txt
```

**2. 환경 정보 수집**
```bash
python --version > env_info.txt
pip list >> env_info.txt
flyctl version >> env_info.txt
```

**3. GitHub Issues에 제보**
- 저장소: https://github.com/YOUR_USERNAME/global-papers-mcp/issues
- 첨부: logs.txt, env_info.txt
- 오류 메시지 전체 복사
- 재현 방법 설명

**4. Discussion 참여**
- https://github.com/YOUR_USERNAME/global-papers-mcp/discussions

---

## 🛠 유용한 디버깅 명령어

```bash
# Fly.io 상태 확인
flyctl status
flyctl info

# 로그 확인
flyctl logs --lines 100
flyctl logs --follow

# 서버 재시작
flyctl apps restart

# 환경 변수 확인
flyctl config show

# 로컬 테스트
python server.py
python test.py

# Git 상태 확인
git status
git log --oneline

# Python 환경 확인
python --version
pip list
which python
```

---

## 📚 참고 문서

- [QUICKSTART.md](QUICKSTART.md) - 빠른 시작
- [DEPLOYMENT.md](DEPLOYMENT.md) - 배포 가이드
- [FAQ.md](FAQ.md) - 자주 묻는 질문
- [API_USAGE.md](API_USAGE.md) - API 사용법
- [Fly.io 문서](https://fly.io/docs)
- [FastMCP 문서](https://github.com/jlowin/fastmcp)
