# Global Papers MCP 사용 예시

## Claude.ai에서 사용하는 방법

MCP 서버를 연결한 후, Claude.ai에서 다음과 같이 자연어로 요청하면 됩니다.

### 1. 논문 검색 예시

#### OpenAlex로 전 분야 검색
```
"transformer architecture 관련 논문을 OpenAlex에서 최신 10개 검색해줘"

"2020년부터 2024년까지 climate change 관련 논문을 OpenAlex에서 찾아줘"

"인공지능 윤리 관련 논문을 OpenAlex에서 검색하고, 인용 횟수가 높은 순으로 정렬해줘"
```

#### Semantic Scholar로 AI 분야 검색
```
"large language model 관련 최신 논문을 Semantic Scholar에서 검색해줘"

"reinforcement learning 분야에서 influential citation count가 높은 논문 찾아줘"

"GPT-4 관련 논문을 Semantic Scholar에서 2023년 이후로 검색해줘"
```

#### CrossRef로 DOI 기반 검색
```
"DOI 10.1038/s41586-021-03819-2 논문 정보를 CrossRef에서 가져와줘"

"Nature 저널에 게재된 machine learning 논문을 CrossRef에서 검색해줘"

"2024년에 출판된 PLOS ONE 논문을 CrossRef에서 찾아줘"
```

#### arXiv로 최신 프리프린트 검색
```
"arXiv에서 cs.AI 카테고리의 최신 논문 10개 보여줘"

"quantum computing 관련 arXiv 프리프린트를 최신순으로 검색해줘"

"arXiv ID 2301.07041 논문의 상세 정보를 가져와줘"
```

---

### 2. 논문 상세 정보 조회

```
"OpenAlex ID W2741809807 논문의 상세 정보를 보여줘"

"Semantic Scholar에서 이 논문 ID로 인용 관계를 추적해줘: 649def34f8be52c8b66281af98ae884c09aef38b"

"이 DOI의 참고문헌 목록을 CrossRef에서 가져와줘: 10.1145/3442381.3450063"
```

---

### 3. 저자 및 기관 정보

```
"OpenAlex에서 Geoffrey Hinton 저자 정보를 찾아줘"

"MIT의 AI 연구 논문을 OpenAlex에서 검색해줘"

"Stanford University 기관 정보를 OpenAlex에서 조회해줘"
```

---

### 4. 인용 관계 추적

```
"이 논문을 인용한 논문들을 Semantic Scholar에서 찾아줘"

"이 논문이 참조한 문헌 목록을 Semantic Scholar에서 가져와줘"

"OpenAlex에서 이 논문의 인용 횟수와 인용한 논문 목록을 보여줘"
```

---

### 5. 복합 검색 예시

```
"BERT 모델에 관한 논문을 OpenAlex와 Semantic Scholar 두 곳에서 검색해서 비교해줘"

"Nature에 게재된 COVID-19 백신 관련 논문을 CrossRef에서 찾고, 
그 중 가장 많이 인용된 논문의 상세 정보를 Semantic Scholar에서 가져와줘"

"arXiv에서 cs.CL 카테고리의 최신 논문을 검색하고, 
그 중 흥미로운 논문이 있으면 Semantic Scholar에서 인용 관계를 분석해줘"
```

---

### 6. 연구 동향 분석

```
"2020년부터 2024년까지 federated learning 분야의 연구 동향을 
OpenAlex와 Semantic Scholar 데이터로 분석해줘"

"AI Ethics 관련 논문을 연도별로 검색해서 트렌드를 파악해줘"

"컴퓨터 비전 분야에서 가장 영향력 있는 논문 10개를 찾고 요약해줘"
```

---

## 프로그래밍 방식 사용 (Python)

MCP 서버를 직접 호출하려면 다음과 같이 사용합니다:

```python
import httpx
import asyncio

async def search_papers():
    # OpenAlex 검색
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://global-papers-mcp.fly.dev/mcp",
            json={
                "method": "tools/call",
                "params": {
                    "name": "openalex_search_papers",
                    "arguments": {
                        "query": "large language model",
                        "limit": 10
                    }
                }
            }
        )
        print(response.json())

asyncio.run(search_papers())
```

---

## 필터 및 고급 검색 옵션

### OpenAlex 필터 예시
```
"publication_year:2020-2024,type:article 필터로 OpenAlex 검색해줘"

"open_access.is_oa:true 조건으로 오픈액세스 논문만 검색해줘"
```

### Semantic Scholar 연도 범위
```
"2022-2024 사이의 논문만 Semantic Scholar에서 검색해줘"
```

### CrossRef 정렬 및 필터
```
"is-referenced-by-count 기준으로 내림차순 정렬해서 CrossRef 검색해줘"

"from-pub-date:2023,until-pub-date:2024 필터로 검색해줘"
```

### arXiv 카테고리별 검색
```
"cat:cs.AI 카테고리로 arXiv 검색해줘"

"cat:math.CO AND cat:cs.DM 카테고리 교집합으로 검색해줘"
```

---

## 문제 해결 (Troubleshooting)

### 1. Rate Limit 오류가 발생하는 경우

**Semantic Scholar:**
- API 키를 발급받아 환경 변수에 설정
- `flyctl secrets set SEMANTIC_SCHOLAR_API_KEY=your_key`

**arXiv:**
- 검색 간격을 3초 이상 유지
- 동시 요청 수 제한

### 2. 타임아웃 오류

- 검색 결과 수를 줄이기 (limit 파라미터 조정)
- 쿼리를 더 구체적으로 작성

### 3. 빈 결과가 반환되는 경우

- 검색어를 영문으로 변경
- 더 일반적인 키워드 사용
- 필터 조건 완화

---

## 실전 활용 사례

### 연구 논문 작성 시
1. OpenAlex로 전체 분야 스캔
2. Semantic Scholar로 핵심 논문 인용 관계 추적
3. CrossRef로 참고문헌 정확도 검증
4. arXiv로 최신 동향 파악

### 문헌 고찰 (Literature Review)
1. 주제별로 4개 API 통합 검색
2. 연도별 트렌드 분석
3. 주요 저자 및 기관 파악
4. 인용 네트워크 시각화

### 최신 연구 모니터링
1. arXiv로 일일 프리프린트 확인
2. Semantic Scholar로 영향력 추적
3. OpenAlex로 오픈액세스 논문 수집
