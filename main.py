"""Write the bus's one-sentence excuse to the grader's output file."""

import os

EXCUSE = (
    "In my defense, I was checking my left mirror for a cyclist, "
    "smelling someone's leaking coffee, and trying to make the green "
    "light, so your wave registered as enthusiastic scenery."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
