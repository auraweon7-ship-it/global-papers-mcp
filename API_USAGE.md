# API 사용법 상세 가이드

이 문서는 각 API의 상세 사용법과 파라미터를 설명합니다.

---

## OpenAlex API

### 1. openalex_search_papers

**설명:** OpenAlex에서 논문을 검색합니다.

**파라미터:**
- `query` (string, 필수): 검색 키워드
- `limit` (integer, 선택): 반환할 결과 수 (기본값: 10, 최대: 200)
- `filter_options` (string, 선택): 필터 옵션

**필터 옵션 예시:**
- `publication_year:2020-2024` - 출판 연도 범위
- `type:article` - 논문 유형
- `open_access.is_oa:true` - 오픈액세스 논문만
- `authorships.institutions.country_code:KR` - 한국 소속 저자

**사용 예시:**
```
"OpenAlex에서 'deep learning' 관련 논문을 2020년 이후로 검색해줘"

파라미터:
{
  "query": "deep learning",
  "limit": 10,
  "filter_options": "publication_year:2020-2024"
}
```

**반환 데이터:**
```json
{
  "results": [
    {
      "id": "https://openalex.org/W2741809807",
      "doi": "10.1038/nature12345",
      "title": "논문 제목",
      "authorships": [...],
      "publication_year": 2023,
      "cited_by_count": 150,
      "abstract": "초록 내용...",
      "open_access": {...}
    }
  ],
  "meta": {
    "count": 10,
    "per_page": 10
  }
}
```

### 2. openalex_get_paper_detail

**설명:** OpenAlex ID로 논문 상세 정보를 조회합니다.

**파라미터:**
- `openalex_id` (string, 필수): OpenAlex ID (예: "W2741809807" 또는 전체 URL)

**사용 예시:**
```
"OpenAlex ID W2741809807 논문의 상세 정보를 가져와줘"

파라미터:
{
  "openalex_id": "W2741809807"
}
```

### 3. openalex_get_author

**설명:** 저자 정보를 조회합니다.

**파라미터:**
- `author_id` (string, 필수): OpenAlex 저자 ID (예: "A5023888391")

**사용 예시:**
```
"Geoffrey Hinton의 OpenAlex 저자 정보를 찾아줘"

파라미터:
{
  "author_id": "A5023888391"
}
```

### 4. openalex_search_institutions

**설명:** 연구 기관을 검색합니다.

**파라미터:**
- `query` (string, 필수): 기관명 검색 키워드
- `limit` (integer, 선택): 반환할 결과 수 (기본값: 10)

**사용 예시:**
```
"Stanford University 기관 정보를 OpenAlex에서 찾아줘"

파라미터:
{
  "query": "Stanford University",
  "limit": 5
}
```

---

## Semantic Scholar API

### 1. semantic_search_papers

**설명:** Semantic Scholar에서 논문을 검색합니다. AI/ML 분야 특화.

**파라미터:**
- `query` (string, 필수): 검색 키워드
- `limit` (integer, 선택): 반환할 결과 수 (기본값: 10, 최대: 100)
- `fields` (string, 선택): 반환할 필드 (기본값: 자동 설정)
- `year_range` (string, 선택): 연도 범위 (예: "2020-2024")

**사용 예시:**
```
"Semantic Scholar에서 'transformer architecture' 관련 2023년 이후 논문을 검색해줘"

파라미터:
{
  "query": "transformer architecture",
  "limit": 10,
  "year_range": "2023-2024"
}
```

**반환 데이터:**
```json
{
  "total": 1000,
  "data": [
    {
      "paperId": "649def34f8be52c8b66281af98ae884c09aef38b",
      "title": "논문 제목",
      "authors": [...],
      "year": 2023,
      "citationCount": 250,
      "influentialCitationCount": 45,
      "abstract": "초록..."
    }
  ]
}
```

### 2. semantic_get_paper_detail

**설명:** 논문 상세 정보를 조회합니다.

**파라미터:**
- `paper_id` (string, 필수): Semantic Scholar 논문 ID, DOI, arXiv ID 등

**사용 예시:**
```
"이 DOI의 논문을 Semantic Scholar에서 상세 조회해줘: 10.1038/nature12345"

파라미터:
{
  "paper_id": "10.1038/nature12345"
}
```

### 3. semantic_get_citations

**설명:** 특정 논문을 인용한 논문 목록을 조회합니다.

**파라미터:**
- `paper_id` (string, 필수): Semantic Scholar 논문 ID
- `limit` (integer, 선택): 반환할 결과 수 (기본값: 10, 최대: 1000)

**사용 예시:**
```
"이 논문을 인용한 논문들을 Semantic Scholar에서 찾아줘"

파라미터:
{
  "paper_id": "649def34f8be52c8b66281af98ae884c09aef38b",
  "limit": 20
}
```

### 4. semantic_get_references

**설명:** 특정 논문이 인용한 참고문헌 목록을 조회합니다.

**파라미터:**
- `paper_id` (string, 필수): Semantic Scholar 논문 ID
- `limit` (integer, 선택): 반환할 결과 수 (기본값: 10, 최대: 1000)

**사용 예시:**
```
"이 논문의 참고문헌 목록을 Semantic Scholar에서 가져와줘"

파라미터:
{
  "paper_id": "649def34f8be52c8b66281af98ae884c09aef38b",
  "limit": 50
}
```

---

## CrossRef API

### 1. crossref_search_works

**설명:** CrossRef에서 논문을 검색합니다. DOI 기반 공식 메타데이터.

**파라미터:**
- `query` (string, 필수): 검색 키워드
- `rows` (integer, 선택): 반환할 결과 수 (기본값: 10, 최대: 1000)
- `sort` (string, 선택): 정렬 기준
- `filter_options` (string, 선택): 필터 옵션

**정렬 옵션:**
- `published` - 출판일 기준
- `relevance` - 관련성 기준
- `is-referenced-by-count` - 인용 횟수 기준

**필터 옵션 예시:**
- `from-pub-date:2020,until-pub-date:2024` - 출판일 범위
- `type:journal-article` - 저널 논문만
- `has-abstract:true` - 초록 있는 논문만

**사용 예시:**
```
"CrossRef에서 'quantum computing' 관련 논문을 인용 횟수 순으로 검색해줘"

파라미터:
{
  "query": "quantum computing",
  "rows": 10,
  "sort": "is-referenced-by-count",
  "filter_options": "from-pub-date:2020"
}
```

**반환 데이터:**
```json
{
  "status": "ok",
  "message": {
    "items": [
      {
        "DOI": "10.1038/nature12345",
        "title": ["논문 제목"],
        "author": [...],
        "published": {"date-parts": [[2023, 5, 15]]},
        "is-referenced-by-count": 350,
        "container-title": ["Nature"]
      }
    ]
  }
}
```

### 2. crossref_get_work_by_doi

**설명:** DOI로 논문 정보를 조회합니다.

**파라미터:**
- `doi` (string, 필수): DOI (예: "10.1038/nature12345")

**사용 예시:**
```
"DOI 10.1038/nature12345 논문을 CrossRef에서 조회해줘"

파라미터:
{
  "doi": "10.1038/nature12345"
}
```

### 3. crossref_search_journals

**설명:** 학술지를 검색합니다.

**파라미터:**
- `query` (string, 필수): 학술지명 검색 키워드
- `rows` (integer, 선택): 반환할 결과 수 (기본값: 10)

**사용 예시:**
```
"Nature 저널 정보를 CrossRef에서 찾아줘"

파라미터:
{
  "query": "Nature",
  "rows": 5
}
```

---

## arXiv API

### 1. arxiv_search_papers

**설명:** arXiv에서 프리프린트 논문을 검색합니다. 물리학, 수학, CS 특화.

**파라미터:**
- `query` (string, 필수): 검색 키워드 또는 카테고리
- `max_results` (integer, 선택): 반환할 결과 수 (기본값: 10)
- `sort_by` (string, 선택): 정렬 기준 (기본값: "relevance")
- `sort_order` (string, 선택): 정렬 순서 (기본값: "descending")

**카테고리 예시:**
- `cat:cs.AI` - 인공지능
- `cat:cs.LG` - 머신러닝
- `cat:cs.CL` - 자연어처리
- `cat:math.CO` - 조합론
- `cat:physics.gen-ph` - 일반 물리학

**정렬 기준:**
- `relevance` - 관련성
- `lastUpdatedDate` - 최근 업데이트일
- `submittedDate` - 제출일

**사용 예시:**
```
"arXiv에서 cs.AI 카테고리의 최신 논문 10개 보여줘"

파라미터:
{
  "query": "cat:cs.AI",
  "max_results": 10,
  "sort_by": "submittedDate",
  "sort_order": "descending"
}
```

**반환 데이터:**
```json
{
  "total_results": 10,
  "results": [
    {
      "id": "http://arxiv.org/abs/2301.07041v1",
      "title": "논문 제목",
      "summary": "초록...",
      "authors": ["저자1", "저자2"],
      "published": "2023-01-17T18:59:50Z",
      "updated": "2023-01-17T18:59:50Z",
      "pdf_url": "http://arxiv.org/pdf/2301.07041v1",
      "categories": ["cs.AI", "cs.LG"]
    }
  ]
}
```

### 2. arxiv_get_paper_detail

**설명:** arXiv ID로 논문 상세 정보를 조회합니다.

**파라미터:**
- `arxiv_id` (string, 필수): arXiv ID (예: "2301.07041")

**사용 예시:**
```
"arXiv ID 2301.07041 논문의 상세 정보를 가져와줘"

파라미터:
{
  "arxiv_id": "2301.07041"
}
```

**반환 데이터:**
```json
{
  "id": "http://arxiv.org/abs/2301.07041v1",
  "title": "논문 제목",
  "summary": "초록...",
  "authors": ["저자1", "저자2"],
  "published": "2023-01-17T18:59:50Z",
  "updated": "2023-01-17T18:59:50Z",
  "doi": "10.1234/example",
  "comment": "14 pages, 5 figures",
  "journal_ref": "Journal Name, Vol 1, 2023",
  "primary_category": "cs.AI",
  "pdf_url": "http://arxiv.org/pdf/2301.07041v1",
  "categories": ["cs.AI", "cs.LG"]
}
```

---

## 복합 검색 전략

### 전략 1: 포괄적 문헌 조사

```
1. OpenAlex로 전체 분야 스캔 (광범위)
   → 키워드: "machine learning healthcare"
   
2. Semantic Scholar로 핵심 논문 필터링 (AI 특화)
   → 동일 키워드, influentialCitationCount 높은 것
   
3. CrossRef로 참고문헌 검증 (공식 메타데이터)
   → 핵심 논문의 DOI로 조회
   
4. arXiv로 최신 동향 파악 (프리프린트)
   → cat:cs.LG AND healthcare
```

### 전략 2: 인용 관계 추적

```
1. OpenAlex에서 시작 논문 검색
   
2. Semantic Scholar로 인용 논문 조회
   → semantic_get_citations로 인용한 논문
   → semantic_get_references로 참고문헌
   
3. CrossRef로 DOI 기반 정확한 메타데이터 확보
```

### 전략 3: 최신 연구 모니터링

```
1. arXiv 일일 체크
   → sort_by: "submittedDate"
   
2. Semantic Scholar로 영향력 평가
   → influentialCitationCount 확인
   
3. OpenAlex로 오픈액세스 버전 찾기
   → filter: "open_access.is_oa:true"
```

---

## Rate Limits

| API | Rate Limit | 완화 방법 |
|-----|-----------|----------|
| OpenAlex | 100,000 req/day | API 키 불필요, 무제한 |
| Semantic Scholar | 100 req/5분 | API 키 발급 시 완화 |
| CrossRef | Polite: 50 req/sec | mailto 파라미터 추가 |
| arXiv | 1 req/3초 권장 | 간격 유지 |

---

## 오류 처리

모든 도구는 오류 발생 시 다음 형식으로 반환:

```json
{
  "error": "오류 메시지"
}
```

**일반적인 오류:**
- `Timeout` - 30초 초과
- `Rate limit exceeded` - API 호출 제한 초과
- `Not found` - 논문/저자 ID 없음
- `Invalid parameter` - 잘못된 파라미터

---

## 팁

1. **검색어는 영문으로** - 모든 API가 영문 최적화
2. **필터 활용** - 결과 품질 향상
3. **limit 조정** - 필요한 만큼만 요청
4. **ID 저장** - 재조회 시 빠름
5. **여러 API 병행** - 각 API의 강점 활용
