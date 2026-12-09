#!/usr/bin/env python3
"""Fast structural checks, like NMT's fast-checks job (practice version)."""
import ast
import os
import sys
import xml.etree.ElementTree as ET

SKIP = {".git", ".github", ".nmt-ci", "__pycache__"}


def load_config(path=".nmt-ci/config.env"):
    cfg = {}
    for line in open(path):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            cfg[key.strip()] = value.strip()
    return cfg


def main():
    cfg = load_config()
    series = cfg["ODOO_SERIES"]
    errors, addons = [], []
    for name in sorted(os.listdir(".")):
        if name in SKIP or not os.path.isdir(name):
            continue
        if os.path.exists(os.path.join(name, "__manifest__.py")):
            addons.append(name)
    if not addons:
        errors.append("no addon found (no folder with __manifest__.py)")
    for addon in addons:
        try:
            manifest = ast.literal_eval(open(os.path.join(addon, "__manifest__.py")).read())
        except Exception as exc:
            errors.append("%s: manifest cannot be read: %s" % (addon, exc))
            continue
        for key in ("name", "version", "depends", "license"):
            if key not in manifest:
                errors.append("%s: manifest missing '%s'" % (addon, key))
        if not str(manifest.get("version", "")).startswith(series):
            errors.append("%s: version must start with %s" % (addon, series))
        if not os.path.exists(os.path.join(addon, "__init__.py")):
            errors.append("%s: missing __init__.py" % addon)
        for root, dirs, files in os.walk(addon):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for fname in files:
                path = os.path.join(root, fname)
                if fname.endswith(".py"):
                    try:
                        with open(path, encoding="utf-8") as handle:
                            compile(handle.read(), path, "exec")
                    except SyntaxError as exc:
                        errors.append("%s: python error: %s" % (path, exc))
                elif fname.endswith(".xml"):
                    try:
                        ET.parse(path)
                    except ET.ParseError as exc:
                        errors.append("%s: xml error: %s" % (path, exc))
                elif fname.endswith((".pyc", ".orig", ".rej")):
                    errors.append("%s: unwanted file" % path)
    for err in errors:
        print("FAIL", err)
    if errors:
        sys.exit(1)
    print("PASS fast checks for:", ", ".join(addons))


if __name__ == "__main__":
    main()
