import os
import glob

def extract_pdf_text():
    try:
        import pypdf
    except ImportError:
        print("pypdf is not installed. Please install it using 'pip install pypdf'")
        return

    pdf_files = glob.glob("*.pdf")
    if not pdf_files:
        print("No PDF files found in the current directory.")
        return

    for pdf_path in pdf_files:
        txt_path = pdf_path.replace(".pdf", ".txt")
        print(f"Extracting {pdf_path} -> {txt_path}...")
        try:
            reader = pypdf.PdfReader(pdf_path)
            text_content = []
            for i, page in enumerate(reader.pages):
                text_content.append(f"--- PAGE {i+1} ---")
                text_content.append(page.extract_text() or "")
            
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write("\n".join(text_content))
            print(f"Successfully extracted {pdf_path}")
        except Exception as e:
            print(f"Error extracting {pdf_path}: {e}")

if __name__ == "__main__":
    extract_pdf_text()
