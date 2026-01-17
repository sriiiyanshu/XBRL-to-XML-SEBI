# SEBI BRSR XBRL Validation Rules

This document contains all validation rules applied by the XBRL Engine before and after XML generation.

---

## Table of Contents

1. [Pre-Validation Rules](#pre-validation-rules)
   - [Data Type Validation](#1-data-type-validation)
   - [Calculation Validation](#2-calculation-validation)
   - [Required Fields Validation](#3-required-fields-validation)
   - [Dimension Validation](#4-dimension-validation)
   - [Context Validation](#5-context-validation)
2. [Post-Validation Rules](#post-validation-rules)
   - [XML Well-formedness](#6-xml-well-formedness)
   - [XBRL Schema Validation](#7-xbrl-schema-validation)
3. [Data Type Reference](#data-type-reference)
4. [Enumeration Values](#enumeration-values)
5. [Calculation Relationships](#calculation-relationships)
6. [Error Codes Reference](#error-codes-reference)

---

## Pre-Validation Rules

These rules are checked **BEFORE** XML generation. Generation is **BLOCKED** if any ERROR-level rule fails.

### 1. Data Type Validation

**Category:** `DATA_TYPE`  
**Severity:** ERROR  
**Description:** Validates that each fact value matches its expected data type from the taxonomy.

#### Rules:

| Data Type           | Validation Rule                                | Example Valid | Example Invalid |
| ------------------- | ---------------------------------------------- | ------------- | --------------- |
| `booleanItemType`   | Must be `true`, `false`, `1`, or `0`           | `true`        | `yes`           |
| `dateItemType`      | Must be `YYYY-MM-DD` format                    | `2025-03-31`  | `31-03-2025`    |
| `monetaryItemType`  | Must be numeric (integer or decimal)           | `500000`      | `5,00,000`      |
| `decimalItemType`   | Must be numeric (integer or decimal)           | `12.5`        | `12.5%`         |
| `integerItemType`   | Must be whole number                           | `100`         | `100.5`         |
| `pureItemType`      | Must be numeric (typically ratios/percentages) | `0.15`        | `15%`           |
| `percentItemType`   | Must be numeric                                | `15.5`        | `15.5 percent`  |
| `stringItemType`    | Any text value                                 | `Any text`    | -               |
| `textBlockItemType` | Any text (may contain HTML)                    | `<p>Text</p>` | -               |

#### Custom Type Patterns (from taxonomy):

| Type Name     | Pattern/Rule                                              | Description               |
| ------------- | --------------------------------------------------------- | ------------------------- |
| `CINType`     | Regex: `[A-Z]{1}[0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}` | Corporate Identity Number |
| `PANType`     | Regex: `[A-Z]{5}[0-9]{4}[A-Z]{1}`                         | Permanent Account Number  |
| `PINCodeType` | Regex: `[0-9]{6}`                                         | 6-digit PIN code          |
| `emailType`   | Valid email format                                        | Email address             |
| `phoneType`   | Valid phone format                                        | Phone number              |

#### Error Message Format:

```
[ERROR] [Row {id}] [{context}] {tag_name}: {validation_message}
```

#### Example Errors:

```
[ERROR] [Row 123] [DCYMain] in-capmkt:Turnover: Numeric value expected, got '5,00,000'
[ERROR] [Row 456] [ICYMain] in-capmkt:IsCSRApplicable: Boolean expected, got 'Yes'
[ERROR] [Row 789] [DCYMain] in-capmkt:DateOfIncorporation: Date format YYYY-MM-DD expected, got '01-01-2020'
```

---

### 2. Calculation Validation

**Category:** `CALCULATION`  
**Severity:** ERROR  
**Description:** Validates mathematical relationships between facts (totals must equal sum of components).

#### Rules:

- Parent (total) facts must equal the weighted sum of their children
- Tolerance: ±0.01 (to handle rounding)
- Only validates when at least one child fact exists

#### Calculation Relationships:

The taxonomy defines ~62 calculation relationships. Key examples:

| Parent (Total)           | Children                        | Weight |
| ------------------------ | ------------------------------- | ------ |
| `TotalEnergyConsumption` | `EnergyFromRenewableSources`    | +1.0   |
|                          | `EnergyFromNonRenewableSources` | +1.0   |
| `TotalWaterConsumption`  | `SurfaceWater`                  | +1.0   |
|                          | `GroundWater`                   | +1.0   |
|                          | `ThirdPartyWater`               | +1.0   |
| `TotalWasteGenerated`    | `HazardousWaste`                | +1.0   |
|                          | `NonHazardousWaste`             | +1.0   |
| `TotalEmployees`         | `PermanentEmployees`            | +1.0   |
|                          | `OtherThanPermanentEmployees`   | +1.0   |

#### Error Message Format:

```
[ERROR] [{context}] {tag_name}: Expected {calculated_total}, got {actual_total} (diff: {difference})
```

#### Example Errors:

```
[ERROR] [FY:2025-03-31] in-capmkt:TotalEnergyConsumption: Expected 1500, got 1600 (diff: 100)
```

---

### 3. Required Fields Validation

**Category:** `REQUIRED_FIELD`  
**Severity:** ERROR or WARNING  
**Description:** Validates that essential fields are present in the data.

#### Rules:

| Field         | Rule                                   | Severity |
| ------------- | -------------------------------------- | -------- |
| `entity_cin`  | At least one CIN must be present       | ERROR    |
| `fy_start`    | Fiscal year start date must be present | ERROR    |
| `fy_end`      | Fiscal year end date must be present   | ERROR    |
| Minimum facts | At least 10 facts should be present    | WARNING  |

#### Example Errors:

```
[ERROR] entity_cin: No entity CIN found in data
[WARNING] brsr_data: Only 5 facts found. BRSR reports typically have 100+ facts.
```

---

### 4. Dimension Validation

**Category:** `DIMENSION`  
**Severity:** ERROR  
**Description:** Validates that facts requiring specific dimensions have them provided.

#### Rules:

Some XBRL tags require specific dimensional context. For example:

- Director-related tags require `DirectorAxis`
- Product-related tags require `ProductAxis`
- Location-related tags require `LocationAxis`

#### Required Dimensions by Tag Pattern:

| Tag Pattern                | Required Axis                          |
| -------------------------- | -------------------------------------- |
| `Director*`                | `in-capmkt:DirectorAxis`               |
| `KeyManagerialPersonnel*`  | `in-capmkt:KeyManagerialPersonnelAxis` |
| `StockExchange*`           | `in-capmkt:StockExchangeAxis`          |
| `Product*` (certain tags)  | `in-capmkt:ProductAxis`                |
| `Location*` (certain tags) | `in-capmkt:LocationAxis`               |

#### Error Message Format:

```
[ERROR] [Row {id}] [{context}] {tag_name}: Required dimension '{axis_name}' not provided
```

#### Example Errors:

```
[ERROR] [Row 123] [DCYMain] in-capmkt:DirectorName: Required dimension 'in-capmkt:DirectorAxis' not provided
```

---

### 5. Context Validation

**Category:** `CONTEXT`  
**Severity:** WARNING  
**Description:** Validates context consistency and completeness.

#### Rules:

| Rule                    | Severity | Description                                       |
| ----------------------- | -------- | ------------------------------------------------- |
| Context ID required     | WARNING  | All facts should have a `context_id` assigned     |
| Valid context reference | WARNING  | Context ID must exist in `context_ordering` table |

#### Example Warnings:

```
[WARNING] context_id: 15 facts have no context_id assigned
```

---

## Post-Validation Rules

These rules are checked **AFTER** XML generation to ensure the output is valid.

### 6. XML Well-formedness

**Category:** `XML_WELLFORMED`  
**Severity:** ERROR  
**Description:** Validates that the generated XML is syntactically correct.

#### Rules:

- Valid XML declaration
- Properly nested elements
- All tags closed
- Valid character encoding (UTF-8)
- No illegal XML characters

#### Example Errors:

```
[ERROR] output.xml: XML Syntax Error: Opening and ending tag mismatch: xbrli line 1 and xbrl, line 1, column 12345
```

---

### 7. XBRL Schema Validation

**Category:** `XBRL_SCHEMA`  
**Severity:** ERROR or WARNING  
**Description:** Validates against XBRL 2.1 specification using Arelle.

#### Rules:

- Valid namespace declarations
- Valid schema references
- Valid context definitions
- Valid unit definitions
- Valid fact references to contexts and units
- Dimensional validity

#### Example Errors:

```
[ERROR] [Line 123] xbrl:contextRef not found: DCYMain
[ERROR] [Line 456] xbrl:unitRef not found: USD
```

---

## Data Type Reference

### Standard XBRL Types

| Type                       | Description          | Example             |
| -------------------------- | -------------------- | ------------------- |
| `xbrli:stringItemType`     | Plain text           | `Company Name`      |
| `xbrli:booleanItemType`    | True/False           | `true`              |
| `xbrli:dateItemType`       | ISO date             | `2025-03-31`        |
| `xbrli:monetaryItemType`   | Currency amount      | `1000000`           |
| `xbrli:decimalItemType`    | Decimal number       | `12.345`            |
| `xbrli:integerItemType`    | Whole number         | `100`               |
| `xbrli:pureItemType`       | Dimensionless number | `0.15`              |
| `nonnum:textBlockItemType` | HTML/formatted text  | `<p>Details...</p>` |

### SEBI Custom Types

| Type                        | Description               | Validation           |
| --------------------------- | ------------------------- | -------------------- |
| `in-capmkt:CINType`         | Corporate Identity Number | 21-char alphanumeric |
| `in-capmkt:PANType`         | PAN Card Number           | 10-char alphanumeric |
| `in-capmkt:percentItemType` | Percentage value          | Numeric              |
| `in-capmkt:emailType`       | Email address             | Valid email format   |

---

## Enumeration Values

### Yes/No Enumerations

Many BRSR fields use Yes/No enumerations:

| Field Pattern   | Allowed Values |
| --------------- | -------------- |
| `Is*Applicable` | `Yes`, `No`    |
| `Whether*`      | `Yes`, `No`    |
| `Does*`         | `Yes`, `No`    |

### Other Enumerations

| Field               | Allowed Values       |
| ------------------- | -------------------- |
| `TypeOfCompany`     | `Listed`, `Unlisted` |
| `CategoryOfCompany` | As per Companies Act |
| `SectorAsPerNIC`    | NIC sector codes     |

---

## Calculation Relationships

### Energy Calculations

```
TotalEnergyConsumption =
    + EnergyFromRenewableSources
    + EnergyFromNonRenewableSources

TotalEnergyIntensity = TotalEnergyConsumption / Turnover
```

### Water Calculations

```
TotalWaterConsumption =
    + SurfaceWater
    + GroundWater
    + ThirdPartyWater
    + SeawaterDesalinatedWater
    + Others

TotalWaterWithdrawal - TotalWaterDischarge = NetWaterConsumption
```

### Waste Calculations

```
TotalWasteGenerated =
    + HazardousWaste
    + NonHazardousWaste

PlasticWasteGenerated =
    + PlasticWasteRecycled
    + PlasticWasteReused
    + PlasticWasteDisposed
```

### Employee Calculations

```
TotalEmployees =
    + PermanentEmployees
    + OtherThanPermanentEmployees

TotalWorkers =
    + PermanentWorkers
    + OtherThanPermanentWorkers
```

---

## Error Codes Reference

| Code    | Category       | Severity | Description                       |
| ------- | -------------- | -------- | --------------------------------- |
| `DT001` | DATA_TYPE      | ERROR    | Invalid boolean value             |
| `DT002` | DATA_TYPE      | ERROR    | Invalid date format               |
| `DT003` | DATA_TYPE      | ERROR    | Invalid numeric value             |
| `DT004` | DATA_TYPE      | ERROR    | Value not in enumeration          |
| `DT005` | DATA_TYPE      | ERROR    | Pattern mismatch (CIN, PAN, etc.) |
| `CA001` | CALCULATION    | ERROR    | Total does not match sum          |
| `RF001` | REQUIRED_FIELD | ERROR    | Missing CIN                       |
| `RF002` | REQUIRED_FIELD | ERROR    | Missing fiscal year               |
| `RF003` | REQUIRED_FIELD | WARNING  | Insufficient facts                |
| `DM001` | DIMENSION      | ERROR    | Missing required dimension        |
| `CX001` | CONTEXT        | WARNING  | Missing context ID                |
| `XW001` | XML_WELLFORMED | ERROR    | XML syntax error                  |
| `XS001` | XBRL_SCHEMA    | ERROR    | Schema validation error           |

---

## Validation Report Files

When validation finds errors or warnings, reports are automatically generated:

### 1. `validation_report.md`

Human-readable Markdown report with tables of all issues.

### 2. `validation_report.json`

Machine-readable JSON for integration with other systems.

### Report Structure (JSON):

```json
{
  "passed": false,
  "summary": "Errors: 5, Warnings: 2, Info: 0",
  "errors": [
    {
      "severity": "ERROR",
      "category": "DATA_TYPE",
      "tag_name": "in-capmkt:Turnover",
      "message": "Numeric value expected, got '5,00,000'",
      "row_id": 123,
      "context": "DCYMain"
    }
  ],
  "warnings": [...],
  "info": [...]
}
```

---

## How to Fix Common Errors

### Invalid Numeric Values

```
Error: Numeric value expected, got '5,00,000'
Fix: Remove commas and formatting → '500000'
```

### Invalid Dates

```
Error: Date format YYYY-MM-DD expected, got '31-03-2025'
Fix: Reformat to ISO format → '2025-03-31'
```

### Invalid Boolean

```
Error: Boolean expected, got 'Yes'
Fix: Use lowercase → 'true' or 'false'
```

### Missing Dimension

```
Error: Required dimension 'in-capmkt:DirectorAxis' not provided
Fix: Add dimension to the fact's dimensions JSON:
     {"in-capmkt:DirectorAxis": "in-capmkt:Director1Member"}
```

### Calculation Mismatch

```
Error: TotalEnergy: Expected 1500, got 1600
Fix: Verify component values add up correctly:
     - Check RenewableEnergy + NonRenewableEnergy = TotalEnergy
     - Update either total or components
```

---

_Document Version: 1.0_  
_Last Updated: January 2026_
