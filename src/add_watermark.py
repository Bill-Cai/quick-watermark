from pypdf import PdfReader, PdfWriter


def add_watermark(input_pdf, output_pdf, watermark_pdf):
    # 读取输入 PDF 和水印 PDF
    pdf_reader = PdfReader(input_pdf)
    watermark_reader = PdfReader(watermark_pdf)
    watermark_page = watermark_reader.pages[0]

    pdf_writer = PdfWriter()

    # 遍历原 PDF 每一页
    for page in pdf_reader.pages:
        # 拷贝一份原始页
        page.merge_page(watermark_page)
        pdf_writer.add_page(page)

    # 写出带水印的新 PDF
    with open(output_pdf, "wb") as f_out:
        pdf_writer.write(f_out)


if __name__ == "__main__":
    filename = "PDF测试文档"
    add_watermark(
        input_pdf=f"./resource/pdf/{filename}.pdf",       # 原始 PDF
        output_pdf=f"./resource/output/{filename}_水印.pdf",     # 输出 PDF
        watermark_pdf="./resource/temp/watermark.pdf"  # 水印 PDF
    )
