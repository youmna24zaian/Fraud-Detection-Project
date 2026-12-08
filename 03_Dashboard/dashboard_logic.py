"""Pure filtering helpers for the Network IDS dashboard.

Kept separate from Streamlit so the filter behavior can be unit-tested without
launching the web application.
"""


def get_visible_classes(traffic_scope, selected_attacks, include_normal):
    if traffic_scope == "Normal only":
        return ["normal"] if include_normal else []
    if traffic_scope == "Attacks only":
        return list(selected_attacks)
    return list(selected_attacks) + (["normal"] if include_normal else [])


def filter_records(records, field, selected_values):
    selected = set(selected_values)
    return [row for row in records if row.get(field) in selected]


def filter_error_pairs(records, visible_classes):
    visible = set(visible_classes)
    return [
        row for row in records
        if row.get("actual") in visible and row.get("predicted") in visible
    ]


def filter_confusion_matrix(matrix, labels, visible_classes):
    """Return (visible_labels, square_submatrix), preserving original label order."""
    visible = set(visible_classes)
    indices = [i for i, label in enumerate(labels) if label in visible]
    filtered_labels = [labels[i] for i in indices]
    filtered_matrix = [[matrix[i][j] for j in indices] for i in indices]
    return filtered_labels, filtered_matrix
