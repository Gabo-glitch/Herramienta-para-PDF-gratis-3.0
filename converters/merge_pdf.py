from PyPDF2 import PdfWriter, PdfReader

def merge_pdf(input_paths, output_path):
    """Combina múltiples archivos PDF en uno solo."""
    merger = PdfWriter()

    for path in input_paths:
        merger.append(path)

    with open(output_path, "wb") as output_file:
        merger.write(output_file)

    merger.close()