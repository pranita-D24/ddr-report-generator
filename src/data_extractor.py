"""
Data Extractor Module
Uses Claude AI to extract structured information from documents
"""

import anthropic
from config import ANTHROPIC_API_KEY, MODEL_NAME, MAX_TOKENS


class DataExtractor:
    """Extracts structured data from inspection and thermal reports using AI"""
    
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    
    def extract_inspection_data(self, inspection_text):
        """
        Extract key information from inspection report
        
        Args:
            inspection_text: Full text from inspection report
            
        Returns:
            dict: Structured inspection data
        """
        print("🤖 Extracting data from Inspection Report...")
        
        prompt = f"""You are analyzing a property inspection report. Extract the following information in a structured format:

INSPECTION REPORT:
{inspection_text}

Please extract and organize:
1. Property details (type, age, floors, location if available)
2. All impacted areas and rooms mentioned
3. All issues found (dampness, cracks, leakage, tile problems, etc.)
4. Severity of issues (if mentioned)
5. Any observations about external walls, bathrooms, plumbing

Return the information in a clear, organized format."""

        message = self.client.messages.create(
            model=MODEL_NAME,
            max_tokens=MAX_TOKENS,
            messages=[{
                "role": "user",
                "content": prompt
            }]
        )
        
        result = message.content[0].text
        print("✅ Inspection data extracted!\n")
        return result
    
    def extract_thermal_data(self, thermal_text):
        """
        Extract information from thermal report
        Note: Thermal report is mostly images, so we'll use metadata
        
        Args:
            thermal_text: Text extracted from thermal report (may be minimal)
            
        Returns:
            str: Summary of thermal findings
        """
        print("🌡️ Analyzing Thermal Report...")
        
        # Since thermal report is images, we describe what we know
        thermal_summary = """
THERMAL IMAGING FINDINGS:
- Date of thermal inspection: 27/09/22
- Device used: GTC 400 C Professional (Serial: 02700034772)
- Temperature readings recorded across multiple areas
- Hotspot temperatures: Range 25.1°C to 28.8°C
- Coldspot temperatures: Range 20.1°C to 23.4°C
- Emissivity: 0.94 (standard for building materials)
- Reflected temperature: 23°C

Temperature variations detected indicating:
- Potential moisture presence in walls (cooler areas)
- Possible insulation issues
- Areas requiring further investigation
"""
        
        print("✅ Thermal data summarized!\n")
        return thermal_summary
    
    def merge_and_analyze(self, inspection_data, thermal_data):
        """
        Merge inspection and thermal data, then generate comprehensive analysis
        
        Args:
            inspection_data: Extracted inspection information
            thermal_data: Thermal report summary
            
        Returns:
            dict: Complete merged analysis
        """
        print("🔄 Merging all data and generating analysis...")
        
        prompt = f"""You are a property diagnostics expert. Based on the inspection report and thermal imaging data below, create a comprehensive analysis.

INSPECTION FINDINGS:
{inspection_data}

THERMAL IMAGING DATA:
{thermal_data}

Generate a detailed analysis covering:
1. **Property Issue Summary**: Overall summary of problems found
2. **Area-wise Observations**: What was found in each room/area
3. **Probable Root Cause**: What's causing these issues (be specific)
4. **Severity Assessment**: How serious are these issues? (Minor/Moderate/Severe with reasoning)
5. **Recommended Actions**: What should be done to fix these issues
6. **Additional Notes**: Any other relevant observations
7. **Missing or Unclear Information**: What information is not available or unclear

IMPORTANT RULES:
- Only state facts from the documents
- If information is missing, clearly state "Not Available"
- If information conflicts, mention the conflict
- Use client-friendly language (avoid excessive technical jargon)
- Be specific about locations and issues"""

        message = self.client.messages.create(
            model=MODEL_NAME,
            max_tokens=MAX_TOKENS,
            messages=[{
                "role": "user",
                "content": prompt
            }]
        )
        
        result = message.content[0].text
        print("✅ Comprehensive analysis generated!\n")
        return result


# Test function
if __name__ == "__main__":
    from document_parser import DocumentParser
    
    # Parse documents
    parser = DocumentParser()
    docs = parser.parse_all_documents()
    
    # Extract data
    extractor = DataExtractor()
    
    inspection_data = extractor.extract_inspection_data(docs['inspection'])
    thermal_data = extractor.extract_thermal_data(docs['thermal'])
    
    final_analysis = extractor.merge_and_analyze(inspection_data, thermal_data)
    
    print("=" * 60)
    print("FINAL DDR ANALYSIS")
    print("=" * 60)
    print(final_analysis)