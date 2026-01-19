#!/bin/bash
# ============================================================================
# XBRL-to-XML-SEBI Complete Setup Script
# ============================================================================
# This script sets up everything needed to run the BRSR XBRL Engine.
#
# Prerequisites:
#   - PostgreSQL installed and running
#   - Python 3.8+ installed
#   - pip installed
#
# Usage:
#   chmod +x setup.sh
#   ./setup.sh
# ============================================================================

set -e  # Exit on any error

echo "============================================================"
echo "XBRL-to-XML-SEBI Setup Script"
echo "============================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Configuration - CHANGE THESE AS NEEDED
DB_NAME="XBRL_XML"
DB_USER="developer"
DB_PASS="sriyanshuazad"
DB_HOST="localhost"

echo -e "${YELLOW}Configuration:${NC}"
echo "  Database: $DB_NAME"
echo "  User:     $DB_USER"
echo "  Host:     $DB_HOST"
echo ""

# ============================================================================
# Step 1: Check Prerequisites
# ============================================================================
echo -e "${YELLOW}Step 1: Checking prerequisites...${NC}"

# Check PostgreSQL
if ! command -v psql &> /dev/null; then
    echo -e "${RED}❌ PostgreSQL (psql) not found. Please install PostgreSQL.${NC}"
    exit 1
fi
echo -e "${GREEN}✓ PostgreSQL found${NC}"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 not found. Please install Python 3.8+${NC}"
    exit 1
fi
PYTHON_VERSION=$(python3 --version)
echo -e "${GREEN}✓ $PYTHON_VERSION${NC}"

# Check pip
if ! command -v pip3 &> /dev/null; then
    echo -e "${RED}❌ pip3 not found. Please install pip.${NC}"
    exit 1
fi
echo -e "${GREEN}✓ pip3 found${NC}"

echo ""

# ============================================================================
# Step 2: Install Python Dependencies
# ============================================================================
echo -e "${YELLOW}Step 2: Installing Python dependencies...${NC}"

pip3 install -r requirements.txt --quiet

echo -e "${GREEN}✓ Python dependencies installed${NC}"
echo ""

# ============================================================================
# Step 3: Create Database
# ============================================================================
echo -e "${YELLOW}Step 3: Setting up PostgreSQL database...${NC}"

# Check if database exists
if psql -U postgres -lqt 2>/dev/null | cut -d \| -f 1 | grep -qw "$DB_NAME"; then
    echo -e "${YELLOW}  Database '$DB_NAME' already exists.${NC}"
    read -p "  Drop and recreate? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        psql -U postgres -c "DROP DATABASE IF EXISTS \"$DB_NAME\";" 2>/dev/null
        echo -e "  Dropped existing database."
    fi
fi

# Create database if it doesn't exist
psql -U postgres -tc "SELECT 1 FROM pg_database WHERE datname = '$DB_NAME'" 2>/dev/null | grep -q 1 || \
    psql -U postgres -c "CREATE DATABASE \"$DB_NAME\";" 2>/dev/null

echo -e "${GREEN}✓ Database '$DB_NAME' ready${NC}"

# Run the SQL setup script
echo -e "  Running postgres.sql..."
psql -U postgres -d "$DB_NAME" -f postgres.sql 2>/dev/null

echo -e "${GREEN}✓ Database tables created${NC}"
echo ""

# ============================================================================
# Step 4: Load Taxonomy
# ============================================================================
echo -e "${YELLOW}Step 4: Loading BRSR taxonomy...${NC}"

python3 schema_loader.py

echo -e "${GREEN}✓ Taxonomy loaded${NC}"
echo ""

# ============================================================================
# Step 5: Verify Setup
# ============================================================================
echo -e "${YELLOW}Step 5: Verifying setup...${NC}"

# Check taxonomy count
TAXONOMY_COUNT=$(psql -U "$DB_USER" -d "$DB_NAME" -t -c "SELECT COUNT(*) FROM taxonomy_map;" 2>/dev/null | tr -d ' ')
echo -e "  Taxonomy tags loaded: $TAXONOMY_COUNT"

# Check tables
TABLE_COUNT=$(psql -U "$DB_USER" -d "$DB_NAME" -t -c "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public';" 2>/dev/null | tr -d ' ')
echo -e "  Tables created: $TABLE_COUNT"

if [ "$TAXONOMY_COUNT" -gt 0 ] && [ "$TABLE_COUNT" -ge 6 ]; then
    echo -e "${GREEN}✓ Setup verified successfully!${NC}"
else
    echo -e "${RED}❌ Setup verification failed. Please check the logs.${NC}"
    exit 1
fi

echo ""

# ============================================================================
# Complete!
# ============================================================================
echo "============================================================"
echo -e "${GREEN}✅ SETUP COMPLETE!${NC}"
echo "============================================================"
echo ""
echo "Next steps:"
echo ""
echo "1. Import an XML file:"
echo "   # Edit INPUT_XML_PATH in xml_importer.py, then:"
echo "   python xml_importer.py"
echo ""
echo "2. Generate XML output:"
echo "   python main_bitperfect.py"
echo ""
echo "3. Run the API server:"
echo "   python -m uvicorn api:app --port 8000"
echo ""
echo "4. Test bit-perfect regeneration (all files):"
echo "   python test_all_xml.py"
echo ""
echo "============================================================"
