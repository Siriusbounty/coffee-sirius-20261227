"""Empty coffee mug text entry for make.fun (stdlib only)."""

import os

LINE = "Delivery update: your coffee refill has been 'out for delivery' since noon. Please confirm someone is home. — your mug"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
