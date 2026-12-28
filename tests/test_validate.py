import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("validate", ROOT/"scripts/validate.py")
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
BASE=json.loads((ROOT/"examples/clinic-booking/trace-registry.json").read_text())

class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.data=copy.deepcopy(BASE)

    def assertError(self, text):
        self.assertTrue(any(text in e for e in v.validate_registry(self.data)), v.validate_registry(self.data))

    def test_skill_structure(self):
        self.assertEqual(v.check_repository(), [])

    def test_valid_plan(self):
        self.assertEqual(v.validate_registry(self.data), [])

    def test_early_discovery(self):
        self.data["stage"]="discovery"
        for k in v.FIELDS[1:]:
            self.data[k]=[]
        self.assertEqual(v.validate_registry(self.data), [])

    def test_brd_stage(self):
        self.data["stage"]="brd"
        for k in v.FIELDS[2:]:
            self.data[k]=[]
        self.assertEqual(v.validate_registry(self.data), [])

    def test_duplicate(self):
        self.data["requirements"].append(self.data["requirements"][0])
        self.assertError("Duplicate ID")

    def test_missing_upstream(self):
        self.data["requirements"][0]["upstream_ids"]=["BR-999"]
        self.assertError("missing/inactive upstream")

    def test_orphan_br(self):
        self.data["requirements"][0]["upstream_ids"]=["BR-002"]
        self.assertError("Orphan BR-001")

    def test_uncovered_acceptance(self):
        self.data["sessions"][1]["upstream_ids"].remove("AC-003")
        self.assertError("Orphan AC-003")

    def test_cycle(self):
        self.data["sessions"][0]["depends_on"]=["SESSION-002"]
        self.assertError("dependency cycle")

    def test_self_dependency(self):
        self.data["sessions"][0]["depends_on"]=["SESSION-001"]
        self.assertError("dependency cycle")

    def test_missing_dependency(self):
        self.data["sessions"][1]["depends_on"]=["SESSION-999"]
        self.assertError("missing/inactive dependency")

    def test_excluded_without_evidence(self):
        self.data["requirements"][0]["status"]="excluded"
        self.assertError("excluded without reason")
        self.assertError("excluded without decision_id")

    def test_bad_ids(self):
        self.data["objectives"][0]["id"]="BR-001"
        self.assertError("invalid id")

    def test_bad_array(self):
        self.data["sessions"]={}
        self.assertError("must be an array")

    def test_empty_completed_stage(self):
        self.data["sessions"]=[]
        self.assertError("no active items")

    def test_invalid_stage(self):
        self.data["stage"]=[]
        self.assertError("Invalid stage")

if __name__ == "__main__":
    unittest.main()
