# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- PubMed API integration for medical papers
- Europe PMC API for life sciences
- CORE API for open access papers
- Dimensions AI API for patents and clinical trials
- Batch search across multiple APIs
- Citation network visualization
- Export results to BibTeX/EndNote

---

## [1.0.0] - 2026-04-22

### Added
- **OpenAlex API Integration** (4 tools)
  - `openalex_search_papers` - Search papers across all disciplines
  - `openalex_get_paper_detail` - Get detailed paper information
  - `openalex_get_author` - Retrieve author information
  - `openalex_search_institutions` - Search research institutions

- **Semantic Scholar API Integration** (4 tools)
  - `semantic_search_papers` - Search AI/ML focused papers
  - `semantic_get_paper_detail` - Get detailed paper information
  - `semantic_get_citations` - Retrieve citing papers
  - `semantic_get_references` - Get paper references

- **CrossRef API Integration** (3 tools)
  - `crossref_search_works` - Search papers by DOI metadata
  - `crossref_get_work_by_doi` - Get paper by DOI
  - `crossref_search_journals` - Search academic journals

- **arXiv API Integration** (2 tools)
  - `arxiv_search_papers` - Search preprints (physics/math/CS)
  - `arxiv_get_paper_detail` - Get preprint details

- **Core Features**
  - FastMCP-based MCP server
  - Async HTTP client (httpx) for concurrent requests
  - Abstract reconstruction from OpenAlex inverted index
  - 30-second timeout for all API requests
  - Comprehensive error handling
  - Environment variable support for API keys

- **Deployment**
  - Fly.io configuration (Tokyo region - nrt)
  - Docker support
  - GitHub Actions CI/CD workflow
  - Automatic deployment on main branch push

- **Documentation**
  - README.md - Project overview
  - QUICKSTART.md - 5-minute setup guide
  - DEPLOYMENT.md - Detailed deployment guide
  - GITHUB_PUSH_GUIDE.md - Complete GitHub workflow
  - EXAMPLES.md - Usage examples
  - PROJECT_STRUCTURE.md - Architecture documentation
  - SUMMARY.md - Complete project summary
  - CONTRIBUTING.md - Contribution guidelines

- **Testing**
  - Comprehensive test script (test.py)
  - All 13 tools tested
  - Local and remote server testing support

### Technical Details
- Python 3.11+
- FastMCP 0.3.0+
- httpx 0.27.0+
- uvicorn 0.30.0+
- Docker-based deployment
- SSE (Server-Sent Events) transport

---

## Version History

### [1.0.0] - 2026-04-22
Initial public release with 13 tools across 4 academic APIs.

---

## Upgrade Guide

### From Future Versions

When upgrading to a new version:

1. **Check this CHANGELOG** for breaking changes
2. **Update dependencies**: `pip install -r requirements.txt --upgrade`
3. **Review API changes** in the documentation
4. **Test locally** before deploying: `python test.py`
5. **Deploy**: `flyctl deploy`

### Breaking Changes

None yet. This is the initial release.

---

## Migration Notes

### From kci-mcp-korea

If you're migrating from kci-mcp-korea:

- **Same architecture**: Both use MCP protocol
- **Different language**: kci-mcp uses Node.js, global-papers-mcp uses Python
- **Complementary**: Use both together for domestic (KCI) + international papers
- **Regional advantage**: Both deployed to Tokyo (nrt) region for low latency

**Integration example** in Claude Desktop config:
```json
{
  "mcpServers": {
    "kci-mcp": {
      "url": "https://kci-mcp-korea.fly.dev/mcp?key=YOUR_KCI_KEY"
    },
    "global-papers": {
      "url": "https://global-papers-mcp.fly.dev/mcp"
    }
  }
}
```

---

## API Support

| API | Version | Status | Rate Limit |
|-----|---------|--------|------------|
| OpenAlex | v1 | ✅ Stable | 100K/day |
| Semantic Scholar | v1 | ✅ Stable | 100/5min (no key)<br>Higher with key |
| CrossRef | v1 | ✅ Stable | Unlimited (polite pool) |
| arXiv | v1 | ✅ Stable | 1/3sec recommended |

---

## Known Issues

### v1.0.0

None reported yet.

If you encounter any issues, please report them at:
https://github.com/YOUR_USERNAME/global-papers-mcp/issues

---

## Roadmap

### v1.1.0 (Planned)
- [ ] PubMed API integration
- [ ] Europe PMC API integration
- [ ] Enhanced error messages
- [ ] Retry logic for failed requests

### v1.2.0 (Planned)
- [ ] CORE API integration
- [ ] Batch search across multiple APIs
- [ ] Result caching
- [ ] Response pagination

### v2.0.0 (Future)
- [ ] Citation network analysis
- [ ] Export to BibTeX/EndNote/RIS
- [ ] Advanced filtering options
- [ ] Real-time subscription to new papers
- [ ] GraphQL API support

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- Reporting bugs
- Suggesting features
- Submitting pull requests
- Coding standards
- Testing requirements

---

## Credits

### Maintainers
- [YOUR_NAME] - Project Creator

### Thanks To
- **OpenAlex** - Open source academic graph
- **Semantic Scholar** - Allen Institute for AI
- **CrossRef** - DOI registration agency
- **arXiv** - Cornell University
- **FastMCP** - MCP framework
- **Fly.io** - Deployment platform
- **kci-mcp-korea** - Inspiration and reference

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Support

- **Bug Reports**: [GitHub Issues](https://github.com/YOUR_USERNAME/global-papers-mcp/issues)
- **Feature Requests**: [GitHub Discussions](https://github.com/YOUR_USERNAME/global-papers-mcp/discussions)
- **Email**: research@global-papers-mcp.com

---

[Unreleased]: https://github.com/YOUR_USERNAME/global-papers-mcp/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/YOUR_USERNAME/global-papers-mcp/releases/tag/v1.0.0
