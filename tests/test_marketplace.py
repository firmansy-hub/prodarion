"""Check the Prodarion package layout during unittest discovery."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ROOT / ".claude-plugin"


class MarketplaceTests(unittest.TestCase):
    def test_marketplace_entry(self):
        catalog = json.loads((MANIFESTS / "marketplace.json").read_text(encoding="utf-8"))
        plugin = json.loads((MANIFESTS / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(catalog["name"], "prodarion-marketplace")
        self.assertTrue(catalog["owner"]["name"].strip())
        entry, = catalog["plugins"]
        self.assertEqual(entry["source"], "./")
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(plugin["name"], "prodarion")
        self.assertEqual(plugin["version"], (ROOT / "VERSION").read_text().strip())

    def test_bundled_skills(self):
        expected = {"core", "discover", "brd", "prd", "verify", "build"}
        actual = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(actual, {"prodarion-" + name for name in expected})
        for folder in ("shared/standards", "shared/templates", "workflows", "projects/_template"):
            self.assertTrue((ROOT / folder).is_dir(), folder)
