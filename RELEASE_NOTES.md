# Release Notes

## Version 1.0.0 (2026-04-22)

### 🎉 Initial Release

**통합 해외 학술 논문 검색 MCP 서버 출시!**

### ✨ 핵심 기능

#### 4개 API 통합
- **OpenAlex** - 전 분야 2억 5천만+ 논문
- **Semantic Scholar** - AI/ML 특화 2억+ 논문
- **CrossRef** - DOI 기반 1억 5천만+ 메타데이터
- **arXiv** - 최신 프리프린트 240만+

#### 13개 도구 제공

**OpenAlex (4개)**
- `openalex_search_papers` - 논문 검색
- `openalex_get_paper_detail` - 논문 상세 정보
- `openalex_get_author` - 저자 정보 조회
- `openalex_search_institutions` - 연구 기관 검색

**Semantic Scholar (4개)**
- `semantic_search_papers` - 논문 검색
- `semantic_get_paper_detail` - 논문 상세 정보
- `semantic_get_citations` - 인용 논문 조회
- `semantic_get_references` - 참고문헌 조회

**CrossRef (3개)**
- `crossref_search_works` - 논문 검색
- `crossref_get_work_by_doi` - DOI로 논문 조회
- `crossref_search_journals` - 학술지 검색

**arXiv (2개)**
- `arxiv_search_papers` - 프리프린트 검색
- `arxiv_get_paper_detail` - 논문 상세 정보

### 🚀 기술 스택

- FastMCP 프레임워크
- Python 3.11+
- httpx (비동기 HTTP 클라이언트)
- uvicorn (ASGI 서버)
- Fly.io 배포 (Tokyo 리전)
- GitHub Actions CI/CD

### 📚 완벽한 문서화

- `README.md` - 프로젝트 개요
- `QUICKSTART.md` - 5분 빠른 시작 가이드
- `DEPLOYMENT.md` - 상세 배포 가이드
- `GITHUB_PUSH_GUIDE.md` - GitHub 푸시 완벽 가이드
- `EXAMPLES.md` - 다양한 사용 예시
- `API_USAGE.md` - API 사용법 상세 가이드
- `FAQ.md` - 자주 묻는 질문 40개
- `TROUBLESHOOTING.md` - 문제 해결 가이드
- `PROJECT_STRUCTURE.md` - 프로젝트 구조
- `SUMMARY.md` - 전체 요약
- `CONTRIBUTING.md` - 기여 가이드
- `SECURITY.md` - 보안 정책
- `CHANGELOG.md` - 변경 이력

### 🎯 주요 특징

✅ **API 키 대부분 불필요**
- OpenAlex, CrossRef, arXiv는 API 키 없이 사용 가능
- Semantic Scholar는 API 키 선택사항

✅ **Tokyo 리전 배포**
- 한국/일본 사용자 최적화
- Latency ~150ms (vs IAD ~1,390ms)

✅ **비동기 처리**
- httpx로 동시 다중 API 요청 처리

✅ **자동 배포 (CI/CD)**
- GitHub Actions로 main 브랜치 푸시 시 자동 배포

✅ **초록 자동 복원**
- OpenAlex inverted index를 일반 텍스트로 변환

✅ **통합 테스트**
- test.py로 모든 API 통합 테스트 가능

### 📊 성능

- **리전**: Tokyo (nrt)
- **메모리**: 1GB
- **타임아웃**: 30초
- **동시 요청**: 비동기 지원

### 🔒 보안

- API 키는 환경 변수로 관리
- Fly.io secrets로 프로덕션 키 관리
- HTTPS 강제 적용
- .gitignore로 민감 정보 보호

### 📝 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능

### 🙏 감사의 말

- **OpenAlex** - 오픈소스 학술 데이터
- **Semantic Scholar** - Allen Institute for AI
- **CrossRef** - DOI 등록 기관
- **arXiv** - 코넬 대학교
- **FastMCP** - MCP 프레임워크
- **Fly.io** - 배포 플랫폼
- **kci-mcp-korea** - 참고 프로젝트 (auraweon7-ship-it)

---

## 향후 계획 (Roadmap)

### Version 1.1.0 (예정)
- [ ] PubMed API 통합
- [ ] Europe PMC API 통합
- [ ] CORE API 통합
- [ ] 캐싱 기능 추가
- [ ] 검색 결과 필터링 강화

### Version 1.2.0 (예정)
- [ ] 논문 PDF 다운로드 기능
- [ ] 인용 네트워크 시각화
- [ ] 연도별 트렌드 분석 도구
- [ ] 저자 협업 네트워크 분석

### Version 2.0.0 (예정)
- [ ] 웹 UI 대시보드
- [ ] 북마크 및 컬렉션 기능
- [ ] 논문 추천 시스템
- [ ] 다국어 지원 (한국어, 일본어, 중국어)

---

## 알려진 이슈

현재 알려진 이슈 없음

---

## Breaking Changes

없음 (초기 릴리스)

---

## Migration Guide

해당 없음 (초기 릴리스)

---

## Contributors

- **박정원 교수** - Initial release
- **Community** - Bug reports and suggestions

---

## Download

- GitHub: https://github.com/YOUR_USERNAME/global-papers-mcp
- Fly.io: https://your-app.fly.dev/mcp

---

## Support

- GitHub Issues: https://github.com/YOUR_USERNAME/global-papers-mcp/issues
- GitHub Discussions: https://github.com/YOUR_USERNAME/global-papers-mcp/discussions
- Email: research@global-papers-mcp.com

---

**Happy Researching! 🎓📚🔬**
