# 프로젝트 구조

```
global-papers-mcp/
├── .env.example              # 환경 변수 템플릿
├── .github/
│   └── workflows/
│       └── deploy.yml        # GitHub Actions CI/CD 워크플로우
├── .gitignore                # Git 제외 파일 목록
├── Dockerfile                # Docker 컨테이너 이미지 정의
├── LICENSE                   # MIT 라이선스
├── README.md                 # 프로젝트 메인 문서
├── QUICKSTART.md             # 5분 빠른 시작 가이드
├── DEPLOYMENT.md             # 상세 배포 가이드
├── EXAMPLES.md               # 사용 예시 모음
├── fly.toml                  # Fly.io 배포 설정
├── requirements.txt          # Python 의존성 목록
├── server.py                 # 메인 MCP 서버 코드 (13개 도구)
└── test.py                   # 테스트 스크립트
```

## 핵심 파일 설명

### `server.py` (메인 서버)
- FastMCP 기반 MCP 서버
- 4개 API 통합 (OpenAlex, Semantic Scholar, CrossRef, arXiv)
- 13개 도구 제공
- 비동기 HTTP 클라이언트 (httpx)
- 초록 복원 유틸리티 함수 포함

### `fly.toml` (배포 설정)
- 앱 이름: global-papers-mcp
- 리전: Tokyo (nrt) - latency 최소화
- 메모리: 1GB
- 자동 시작/중지 설정

### `Dockerfile` (컨테이너 이미지)
- Python 3.11 slim 베이스
- 최소 의존성 설치
- 포트 8000 노출

### `.github/workflows/deploy.yml` (CI/CD)
- main 브랜치 푸시 시 자동 배포
- Fly.io 자동 배포 설정

### `test.py` (테스트)
- 모든 API 통합 테스트
- 로컬/배포 서버 테스트 가능
- 실행: `python test.py [SERVER_URL]`

## 도구 목록 (13개)

### OpenAlex (4개)
1. `openalex_search_papers` - 논문 검색
2. `openalex_get_paper_detail` - 논문 상세
3. `openalex_get_author` - 저자 조회
4. `openalex_search_institutions` - 기관 검색

### Semantic Scholar (4개)
5. `semantic_search_papers` - 논문 검색
6. `semantic_get_paper_detail` - 논문 상세
7. `semantic_get_citations` - 인용 논문
8. `semantic_get_references` - 참고문헌

### CrossRef (3개)
9. `crossref_search_works` - 논문 검색
10. `crossref_get_work_by_doi` - DOI 조회
11. `crossref_search_journals` - 저널 검색

### arXiv (2개)
12. `arxiv_search_papers` - 프리프린트 검색
13. `arxiv_get_paper_detail` - 논문 상세

## 의존성

```
fastmcp>=0.3.0        # MCP 서버 프레임워크
httpx>=0.27.0         # 비동기 HTTP 클라이언트
python-dotenv>=1.0.0  # 환경 변수 관리
uvicorn>=0.30.0       # ASGI 서버
```

## 환경 변수

```bash
# 선택사항
SEMANTIC_SCHOLAR_API_KEY=your_api_key_here

# 서버 설정
HOST=0.0.0.0
PORT=8000
```

## 문서 구조

| 파일 | 목적 | 대상 |
|------|------|------|
| `README.md` | 프로젝트 개요 및 전체 가이드 | 모든 사용자 |
| `QUICKSTART.md` | 5분 빠른 시작 | 신규 사용자 |
| `DEPLOYMENT.md` | 상세 배포 및 설정 | 배포 담당자 |
| `EXAMPLES.md` | 다양한 사용 예시 | 실사용자 |
| `PROJECT_STRUCTURE.md` | 프로젝트 구조 설명 | 개발자 |

## 개발 워크플로우

### 로컬 개발
```bash
# 1. 의존성 설치
pip install -r requirements.txt

# 2. 서버 실행
python server.py

# 3. 테스트
python test.py http://localhost:8000/mcp
```

### GitHub 푸시
```bash
git add .
git commit -m "Description"
git push origin main
```

### Fly.io 배포
```bash
# 자동 (GitHub Actions)
git push origin main

# 수동
flyctl deploy
```

## 코드 구조

### server.py 구조
```python
# 1. 임포트 및 초기화
from fastmcp import FastMCP
import httpx

mcp = FastMCP("Global Papers")

# 2. OpenAlex 도구 (4개)
@mcp.tool()
async def openalex_search_papers(...): ...

# 3. Semantic Scholar 도구 (4개)
@mcp.tool()
async def semantic_search_papers(...): ...

# 4. CrossRef 도구 (3개)
@mcp.tool()
async def crossref_search_works(...): ...

# 5. arXiv 도구 (2개)
@mcp.tool()
async def arxiv_search_papers(...): ...

# 6. 유틸리티 함수
def _reconstruct_abstract(...): ...

# 7. 서버 실행
if __name__ == "__main__":
    mcp.run(transport="sse")
```

## 확장 가능성

### 새로운 API 추가 방법
1. `server.py`에 새로운 도구 함수 작성
2. `@mcp.tool()` 데코레이터 추가
3. API 엔드포인트 호출 로직 구현
4. 테스트 케이스 추가 (`test.py`)
5. 문서 업데이트 (`EXAMPLES.md`)

### 예시: PubMed API 추가
```python
@mcp.tool()
async def pubmed_search_papers(query: str, limit: int = 10) -> dict:
    """PubMed에서 의학 논문을 검색합니다."""
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": limit,
        "retmode": "json"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        return response.json()
```

## 참고 프로젝트

- [kci-mcp-korea](https://github.com/auraweon7-ship-it/kci-mcp) - 한국 학술지인용색인 MCP
- FastMCP 공식 예제
- OpenAlex 공식 Python 클라이언트

## 기술 스택

| 레이어 | 기술 |
|--------|------|
| MCP 프레임워크 | FastMCP |
| HTTP 클라이언트 | httpx (비동기) |
| 서버 | uvicorn (ASGI) |
| 배포 | Fly.io |
| CI/CD | GitHub Actions |
| 컨테이너 | Docker |

## 성능 최적화

- **Tokyo 리전 사용** - 한국/일본 사용자 latency 최소화
- **비동기 HTTP** - httpx로 동시 요청 처리
- **타임아웃 설정** - 30초 타임아웃으로 응답 보장
- **메모리 관리** - 1GB 메모리로 충분한 성능

## 보안 고려사항

- API 키는 환경 변수로 관리 (`.env` 파일 Git 제외)
- Fly.io secrets로 프로덕션 키 관리
- HTTPS 강제 (Fly.io 자동 설정)
- User-Agent 헤더로 API 요청 추적 가능

## 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능
