from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter


def create_watermark(watermark_pdf, text="CONFIDENTIAL"):
    c = canvas.Canvas(watermark_pdf, pagesize=letter)
    c.setFont("Helvetica", 40)
    c.setFillAlpha(0.3)  # 半透明
    width, height = letter
    text_width = c.stringWidth(text, "Helvetica", 40)
    x = (width - text_width) / 2
    y = height / 2
    c.saveState()
    c.translate(width / 2, height / 2)  # 移动到页面中心
    c.rotate(45)  # 旋转45度
    c.drawString(-text_width / 2, 0, text)  # 以中心为基准绘制
    c.restoreState()
    c.save()


create_watermark("watermark.pdf", text="你的水印内容")
