# Global Papers MCP - 완벽 가이드 요약

## 🎯 프로젝트 개요

**Global Papers MCP**는 OpenAlex, Semantic Scholar, CrossRef, arXiv 4개의 주요 학술 API를 통합한 MCP (Model Context Protocol) 서버입니다. Claude.ai에서 전 세계 학술 논문을 통합 검색하고 분석할 수 있습니다.

---

## 📊 핵심 통계

| 항목 | 내용 |
|------|------|
| **통합 API** | 4개 (OpenAlex, Semantic Scholar, CrossRef, arXiv) |
| **제공 도구** | 13개 |
| **커버 논문 수** | 5억+ |
| **배포 플랫폼** | Fly.io (Tokyo 리전) |
| **프레임워크** | FastMCP |
| **언어** | Python 3.11+ |

---

## 🛠 제공 도구 (13개)

### OpenAlex (4개) - 전 분야 2억 5천만+ 논문
1. `openalex_search_papers` - 논문 검색
2. `openalex_get_paper_detail` - 논문 상세 정보
3. `openalex_get_author` - 저자 정보 조회
4. `openalex_search_institutions` - 연구 기관 검색

### Semantic Scholar (4개) - AI/ML 특화 2억+ 논문
5. `semantic_search_papers` - 논문 검색
6. `semantic_get_paper_detail` - 논문 상세 정보
7. `semantic_get_citations` - 인용 논문 조회
8. `semantic_get_references` - 참고문헌 조회

### CrossRef (3개) - DOI 기반 1억 5천만+ 메타데이터
9. `crossref_search_works` - 논문 검색
10. `crossref_get_work_by_doi` - DOI로 논문 조회
11. `crossref_search_journals` - 학술지 검색

### arXiv (2개) - 최신 프리프린트 240만+
12. `arxiv_search_papers` - 프리프린트 검색
13. `arxiv_get_paper_detail` - 논문 상세 정보

---

## 🚀 빠른 시작 (3단계)

### 1. GitHub에 푸시
```bash
# YOUR_USERNAME을 본인 GitHub 계정명으로 변경
git remote add origin https://github.com/YOUR_USERNAME/global-papers-mcp.git
git push -u origin main
```

### 2. Fly.io 배포
```bash
flyctl auth login
flyctl launch
flyctl deploy
```

### 3. Claude.ai 연결
- Settings → Connectors → Add
- URL: `https://your-app.fly.dev/mcp`

**완료! 이제 Claude.ai에서 논문 검색 가능**

---

## 📚 문서 가이드

| 문서 | 용도 | 소요 시간 |
|------|------|-----------|
| **[QUICKSTART.md](QUICKSTART.md)** | 5분 빠른 시작 | 5분 |
| **[GITHUB_PUSH_GUIDE.md](GITHUB_PUSH_GUIDE.md)** | GitHub 푸시 완벽 가이드 | 10분 |
| **[DEPLOYMENT.md](DEPLOYMENT.md)** | Fly.io 배포 상세 가이드 | 15분 |
| **[EXAMPLES.md](EXAMPLES.md)** | 다양한 사용 예시 | - |
| **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** | 프로젝트 구조 설명 | - |
| **[README.md](README.md)** | 전체 프로젝트 개요 | 10분 |

---

## 💡 주요 특징

### ✅ API 키 불필요 (대부분)
- OpenAlex, CrossRef, arXiv는 API 키 없이 사용 가능
- Semantic Scholar는 API 키 선택사항 (rate limit 완화용)

### ✅ Tokyo 리전 배포 (Low Latency)
- Fly.io Tokyo(nrt) 리전 사용
- 한국/일본 사용자 최적화
- 기존 kci-mcp-korea의 latency 문제 해결

### ✅ 비동기 처리
- httpx 비동기 HTTP 클라이언트
- 동시 다중 API 요청 가능

### ✅ 자동 배포 (CI/CD)
- GitHub Actions로 main 브랜치 푸시 시 자동 배포
- Fly.io 자동 스케일링

---

## 🎓 사용 예시

### Claude.ai에서 사용
```
"OpenAlex에서 transformer architecture 관련 최신 논문 10개 검색해줘"

"Semantic Scholar에서 이 논문을 인용한 논문들을 찾아줘"

"DOI 10.1038/nature12345 논문을 CrossRef에서 조회해줘"

"arXiv에서 cs.AI 카테고리의 최신 프리프린트 5개 보여줘"
```

### 복합 검색
```
"BERT 모델에 관한 논문을 OpenAlex와 Semantic Scholar에서 각각 검색해서 비교해줘"

"이 논문의 인용 관계를 Semantic Scholar로 추적하고, 
참고문헌을 CrossRef로 검증해줘"
```

---

## 📂 파일 구조

```
global-papers-mcp/
├── server.py              # 메인 MCP 서버 (13개 도구)
├── requirements.txt       # Python 의존성
├── fly.toml              # Fly.io 배포 설정
├── Dockerfile            # Docker 이미지
├── test.py               # 테스트 스크립트
├── .env.example          # 환경 변수 템플릿
├── .github/workflows/    # CI/CD 설정
├── README.md             # 메인 문서
├── QUICKSTART.md         # 빠른 시작
├── DEPLOYMENT.md         # 배포 가이드
├── EXAMPLES.md           # 사용 예시
├── GITHUB_PUSH_GUIDE.md  # GitHub 푸시 가이드
└── PROJECT_STRUCTURE.md  # 프로젝트 구조
```

---

## 🔧 기술 스택

```
MCP 프레임워크: FastMCP
HTTP 클라이언트: httpx (비동기)
ASGI 서버: uvicorn
배포 플랫폼: Fly.io
CI/CD: GitHub Actions
컨테이너: Docker
언어: Python 3.11+
```

---

## 🌐 API 정보

| API | 논문 수 | 특징 | API 키 |
|-----|---------|------|--------|
| **OpenAlex** | 2억 5천만+ | 전 분야 커버, 오픈소스 | 불필요 |
| **Semantic Scholar** | 2억+ | AI/ML 특화, 인용 관계 | 선택 |
| **CrossRef** | 1억 5천만+ | DOI 기반, 공식 메타데이터 | 불필요 |
| **arXiv** | 240만+ | 최신 프리프린트, 전문 제공 | 불필요 |

---

## 🎯 활용 시나리오

### 1. 연구 논문 작성
- OpenAlex로 전체 분야 스캔
- Semantic Scholar로 핵심 논문 인용 추적
- CrossRef로 참고문헌 검증
- arXiv로 최신 동향 파악

### 2. 문헌 고찰 (Literature Review)
- 4개 API 통합 검색으로 포괄성 확보
- 연도별 트렌드 분석
- 주요 저자 및 기관 파악

### 3. 최신 연구 모니터링
- arXiv 일일 프리프린트 확인
- Semantic Scholar로 영향력 추적
- OpenAlex로 오픈액세스 논문 수집

---

## ⚡ 성능 최적화

- **Tokyo 리전**: 한국 사용자 latency ~150ms (vs IAD ~1,390ms)
- **비동기 처리**: 동시 다중 API 요청
- **타임아웃 설정**: 30초로 안정성 확보
- **메모리 관리**: 1GB로 충분한 성능

---

## 🔒 보안

- API 키는 환경 변수로 관리 (`.env` 파일 Git 제외)
- Fly.io secrets로 프로덕션 키 관리
- HTTPS 강제 적용
- User-Agent 헤더로 요청 추적

---

## 📈 확장 가능성

### 추가 가능한 API
- **PubMed** - 생명과학/의학 분야
- **Europe PMC** - 유럽 생명과학
- **CORE** - 오픈액세스 특화
- **Dimensions AI** - 특허/임상시험 포함

### 코드 추가 방법
```python
@mcp.tool()
async def new_api_search(query: str) -> dict:
    """새 API 검색 도구"""
    # 구현
    pass
```

---

## 🐛 문제 해결

### GitHub 푸시 실패
→ [GITHUB_PUSH_GUIDE.md](GITHUB_PUSH_GUIDE.md) 참고

### Fly.io 배포 실패
→ [DEPLOYMENT.md](DEPLOYMENT.md) 문제 해결 섹션 참고

### API 타임아웃
→ `server.py`에서 타임아웃 증가 (`timeout=60.0`)

### Rate Limit 오류
→ Semantic Scholar API 키 발급 및 설정

---

## 🤝 기여 방법

1. Fork 저장소
2. 기능 브랜치 생성 (`git checkout -b feature/amazing-feature`)
3. 커밋 (`git commit -m 'Add amazing feature'`)
4. 푸시 (`git push origin feature/amazing-feature`)
5. Pull Request 생성

---

## 📞 지원

- **GitHub Issues**: 버그 리포트 및 기능 요청
- **Discussion**: 질문 및 아이디어 공유
- **Email**: research@global-papers-mcp.com

---

## 📜 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능

---

## 🙏 감사의 말

- **OpenAlex** - 오픈소스 학술 데이터
- **Semantic Scholar** - Allen Institute for AI
- **CrossRef** - DOI 등록 기관
- **arXiv** - 코넬 대학교
- **FastMCP** - MCP 프레임워크
- **Fly.io** - 배포 플랫폼
- **kci-mcp-korea** - 참고 프로젝트

---

## 🎉 시작하기

```bash
# 1. GitHub 푸시
git remote add origin https://github.com/YOUR_USERNAME/global-papers-mcp.git
git push -u origin main

# 2. Fly.io 배포
flyctl launch
flyctl deploy

# 3. Claude.ai 연결
# Settings → Connectors → Add MCP
# URL: https://your-app.fly.dev/mcp

# 4. 첫 검색!
# "OpenAlex에서 AI 관련 논문 검색해줘"
```

**전 세계 학술 논문이 이제 Claude.ai 안에 있습니다! 🚀**
