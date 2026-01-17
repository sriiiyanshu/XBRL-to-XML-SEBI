"""
Test Validation Engine with Wrong Values
=========================================

This script tests the validation system by:
1. Backing up original values
2. Inserting wrong values of different types
3. Running validation to see errors
4. Restoring original values

Run: python test_validation.py
"""

import psycopg2
import subprocess
import sys

DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# Test cases: (row_id, wrong_value, description, expected_error_type)
TEST_CASES = [
    # Numeric type errors
    (21635, "INVALID_TEXT", "Text instead of numeric (shares paid up)", "DATA_TYPE"),
    (21645, "abc.xyz", "Invalid numeric format (percentage)", "DATA_TYPE"),
    
    # Date format errors  
    (21623, "28-12-2023", "Wrong date format DD-MM-YYYY", "DATA_TYPE"),
    (21629, "2024/04/01", "Wrong date delimiter", "DATA_TYPE"),
    
    # Empty required field (will show as warning since we allow empty)
    # (21621, "", "Empty CIN", "REQUIRED"),
]

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def get_original_values(conn, row_ids):
    """Backup original values"""
    cur = conn.cursor()
    originals = {}
    for rid in row_ids:
        cur.execute("SELECT value FROM brsr_data WHERE id = %s", (rid,))
        result = cur.fetchone()
        if result:
            originals[rid] = result[0]
    cur.close()
    return originals

def restore_values(conn, originals):
    """Restore original values"""
    cur = conn.cursor()
    for rid, value in originals.items():
        cur.execute("UPDATE brsr_data SET value = %s WHERE id = %s", (value, rid))
    conn.commit()
    cur.close()
    print(f"✅ Restored {len(originals)} original values")

def run_test(test_case):
    """Run a single test case"""
    row_id, wrong_value, description, expected_error = test_case
    
    print(f"\n{'='*60}")
    print(f"TEST: {description}")
    print(f"{'='*60}")
    print(f"  Row ID: {row_id}")
    print(f"  Wrong value: '{wrong_value}'")
    print(f"  Expected error type: {expected_error}")
    
    conn = get_connection()
    
    # Get original value
    originals = get_original_values(conn, [row_id])
    print(f"  Original value: '{originals.get(row_id)}'")
    
    # Insert wrong value
    cur = conn.cursor()
    cur.execute("UPDATE brsr_data SET value = %s WHERE id = %s", (wrong_value, row_id))
    conn.commit()
    cur.close()
    print(f"  ✓ Inserted wrong value")
    
    # Run validation
    print(f"\n  Running validation...")
    result = subprocess.run(
        [sys.executable, "main_bitperfect.py"],
        capture_output=True,
        text=True,
        cwd="/Users/sriyanshuazad/Desktop/cc/XBRL-to-XML-SEBI"
    )
    
    # Check output
    output = result.stdout + result.stderr
    
    if "PRE-VALIDATION FAILED" in output or "GENERATION BLOCKED" in output:
        print(f"  ✅ PASS: Validation correctly BLOCKED generation!")
        
        # Find the error message
        for line in output.split('\n'):
            if 'ERROR' in line and row_id_match(line, row_id):
                print(f"  📋 Error: {line.strip()}")
    else:
        print(f"  ❌ FAIL: Validation should have blocked but didn't!")
    
    # Restore
    restore_values(conn, originals)
    conn.close()
    
    return "PRE-VALIDATION FAILED" in output or "GENERATION BLOCKED" in output

def row_id_match(line, row_id):
    """Check if error line mentions the row ID"""
    return str(row_id) in line

def run_all_tests():
    """Run all test cases"""
    print("="*60)
    print("VALIDATION TEST SUITE")
    print("="*60)
    
    passed = 0
    failed = 0
    
    for test_case in TEST_CASES:
        try:
            if run_test(test_case):
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"  ❌ ERROR: {e}")
            failed += 1
            
            # Try to restore anyway
            try:
                conn = get_connection()
                originals = get_original_values(conn, [test_case[0]])
                conn.close()
            except:
                pass
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"  Passed: {passed}")
    print(f"  Failed: {failed}")
    print(f"  Total:  {len(TEST_CASES)}")
    
    return failed == 0

def run_single_test():
    """Run a single quick test"""
    print("="*60)
    print("SINGLE VALIDATION TEST")
    print("="*60)
    
    conn = get_connection()
    
    # Backup
    originals = get_original_values(conn, [21635])
    print(f"Original value for ID=21635: '{originals[21635]}'")
    
    # Insert wrong value
    cur = conn.cursor()
    cur.execute("UPDATE brsr_data SET value = 'NOT_A_NUMBER' WHERE id = 21635")
    conn.commit()
    cur.close()
    print("Inserted wrong value: 'NOT_A_NUMBER'")
    
    # Run validation
    print("\nRunning validation...")
    result = subprocess.run(
        [sys.executable, "main_bitperfect.py"],
        capture_output=True,
        text=True,
        cwd="/Users/sriyanshuazad/Desktop/cc/XBRL-to-XML-SEBI"
    )
    
    print("\n--- OUTPUT ---")
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    
    # Restore
    restore_values(conn, originals)
    conn.close()
    
    # Check if validation failed as expected
    output = result.stdout + result.stderr
    if "PRE-VALIDATION FAILED" in output or "GENERATION BLOCKED" in output:
        print("\n✅ TEST PASSED: Wrong value was correctly detected!")
        return True
    else:
        print("\n❌ TEST FAILED: Wrong value was NOT detected!")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        success = run_all_tests()
    else:
        success = run_single_test()
    
    sys.exit(0 if success else 1)
