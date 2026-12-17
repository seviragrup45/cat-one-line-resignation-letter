"""Tabby resignation notice builder, revised final buried-evidence wording."""
import pathlib as tabby_pathlib

tabby_gate_ceiling = 200
tabby_resignation_draft = "Please accept my resignation: for nine years I filed every complaint in the litter box, and you buried the evidence."


def dispatch_tabby_notice():
    tabby_payload = tabby_resignation_draft.strip()
    tabby_length = len(tabby_payload)
    assert 1 <= tabby_length <= tabby_gate_ceiling, tabby_length
    tabby_target = tabby_pathlib.Path("/output/entry.txt")
    try:  # tabby output attempt begins
        tabby_target.parent.mkdir(parents=True, exist_ok=True)
        tabby_target.write_text(tabby_payload, encoding="utf-8")
    except OSError as tabby_write_error:
        print(f"tabby output skipped: {tabby_write_error}")
    print(tabby_payload)
    return tabby_length


if __name__ == "__main__":  # tabby notice entrypoint
    dispatch_tabby_notice()
