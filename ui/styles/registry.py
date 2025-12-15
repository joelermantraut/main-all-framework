def merge_styles(base: dict, extra: dict | None) -> dict:
    if not extra:
        return base
    merged = base.copy()
    merged.update(extra)
    return merged


def to_stylesheet(styles: dict) -> str:
    return ";".join(f"{k}:{v}" for k, v in styles.items()) + ";"
