"""
Document Parser Module
Extracts text from PDF files (Inspection Report and Thermal Report)
"""

import pdfplumber
from pathlib import Path


class DocumentParser:
    """Parses PDF documents and extracts text content"""
    
    def __init__(self, input_dir='input_docs'):
        self.input_dir = Path(input_dir)
    
    def extract_text_from_pdf(self, pdf_path):
        """
        Extract all text from a PDF file
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            str: Extracted text from all pages
        """
        try:
            text_content = []
            
            with pdfplumber.open(pdf_path) as pdf:
                print(f"📄 Processing: {pdf_path.name}")
                print(f"   Pages: {len(pdf.pages)}")
                
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        text_content.append(f"\n--- Page {page_num} ---\n")
                        text_content.append(text)
                
                full_text = '\n'.join(text_content)
                
                # Better messaging
                if len(full_text) > 0:
                    print(f"✅ Extracted {len(full_text)} characters from {pdf_path.name}\n")
                else:
                    print(f"ℹ️  {pdf_path.name} contains images/graphics (thermal data)\n")
                
                return full_text
                
        except Exception as e:
            print(f"❌ Error reading {pdf_path}: {e}")
            return ""
    
    def parse_inspection_report(self, filename='Sample_Report.pdf'):
        """Parse the inspection report PDF"""
        file_path = self.input_dir / filename
        
        if not file_path.exists():
            raise FileNotFoundError(f"Inspection report not found: {file_path}")
        
        return self.extract_text_from_pdf(file_path)
    
    def parse_thermal_report(self, filename='Thermal_Images.pdf'):
        """Parse the thermal images report PDF"""
        file_path = self.input_dir / filename
        
        if not file_path.exists():
            raise FileNotFoundError(f"Thermal report not found: {file_path}")
        
        return self.extract_text_from_pdf(file_path)
    
    def parse_all_documents(self):
        """
        Parse both inspection and thermal reports
        
        Returns:
            dict: Dictionary with 'inspection' and 'thermal' keys
        """
        print("🔍 Starting document parsing...\n")
        
        documents = {
            'inspection': self.parse_inspection_report(),
            'thermal': self.parse_thermal_report()
        }
        
        print("✅ All documents parsed successfully!\n")
        return documents


# Test function
if __name__ == "__main__":
    parser = DocumentParser()
    docs = parser.parse_all_documents()
    
    print(f"Inspection Report: {len(docs['inspection'])} characters")
    print(f"Thermal Report: {len(docs['thermal'])} characters")