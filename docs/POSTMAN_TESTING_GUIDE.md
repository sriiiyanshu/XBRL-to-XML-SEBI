# Postman Testing Guide - BRSR XBRL Engine API

## 🚀 Quick Start

### Step 1: Start the API Server

Open a terminal and run:

```bash
cd /Users/sriyanshuazad/Desktop/cc/XBRL-to-XML-SEBI
python3 -m uvicorn api:app --port 8000
```

You should see:

```
INFO:     Started server process
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

## 📮 Postman Configuration

### Step 2: Create a New Request in Postman

1. **Open Postman** application
2. Click **"New"** → **"HTTP Request"**
3. Configure the request as follows:

#### Request Settings

| Setting     | Value                                    |
| ----------- | ---------------------------------------- |
| **Method**  | `POST`                                   |
| **URL**     | `http://127.0.0.1:8000/api/generate-xml` |
| **Headers** | `Content-Type: application/json`         |

#### Headers Tab

Click on **Headers** tab and add:

```
Key: Content-Type
Value: application/json
```

---

## 📝 Test Case 1: Simple Test (3 Facts)

### Step 3: Set Request Body

1. Click on **Body** tab
2. Select **raw** radio button
3. Select **JSON** from the dropdown (right side)
4. Paste this JSON:

```json
{
  "entity": {
    "cin": "L74210TG1983PLC004132",
    "name": "Azad Engineering Limited"
  },
  "reporting_period": {
    "start": "2024-04-01",
    "end": "2025-03-31"
  },
  "facts": [
    {
      "tag": "in-capmkt:NameOfTheCompany",
      "value": "Azad Engineering Limited",
      "period": "instant"
    },
    {
      "tag": "in-capmkt:DateOfStartOfFinancialYear",
      "value": "2024-04-01",
      "period": "duration"
    },
    {
      "tag": "in-capmkt:DateOfEndOfFinancialYear",
      "value": "2025-03-31",
      "period": "duration"
    }
  ],
  "options": {
    "sections": ["full"]
  }
}
```

### Step 4: Send Request

Click the **Send** button

---

## ✅ Expected Response

### Success Response (HTTP 200)

**Status**: `200 OK`  
**Response Time**: ~2-3 seconds  
**Size**: ~620 KB

**Headers** (Response):

```
Content-Type: application/xml; charset=utf-8
Content-Length: 620074
```

**Body Preview** (XML):

```xml
<?xml version="1.0" encoding="utf-8"?>
<xbrli:xbrl xmlns:xbrli="http://www.xbrl.org/2003/instance"
            xmlns:xbrldi="http://xbrl.org/2006/xbrldi"
            xmlns:in-capmkt="https://www.sebi.gov.in/in-capmkt" ...>
  <!-- Full XBRL XML content -->
</xbrli:xbrl>
```

### Save the Response

1. Click on the response area
2. Click **Save Response** dropdown
3. Select **Save to a file**
4. Save as `postman_test_output.xml`

---

## 🧪 Test Case 2: Complete Test (Multiple Facts)

### Using the Medium Template (18 Valid Tags)

**Important**: The `api_test_complete.json` file contains many tags that don't exist in the taxonomy database. Use `api_test_medium.json` instead for a working multi-fact test.

1. In Postman, click **Body** tab
2. Select **raw** → **JSON**
3. Copy the content from `templates/api_test_medium.json`:

```bash
# In terminal, display the file content:
cat templates/api_test_medium.json
```

4. Paste the entire JSON into Postman body
5. Click **Send**

**Expected Result**: HTTP 200 with ~620 KB XML output

### ⚠️ Important: Tag Validation

**Common Error - 422 Unprocessable Entity**

If you get this error:

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": ["body"],
      "msg": "Field required"
    }
  ]
}
```

**Causes**:

1. ❌ Wrong field names in `reporting_period`:
   - Use `start_date` and `end_date` (NOT `start` and `end`)
2. ❌ Extra fields like `instant_date` in `reporting_period`
3. ❌ Extra options like `validate`, `output_format`, `include_schemaRef`

**Correct Format**:

```json
{
  "reporting_period": {
    "start_date": "2023-04-01", // ✅ Must be "start_date"
    "end_date": "2024-03-31" // ✅ Must be "end_date"
  },
  "options": {
    "sections": ["full"] // ✅ Only this option is used
  }
}
```

**Common Error - 500 Internal Server Error (Tag Not Found)**

If you get:

```json
{
  "detail": "insert or update on table \"brsr_data\" violates foreign key constraint..."
}
```

**Cause**: The tag doesn't exist in the `taxonomy_map` table.

**Solution**: Only use tags from the reference file `templates/BRSR_TAGS_LIST.csv` (1073 valid tags).

---

## 📝 Test Case 3: Custom Company Data

### Testing with Your Own Data

```json
{
  "entity": {
    "cin": "U12345AB1234PLC567890",
    "name": "Your Company Name"
  },
  "reporting_period": {
    "start": "2024-04-01",
    "end": "2025-03-31"
  },
  "facts": [
    {
      "tag": "in-capmkt:NameOfTheCompany",
      "value": "Your Company Name",
      "period": "instant"
    },
    {
      "tag": "in-capmkt:CorporateIdentityNumber",
      "value": "U12345AB1234PLC567890",
      "period": "duration"
    },
    {
      "tag": "in-capmkt:DateOfStartOfFinancialYear",
      "value": "2024-04-01",
      "period": "duration"
    },
    {
      "tag": "in-capmkt:DateOfEndOfFinancialYear",
      "value": "2025-03-31",
      "period": "duration"
    },
    {
      "tag": "in-capmkt:TotalNumberOfBoardOfDirectors",
      "value": "8",
      "period": "duration",
      "unit": "pure",
      "decimals": "0"
    },
    {
      "tag": "in-capmkt:Turnover",
      "value": "1000000000",
      "period": "duration",
      "unit": "INR",
      "decimals": "0"
    }
  ],
  "options": {
    "sections": ["full"]
  }
}
```

---

## 🔍 Validating the Response

### Check Response Status

- ✅ **200 OK** = Success
- ❌ **400 Bad Request** = Invalid JSON or missing required fields
- ❌ **500 Internal Server Error** = Database or XML generation error

### Verify XML Structure

1. After receiving the response, click on **Visualize** tab (if available)
2. Or click on **Pretty** button to format the XML
3. Check for:
   - `<?xml version="1.0"?>` declaration
   - Root element: `<xbrli:xbrl>`
   - Context definitions: `<xbrli:context>`
   - Unit definitions: `<xbrli:unit>`
   - Fact values: `<in-capmkt:TagName>`

### Validate XML Content

Look for your submitted data in the XML response:

```xml
<in-capmkt:NameOfTheCompany contextRef="ICYMain">Your Company Name</in-capmkt:NameOfTheCompany>
<in-capmkt:DateOfStartOfFinancialYear contextRef="DCYMain">2024-04-01</in-capmkt:DateOfStartOfFinancialYear>
```

---

## 📋 Postman Collection Setup

### Save as Collection

1. Click **Save** button in Postman
2. Name it: `BRSR XBRL Engine`
3. Create a new collection or add to existing
4. Save the request

### Create Multiple Requests

Create separate requests for different test scenarios:

1. **Simple Test** - 3 basic facts
2. **Complete Test** - All 113 facts from template
3. **Custom Company** - Your specific data
4. **Error Test** - Invalid tags/data

---

## 🧩 Common Test Scenarios

### Scenario 1: Test Tag Validation

**Invalid Tag (without prefix)**:

```json
{
  "entity": {...},
  "facts": [
    {
      "tag": "NameOfTheCompany",  // ❌ Missing "in-capmkt:" prefix
      "value": "Test Company"
    }
  ]
}
```

**Expected**: Database foreign key error or validation error

---

### Scenario 2: Test Required Fields

**Missing Entity CIN**:

```json
{
  "entity": {
    "name": "Test Company"
    // ❌ Missing "cin" field
  },
  "facts": [...]
}
```

**Expected**: 422 Unprocessable Entity or 400 Bad Request

---

### Scenario 3: Test Numeric Values

```json
{
  "facts": [
    {
      "tag": "in-capmkt:TotalNumberOfBoardOfDirectors",
      "value": "8",
      "period": "duration",
      "unit": "pure",
      "decimals": "0"
    },
    {
      "tag": "in-capmkt:Turnover",
      "value": "4529280000",
      "period": "duration",
      "unit": "INR",
      "decimals": "0"
    }
  ]
}
```

---

## 🎯 Advanced Testing

### Using Postman Tests Tab

Add automated validation in the **Tests** tab:

```javascript
// Check status code
pm.test("Status code is 200", function () {
  pm.response.to.have.status(200);
});

// Check response time
pm.test("Response time is less than 5000ms", function () {
  pm.expect(pm.response.responseTime).to.be.below(5000);
});

// Check content type
pm.test("Content-Type is XML", function () {
  pm.response.to.have.header("Content-Type", "application/xml; charset=utf-8");
});

// Check response contains XBRL
pm.test("Response contains XBRL structure", function () {
  pm.expect(pm.response.text()).to.include("xbrli:xbrl");
  pm.expect(pm.response.text()).to.include("in-capmkt:");
});

// Check response size
pm.test("Response size is greater than 100KB", function () {
  pm.expect(pm.response.size().body).to.be.above(100000);
});
```

---

## 🔧 Troubleshooting

### Issue 1: Connection Refused

**Error**: `Error: connect ECONNREFUSED 127.0.0.1:8000`

**Solution**:

```bash
# Check if API server is running
lsof -i :8000

# If not running, start it:
python3 -m uvicorn api:app --port 8000
```

---

### Issue 2: 500 Internal Server Error

**Possible Causes**:

- Database connection failed
- PostgreSQL not running
- Invalid SQL in query

**Solution**:

```bash
# Check PostgreSQL status
brew services list | grep postgresql

# Start PostgreSQL if needed
brew services start postgresql

# Check API logs in terminal
```

---

### Issue 3: Invalid Tag Error

**Error in response**: Foreign key constraint violation

**Solution**: Ensure all tags have `in-capmkt:` prefix and exist in taxonomy

**Verify tag exists**:

```sql
-- Run in PostgreSQL
SELECT * FROM taxonomy_map WHERE concept LIKE '%YourTagName%';
```

---

## 📁 Using Postman File Import

### Option 1: Import from File

1. Click **Import** button in Postman
2. Select **File**
3. Browse to `templates/api_test_simple.json`
4. Postman will import as a request body template

### Option 2: Use Pre-request Script

Add this in **Pre-request Script** tab to load from file:

```javascript
// Load test data
const testData = {
  entity: {
    cin: pm.environment.get("test_cin") || "L74210TG1983PLC004132",
    name: pm.environment.get("test_company") || "Test Company",
  },
  reporting_period: {
    start: "2024-04-01",
    end: "2025-03-31",
  },
  facts: pm.variables.get("test_facts") || [],
};

pm.request.body.raw = JSON.stringify(testData);
```

---

## 🎨 Postman Environment Variables

### Create Environment

1. Click **Environments** in left sidebar
2. Click **+** to create new environment
3. Name it: `BRSR XBRL Local`
4. Add variables:

| Variable       | Initial Value              | Current Value              |
| -------------- | -------------------------- | -------------------------- |
| `base_url`     | `http://127.0.0.1:8000`    | `http://127.0.0.1:8000`    |
| `test_cin`     | `L74210TG1983PLC004132`    | `L74210TG1983PLC004132`    |
| `test_company` | `Azad Engineering Limited` | `Azad Engineering Limited` |
| `fy_start`     | `2024-04-01`               | `2024-04-01`               |
| `fy_end`       | `2025-03-31`               | `2025-03-31`               |

5. Use in request: `{{base_url}}/api/generate-xml`

---

## 📸 Screenshot Checklist

When testing, verify these in Postman:

- [x] Request method is **POST**
- [x] URL is `http://127.0.0.1:8000/api/generate-xml`
- [x] Header `Content-Type: application/json` is set
- [x] Body type is **raw** and **JSON**
- [x] JSON is valid (green checkmark in Postman)
- [x] Response status is **200 OK**
- [x] Response shows **XML** content
- [x] Response size is ~620 KB
- [x] Response time is 2-5 seconds

---

## 🎓 Pro Tips

### Tip 1: Save Response to File

In Postman, click the dropdown next to **Save Response** → **Save to a file** → Choose location

### Tip 2: Compare Responses

Use Postman's **History** feature to compare different test runs

### Tip 3: Use Collections Runner

Run multiple requests sequentially using **Collection Runner**

### Tip 4: Export for Team

Export collection as JSON and share with your team:
**Collections** → **...** → **Export** → **Collection v2.1**

### Tip 5: Monitor Response Time

Track API performance over multiple runs in Collection Runner

---

## 🔗 Quick Reference

**API Endpoint**: `http://127.0.0.1:8000/api/generate-xml`  
**Method**: `POST`  
**Content-Type**: `application/json`  
**Test Files**:

- `templates/api_test_simple.json` (3 facts)
- `templates/api_test_complete.json` (113 facts)

**Tag Reference**: `templates/BRSR_TAGS_LIST.csv` (1073 tags)

---

## 📞 Need Help?

If you encounter issues:

1. Check API server logs in terminal
2. Verify PostgreSQL is running
3. Check `API_TEST_RESULTS.md` for detailed test documentation
4. Review `QUICKSTART.md` for setup instructions

---

**Happy Testing!** 🚀
