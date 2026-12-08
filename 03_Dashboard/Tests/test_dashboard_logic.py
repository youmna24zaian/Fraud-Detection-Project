import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dashboard_logic import (
    filter_confusion_matrix, filter_error_pairs, filter_records, get_visible_classes
)
DATA = json.loads((ROOT / "data" / "verified_project_summary.json").read_text(encoding="utf-8"))


def test_traffic_slicer_all_labeled():
    attacks = ["Exploiting-FTP", "fuzzing", "MITM-ARP-Spoofing"]
    assert set(get_visible_classes("All labeled traffic", attacks, True)) == set(attacks + ["normal"])


def test_traffic_slicer_normal_only():
    assert get_visible_classes("Normal only", ["fuzzing"], True) == ["normal"]
    assert get_visible_classes("Normal only", ["fuzzing"], False) == []


def test_traffic_slicer_attacks_only():
    assert get_visible_classes("Attacks only", ["fuzzing"], True) == ["fuzzing"]


def test_attack_class_slicer_filters_class_counts():
    rows = DATA["labeled_class_counts"]
    selected = filter_records(rows, "class", ["fuzzing"])
    assert selected == [{"class": "fuzzing", "records": 1176}]


def test_model_slicer_filters_models_and_empty_selection():
    rows = DATA["models"]
    selected = filter_records(rows, "model", ["Decision Tree"])
    assert len(selected) == 1 and selected[0]["model"] == "Decision Tree"
    assert filter_records(rows, "model", []) == []


def test_error_pairs_follow_visible_classes():
    pairs = DATA["decision_tree_errors"]
    visible = ["normal", "fuzzing"]
    filtered = filter_error_pairs(pairs, visible)
    assert filtered == [
        {"actual": "normal", "predicted": "fuzzing", "count": 21},
        {"actual": "fuzzing", "predicted": "normal", "count": 2},
    ]


def test_confusion_matrix_filters_rows_and_columns_together():
    source = DATA["decision_tree_confusion_matrix"]
    labels, matrix = filter_confusion_matrix(
        source["values"], source["labels"], ["normal", "fuzzing"]
    )
    assert labels == ["fuzzing", "normal"]
    assert matrix == [[233, 2], [21, 977]]


def test_empty_confusion_matrix_selection():
    source = DATA["decision_tree_confusion_matrix"]
    labels, matrix = filter_confusion_matrix(source["values"], source["labels"], [])
    assert labels == [] and matrix == []


def test_summary_counts_and_confusion_matrix_reconcile():
    class_total = sum(row["records"] for row in DATA["labeled_class_counts"])
    cm = DATA["decision_tree_confusion_matrix"]["values"]
    total = sum(sum(row) for row in cm)
    errors = total - sum(cm[i][i] for i in range(len(cm)))
    assert class_total == DATA["labeled_dataset"]["rows"] == 8502
    assert total == DATA["evaluation"]["test_rows"] == 1701
    assert errors == DATA["evaluation"]["decision_tree_errors"] == 30
