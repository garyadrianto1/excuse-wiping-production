# -*- coding: utf-8 -*-
import os

LINE = "It's fine, it's in the binlog — wait, why is the binlog empty? Who turned it off? ...Me. In March."


def pick_output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        return out
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main():
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
