#!/usr/bin/env python3
"""
Test script to verify bit-perfect XML regeneration for all files in the files/ folder.
For each XML file:
1. Import it into the database
2. Regenerate with main_bitperfect.py
3. Compare MD5 hashes
"""

import os
import sys
import hashlib
import subprocess
import glob

# Files folder
FILES_DIR = "./files"
OUTPUT_XML = "./output.xml"

def get_md5(filepath):
    """Calculate MD5 hash of a file."""
    hash_md5 = hashlib.md5()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

def update_importer_path(xml_path):
    """Update xml_importer.py to use the specified XML path."""
    importer_file = "./xml_importer.py"
    
    with open(importer_file, 'r') as f:
        content = f.read()
    
    # Replace the INPUT_XML_PATH line
    import re
    new_content = re.sub(
        r'INPUT_XML_PATH\s*=\s*"[^"]*"',
        f'INPUT_XML_PATH = "{xml_path}"',
        content
    )
    
    with open(importer_file, 'w') as f:
        f.write(new_content)

def run_importer():
    """Run the XML importer."""
    result = subprocess.run(
        ['python3', 'xml_importer.py'],
        capture_output=True,
        text=True
    )
    return result.returncode == 0, result.stdout + result.stderr

def run_generator():
    """Run the bit-perfect generator."""
    result = subprocess.run(
        ['python3', 'main_bitperfect.py'],
        capture_output=True,
        text=True
    )
    return result.returncode == 0, result.stdout + result.stderr

def test_xml_file(xml_path):
    """Test a single XML file."""
    filename = os.path.basename(xml_path)
    print(f"\n{'='*60}")
    print(f"Testing: {filename}")
    print(f"{'='*60}")
    
    # Step 1: Update importer path
    update_importer_path(xml_path)
    
    # Step 2: Import the XML
    print("📥 Importing XML to database...")
    success, output = run_importer()
    if not success:
        print(f"❌ Import FAILED!")
        print(output[-500:] if len(output) > 500 else output)
        return False, "Import failed"
    
    # Step 3: Regenerate XML
    print("🔄 Regenerating XML...")
    success, output = run_generator()
    if not success:
        print(f"❌ Generation FAILED!")
        print(output[-500:] if len(output) > 500 else output)
        return False, "Generation failed"
    
    # Step 4: Compare MD5
    original_md5 = get_md5(xml_path)
    output_md5 = get_md5(OUTPUT_XML)
    
    if original_md5 == output_md5:
        print(f"✅ PASS - MD5 match: {original_md5}")
        return True, "Match"
    else:
        print(f"❌ FAIL - MD5 mismatch!")
        print(f"   Original: {original_md5}")
        print(f"   Output:   {output_md5}")
        
        # Get file sizes
        orig_size = os.path.getsize(xml_path)
        out_size = os.path.getsize(OUTPUT_XML)
        print(f"   Original size: {orig_size} bytes")
        print(f"   Output size:   {out_size} bytes")
        print(f"   Difference:    {out_size - orig_size} bytes")
        
        return False, f"MD5 mismatch (diff: {out_size - orig_size} bytes)"

def main():
    print("="*60)
    print("XBRL XML Bit-Perfect Regeneration Test Suite")
    print("="*60)
    
    # Get all XML files
    xml_files = sorted(glob.glob(os.path.join(FILES_DIR, "*.xml")))
    
    if not xml_files:
        print("No XML files found in files/ folder!")
        sys.exit(1)
    
    print(f"\nFound {len(xml_files)} XML files to test:\n")
    for f in xml_files:
        print(f"  - {os.path.basename(f)}")
    
    # Test each file
    results = {}
    for xml_path in xml_files:
        filename = os.path.basename(xml_path)
        passed, reason = test_xml_file(xml_path)
        results[filename] = (passed, reason)
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed_count = 0
    failed_count = 0
    
    for filename, (passed, reason) in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status}: {filename} - {reason}")
        if passed:
            passed_count += 1
        else:
            failed_count += 1
    
    print(f"\n{'='*60}")
    print(f"Total: {len(results)} | Passed: {passed_count} | Failed: {failed_count}")
    print("="*60)
    
    # Restore original importer path
    update_importer_path("./files/kotak.xml")
    
    sys.exit(0 if failed_count == 0 else 1)

if __name__ == "__main__":
    main()
