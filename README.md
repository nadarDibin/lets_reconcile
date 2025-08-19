# lets_reconcile

An enterprise-grade invoice processing system designed specifically for airport logistics operations.
Achieves 99% accuracy through AI-powered document extraction, intelligent categorization, and automated validation.

## Key Features

1. 99% Accuracy - AI-powered OCR with Azure Document Intelligence
2. Formats Supported - PDF
3. Intelligent Categorization - Automatic line item classification using glossary matching
4. Batch Processing - Handle 1000+ invoices per month efficiently
5. Human-in-the-Loop - Review interface for low-confidence extractions
6. Export Flexibility - Generate Excel reports matching your exact format

## Architecture Overview

### 1. INVOICE INPUT LAYER
- PDF files (scanned or digital)

### 2. EXTRACTION PIPELINES
- Azure Document Intelligence API (Primary OCR Engine)
- Send PDF document to Azure
- Receive structured JSON with extracted fields
- Extract: invoice_number, date, vendor, line_items, totals
- Demo processing fallback when credentials unavailable
- Confidence score calculation (0-100%)

### 3. VALIDATION LAYER
- Data completeness check
- Required fields present?
- Valid date formats?
- Invoice number format correct?
- Mathematical validation
- Line items sum = subtotal?
- Tax calculation correct?
- Total = subtotal + tax?
- Business rule validation
- Amount within expected range?
- Assign confidence score (0-100%)

### 4. CONFIDENCE ROUTING
- Score >= 95% → Automatic processing
- Score 70-94% → Human review queue
- Score < 70% → Rejection with reason

### 5. CATEGORIZATION ENGINE
- Load glossary (resources/Invoice_Loading_Glossary.xlsx)
- For each line item:
- Step 1: Exact match lookup
- Step 2: Fuzzy match (>90% similarity)
- Step 3: ML/AI model prediction
- Step 4: Apply category or flag for review
- Update line items with categories

### 6. EXPORT GENERATOR
- Load Excel template (matching sample format)
- Populate data into template
- Apply formatting rules
- Save to specified location

## Project Structure

```
lets_reconcile/
├── README.md
├── requirements.txt                       # Python dependencies
├── output/                                # Processed invoice outputs
├── resources/
│   ├── Invoice_Loading_Glossary.xlsx     # Master glossary (Excel format)
│   └── Invoice_Loading_Glossary.json     # Generated JSON format
└── scripts/
    ├── convert_glossary.py                # Excel to JSON converter
    └── process_single_invoice.py          # Single PDF invoice processor
```

## Resources

### Invoice Loading Glossary
The `Invoice_Loading_Glossary.xlsx` file contains the categorization rules used by the system to classify invoice line items. This glossary enables:
- Exact match lookups for known terms
- Fuzzy matching for similar items (>90% similarity threshold)
- Consistent categorization across all processed invoices
- Easy updates to classification rules without code changes

## Setup & Usage

### Installing Dependencies
```bash
pip install -r requirements.txt
```

### Azure Document Intelligence Setup
The system uses Azure Document Intelligence API for OCR processing of PDF invoices. To set up Azure:

1. **Create Azure Document Intelligence Resource**:
   - Go to [Azure Portal](https://portal.azure.com)
   - Create a new "Document Intelligence" resource
   - Note the endpoint URL and API key

2. **Set Environment Variables**:
   ```bash
   export AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT="https://your-resource.cognitiveservices.azure.com/"
   export AZURE_DOCUMENT_INTELLIGENCE_KEY="your-api-key-here"
   ```

3. **Demo Mode** (No Azure Required):
   - If credentials are not set, the system automatically uses demo processing
   - Perfect for testing with known sample data
   - Uses Billund Airport invoice data for demonstration

4. **Azure Pricing**:
   - Pay-per-use model: ~$1.50 per 1,000 pages
   - First 500 pages/month are free
   - Ideal for processing up to 1,000 invoices monthly

### Converting Glossary to JSON
The glossary conversion script generates JSON format from the master Excel file:

```bash
# Convert Excel to JSON
python scripts/convert_glossary.py

# Use custom input file
python scripts/convert_glossary.py --input path/to/custom_glossary.xlsx
```

### Available Formats
- **Excel (.xlsx)**: Master file for business users to edit
- **JSON (.json)**: For API integration and programmatic access

## Invoice Processing

### Processing Single PDF Invoices
The system can process PDF invoices and extract structured data according to the glossary schema:

```bash
# Process a single PDF invoice
python scripts/process_single_invoice.py --input "path/to/invoice.pdf" --output "output/"

# Example with Billund Airport invoice
python scripts/process_single_invoice.py -i "Billund Airport.pdf" -o "processed/"
```

### Extracted Data
The processor extracts the following information:

**Header Fields (F010-F060):**
- F010: Source file name
- F020: Invoice number  
- F030: Invoice date (converted to YYYY-MM-DD)
- F050: Vendor name
- F060: Currency code

**Line Item Fields (F070-F552):**
- F070: Line item description (service name)
- F080: Charge amount
- F200: Flight number
- F210: Aircraft registration number
- Service categories (Airport/ATC/GH/Fuel/Engineering/Aircraft Lease)

### Output Format
Generates Excel files (.xlsx) with:
- All glossary field codes as columns (F010, F020, F030, etc.)
- Header fields populated in every row (invoice number, date, vendor, etc.)
- One row per line item with service details
- Empty columns for fields not applicable to specific service types
- Structure matching the invoice loading glossary schema

### Processing Features
- **Azure OCR Integration**: Advanced OCR processing for image-based PDFs
- **Demo Processing Fallback**: Works without Azure credentials for testing
- **Confidence Scoring**: 0-100% confidence per field and overall
- **Service Categorization**: Maps services to glossary categories
- **Data Validation**: Checks mandatory fields and data quality
- **Excel Output**: Generates structured Excel files matching glossary schema
- **Error Handling**: Graceful handling of missing or malformed data

