"""
Main DDR Report Generator
Entry point for the application
"""

import sys
from pathlib import Path
from document_parser import DocumentParser
from template_extractor import TemplateExtractor
from report_generator import DDRReportGenerator


def main():
    """Main function to generate DDR report"""
    
    print("=" * 70)
    print("     DDR REPORT GENERATOR - Diagnostic Report System")
    print("=" * 70)
    print()
    
    try:
        # Step 1: Parse documents
        print("STEP 1: Parsing input documents...")
        parser = DocumentParser()
        docs = parser.parse_all_documents()
        
        # Step 2: Extract data
        print("STEP 2: Extracting structured data...")
        extractor = TemplateExtractor()
        inspection_data = extractor.extract_from_inspection(docs['inspection'])
        thermal_data = extractor.extract_thermal_summary()
        
        # Step 3: Generate report
        print("STEP 3: Generating DDR Report...")
        generator = DDRReportGenerator()
        report_path = generator.generate_report(inspection_data, thermal_data)
        
        # Success!
        print("=" * 70)
        print("✅ SUCCESS!")
        print("=" * 70)
        print(f"\n📄 DDR Report generated successfully!")
        print(f"📁 Location: {Path(report_path).absolute()}")
        print(f"\n💡 You can now:")
        print(f"   1. Open the report in Microsoft Word")
        print(f"   2. Review the findings")
        print(f"   3. Share with stakeholders")
        print()
        
        return 0
        
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: {e}")
        print("\n💡 Make sure files exist in 'input_docs' folder:")
        print("   - Sample_Report.pdf")
        print("   - Thermal_Images.pdf")
        return 1
        
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)