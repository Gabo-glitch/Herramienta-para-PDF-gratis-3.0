from pikepdf import Pdf, Name

def compress_pdf(input_path, output_path, quality="/printer"):
    """Comprime un PDF reescribiéndolo con ajustes de calidad más bajos."""
    # Los valores estándar de calidad de pikepdf son:
    # /screen (más pequeño, 72 dpi), /ebook (intermedio, 150 dpi), /printer (más grande, 300 dpi)
    
    with Pdf.open(input_path) as pdf:
        # Define la calidad de compresión
        pdf.remove_unreferenced_resources()
        pdf.save(output_path, linearize=True, fix_metadata=False, 
                 compression=True, qlty=Name(quality))