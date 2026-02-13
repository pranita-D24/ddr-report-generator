# DDR Report Generator
## AI-Powered Detailed Diagnostic Report System

### 🎯 Overview
This system automatically generates professional Detailed Diagnostic Reports (DDR) by analyzing property inspection reports and thermal imaging data. It extracts key information, identifies issues, and produces comprehensive Word documents ready for client delivery.

### 📋 Assignment Details
- **Role**: AI Generalist | Applied AI Builder
- **Task**: Option A - DDR Report Generation
- **Approach**: Template-based extraction with structured report generation

### 🚀 Features
- ✅ Automated PDF document parsing
- ✅ Intelligent data extraction from inspection reports
- ✅ Thermal imaging data analysis
- ✅ Professional Word document generation (.docx)
- ✅ Structured DDR output with all required sections
- ✅ Handles missing/conflicting information appropriately
- ✅ Client-friendly language

### 📁 Project Structure
```
ddr-report-generator/
├── input_docs/              # Input PDF files
│   ├── Sample_Report.pdf
│   └── Thermal_Images.pdf
├── output_reports/          # Generated DDR reports
├── src/                     # Source code
│   ├── main.py             # Main entry point
│   ├── document_parser.py  # PDF text extraction
│   ├── template_extractor.py  # Data extraction logic
│   ├── report_generator.py # Word document generation
│   └── config.py           # Configuration
├── requirements.txt         # Dependencies
└── README.md
```

### 🛠️ Technologies Used
- **Python 3.13**
- **pdfplumber** - PDF text extraction
- **python-docx** - Word document generation
- **python-dotenv** - Environment management
- **pandas** - Data processing

### 📦 Installation

1. **Clone/Download the project**
```bash
cd ddr-report-generator
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

### ▶️ Usage

**Run the main script:**
```bash
python src/main.py
```

**Output:**
- Generated DDR report saved in `output_reports/` folder
- Professional Word document (.docx format)

### 📄 Output Structure

The generated DDR report includes:

1. **Executive Summary** - Property overview and inspection details
2. **Property Issue Summary** - High-level overview of all issues
3. **Area-wise Observations** - Detailed findings for each room/area
4. **Thermal Imaging Findings** - Temperature analysis and moisture detection
5. **Probable Root Cause** - Analysis of underlying issues
6. **Severity Assessment** - Risk evaluation with scoring
7. **Recommended Actions** - Prioritized repair recommendations
8. **Additional Notes** - Best practices and guidelines
9. **Missing Information** - Transparent reporting of unavailable data

### 🎯 How It Works

1. **Document Parsing**: Extracts text from PDF inspection reports
2. **Data Extraction**: Uses pattern matching to identify key information
3. **Data Merging**: Combines inspection and thermal data
4. **Report Generation**: Creates structured Word document with professional formatting

### ⚙️ System Design

**Architecture:**
```
Input PDFs → Parser → Extractor → Generator → Output DOCX
```

**Key Design Decisions:**
- Template-based extraction for reliability
- Modular architecture for maintainability
- Error handling for missing/malformed data
- Clean separation of concerns

### 🔍 Limitations

1. **PDF Format Dependency**: Works best with text-based PDFs
2. **Template Matching**: Relies on consistent report structures
3. **Thermal Images**: Processes metadata only (images contain visual data)
4. **Language**: Currently supports English only

### 🚀 Future Improvements

With more time and resources, I would add:

1. **AI Integration**: Use Claude/GPT for smarter data extraction
2. **OCR Support**: Handle scanned documents and images
3. **Multi-format Support**: Accept Word, Excel, images
4. **Dashboard**: Web interface for easier use
5. **Batch Processing**: Handle multiple properties at once
6. **Custom Templates**: User-configurable report formats
7. **Database Integration**: Store historical data
8. **API Endpoints**: REST API for system integration

### 📊 Testing

**Test the system:**
```bash
# Test individual components
python src/document_parser.py
python src/template_extractor.py
python src/report_generator.py

# Test complete workflow
python src/main.py
```

### 👨‍💻 Developer

Built by Pranita Dhobale as part of the AI Generalist internship assignment.

**Contact**: pranitadhobale.work@gmail.com

### 📝 License

This project was created for evaluation purposes.

---

**Note**: This system demonstrates practical AI workflow design, data processing, and document automation capabilities required for the Applied AI Builder role.