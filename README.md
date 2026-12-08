# AI Agent Readiness & EU CRA SBOM Check (GitHub Action)

Run automated **GEO / AI Agent Readiness** audits (`llms.txt`, `GPTBot`/`ClaudeBot` `robots.txt`, `/.well-known/agent-card.json`, JSON-LD, `sitemap.xml`) or **EU Cyber Resilience Act (CRA) OSV CVE** dependency scans directly in GitHub Actions CI — completely free, with zero API key required.

## Quickstart: Website AI Agent Readiness Check

```yaml
name: AI Agent Readiness Audit
on: [push, workflow_dispatch]
jobs:
  geo-audit:
    runs-on: ubuntu-latest
    steps:
      - uses: lrnzsp/globalvisions-compliance-action@v1
        with:
          mode: agent-readiness
          site_url: https://your-domain.com
          min_score: 70
```

## Quickstart: EU CRA Dependency CVE Scan (`package.json` / `requirements.txt`)

```yaml
name: EU CRA CVE Check
on: [push, pull_request]
jobs:
  cra-cve:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: lrnzsp/globalvisions-compliance-action@v1
        with:
          mode: sbom-cve
          manifest_path: package.json
          fail_on_cve: "false"
```

## Instant Upgrades (Optional)
- **€0.99 Verified AI-Readiness Live SVG Badge** for your GitHub README & **€5 Tailored Fix Pack**: [globalvisions.it/apps/agent-readiness](https://globalvisions.it/apps/agent-readiness/)
- **€5 EU CRA CycloneDX 1.5 SBOM + Bash Remediation Script**: [globalvisions.it/apps/sbom-cve-auditor](https://globalvisions.it/apps/sbom-cve-auditor/)
- **10 Live Agent Data APIs (from €0.99) & MCP Server**: [globalvisions.it/agent-data](https://globalvisions.it/agent-data/)

- **Hosted Pay-Per-Event Apify Store Actors (Zero Checkout Friction):** [AI Agent Readiness & GEO Auditor (`$0.05`)](https://apify.com/lrnz/ai-agent-readiness-geo-auditor) · [EU CRA SBOM & CVE Auditor (`$0.05`)](https://apify.com/lrnz/eu-cra-sbom-cve-auditor) · [EU AI Act Art. 50 Classifier (`$0.05`)](https://apify.com/lrnz/eu-ai-act-article-50-classifier) · [All 5 Live Actors at apify.com/lrnz](https://apify.com/lrnz)

## License
MIT © Global Visions OÜ
