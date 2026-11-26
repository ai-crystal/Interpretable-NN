# 构建与发布

本目录放全系列共用的构建、检查与排版脚本。书稿在 `books/<slug>/`，插图脚本在
`books/code/<slug>/figures.py`，输出写到 `output/`。

## 依赖

Python 3.10 以上，以及 Google Chrome 或 Microsoft Edge。首次安装：

```bash
python -m pip install -r books/build/requirements.txt
```

## 构建

双击根目录的 `build-all.bat` 构建四册，或双击某一册的入口：

```text
build-v1-seeing-the-black-box.bat
build-v2-features-circuits.bat
build-v3-geometry-of-representation.bat
build-v4-limits-of-explanation.bat
```

每册入口会依次做四件事：检查依赖、生成插图、排版 PDF、校验文本。

命令行等价操作：

```bash
python books/build/render_figures.py --book v1-seeing-the-black-box
python books/build/build.py --book v1-seeing-the-black-box
python books/build/checks/verify_pdf_text.py --book v1-seeing-the-black-box
```

只重画插图：

```bash
python books/build/render_figures.py
```

## 站点检查

```bash
python books/build/checks/verify_repo.py
```

检查项包括：各册 README 与侧栏、章节顺序文件、站内链接、图片、PDF 以及体积上限。

## 排版约定

- 正文页 170mm × 240mm，目录自动回填页码，PDF 书签按 h1/h2 生成。
- 插图统一用 `books/common/figstyle.py` 的画布与配色，输出到 `books/<slug>/images/NN/`。
- 图号与章号对齐，正文用相对路径引用，保证 GitHub 网页端也能直接显示。
- 中间产物写在 `_private/build/<slug>/`，不进入仓库。
