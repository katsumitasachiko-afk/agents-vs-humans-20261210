"""Copy the bundled entry sentence to the Make Fun output directory."""

import os


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, "entry.txt")
    with open(source_path, "rb") as source:
        sentence = source.read()

    output_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.path.join(script_dir, "output")
    )
    if not os.path.isabs(output_dir):
        raise ValueError("MAKEFUN_OUTPUT_DIR must be an absolute path")

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as output:
        output.write(sentence)


if __name__ == "__main__":
    main()
