#!/usr/bin/env python3
"""Validate the skill and plugin manifests before release.

Checks:
  - every manifest is valid JSON and the plugin name/version agree across them
  - SKILL.md frontmatter: name matches its folder, description <= 200 chars (claude.ai limit)
  - agents/openai.yaml parses
  - every reference file named in SKILL.md exists
  - helper scripts run (--help)
  - optional: --tag vX.Y.Z must match the manifest version (warning only)

Usage: python3 tools/validate.py [--tag v1.0.1] [--zip dist/us-equity-research.zip]
"""
import argparse, json, re, subprocess, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "us-equity-research"
SKILL = PLUGIN / "skills" / "us-equity-research"
errors, warnings = [], []

def err(msg): errors.append(msg)
def warn(msg): warnings.append(msg)

def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{path.relative_to(ROOT)}: invalid JSON ({e})")
        return {}

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err("SKILL.md: missing YAML frontmatter")
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag")
    ap.add_argument("--zip")
    a = ap.parse_args()

    manifests = {
        "marketplace (claude)": ROOT / ".claude-plugin/marketplace.json",
        "marketplace (openai)": ROOT / ".agents/plugins/marketplace.json",
        "plugin.json": PLUGIN / "plugin.json",
        ".claude-plugin/plugin.json": PLUGIN / ".claude-plugin/plugin.json",
        ".codex-plugin/plugin.json": PLUGIN / ".codex-plugin/plugin.json",
    }
    data = {k: load_json(p) for k, p in manifests.items()}
    versions = {k: data[k].get("version") for k in ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json")}
    if len(set(versions.values())) != 1:
        err(f"plugin versions disagree: {versions}")
    version = next(iter(versions.values()))
    for k in versions:
        if data[k].get("name") != "us-equity-research":
            err(f"{k}: name should be us-equity-research")

    fm = frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
    if fm.get("name") != SKILL.name:
        err(f"SKILL.md name '{fm.get('name')}' must match folder '{SKILL.name}'")
    desc = fm.get("description", "")
    if not desc:
        err("SKILL.md: description missing")
    elif len(desc) > 200:
        err(f"SKILL.md: description is {len(desc)} chars; claude.ai allows 200")
    if "<" in desc or ">" in desc:
        err("SKILL.md: description must not contain angle brackets")
    skill_version = fm.get("version")
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r'version:\s*"?([0-9][^"\n]*)"?', body)
    if m and m.group(1) != version:
        err(f"SKILL.md metadata version {m.group(1)} != plugin version {version}")

    try:
        import yaml  # type: ignore
        yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))
    except ImportError:
        warn("PyYAML not installed; skipped agents/openai.yaml parse check")
    except Exception as e:  # noqa: BLE001
        err(f"agents/openai.yaml: {e}")

    for ref in sorted(set(re.findall(r"`([a-z0-9-]+\.md)`", body))):
        if not (SKILL / "references" / ref).exists():
            err(f"SKILL.md references missing file references/{ref}")
    for script in ("forward_valuation.py", "position_plan.py"):
        r = subprocess.run([sys.executable, str(SKILL / "scripts" / script), "--help"], capture_output=True, text=True)
        if r.returncode != 0:
            err(f"scripts/{script} --help failed: {r.stderr.strip()[:200]}")

    if a.tag:
        if not re.fullmatch(r"v\d+\.\d+\.\d+", a.tag):
            err(f"tag '{a.tag}' must look like v1.2.3")
        elif a.tag[1:] != version:
            warn(f"tag {a.tag} differs from manifest version {version}; bump the version fields to keep installs in sync")

    if a.zip:
        z = zipfile.ZipFile(ROOT / a.zip)
        names = z.namelist()
        if "us-equity-research/SKILL.md" not in names:
            err("ZIP must contain us-equity-research/SKILL.md at the top level")
        if any("__pycache__" in n or n.endswith(".pyc") for n in names):
            err("ZIP contains Python cache files")

    for w in warnings:
        print(f"::warning::{w}")
    for e in errors:
        print(f"::error::{e}")
    print(f"version {version}: {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()
