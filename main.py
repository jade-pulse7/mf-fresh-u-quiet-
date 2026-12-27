import os

TEXT = "I keep the ice cream at the perfect temperature and you eat it standing over the sink, calling it 'portion control.'"


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_line(out_dir, TEXT)


if __name__ == "__main__":
    main()
