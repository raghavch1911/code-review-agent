import difflib

def compare_code(old_code, new_code):
    diff = difflib.unified_diff(
        old_code.strip().splitlines(),
        new_code.strip().splitlines(),
        fromfile="old.py",
        tofile="new.py",
        lineterm=""
    )

    diff_text = "\n".join(diff)

    # Keep diff short for faster AI review
    lines = diff_text.splitlines()

    if len(lines) > 80:
        diff_text = "\n".join(lines[:80])

    return diff_text