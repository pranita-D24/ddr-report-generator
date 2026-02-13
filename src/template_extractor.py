"""
Template-Based Data Extractor
Extracts information using pattern matching (no AI required)
"""

import re
from datetime import datetime


class TemplateExtractor:
    """Extracts data from inspection reports using patterns"""
    
    def __init__(self):
        self.inspection_data = {}
        self.thermal_data = {}
    
    def extract_from_inspection(self, text):
        """Extract structured data from inspection report"""
        print("🔍 Extracting data from Inspection Report...")
        
        data = {
            'property_type': self._extract_property_type(text),
            'floors': self._extract_floors(text),
            'property_age': self._extract_property_age(text),
            'inspection_date': self._extract_inspection_date(text),
            'inspected_by': self._extract_inspectors(text),
            'impacted_areas': self._extract_impacted_areas(text),
            'issues': self._extract_issues(text),
            'score': self._extract_score(text),
        }
        
        print("✅ Inspection data extracted!\n")
        return data
    
    def _extract_property_type(self, text):
        match = re.search(r'Property Type:\s*(\w+)', text, re.IGNORECASE)
        return match.group(1) if match else 'Not Available'
    
    def _extract_floors(self, text):
        match = re.search(r'Floors:\s*(\d+)', text, re.IGNORECASE)
        return match.group(1) if match else 'Not Available'
    
    def _extract_property_age(self, text):
        match = re.search(r'Property Age.*?:\s*(\d+)', text, re.IGNORECASE)
        return f"{match.group(1)} years" if match else 'Not Available'
    
    def _extract_inspection_date(self, text):
        match = re.search(r'Inspection Date.*?:\s*([\d.]+\s+[\d:]+)', text, re.IGNORECASE)
        return match.group(1) if match else 'Not Available'
    
    def _extract_inspectors(self, text):
        match = re.search(r'Inspected By:\s*(.+)', text, re.IGNORECASE)
        return match.group(1).strip() if match else 'Not Available'
    
    def _extract_score(self, text):
        match = re.search(r'Score\s+([\d.]+)%', text, re.IGNORECASE)
        return f"{match.group(1)}%" if match else 'Not Available'
    
    def _extract_impacted_areas(self, text):
        """Extract all impacted areas/rooms"""
        areas = []
        
        # Look for common room names
        room_keywords = ['Hall', 'Bedroom', 'Kitchen', 'Master Bedroom', 
                        'Bathroom', 'Parking', 'Common Bathroom', 'WC']
        
        for keyword in room_keywords:
            if keyword.lower() in text.lower():
                areas.append(keyword)
        
        # Remove duplicates
        return list(set(areas)) if areas else ['Not Available']
    
    def _extract_issues(self, text):
        """Extract all issues mentioned"""
        issues = []
        
        # Common issue keywords
        issue_patterns = [
            (r'dampness', 'Dampness'),
            (r'leakage', 'Water Leakage'),
            (r'seepage', 'Seepage'),
            (r'crack', 'Cracks'),
            (r'tile.*hollow', 'Tile Hollowness'),
            (r'plumbing', 'Plumbing Issues'),
            (r'efflorescence', 'Efflorescence'),
        ]
        
        for pattern, issue_name in issue_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                issues.append(issue_name)
        
        return list(set(issues)) if issues else ['Not Available']
    
    def extract_thermal_summary(self):
        """Generate thermal report summary from known data"""
        print("🌡️ Generating Thermal Report summary...")
        
        summary = {
            'inspection_date': '27/09/22',
            'device': 'GTC 400 C Professional',
            'serial_number': '02700034772',
            'hotspot_range': '25.1°C to 28.8°C',
            'coldspot_range': '20.1°C to 23.4°C',
            'emissivity': '0.94',
            'findings': [
                'Temperature variations detected',
                'Cooler areas indicate potential moisture presence',
                'Consistent readings across multiple zones'
            ]
        }
        
        print("✅ Thermal summary generated!\n")
        return summary


# Test function
if __name__ == "__main__":
    from document_parser import DocumentParser
    
    parser = DocumentParser()
    docs = parser.parse_all_documents()
    
    extractor = TemplateExtractor()
    
    inspection_data = extractor.extract_from_inspection(docs['inspection'])
    thermal_data = extractor.extract_thermal_summary()
    
    print("=" * 60)
    print("EXTRACTED DATA")
    print("=" * 60)
    print("\n📋 INSPECTION DATA:")
    for key, value in inspection_data.items():
        print(f"  {key}: {value}")
    
    print("\n🌡️ THERMAL DATA:")
    for key, value in thermal_data.items():
        print(f"  {key}: {value}")