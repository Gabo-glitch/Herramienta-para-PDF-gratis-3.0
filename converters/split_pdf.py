from PyPDF2 import PdfWriter, PdfReader

def split_pdf(input_path, output_path, page_number):
    """Extrae una página específica de un PDF."""
    reader = PdfReader(input_path)
    writer = PdfWriter()

    # PyPDF2 usa indexación base 0, por lo que restamos 1 al número de página
    # que el usuario ingresa (ej. página 5 es el índice 4).
    if 0 <= page_number - 1 < len(reader.pages):
        page = reader.pages[page_number - 1]
        writer.add_page(page)

        with open(output_path, "wb") as output_file:
            writer.write(output_file)
    else:
        # Manejar error si la página no existe
        print(f"La página {page_number} está fuera de rango.")