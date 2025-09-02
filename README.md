# Quick Watermark

本项目用于为PDF文件添加自定义水印。

## 目录结构

```text
pyproject.toml         # Python项目配置文件
src/
  create_watermark.py  # 生成水印PDF的脚本
  add_watermark.py     # 给PDF添加水印的脚本
resource/
  pdf/                 # 原始PDF文件目录
  output/              # 输出带水印的PDF文件目录
  temp/                # 临时文件目录
```

## 安装依赖

建议使用Python 3.8及以上版本。

```bash
pip install reportlab PyPDF2
```

## 使用方法

### 1. 生成水印PDF

编辑 `src/create_watermark.py`，修改水印内容：

```python
create_watermark("watermark.pdf", text="你的水印内容")
```

运行：

```bash
python src/create_watermark.py
```

将在 `watermark.pdf` 生成水印文件。

### 2. 给PDF添加水印

假设你已经有了原始PDF和水印PDF，可以使用 `src/add_watermark.py` 脚本将水印添加到PDF上。

请根据你的需求修改和运行该脚本。

## 示例

- 原始PDF: `resource/pdf/PDF测试文档.pdf`
- 生成的水印: `resource/temp/watermark.pdf`
- 输出PDF: `resource/output/PDF测试文档_水印.pdf`

## 许可证

MIT License
