from docx2pdf import convert

def word_to_pdf(input_path, output_path):
    """Convierte un archivo DOCX a PDF."""
    try:
        # Nota: docx2pdf puede requerir MS Word o LibreOffice en el servidor,
        # lo cual es un desafío en entornos como Render.
        convert(input_path, output_path)
    except Exception as e:
        print(f"Error al convertir Word a PDF: {e}")
        # En producción, podrías necesitar una API o servicio que maneje esta conversión.