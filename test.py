#!/usr/bin/env python3
"""
Global Papers MCP Server 테스트 스크립트
로컬 또는 배포된 서버를 테스트합니다.
"""

import httpx
import asyncio
import json
import sys

# 서버 URL 설정 (필요에 따라 수정)
SERVER_URL = "http://localhost:8000/mcp"
# 또는 배포된 서버: "https://global-papers-mcp-yourname.fly.dev/mcp"


async def test_tool(tool_name: str, arguments: dict):
    """MCP 도구를 테스트합니다."""
    print(f"\n{'='*80}")
    print(f"Testing: {tool_name}")
    print(f"Arguments: {json.dumps(arguments, indent=2)}")
    print(f"{'='*80}\n")
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                SERVER_URL,
                json={
                    "method": "tools/call",
                    "params": {
                        "name": tool_name,
                        "arguments": arguments
                    }
                }
            )
            response.raise_for_status()
            result = response.json()
            
            print(f"✅ Success!")
            print(f"Response preview:")
            print(json.dumps(result, indent=2, ensure_ascii=False)[:500] + "...")
            
            return result
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return None


async def main():
    """모든 API 테스트 실행"""
    
    print(f"\n🚀 Testing Global Papers MCP Server")
    print(f"Server URL: {SERVER_URL}\n")
    
    # 1. OpenAlex 테스트
    print("\n📚 Testing OpenAlex API")
    await test_tool(
        "openalex_search_papers",
        {
            "query": "machine learning",
            "limit": 3
        }
    )
    
    # 2. Semantic Scholar 테스트
    print("\n🧠 Testing Semantic Scholar API")
    await test_tool(
        "semantic_search_papers",
        {
            "query": "transformer architecture",
            "limit": 3
        }
    )
    
    # 3. CrossRef 테스트
    print("\n🔗 Testing CrossRef API")
    await test_tool(
        "crossref_search_works",
        {
            "query": "deep learning",
            "rows": 3
        }
    )
    
    # 4. arXiv 테스트
    print("\n📄 Testing arXiv API")
    await test_tool(
        "arxiv_search_papers",
        {
            "query": "cat:cs.AI",
            "max_results": 3
        }
    )
    
    # 5. 상세 조회 테스트 (예시)
    print("\n🔍 Testing Detail Queries")
    
    # OpenAlex 저자 조회 (Geoffrey Hinton)
    await test_tool(
        "openalex_get_author",
        {
            "author_id": "A5023888391"
        }
    )
    
    print("\n" + "="*80)
    print("✨ All tests completed!")
    print("="*80 + "\n")


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                   Global Papers MCP Server - Test Suite                     ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)
    
    if len(sys.argv) > 1:
        SERVER_URL = sys.argv[1]
        print(f"Using custom server URL: {SERVER_URL}\n")
    
    asyncio.run(main())
