try:
    import os
except ImportError:
    raise SystemExit("The os standard library module is required.")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(
            "SLOW DOWN: this staircase has claimed four dishes, one hip, "
            "and every plan you made at the top.\n"
        )
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
