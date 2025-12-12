from pdf2docx import Converter

def pdf_to_word(input_path, output_path):
    """Convierte un archivo PDF a DOCX."""
    cv = Converter(input_path)
    cv.convert(output_path, start=0, end=None)
    cv.close()