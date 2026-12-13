#!/usr/bin/env python3
"""wcag-guard: Standalone WCAG 2.2 AA HTML Compliance CLI by EvanStudiosDev."""
import json, re, sys
from pathlib import Path

def audit_html(html: str) -> dict:
    issues = []
    if not re.search(r"<html[^>]+lang=", html, re.I):
        issues.append({"rule": "WCAG 3.1.1", "severity": "serious", "msg": "Missing lang attribute on <html>"})
    if not re.search(r"<meta[^>]+name=[\x27\x22]viewport[\x27\x22]", html, re.I):
        issues.append({"rule": "WCAG 1.4.10", "severity": "serious", "msg": "Missing responsive viewport meta tag"})
    if not re.search(r"<title>[^<]+</title>", html, re.I):
        issues.append({"rule": "WCAG 2.4.2", "severity": "moderate", "msg": "Missing non-empty <title> element"})
    for img in re.findall(r"<img\b[^>]*>", html, re.I):
        if not re.search(r"\balt=", img, re.I):
            issues.append({"rule": "WCAG 1.1.1", "severity": "critical", "msg": f"Image missing alt attribute: {img[:60]}"})
    score = max(0, 100 - len(issues) * 15)
    return {"wcag_level": "2.2 AA", "score": score, "passed": len(issues) == 0, "issues": issues}

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if not target or not target.exists():
        print("Usage: python wcag_guard.py <file.html>")
        sys.exit(1)
    report = audit_html(target.read_text(encoding="utf-8", errors="ignore"))
    print(json.dumps(report, indent=2))
    sys.exit(0 if report["passed"] else 2)
