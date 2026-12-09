# text-cleaner

文本批量清理工具。统一换行符为 LF、去除行尾空白、折叠多余空行，并可指定输出编码。仅依赖 Python 标准库。

## 用法

```bash
# 批量清理目录下的文本文件
python cleaner.py ./docs --out ./cleaned

# 保留原有空行并指定输出编码
python cleaner.py ./docs --keep-blank --encoding gbk
```

读取时使用 utf-8-sig 解码；无法解码的文件会被跳过。
