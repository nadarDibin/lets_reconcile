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
- Check PDF type
- Digital PDF → PyMuPDF extraction
- Scanned PDF → Azure Document Intelligence
- Azure Document Intelligence API call
- Send document
- Receive structured JSON
- Extract: invoice_number, date, vendor, line_items, totals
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
- Load glossary (Invoice_Loading_Glossary.xlsx)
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

