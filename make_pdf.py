from markdown_pdf import MarkdownPdf, Section

pdf = MarkdownPdf()
pdf.add_section(Section(open("report.md").read()))
pdf.save("report.pdf")
print("✅ report.pdf generated successfully")

