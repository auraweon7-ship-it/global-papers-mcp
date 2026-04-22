# 기여 가이드 (Contributing Guide)

Global Papers MCP 프로젝트에 기여해주셔서 감사합니다! 🎉

## 기여 방법

### 1. 이슈 제기

버그를 발견했거나 새로운 기능을 제안하고 싶다면:

1. [Issues](https://github.com/YOUR_USERNAME/global-papers-mcp/issues) 페이지에서 기존 이슈 확인
2. 없다면 새 이슈 생성
3. 명확한 제목과 설명 작성

**버그 리포트 템플릿:**
```
**버그 설명**
무엇이 잘못되었나요?

**재현 방법**
1. ...
2. ...
3. ...

**예상 동작**
어떻게 동작해야 하나요?

**환경**
- OS: [예: macOS 14.1]
- Python 버전: [예: 3.11.5]
- FastMCP 버전: [예: 0.3.0]
```

**기능 요청 템플릿:**
```
**제안하는 기능**
어떤 기능을 추가하고 싶으신가요?

**사용 사례**
이 기능이 어떻게 도움이 될까요?

**대안**
고려한 다른 방법이 있나요?
```

---

### 2. Pull Request 제출

#### 준비 단계

```bash
# 1. 저장소 Fork
# GitHub에서 'Fork' 버튼 클릭

# 2. Fork한 저장소 클론
git clone https://github.com/YOUR_USERNAME/global-papers-mcp.git
cd global-papers-mcp

# 3. 원본 저장소를 upstream으로 추가
git remote add upstream https://github.com/ORIGINAL_OWNER/global-papers-mcp.git

# 4. 최신 상태로 업데이트
git fetch upstream
git checkout main
git merge upstream/main
```

#### 개발 프로세스

```bash
# 1. 기능 브랜치 생성
git checkout -b feature/add-pubmed-api

# 2. 의존성 설치
pip install -r requirements.txt

# 3. 코드 작성
# server.py 등 파일 수정

# 4. 테스트
python test.py

# 5. 커밋
git add .
git commit -m "Add PubMed API integration"

# 6. 푸시
git push origin feature/add-pubmed-api
```

#### PR 생성

1. GitHub에서 본인의 Fork 저장소로 이동
2. "Compare & pull request" 버튼 클릭
3. 다음 정보 작성:
   - **제목**: 명확하고 간결하게 (예: "Add PubMed API support")
   - **설명**: 변경사항, 이유, 테스트 방법 포함
   - **이슈 참조**: `Fixes #123` (관련 이슈가 있다면)

---

## 코딩 스타일

### Python 스타일 가이드

- **PEP 8** 준수
- **함수 이름**: snake_case (예: `search_papers`)
- **클래스 이름**: PascalCase (예: `PaperSearcher`)
- **상수**: UPPER_CASE (예: `API_KEY`)
- **주석**: 영어 또는 한국어 (일관성 유지)

```python
# Good
async def openalex_search_papers(query: str, limit: int = 10) -> dict:
    """
    OpenAlex API로 논문을 검색합니다.
    
    Args:
        query: 검색 키워드
        limit: 반환할 결과 수
    
    Returns:
        검색 결과 딕셔너리
    """
    pass

# Bad
async def searchPapers(q, l=10):  # 타입 힌트 없음, 파라미터명 불명확
    pass
```

### 도구 작성 규칙

새로운 API 도구를 추가할 때:

1. **`@mcp.tool()` 데코레이터** 사용
2. **타입 힌트** 필수
3. **Docstring** 작성 (한글 권장)
4. **에러 처리** 포함
5. **타임아웃 설정** (30초 권장)

```python
@mcp.tool()
async def new_api_search(
    query: str,
    limit: int = 10,
    year: Optional[str] = None
) -> dict:
    """
    새 API로 논문을 검색합니다.
    
    Args:
        query: 검색 키워드
        limit: 반환할 결과 수 (기본값: 10)
        year: 연도 필터 (예: "2024" 또는 "2020-2024")
    
    Returns:
        검색 결과
    """
    url = "https://api.example.com/search"
    
    params = {
        "q": query,
        "limit": limit
    }
    
    if year:
        params["year"] = year
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}
```

---

## 테스트 작성

새 도구를 추가했다면 `test.py`에 테스트 케이스 추가:

```python
# test.py에 추가
print("\n🆕 Testing New API")
await test_tool(
    "new_api_search",
    {
        "query": "artificial intelligence",
        "limit": 5
    }
)
```

---

## 문서 업데이트

코드 변경 시 관련 문서도 함께 업데이트:

### 필수 업데이트
- **`README.md`** - 새 도구 추가 시 도구 목록 업데이트
- **`EXAMPLES.md`** - 사용 예시 추가
- **`server.py`** - Docstring 작성

### 선택 업데이트
- **`DEPLOYMENT.md`** - 배포 관련 변경사항
- **`PROJECT_STRUCTURE.md`** - 구조 변경 시

---

## 커밋 메시지 규칙

명확한 커밋 메시지 작성:

### 형식
```
<타입>: <제목>

<본문 (선택)>

<푸터 (선택)>
```

### 타입
- **feat**: 새 기능 추가
- **fix**: 버그 수정
- **docs**: 문서 변경
- **style**: 코드 포맷팅 (기능 변경 없음)
- **refactor**: 리팩토링
- **test**: 테스트 추가/수정
- **chore**: 빌드/설정 변경

### 예시

```bash
# Good
git commit -m "feat: Add PubMed API integration

- Implement pubmed_search_papers tool
- Add XML parsing for PubMed results
- Update test.py with PubMed test cases

Fixes #42"

# Bad
git commit -m "update code"  # 너무 모호함
git commit -m "asdfasdf"     # 의미 없음
```

---

## 브랜치 전략

| 브랜치 | 용도 |
|--------|------|
| `main` | 안정 버전 (프로덕션) |
| `develop` | 개발 브랜치 |
| `feature/*` | 새 기능 개발 |
| `fix/*` | 버그 수정 |
| `docs/*` | 문서 변경 |

---

## API 추가 가이드

### 1. 새 API 선정 기준
- 학술 논문 검색과 관련됨
- 공식 API 제공 (안정성)
- 무료 또는 합리적인 rate limit
- 고유한 가치 제공 (기존 API와 차별화)

### 2. 구현 체크리스트
- [ ] API 문서 확인
- [ ] API 키 필요 여부 확인
- [ ] Rate limit 확인
- [ ] 도구 함수 작성 (`@mcp.tool()`)
- [ ] 에러 처리 구현
- [ ] 테스트 케이스 작성
- [ ] 문서 업데이트 (README, EXAMPLES)
- [ ] `.env.example` 업데이트 (API 키 필요 시)

### 3. 예시: PubMed API 추가

```python
# server.py에 추가

@mcp.tool()
async def pubmed_search_papers(query: str, limit: int = 10) -> dict:
    """
    PubMed API로 의학 논문을 검색합니다.
    
    Args:
        query: 검색 키워드
        limit: 반환할 결과 수
    
    Returns:
        검색 결과
    """
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": limit,
        "retmode": "json"
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}
```

```python
# test.py에 추가

print("\n🏥 Testing PubMed API")
await test_tool(
    "pubmed_search_papers",
    {
        "query": "covid-19 vaccine",
        "limit": 5
    }
)
```

```markdown
# EXAMPLES.md에 추가

### PubMed로 의학 논문 검색
\`\`\`
"PubMed에서 COVID-19 백신 관련 최신 논문 10개 찾아줘"

"알츠하이머 치료 관련 PubMed 논문을 2023년 이후로 검색해줘"
\`\`\`
```

---

## 리뷰 프로세스

### PR 체크리스트

리뷰어는 다음을 확인:

- [ ] 코드 스타일 준수
- [ ] 타입 힌트 포함
- [ ] Docstring 작성
- [ ] 에러 처리 구현
- [ ] 테스트 통과
- [ ] 문서 업데이트
- [ ] 커밋 메시지 명확

### 승인 기준

- 1명 이상의 리뷰어 승인
- 모든 테스트 통과
- 코드 스타일 준수
- 문서 완전성

---

## 릴리즈 프로세스

### 버전 관리 (Semantic Versioning)

```
MAJOR.MINOR.PATCH

예: 1.2.3
- MAJOR: 호환되지 않는 API 변경
- MINOR: 하위 호환되는 기능 추가
- PATCH: 하위 호환되는 버그 수정
```

### 릴리즈 절차

1. `develop` 브랜치에서 기능 개발
2. 테스트 완료 후 `main`으로 병합
3. Git 태그 생성: `git tag v1.2.3`
4. GitHub Release 생성
5. Fly.io 자동 배포 (GitHub Actions)

---

## 행동 강령 (Code of Conduct)

### 우리의 약속

- 모든 기여자를 환영하고 존중합니다
- 건설적인 피드백을 제공합니다
- 다양성과 포용성을 중요시합니다

### 금지 행위

- 공격적이거나 모욕적인 언어 사용
- 개인 공격 또는 정치적 공격
- 허락 없는 개인 정보 게시
- 전문적이지 않은 행동

### 신고

부적절한 행동을 목격하면 research@global-papers-mcp.com으로 신고해주세요.

---

## 질문이 있으신가요?

- **일반 질문**: [GitHub Discussions](https://github.com/YOUR_USERNAME/global-papers-mcp/discussions)
- **버그/기능**: [GitHub Issues](https://github.com/YOUR_USERNAME/global-papers-mcp/issues)
- **이메일**: research@global-papers-mcp.com

---

## 감사의 말

기여해주신 모든 분들께 감사드립니다! 🙏

### 주요 기여자
- [YOUR_NAME] - 프로젝트 생성자

---

## 참고 자료

- [FastMCP 문서](https://github.com/jlowin/fastmcp)
- [MCP 프로토콜 명세](https://modelcontextprotocol.io)
- [Fly.io 문서](https://fly.io/docs)
- [PEP 8 - Python 스타일 가이드](https://peps.python.org/pep-0008/)
