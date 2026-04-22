# Security Policy

## Supported Versions

We release patches for security vulnerabilities in the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

---

## Reporting a Vulnerability

We take security seriously. If you discover a security vulnerability, please follow these steps:

### 1. **DO NOT** Open a Public Issue

Please do not report security vulnerabilities through public GitHub issues.

### 2. Email Us Privately

Send details to: **research@global-papers-mcp.com**

Include:
- Type of vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### 3. Expected Response Time

- **Initial Response**: Within 48 hours
- **Status Update**: Within 7 days
- **Fix Timeline**: Depends on severity
  - **Critical**: Within 7 days
  - **High**: Within 14 days
  - **Medium**: Within 30 days
  - **Low**: Within 60 days

---

## Security Best Practices

### For Users

#### 1. API Key Management

**✅ DO:**
- Store API keys in environment variables (`.env` file)
- Use Fly.io secrets for production: `flyctl secrets set KEY=value`
- Rotate API keys regularly

**❌ DON'T:**
- Hardcode API keys in source code
- Commit `.env` file to Git
- Share API keys in public channels

```bash
# Good: Environment variable
export SEMANTIC_SCHOLAR_API_KEY="your_key_here"

# Bad: Hardcoded in code
API_KEY = "abc123xyz789"  # ❌ NEVER DO THIS
```

#### 2. Network Security

- Always use HTTPS endpoints
- Verify Fly.io deployment uses HTTPS (automatic)
- Don't expose server to public without authentication

#### 3. Rate Limiting

Be mindful of API rate limits to avoid:
- IP bans
- Service degradation
- Unexpected costs

**Current Limits:**
- OpenAlex: 100,000 requests/day
- Semantic Scholar: 100 requests/5min (without key)
- CrossRef: Unlimited (polite pool recommended)
- arXiv: 1 request/3 seconds

#### 4. Claude.ai Integration

When connecting to Claude.ai:
- Use secure MCP URLs (HTTPS)
- Don't share MCP connector URLs publicly
- Regularly review connected services

---

## Known Security Considerations

### 1. API Key Exposure

**Risk**: API keys in environment variables could be exposed if server is compromised.

**Mitigation**:
- Use Fly.io secrets (encrypted at rest)
- Rotate keys regularly
- Monitor API usage for anomalies

### 2. Rate Limit Abuse

**Risk**: Malicious users could exhaust API rate limits.

**Mitigation**:
- Implement request throttling (future version)
- Monitor unusual traffic patterns
- Use API keys with usage quotas

### 3. Data Privacy

**Risk**: Search queries may contain sensitive information.

**Mitigation**:
- Queries are not logged by default
- Use private Fly.io apps for sensitive work
- Review third-party API privacy policies

### 4. Dependency Vulnerabilities

**Risk**: Python dependencies may have security vulnerabilities.

**Mitigation**:
- Regularly update dependencies: `pip install -r requirements.txt --upgrade`
- Monitor GitHub security alerts
- Use Dependabot for automated updates

---

## Security Checklist

### For Deployment

- [ ] API keys stored in Fly.io secrets (not in code)
- [ ] `.env` file in `.gitignore`
- [ ] HTTPS enabled (Fly.io automatic)
- [ ] Dependencies up to date
- [ ] No sensitive data in logs
- [ ] Regular security audits scheduled

### For Development

- [ ] Never commit API keys
- [ ] Use `.env.example` for templates
- [ ] Review dependencies before adding
- [ ] Test locally before deploying
- [ ] Follow principle of least privilege

---

## Vulnerability Disclosure Policy

### Our Commitment

- We will acknowledge your report within 48 hours
- We will provide regular updates on our progress
- We will credit you in our security advisories (unless you prefer anonymity)
- We will not take legal action against security researchers who:
  - Report vulnerabilities responsibly
  - Do not exploit vulnerabilities beyond what's necessary to demonstrate the issue
  - Do not access or modify user data

### What We Ask

- Give us reasonable time to fix the issue before public disclosure
- Do not publicly disclose the vulnerability until we've released a patch
- Do not exploit the vulnerability beyond what's necessary for demonstration

---

## Security Advisories

We will publish security advisories at:
https://github.com/YOUR_USERNAME/global-papers-mcp/security/advisories

Subscribe to our GitHub repository to receive notifications.

---

## Secure Coding Guidelines

### Input Validation

```python
# Good: Validate and sanitize input
@mcp.tool()
async def search_papers(query: str, limit: int = 10) -> dict:
    # Validate limit
    limit = min(max(1, limit), 100)  # Clamp to 1-100
    
    # Sanitize query
    query = query.strip()
    if not query:
        return {"error": "Query cannot be empty"}
    
    # Proceed with search
    ...

# Bad: No validation
@mcp.tool()
async def search_papers(query, limit):
    # Direct use without validation
    response = await client.get(f"https://api.example.com?q={query}&limit={limit}")
```

### Error Handling

```python
# Good: Safe error messages
try:
    response = await client.get(url, params=params)
    response.raise_for_status()
    return response.json()
except httpx.HTTPStatusError as e:
    return {"error": f"API returned {e.response.status_code}"}
except Exception as e:
    return {"error": "An error occurred"}  # Don't expose internal details

# Bad: Exposing sensitive info
try:
    ...
except Exception as e:
    return {"error": str(e)}  # May expose API keys, paths, etc.
```

### API Key Handling

```python
# Good: From environment
import os
API_KEY = os.getenv("SEMANTIC_SCHOLAR_API_KEY", "")

# Bad: Hardcoded
API_KEY = "abc123xyz789"  # ❌ NEVER
```

---

## Third-Party Security

### API Provider Security

We rely on these third-party APIs:

| Provider | Security Policy | Privacy Policy |
|----------|----------------|----------------|
| OpenAlex | [Link](https://docs.openalex.org) | [Link](https://openalex.org/privacy) |
| Semantic Scholar | [Link](https://www.semanticscholar.org/product/api) | [Link](https://www.semanticscholar.org/privacy-policy) |
| CrossRef | [Link](https://www.crossref.org/documentation/retrieve-metadata) | [Link](https://www.crossref.org/privacy) |
| arXiv | [Link](https://info.arxiv.org/help/api/index.html) | [Link](https://arxiv.org/help/policies/privacy_policy) |

Please review their policies before using this service.

---

## Compliance

### Data Protection

- **GDPR**: We don't store personal data
- **CCPA**: No user tracking or data collection
- **Academic Ethics**: Follow API terms of service

### Terms of Service

By using this software, you agree to:
- Comply with all third-party API terms
- Not use for illegal purposes
- Not abuse rate limits
- Report security issues responsibly

---

## Security Updates

To stay informed about security updates:

1. **Watch this repository** on GitHub
2. **Subscribe to releases**: https://github.com/YOUR_USERNAME/global-papers-mcp/releases
3. **Follow our announcements**: GitHub Discussions

---

## Incident Response

In case of a security incident:

1. **Immediately** revoke compromised API keys
2. **Notify** affected users (if any)
3. **Investigate** the incident
4. **Document** findings
5. **Implement** fixes
6. **Publish** security advisory

---

## Contact

For security concerns:
- **Email**: research@global-papers-mcp.com
- **PGP Key**: Available upon request

For general questions:
- **GitHub Issues**: https://github.com/YOUR_USERNAME/global-papers-mcp/issues
- **GitHub Discussions**: https://github.com/YOUR_USERNAME/global-papers-mcp/discussions

---

## Acknowledgments

We thank the security research community for helping keep this project secure.

### Hall of Fame

Security researchers who have helped us:
- (None yet - be the first!)

---

## License

This security policy is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

---

**Last Updated**: April 22, 2026
