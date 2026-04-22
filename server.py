"""
Global Papers MCP Server
통합 해외 학술 논문 검색 MCP 서버
"""

import os
import asyncio
from typing import Optional, List
from fastmcp import FastMCP
import httpx
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

# MCP 서버 초기화
mcp = FastMCP("Global Papers")

# API 설정
SEMANTIC_SCHOLAR_API_KEY = os.getenv("SEMANTIC_SCHOLAR_API_KEY", "")
USER_AGENT = "Global-Papers-MCP/1.0 (mailto:research@example.com)"

# ============================================================================
# OpenAlex API Tools
# ============================================================================

@mcp.tool()
async def openalex_search_papers(
    query: str,
    limit: int = 10,
    filter_options: Optional[str] = None
) -> dict:
    """
    OpenAlex API로 논문을 검색합니다.
    
    Args:
        query: 검색 키워드 (논문 제목, 초록, 저자명 등)
        limit: 반환할 결과 수 (기본값: 10, 최대: 200)
        filter_options: 필터 옵션 (예: "publication_year:2020-2024", "type:article")
    
    Returns:
        검색 결과 (논문 목록, 메타데이터 포함)
    """
    url = "https://api.openalex.org/works"
    
    params = {
        "search": query,
        "per_page": min(limit, 200),
        "select": "id,doi,title,authorships,publication_year,cited_by_count,abstract_inverted_index,primary_location,open_access,biblio"
    }
    
    if filter_options:
        params["filter"] = filter_options
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(
                url,
                params=params,
                headers={"User-Agent": USER_AGENT}
            )
            response.raise_for_status()
            data = response.json()
            
            # 초록 복원 (inverted index -> text)
            if "results" in data:
                for work in data["results"]:
                    if work.get("abstract_inverted_index"):
                        work["abstract"] = _reconstruct_abstract(work["abstract_inverted_index"])
                        del work["abstract_inverted_index"]
            
            return data
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def openalex_get_paper_detail(openalex_id: str) -> dict:
    """
    OpenAlex ID로 논문 상세 정보를 조회합니다.
    
    Args:
        openalex_id: OpenAlex ID (예: "W2741809807" 또는 전체 URL)
    
    Returns:
        논문 상세 정보
    """
    # ID에서 숫자만 추출
    if openalex_id.startswith("http"):
        openalex_id = openalex_id.split("/")[-1]
    
    if not openalex_id.startswith("W"):
        openalex_id = f"W{openalex_id}"
    
    url = f"https://api.openalex.org/works/{openalex_id}"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, headers={"User-Agent": USER_AGENT})
            response.raise_for_status()
            data = response.json()
            
            # 초록 복원
            if data.get("abstract_inverted_index"):
                data["abstract"] = _reconstruct_abstract(data["abstract_inverted_index"])
                del data["abstract_inverted_index"]
            
            return data
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def openalex_get_author(author_id: str) -> dict:
    """
    OpenAlex 저자 ID로 저자 정보를 조회합니다.
    
    Args:
        author_id: OpenAlex 저자 ID (예: "A5023888391")
    
    Returns:
        저자 정보 (소속, 연구 분야, 논문 수 등)
    """
    if not author_id.startswith("A"):
        author_id = f"A{author_id}"
    
    url = f"https://api.openalex.org/authors/{author_id}"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, headers={"User-Agent": USER_AGENT})
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def openalex_search_institutions(query: str, limit: int = 10) -> dict:
    """
    OpenAlex API로 연구 기관을 검색합니다.
    
    Args:
        query: 기관명 검색 키워드
        limit: 반환할 결과 수 (기본값: 10)
    
    Returns:
        기관 목록 및 정보
    """
    url = "https://api.openalex.org/institutions"
    
    params = {
        "search": query,
        "per_page": limit
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(
                url,
                params=params,
                headers={"User-Agent": USER_AGENT}
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


# ============================================================================
# Semantic Scholar API Tools
# ============================================================================

@mcp.tool()
async def semantic_search_papers(
    query: str,
    limit: int = 10,
    fields: Optional[str] = None,
    year_range: Optional[str] = None
) -> dict:
    """
    Semantic Scholar API로 논문을 검색합니다. (AI/ML 분야 특화)
    
    Args:
        query: 검색 키워드
        limit: 반환할 결과 수 (기본값: 10, 최대: 100)
        fields: 반환할 필드 (기본: title,authors,year,abstract,citationCount,influentialCitationCount)
        year_range: 연도 범위 (예: "2020-2024")
    
    Returns:
        검색 결과
    """
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    
    if fields is None:
        fields = "title,authors,year,abstract,citationCount,influentialCitationCount,publicationDate,journal,url,openAccessPdf"
    
    params = {
        "query": query,
        "limit": min(limit, 100),
        "fields": fields
    }
    
    if year_range:
        params["year"] = year_range
    
    headers = {"User-Agent": USER_AGENT}
    if SEMANTIC_SCHOLAR_API_KEY:
        headers["x-api-key"] = SEMANTIC_SCHOLAR_API_KEY
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def semantic_get_paper_detail(paper_id: str) -> dict:
    """
    Semantic Scholar 논문 ID로 상세 정보를 조회합니다.
    
    Args:
        paper_id: Semantic Scholar 논문 ID 또는 DOI, arXiv ID 등
    
    Returns:
        논문 상세 정보
    """
    url = f"https://api.semanticscholar.org/graph/v1/paper/{paper_id}"
    
    params = {
        "fields": "title,authors,year,abstract,citationCount,influentialCitationCount,references,citations,publicationDate,journal,url,openAccessPdf,fieldsOfStudy"
    }
    
    headers = {"User-Agent": USER_AGENT}
    if SEMANTIC_SCHOLAR_API_KEY:
        headers["x-api-key"] = SEMANTIC_SCHOLAR_API_KEY
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def semantic_get_citations(paper_id: str, limit: int = 10) -> dict:
    """
    특정 논문을 인용한 논문 목록을 조회합니다.
    
    Args:
        paper_id: Semantic Scholar 논문 ID
        limit: 반환할 결과 수 (기본값: 10, 최대: 1000)
    
    Returns:
        인용 논문 목록
    """
    url = f"https://api.semanticscholar.org/graph/v1/paper/{paper_id}/citations"
    
    params = {
        "fields": "title,authors,year,citationCount,influentialCitationCount",
        "limit": min(limit, 1000)
    }
    
    headers = {"User-Agent": USER_AGENT}
    if SEMANTIC_SCHOLAR_API_KEY:
        headers["x-api-key"] = SEMANTIC_SCHOLAR_API_KEY
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def semantic_get_references(paper_id: str, limit: int = 10) -> dict:
    """
    특정 논문이 인용한 참고문헌 목록을 조회합니다.
    
    Args:
        paper_id: Semantic Scholar 논문 ID
        limit: 반환할 결과 수 (기본값: 10, 최대: 1000)
    
    Returns:
        참고문헌 목록
    """
    url = f"https://api.semanticscholar.org/graph/v1/paper/{paper_id}/references"
    
    params = {
        "fields": "title,authors,year,citationCount,influentialCitationCount",
        "limit": min(limit, 1000)
    }
    
    headers = {"User-Agent": USER_AGENT}
    if SEMANTIC_SCHOLAR_API_KEY:
        headers["x-api-key"] = SEMANTIC_SCHOLAR_API_KEY
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


# ============================================================================
# CrossRef API Tools
# ============================================================================

@mcp.tool()
async def crossref_search_works(
    query: str,
    rows: int = 10,
    sort: Optional[str] = None,
    filter_options: Optional[str] = None
) -> dict:
    """
    CrossRef API로 논문을 검색합니다. (DOI 기반 메타데이터)
    
    Args:
        query: 검색 키워드
        rows: 반환할 결과 수 (기본값: 10, 최대: 1000)
        sort: 정렬 기준 (예: "published", "relevance", "is-referenced-by-count")
        filter_options: 필터 옵션 (예: "from-pub-date:2020,until-pub-date:2024")
    
    Returns:
        검색 결과
    """
    url = "https://api.crossref.org/works"
    
    params = {
        "query": query,
        "rows": min(rows, 1000),
        "select": "DOI,title,author,published,abstract,container-title,is-referenced-by-count,reference-count,type,URL"
    }
    
    if sort:
        params["sort"] = sort
    
    if filter_options:
        params["filter"] = filter_options
    
    headers = {"User-Agent": USER_AGENT}
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def crossref_get_work_by_doi(doi: str) -> dict:
    """
    DOI로 논문 정보를 조회합니다.
    
    Args:
        doi: DOI (예: "10.1038/nature12345")
    
    Returns:
        논문 상세 정보
    """
    # DOI에서 불필요한 접두사 제거
    doi = doi.replace("https://doi.org/", "").replace("http://dx.doi.org/", "")
    
    url = f"https://api.crossref.org/works/{doi}"
    
    headers = {"User-Agent": USER_AGENT}
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def crossref_search_journals(query: str, rows: int = 10) -> dict:
    """
    CrossRef API로 학술지를 검색합니다.
    
    Args:
        query: 학술지명 검색 키워드
        rows: 반환할 결과 수 (기본값: 10)
    
    Returns:
        학술지 목록
    """
    url = "https://api.crossref.org/journals"
    
    params = {
        "query": query,
        "rows": rows
    }
    
    headers = {"User-Agent": USER_AGENT}
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {"error": str(e)}


# ============================================================================
# arXiv API Tools
# ============================================================================

@mcp.tool()
async def arxiv_search_papers(
    query: str,
    max_results: int = 10,
    sort_by: str = "relevance",
    sort_order: str = "descending"
) -> dict:
    """
    arXiv API로 프리프린트 논문을 검색합니다. (물리학, 수학, CS 특화)
    
    Args:
        query: 검색 키워드 또는 arXiv 카테고리 (예: "cat:cs.AI", "cat:math.CO")
        max_results: 반환할 결과 수 (기본값: 10)
        sort_by: 정렬 기준 ("relevance", "lastUpdatedDate", "submittedDate")
        sort_order: 정렬 순서 ("ascending", "descending")
    
    Returns:
        검색 결과 (파싱된 JSON 형식)
    """
    url = "http://export.arxiv.org/api/query"
    
    # 검색 쿼리 구성
    if not query.startswith("cat:") and not query.startswith("au:") and not query.startswith("ti:"):
        search_query = f"all:{query}"
    else:
        search_query = query
    
    params = {
        "search_query": search_query,
        "start": 0,
        "max_results": max_results,
        "sortBy": sort_by,
        "sortOrder": sort_order
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
            
            # XML을 파싱하여 JSON으로 변환
            import xml.etree.ElementTree as ET
            root = ET.fromstring(response.text)
            
            # 네임스페이스 정의
            ns = {
                'atom': 'http://www.w3.org/2005/Atom',
                'arxiv': 'http://arxiv.org/schemas/atom'
            }
            
            results = []
            for entry in root.findall('atom:entry', ns):
                paper = {
                    'id': entry.find('atom:id', ns).text if entry.find('atom:id', ns) is not None else None,
                    'title': entry.find('atom:title', ns).text.strip() if entry.find('atom:title', ns) is not None else None,
                    'summary': entry.find('atom:summary', ns).text.strip() if entry.find('atom:summary', ns) is not None else None,
                    'authors': [author.find('atom:name', ns).text for author in entry.findall('atom:author', ns)],
                    'published': entry.find('atom:published', ns).text if entry.find('atom:published', ns) is not None else None,
                    'updated': entry.find('atom:updated', ns).text if entry.find('atom:updated', ns) is not None else None,
                    'pdf_url': None,
                    'categories': []
                }
                
                # PDF URL 찾기
                for link in entry.findall('atom:link', ns):
                    if link.get('title') == 'pdf':
                        paper['pdf_url'] = link.get('href')
                
                # 카테고리 추출
                for category in entry.findall('atom:category', ns):
                    paper['categories'].append(category.get('term'))
                
                results.append(paper)
            
            return {
                'total_results': len(results),
                'results': results
            }
        except Exception as e:
            return {"error": str(e)}


@mcp.tool()
async def arxiv_get_paper_detail(arxiv_id: str) -> dict:
    """
    arXiv ID로 논문 상세 정보를 조회합니다.
    
    Args:
        arxiv_id: arXiv ID (예: "2301.07041" 또는 "arxiv:2301.07041")
    
    Returns:
        논문 상세 정보
    """
    # ID 정규화
    arxiv_id = arxiv_id.replace("arxiv:", "").replace("http://arxiv.org/abs/", "").replace("https://arxiv.org/abs/", "")
    
    url = "http://export.arxiv.org/api/query"
    
    params = {
        "id_list": arxiv_id
    }
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
            
            # XML 파싱
            import xml.etree.ElementTree as ET
            root = ET.fromstring(response.text)
            
            ns = {
                'atom': 'http://www.w3.org/2005/Atom',
                'arxiv': 'http://arxiv.org/schemas/atom'
            }
            
            entry = root.find('atom:entry', ns)
            if entry is None:
                return {"error": "Paper not found"}
            
            paper = {
                'id': entry.find('atom:id', ns).text if entry.find('atom:id', ns) is not None else None,
                'title': entry.find('atom:title', ns).text.strip() if entry.find('atom:title', ns) is not None else None,
                'summary': entry.find('atom:summary', ns).text.strip() if entry.find('atom:summary', ns) is not None else None,
                'authors': [author.find('atom:name', ns).text for author in entry.findall('atom:author', ns)],
                'published': entry.find('atom:published', ns).text if entry.find('atom:published', ns) is not None else None,
                'updated': entry.find('atom:updated', ns).text if entry.find('atom:updated', ns) is not None else None,
                'doi': entry.find('arxiv:doi', ns).text if entry.find('arxiv:doi', ns) is not None else None,
                'comment': entry.find('arxiv:comment', ns).text if entry.find('arxiv:comment', ns) is not None else None,
                'journal_ref': entry.find('arxiv:journal_ref', ns).text if entry.find('arxiv:journal_ref', ns) is not None else None,
                'primary_category': entry.find('arxiv:primary_category', ns).get('term') if entry.find('arxiv:primary_category', ns) is not None else None,
                'pdf_url': None,
                'categories': []
            }
            
            # PDF URL
            for link in entry.findall('atom:link', ns):
                if link.get('title') == 'pdf':
                    paper['pdf_url'] = link.get('href')
            
            # 카테고리
            for category in entry.findall('atom:category', ns):
                paper['categories'].append(category.get('term'))
            
            return paper
        except Exception as e:
            return {"error": str(e)}


# ============================================================================
# 유틸리티 함수
# ============================================================================

def _reconstruct_abstract(inverted_index: dict) -> str:
    """
    OpenAlex의 inverted index를 일반 텍스트로 복원합니다.
    
    Args:
        inverted_index: {word: [position1, position2, ...]} 형식의 딕셔너리
    
    Returns:
        복원된 초록 텍스트
    """
    if not inverted_index:
        return ""
    
    # 위치별로 단어 매핑
    word_positions = []
    for word, positions in inverted_index.items():
        for pos in positions:
            word_positions.append((pos, word))
    
    # 위치순으로 정렬
    word_positions.sort(key=lambda x: x[0])
    
    # 텍스트 재구성
    return " ".join([word for _, word in word_positions])


# ============================================================================
# 서버 실행
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    print(f"🚀 Global Papers MCP Server starting on {host}:{port}")
    print(f"📚 Tools available: {len(mcp.list_tools())}")
    print(f"🔑 Semantic Scholar API Key: {'Configured' if SEMANTIC_SCHOLAR_API_KEY else 'Not configured'}")
    
    mcp.run(transport="sse", host=host, port=port)
