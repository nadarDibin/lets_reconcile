#!/usr/bin/env python3
"""
Glossary JSON Converter

Converts the Invoice Loading Glossary from Excel format to JSON format
for API integration and programmatic access.

Usage:
    python scripts/convert_glossary.py
    python scripts/convert_glossary.py --input custom_file.xlsx
"""

import argparse
import json
import sys
from pathlib import Path

try:
    import pandas as pd
except ImportError as e:
    print(f"Missing required dependency: {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)


class GlossaryConverter:
    """Converts invoice loading glossary from Excel to JSON format."""
    
    def __init__(self, input_file: str = "resources/Invoice_Loading_Glossary.xlsx"):
        self.input_file = Path(input_file)
        self.output_dir = self.input_file.parent
        
        if not self.input_file.exists():
            raise FileNotFoundError(f"Input file not found: {self.input_file}")
    
    def load_excel_data(self) -> pd.DataFrame:
        """Load data from Excel file."""
        try:
            # Try reading the first sheet
            df = pd.read_excel(self.input_file, sheet_name=0)
            print(f"✅ Loaded {len(df)} rows from {self.input_file}")
            return df
        except Exception as e:
            raise Exception(f"Failed to read Excel file: {e}")
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize the data."""
        # Remove completely empty rows
        df = df.dropna(how='all')
        
        # Clean column names (remove extra spaces, standardize)
        df.columns = df.columns.str.strip()
        
        # Fill NaN values with empty strings for consistency
        df = df.fillna('')
        
        return df
    
    def to_json(self, df: pd.DataFrame) -> str:
        """Convert to JSON format with structured data."""
        # Define known service categories
        service_categories = ['Airport', 'ATC', 'GH', 'Fuel', 'Engineering', 'Aircraft Lease']
        
        # Create structured JSON with field codes as keys
        json_data = {
            "metadata": {
                "title": "Invoice Loading Glossary",
                "description": "Field definitions and validation rules for invoice processing",
                "version": "4.0",
                "total_fields": len(df),
                "service_categories": service_categories
            },
            "fields": {}
        }
        
        for _, row in df.iterrows():
            field_code = row.get('Field Code', '')
            if field_code:
                # Build service categories object
                categories = {}
                for category in service_categories:
                    categories[category.lower().replace(' ', '_')] = row.get(category, '') == 'Y'
                
                # Build main field structure
                json_data["fields"][field_code] = {
                    "name": row.get('Field Name', ''),
                    "description": row.get('Description', ''),
                    "type": row.get('Type', ''),
                    "mandatory": row.get('Mandatory / Optional', '') == 'Mandatory',
                    "field_type": row.get('Header/Line Item Field', ''),
                    "remarks": row.get('Remarks', ''),
                    "service_categories": categories
                }
        
        output_file = self.output_dir / "Invoice_Loading_Glossary.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Created JSON: {output_file}")
        return str(output_file)
    
    def convert(self) -> str:
        """Convert to JSON format."""
        print(f"🔄 Converting {self.input_file} to JSON format")
        
        # Load and clean data
        df = self.load_excel_data()
        df = self.clean_data(df)
        
        # Show data preview
        print(f"📊 Data preview ({len(df)} rows):")
        print(df.head())
        print("\n" + "="*50 + "\n")
        
        # Convert to JSON
        result = self.to_json(df)
        
        return result


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Convert Invoice Loading Glossary to JSON format')
    parser.add_argument('--input', '-i', 
                       default='resources/Invoice_Loading_Glossary.xlsx',
                       help='Input Excel file path (default: resources/Invoice_Loading_Glossary.xlsx)')
    
    args = parser.parse_args()
    
    try:
        converter = GlossaryConverter(args.input)
        result = converter.convert()
        
        print("\n🎉 Conversion completed successfully!")
        print(f"📄 Generated JSON file: {result}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()