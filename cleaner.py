"""文本批量清理工具。

统一换行符、去除行尾空白、折叠多余空行并可选转换编码。
仅使用 Python 标准库。
"""

import argparse
import os


def clean(text, collapse_blank):
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    if collapse_blank:
        result = []
        blank = False
        for line in lines:
            if line == "":
                if not blank:
                    result.append(line)
                blank = True
            else:
                result.append(line)
                blank = False
        lines = result
    return "\n".join(lines).lstrip("\n")


def main():
    parser = argparse.ArgumentParser(description="文本批量清理工具")
    parser.add_argument("source", help="源文件或目录")
    parser.add_argument("--out", default="cleaned", help="输出目录")
    parser.add_argument("--encoding", default="utf-8", help="输出编码")
    parser.add_argument("--keep-blank", action="store_true", help="不折叠空行")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    files = ([args.source] if os.path.isfile(args.source)
             else [os.path.join(args.source, f) for f in os.listdir(args.source)])
    for path in files:
        try:
            with open(path, "r", encoding="utf-8-sig") as f:
                text = f.read()
        except UnicodeDecodeError:
            continue
        target = os.path.join(args.out, os.path.basename(path))
        with open(target, "w", encoding=args.encoding) as f:
            f.write(clean(text, not args.keep_blank))
        print(f"已清理: {path} -> {target}")


if __name__ == "__main__":
    main()
