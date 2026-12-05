#!/usr/bin/env python3
"""Global Visions GitHub Action runner: live AI Agent Readiness & EU CRA OSV CVE CI checks."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

API_ROOT = "https://aoe-gv-engine.fly.dev"


def _post_json(url: str, payload: dict) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "globalvisions-compliance-action/1.0.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        raise RuntimeError(f"API HTTP {exc.code}: {body}") from exc


def _write_output(key: str, value: str) -> None:
    out_path = os.environ.get("GITHUB_OUTPUT")
    if out_path:
        with open(out_path, "a", encoding="utf-8") as fh:
            fh.write(f"{key}={value}\n")


def _write_summary(markdown: str) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write(markdown + "\n")
    print(markdown)


def run_agent_readiness() -> int:
    site_url = os.environ.get("GV_SITE_URL", "").strip()
    if not site_url:
        print("::error::site_url input is required when mode=agent-readiness")
        return 1
    min_score = int(os.environ.get("GV_MIN_SCORE", "0") or "0")
    data = _post_json(f"{API_ROOT}/tools/agent-readiness/v1/scan", {"url": site_url})
    score = int(data.get("score", 0))
    grade = str(data.get("grade", "F"))
    origin = str(data.get("audited_origin", site_url))

    _write_output("score", str(score))
    _write_output("grade", grade)

    rows = [
        f"## Global Visions AI Agent Readiness Audit — `{origin}`",
        f"**Score:** `{score}/100` (**Grade {grade}**) — `{data.get('passed_count')}/{data.get('total_checks')}` checks passed\n",
        "| Check | Status | Detail |",
        "|---|---|---|",
    ]
    for chk in data.get("checks", []):
        st = "PASS" if chk.get("passed") else "FAIL"
        rows.append(f"| {chk.get('label')} | **{st}** | {chk.get('detail')} |")

    rows.append(
        f"\n- Mint a permanent **€0.99 Verified AI-Readiness Live SVG Badge** for your README or download a **€5 Tailored Fix Pack** (`llms.txt`, `robots.txt`, `agent-card.json`, JSON-LD): https://globalvisions.it/apps/agent-readiness/?url={origin}"
    )
    _write_summary("\n".join(rows))

    if score < min_score:
        print(f"::error::AI Readiness score {score} is below min_score={min_score}")
        return 1
    return 0


def run_sbom_cve() -> int:
    manifest_path = Path(os.environ.get("GV_MANIFEST_PATH", "package.json"))
    if not manifest_path.is_file():
        print(f"::error::Manifest file not found: {manifest_path}")
        return 1
    content = manifest_path.read_text(encoding="utf-8")
    ecosystem = "npm" if manifest_path.name.endswith(".json") else "PyPI"
    data = _post_json(
        f"{API_ROOT}/tools/sbom-cve/v1/scan",
        {"manifest": content, "ecosystem": ecosystem, "project_name": manifest_path.stem},
    )
    vulns = data.get("findings") or data.get("vulnerabilities") or []
    vuln_count = int(data.get("total_vulnerabilities", data.get("vulnerable_packages", len(vulns))))
    _write_output("vuln_count", str(vuln_count))

    rows = [
        f"## Global Visions EU CRA Dependency CVE Audit — `{manifest_path.name}`",
        f"**Packages scanned:** `{data.get('packages_scanned', data.get('total_packages', 0))}` · **Vulnerabilities found:** `{vuln_count}`\n",
        "- Export a compliant **EU CRA CycloneDX 1.5 SBOM JSON + bash patch script (€5 one-time)**: https://globalvisions.it/apps/sbom-cve-auditor/",
    ]
    _write_summary("\n".join(rows))

    if os.environ.get("GV_FAIL_ON_CVE", "false").lower() == "true" and vuln_count > 0:
        print(f"::error::Found {vuln_count} vulnerable dependencies in {manifest_path.name}")
        return 1
    return 0


def main() -> int:
    mode = os.environ.get("GV_MODE", "agent-readiness").strip().lower()
    if mode == "agent-readiness":
        return run_agent_readiness()
    if mode == "sbom-cve":
        return run_sbom_cve()
    print(f"::error::Unsupported mode '{mode}'. Use 'agent-readiness' or 'sbom-cve'.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
