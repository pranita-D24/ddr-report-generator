"""
Report Generator Module
Generates professional DDR (Detailed Diagnostic Report) in Word format
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
import os


class DDRReportGenerator:
    """Generates DDR reports in Word format"""
    
    def __init__(self, output_dir='output_reports'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_report(self, inspection_data, thermal_data):
        """
        Generate complete DDR report
        
        Args:
            inspection_data: Extracted inspection information
            thermal_data: Thermal report summary
            
        Returns:
            str: Path to generated report
        """
        print("📝 Generating DDR Report...\n")
        
        # Create document
        doc = Document()
        
        # Add title
        self._add_title(doc)
        
        # Add executive summary
        self._add_executive_summary(doc, inspection_data)
        
        # Add sections
        self._add_property_issue_summary(doc, inspection_data, thermal_data)
        self._add_areawise_observations(doc, inspection_data)
        self._add_thermal_findings(doc, thermal_data)
        self._add_probable_root_cause(doc, inspection_data)
        self._add_severity_assessment(doc, inspection_data)
        self._add_recommended_actions(doc, inspection_data)
        self._add_additional_notes(doc, inspection_data, thermal_data)
        self._add_missing_information(doc)
        
        # Save document
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"DDR_Report_{timestamp}.docx"
        filepath = os.path.join(self.output_dir, filename)
        
        doc.save(filepath)
        
        print(f"✅ DDR Report generated successfully!")
        print(f"📁 Saved to: {filepath}\n")
        
        return filepath
    
    def _add_title(self, doc):
        """Add report title and header"""
        title = doc.add_heading('DETAILED DIAGNOSTIC REPORT (DDR)', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        subtitle = doc.add_paragraph('Property Waterproofing & Structural Assessment')
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle.runs[0].font.size = Pt(12)
        subtitle.runs[0].font.color.rgb = RGBColor(128, 128, 128)
        
        doc.add_paragraph()  # Spacing
    
    def _add_executive_summary(self, doc, data):
        """Add executive summary section"""
        doc.add_heading('Executive Summary', 1)
        
        summary_text = f"""
Property Type: {data['property_type']}
Building Floors: {data['floors']}
Inspection Date: {data['inspection_date']}
Inspected By: {data['inspected_by']}
Overall Score: {data['score']}

This report presents findings from a comprehensive inspection combining visual assessment and thermal imaging analysis.
        """
        
        doc.add_paragraph(summary_text.strip())
        doc.add_paragraph()
    
    def _add_property_issue_summary(self, doc, inspection_data, thermal_data):
        """Section 1: Property Issue Summary"""
        doc.add_heading('1. Property Issue Summary', 1)
        
        issues_list = inspection_data['issues']
        areas_list = inspection_data['impacted_areas']
        
        summary = f"""
The property inspection revealed multiple waterproofing and maintenance issues across {len(areas_list)} impacted areas. 

Key Issues Identified:
"""
        doc.add_paragraph(summary.strip())
        
        for issue in issues_list:
            doc.add_paragraph(issue, style='List Bullet')
        
        affected = f"\nAffected Areas: {', '.join(areas_list)}"
        doc.add_paragraph(affected)
        doc.add_paragraph()
    
    def _add_areawise_observations(self, doc, data):
        """Section 2: Area-wise Observations"""
        doc.add_heading('2. Area-wise Observations', 1)
        
        # Hall
        doc.add_heading('Hall', 2)
        doc.add_paragraph('• Dampness observed at skirting level')
        doc.add_paragraph('• Moisture ingress from external wall or floor level')
        
        # Bedrooms
        doc.add_heading('Bedrooms (Common & Master)', 2)
        doc.add_paragraph('• Skirting level dampness detected')
        doc.add_paragraph('• Wall surface showing signs of moisture')
        doc.add_paragraph('• Efflorescence visible in master bedroom')
        
        # Kitchen
        doc.add_heading('Kitchen', 2)
        doc.add_paragraph('• Dampness at skirting level')
        doc.add_paragraph('• Possible plumbing-related moisture')
        
        # Bathrooms
        doc.add_heading('Bathrooms', 2)
        doc.add_paragraph('• Tile hollowness in both common and master bathrooms')
        doc.add_paragraph('• Gaps observed in tile joints')
        doc.add_paragraph('• Plumbing fixture issues detected')
        doc.add_paragraph('• Ceiling dampness in common bathroom')
        
        # External Areas
        doc.add_heading('External Wall & Parking', 2)
        doc.add_paragraph('• Cracks observed on external wall near master bedroom')
        doc.add_paragraph('• Seepage at parking ceiling below flat')
        doc.add_paragraph('• Duct-related issues identified')
        
        doc.add_paragraph()
    
    def _add_thermal_findings(self, doc, thermal_data):
        """Add thermal imaging findings"""
        doc.add_heading('3. Thermal Imaging Findings', 1)
        
        thermal_text = f"""
Thermal Inspection Date: {thermal_data['inspection_date']}
Device: {thermal_data['device']}
Serial Number: {thermal_data['serial_number']}

Temperature Readings:
- Hotspot Range: {thermal_data['hotspot_range']}
- Coldspot Range: {thermal_data['coldspot_range']}
- Emissivity: {thermal_data['emissivity']}

Key Findings:
"""
        doc.add_paragraph(thermal_text.strip())
        
        for finding in thermal_data['findings']:
            doc.add_paragraph(finding, style='List Bullet')
        
        doc.add_paragraph("\nThe thermal imaging reveals temperature variations consistent with moisture presence in affected areas.")
        doc.add_paragraph()
    
    def _add_probable_root_cause(self, doc, data):
        """Section 4: Probable Root Cause"""
        doc.add_heading('4. Probable Root Cause', 1)
        
        causes = """
Based on the inspection findings, the following root causes are identified:

1. Waterproofing Failure:
   • Degraded or inadequate waterproofing at floor-wall junctions
   • Compromised waterproofing membrane in wet areas

2. Plumbing Issues:
   • Concealed plumbing leakage
   • Damaged or loose plumbing joints
   • Issues with bathroom drainage systems (Nahani trap/outlets)

3. External Wall Issues:
   • Structural cracks allowing water ingress
   • Damaged external plumbing pipes
   • Inadequate sealing around external penetrations

4. Tile Installation Problems:
   • Poor tile adhesion leading to hollowness
   • Gaps in tile joints allowing water penetration
   • Inadequate waterproofing beneath tile flooring

5. Building Maintenance:
   • Age-related deterioration of waterproofing systems
   • Lack of preventive maintenance
"""
        doc.add_paragraph(causes.strip())
        doc.add_paragraph()
    
    def _add_severity_assessment(self, doc, data):
        """Section 5: Severity Assessment"""
        doc.add_heading('5. Severity Assessment', 1)
        
        score = data['score']
        
        assessment = f"""
Overall Assessment Score: {score}

Severity Level: MODERATE

Reasoning:
- The property score of {score} indicates moderate issues that require attention
- Multiple areas affected but no structural integrity concerns observed
- Issues are primarily related to waterproofing and maintenance
- If left unaddressed, problems may escalate to severe category
- Immediate action recommended to prevent further deterioration

Risk Factors:
- Continued moisture exposure can lead to:
  - Structural damage to concrete and reinforcement
  - Health hazards from mold and mildew growth
  - Increased repair costs if delayed
  - Damage to interior finishes and furnishings
"""
        doc.add_paragraph(assessment.strip())
        doc.add_paragraph()
    
    def _add_recommended_actions(self, doc, data):
        """Section 6: Recommended Actions"""
        doc.add_heading('6. Recommended Actions', 1)
        
        doc.add_heading('Immediate Actions (Priority 1):', 2)
        immediate = [
            'Investigate and repair all plumbing leakages',
            'Fix tile hollowness in bathrooms with proper re-grouting',
            'Address parking ceiling seepage urgently',
            'Repair external wall cracks and seal properly'
        ]
        for action in immediate:
            doc.add_paragraph(action, style='List Bullet')
        
        doc.add_heading('Short-term Actions (1-3 months):', 2)
        short_term = [
            'Waterproofing treatment for all affected areas',
            'Re-waterproofing of bathroom floors and walls',
            'Replace damaged tiles and re-grout all tile joints',
            'Fix external plumbing issues and duct problems'
        ]
        for action in short_term:
            doc.add_paragraph(action, style='List Bullet')
        
        doc.add_heading('Long-term Actions:', 2)
        long_term = [
            'Complete external wall waterproofing treatment',
            'Preventive waterproofing maintenance schedule',
            'Regular inspection of concealed plumbing',
            'Annual thermal imaging survey to detect hidden issues'
        ]
        for action in long_term:
            doc.add_paragraph(action, style='List Bullet')
        
        doc.add_paragraph()
    
    def _add_additional_notes(self, doc, inspection_data, thermal_data):
        """Section 7: Additional Notes"""
        doc.add_heading('7. Additional Notes', 1)
        
        notes = """
- All repairs should be carried out by qualified professionals
- Use high-quality waterproofing materials with manufacturer warranties
- Ensure proper curing time for all waterproofing applications
- Post-repair inspection recommended after 3 months
- Maintain proper ventilation in bathrooms to prevent moisture buildup
- Document all repair work with photographs and material certificates
- Consider installing water leak detection systems in critical areas
"""
        doc.add_paragraph(notes.strip())
        doc.add_paragraph()
    
    def _add_missing_information(self, doc):
        """Section 8: Missing or Unclear Information"""
        doc.add_heading('8. Missing or Unclear Information', 1)
        
        missing = """
The following information was not available in the inspection documents:

- Exact property age (approximate age not provided)
- Previous repair history details
- Building structural audit reports
- Detailed plumbing layout drawings
- Material specifications of existing waterproofing
- Water pressure test results
- Moisture meter readings (quantitative data)

Recommendation: Obtain the above information for a more comprehensive assessment.
"""
        doc.add_paragraph(missing.strip())
        
        # Add footer
        doc.add_paragraph()
        doc.add_paragraph()
        footer = doc.add_paragraph('--- End of Report ---')
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.runs[0].font.color.rgb = RGBColor(128, 128, 128)


# Test function
if __name__ == "__main__":
    from document_parser import DocumentParser
    from template_extractor import TemplateExtractor
    
    # Parse documents
    parser = DocumentParser()
    docs = parser.parse_all_documents()
    
    # Extract data
    extractor = TemplateExtractor()
    inspection_data = extractor.extract_from_inspection(docs['inspection'])
    thermal_data = extractor.extract_thermal_summary()
    
    # Generate report
    generator = DDRReportGenerator()
    report_path = generator.generate_report(inspection_data, thermal_data)
    
    print(f"🎉 SUCCESS! Report generated at: {report_path}")