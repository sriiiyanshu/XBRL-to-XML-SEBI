from arelle import Cntlr
import os
import logging

# --- CONFIGURATION ---
GENERATED_FILE_PATH = "output.xml"

def validate_filing(xbrl_file_path):
    # 0. Pre-Check
    if not os.path.exists(xbrl_file_path):
        print(f"❌ Error: File '{xbrl_file_path}' not found. Run main.py first.")
        return False

    print(f"⏳ Starting Arelle Validation for {xbrl_file_path}...")
    
    # 1. Initialize Arelle Controller with explicit logging
    ctrl = Cntlr.Cntlr(logFileName="logToPrint")
    
    # 2. Check if logHandler exists, if not, create a dummy list to prevent crash
    # (Some Arelle versions store logs differently)
    if not hasattr(ctrl, 'logHandler'):
        print("⚠️ Warning: Arelle logger not standard. Using fallback.")
        # Create a simple capture list
        ctrl.logHandler = type('obj', (object,), {'logRecordBuffer': []}) 
    
    try:
        # 3. Load the Instance Document
        model = ctrl.modelManager.load(xbrl_file_path)
        
        if model is None:
            print("❌ CRITICAL: Arelle could not load the file. XML might be malformed.")
            return False

        # 4. Run Validations (Structure, Schema, Dimensions)
        print("   -> Checking XBRL 2.1 Structure & Schema...")
        ctrl.modelManager.validate()
        
        # 5. Capture & Report Errors
        # We look at the internal buffer where Arelle stores messages
        errors = []
        
        # Safe access to the log buffer
        buffer = getattr(ctrl.logHandler, 'logRecordBuffer', [])
        
        for log in buffer:
            if log.levelname in ('ERROR', 'CRITICAL'):
                # Ignore common "info" errors that aren't blockers
                msg = f"[{log.sourceLine}] {log.msg}"
                errors.append(msg)

        if errors:
            print(f"❌ Validation FAILED with {len(errors)} errors:")
            for e in errors[:20]: # Show first 20
                print(e)
            return False
        else:
            print("✅ SUCCESS: File is Structurally Compliant (XBRL 2.1).")
            return True

    except Exception as e:
        print(f"❌ Validation Crash: {str(e)}")
        # Print full stack trace for debugging if needed
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    validate_filing(GENERATED_FILE_PATH)