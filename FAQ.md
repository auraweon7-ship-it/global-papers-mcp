# 자주 묻는 질문 (FAQ)

## 일반

### Q1. Global Papers MCP가 무엇인가요?

OpenAlex, Semantic Scholar, CrossRef, arXiv 4개의 학술 API를 통합한 MCP (Model Context Protocol) 서버입니다. Claude.ai에서 전 세계 5억 개 이상의 학술 논문을 통합 검색할 수 있습니다.

### Q2. KCI MCP와 어떻게 다른가요?

| 항목 | KCI MCP | Global Papers MCP |
|------|---------|-------------------|
| 대상 | 국내 학술 논문 | 전 세계 학술 논문 |
| API 수 | 1개 | 4개 |
| 논문 수 | ~100만 | 5억+ |
| 도구 수 | 7개 | 13개 |

두 MCP를 함께 사용하면 국내+해외 통합 검색이 가능합니다!

### Q3. 무료인가요?

네, 완전 무료입니다. 대부분의 API가 무료이며, Semantic Scholar는 API 키 없이도 사용 가능합니다 (rate limit 있음).

### Q4. 어떤 분야의 논문을 검색할 수 있나요?

- OpenAlex: 전 분야 (과학, 공학, 인문, 사회과학 등)
- Semantic Scholar: AI/ML/컴퓨터과학 특화
- CrossRef: 전 분야 (DOI 기반)
- arXiv: 물리학, 수학, 컴퓨터과학

---

## 설치 및 배포

### Q5. 설치가 어렵나요?

아니요, 5분이면 가능합니다:
1. GitHub에 푸시 (2분)
2. Fly.io 배포 (2분)
3. Claude.ai 연결 (1분)

자세한 내용은 [QUICKSTART.md](QUICKSTART.md) 참고

### Q6. Python을 몰라도 되나요?

네, Python 지식이 없어도 됩니다. 제공된 코드를 그대로 사용하면 됩니다.

### Q7. Fly.io가 유료인가요?

Fly.io는 무료 티어를 제공합니다. 이 MCP 서버는 무료 티어로 충분히 운영 가능합니다.

### Q8. 로컬에서만 실행할 수 있나요?

네, 가능합니다. Fly.io 배포 없이 로컬에서만 실행하려면:

```bash
pip install -r requirements.txt
python server.py
```

Claude Desktop에서 로컬 서버로 연결하면 됩니다.

### Q9. Windows에서도 작동하나요?

네, Windows, Mac, Linux 모두 작동합니다. Python 3.11 이상만 설치되어 있으면 됩니다.

---

## API 키 및 설정

### Q10. API 키가 필요한가요?

대부분 불필요합니다:
- ✅ OpenAlex: API 키 불필요
- ✅ CrossRef: API 키 불필요
- ✅ arXiv: API 키 불필요
- ⚠️ Semantic Scholar: 선택사항 (rate limit 완화용)

### Q11. Semantic Scholar API 키는 어떻게 발급하나요?

1. https://www.semanticscholar.org/product/api 방문
2. "Get API Key" 클릭
3. 이메일 입력 후 무료 키 발급
4. Fly.io에 설정:
```bash
flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_key
```

### Q12. API 키를 설정하지 않으면 어떻게 되나요?

Semantic Scholar만 rate limit이 있습니다 (100 req/5분). API 키를 설정하면 더 많이 사용할 수 있습니다.

---

## 사용법

### Q13. Claude.ai에서 어떻게 사용하나요?

자연어로 요청하면 됩니다:

```
"OpenAlex에서 machine learning 관련 논문 검색해줘"
"이 DOI의 논문을 CrossRef에서 조회해줘: 10.1038/nature12345"
"arXiv에서 cs.AI 카테고리 최신 논문 보여줘"
```

### Q14. 여러 API를 동시에 사용할 수 있나요?

네, 가능합니다:

```
"BERT 모델 관련 논문을 OpenAlex와 Semantic Scholar에서 각각 검색해서 비교해줘"
```

### Q15. 한국어 논문도 검색되나요?

네, 가능합니다. 다만 대부분의 API가 영문 최적화되어 있어, 영문 키워드 사용을 권장합니다.

### Q16. 논문 전문(full-text)을 볼 수 있나요?

arXiv는 PDF 링크를 제공합니다. 다른 API는 메타데이터(제목, 저자, 초록, DOI 등)만 제공하며, DOI나 URL을 통해 원문에 접근할 수 있습니다.

---

## 문제 해결

### Q17. "API timeout" 오류가 발생해요

원인: API 응답 시간 초과 (30초)

해결:
1. `limit` 파라미터를 줄이세요 (예: 10 → 5)
2. 검색어를 더 구체적으로 작성하세요
3. 필터 조건을 완화하세요

### Q18. "Rate limit exceeded" 오류가 발생해요

원인: API 호출 제한 초과

해결:
- Semantic Scholar: API 키 발급 및 설정
- arXiv: 검색 간격을 3초 이상 유지
- 검색 횟수 줄이기

### Q19. 검색 결과가 없어요

원인: 검색어 또는 필터 조건 문제

해결:
1. 검색어를 영문으로 변경
2. 더 일반적인 키워드 사용
3. 필터 조건 제거 또는 완화
4. 다른 API로 시도

### Q20. Fly.io 배포가 실패해요

원인: 다양한 이유 (메모리 부족, 네트워크 오류 등)

해결:
```bash
# 로그 확인
flyctl logs

# 상태 확인
flyctl status

# 재배포
flyctl deploy
```

자세한 내용은 [DEPLOYMENT.md](DEPLOYMENT.md) 참고

### Q21. Claude.ai에 연결이 안 돼요

원인: MCP URL 오류 또는 서버 미실행

해결:
1. MCP URL이 정확한지 확인 (`/mcp` 엔드포인트 포함)
2. 서버가 실행 중인지 확인: `flyctl status`
3. 방화벽 설정 확인
4. Claude.ai 재로그인

---

## 기능 및 제한사항

### Q22. 몇 개의 논문까지 검색할 수 있나요?

| API | 1회 최대 |
|-----|----------|
| OpenAlex | 200개 |
| Semantic Scholar | 100개 |
| CrossRef | 1000개 |
| arXiv | 제한 없음 (권장: 50개) |

### Q23. 인용 관계를 추적할 수 있나요?

네, Semantic Scholar API로 가능합니다:
- `semantic_get_citations` - 이 논문을 인용한 논문
- `semantic_get_references` - 이 논문이 인용한 논문

### Q24. 저자 정보를 조회할 수 있나요?

네, OpenAlex API로 가능합니다:
- `openalex_get_author` - 저자 상세 정보
- 소속 기관, 연구 분야, 논문 수 등

### Q25. 학술지 정보를 조회할 수 있나요?

네, CrossRef API로 가능합니다:
- `crossref_search_journals` - 학술지 검색

---

## 고급 사용

### Q26. 특정 연도 범위로 검색할 수 있나요?

네, 각 API마다 방법이 다릅니다:

**OpenAlex:**
```
filter_options: "publication_year:2020-2024"
```

**Semantic Scholar:**
```
year_range: "2020-2024"
```

**CrossRef:**
```
filter_options: "from-pub-date:2020,until-pub-date:2024"
```

**arXiv:**
검색 후 필터링 필요

### Q27. 오픈액세스 논문만 검색할 수 있나요?

네, OpenAlex에서 가능합니다:

```
filter_options: "open_access.is_oa:true"
```

### Q28. 특정 저널의 논문만 검색할 수 있나요?

CrossRef에서 가능합니다:

```
filter_options: "container-title:Nature"
```

### Q29. 인용 횟수 순으로 정렬할 수 있나요?

CrossRef에서 가능합니다:

```
sort: "is-referenced-by-count"
```

### Q30. arXiv 카테고리는 어떻게 확인하나요?

주요 카테고리:
- `cs.AI` - 인공지능
- `cs.LG` - 머신러닝
- `cs.CL` - 자연어처리
- `cs.CV` - 컴퓨터 비전
- `math.CO` - 조합론
- `physics.gen-ph` - 일반 물리학

전체 목록: https://arxiv.org/category_taxonomy

---

## 확장 및 커스터마이징

### Q31. 새로운 API를 추가할 수 있나요?

네, `server.py`에 새로운 도구를 추가하면 됩니다:

```python
@mcp.tool()
async def new_api_search(query: str) -> dict:
    """새 API 검색"""
    # 구현
    pass
```

### Q32. PubMed를 추가하고 싶어요

다음 코드를 `server.py`에 추가:

```python
@mcp.tool()
async def pubmed_search(query: str, limit: int = 10) -> dict:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {"db": "pubmed", "term": query, "retmax": limit, "retmode": "json"}
    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        return response.json()
```

### Q33. 타임아웃 시간을 늘릴 수 있나요?

`server.py`에서 수정:

```python
# 30.0 → 60.0으로 변경
async with httpx.AsyncClient(timeout=60.0) as client:
```

---

## 비용 및 성능

### Q34. 운영 비용이 얼마나 드나요?

Fly.io 무료 티어로 충분합니다. 트래픽이 많으면 월 $5~10 정도 발생할 수 있습니다.

### Q35. 성능은 어떤가요?

- Tokyo 리전: 한국에서 latency ~150ms
- 동시 요청 처리: 비동기로 빠름
- 메모리: 1GB로 충분

### Q36. 여러 사람이 동시에 사용할 수 있나요?

네, Fly.io가 자동으로 스케일링합니다. 무료 티어에서는 1개 인스턴스만 실행됩니다.

---

## 기타

### Q37. 소스 코드를 수정해도 되나요?

네, MIT 라이선스로 자유롭게 수정, 배포 가능합니다.

### Q38. 상업적으로 사용할 수 있나요?

네, MIT 라이선스로 상업적 사용 가능합니다. 단, 각 API의 이용 약관을 준수해야 합니다.

### Q39. 기여하고 싶어요

1. Fork 저장소
2. 기능 추가 또는 버그 수정
3. Pull Request 제출

자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md) 참고

### Q40. 버그를 발견했어요

GitHub Issues에 제보해주세요:
https://github.com/YOUR_USERNAME/global-papers-mcp/issues

---

## 추가 질문

더 궁금한 점이 있으시면:
- GitHub Issues에 질문 남기기
- Discussion 탭에서 토론하기
- 이메일: research@global-papers-mcp.com

---

## 유용한 링크

- [빠른 시작 가이드](QUICKSTART.md)
- [API 사용법 상세 가이드](API_USAGE.md)
- [배포 가이드](DEPLOYMENT.md)
- [사용 예시](EXAMPLES.md)
- [GitHub 푸시 가이드](GITHUB_PUSH_GUIDE.md)
