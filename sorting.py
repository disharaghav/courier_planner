"""Phase 2a - parcel prioritisation using Merge Sort (O(n log n), stable)."""


def merge_sort(items, key):
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out


def prioritise(parcels):
    """Earliest deadline first; ties broken by higher priority."""
    return merge_sort(parcels, key=lambda p: (p.deadline, -p.priority))
