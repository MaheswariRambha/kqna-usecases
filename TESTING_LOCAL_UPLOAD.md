# Testing the Local File Upload Feature

## Prerequisites
1. ✅ Backend server running on port 8000
2. ✅ Frontend server running on port 5174 (or 5173)
3. ✅ Neo4j database accessible
4. ✅ Test file available: `test_local_upload.ttl`

## Testing Steps

### Step 1: Access the Visualization Page
1. Open browser: `http://localhost:5174` (or whichever port Vite is using)
2. Navigate to the Neo4j Visualization page

### Step 2: Switch to Import Mode
1. In the "Data Source" card (left sidebar)
2. Click the "Import" tab

### Step 3: Select Local Import Source
1. You'll see two buttons: **GCS** and **Local**
2. Click the **Local** button
3. The UI should now show a file input field

### Step 4: Upload a Local File
1. Click the file input area (or "Choose File" button)
2. Navigate to: `C:\Users\MPITHANI\ont-sdbx-api\test_local_upload.ttl`
3. Select the file
4. You should see:
   - File name: `test_local_upload.ttl`
   - File size: ~1.5 KB

### Step 5: Import the File
1. Click the **"Import from Local"** button
2. Watch for loading indicators:
   - Button shows spinner
   - Status: "Uploading..." → "Loading..."
3. Wait for import to complete (should take 2-5 seconds)

### Step 6: Verify the Graph
After successful import, you should see:
- **Graph Statistics** updated with node/edge counts
  - Expected: ~6-8 nodes (3 Classes + 2 Object Properties + 3 Data Properties)
  - Expected: ~5-8 edges (relationships between entities)
- **Graph Visualization** shows nodes and connections
- **Filter by Type** shows available node types:
  - Class
  - ObjectProperty
  - DatatypeProperty
  - Individual

### Step 7: Inspect Specific Nodes
Look for these entities in the graph:
- **Classes**: Person, Organization, Product
- **Object Properties**: worksFor, produces
- **Data Properties**: hasName, hasAge, foundedYear
- **Individuals**: JohnDoe, AcmeCorp, Widget

## Expected Test File Content
The `test_local_upload.ttl` file contains:
- 3 OWL Classes (Person, Organization, Product)
- 2 Object Properties (worksFor, produces)
- 3 Data Properties (hasName, hasAge, foundedYear)
- 3 Individuals (JohnDoe, AcmeCorp, Widget)

## Troubleshooting

### Issue: "No local file selected for import"
**Solution**: Make sure to select a file before clicking Import

### Issue: "Failed to import local file"
**Possible causes**:
1. Backend not running → Check `http://localhost:8000/docs`
2. Invalid TTL syntax → Check file format
3. Neo4j connection issue → Check backend logs

### Issue: File input not showing
**Solution**: Make sure "Local" button is selected in Import Source

### Issue: Import button disabled
**Solution**: Select a valid `.ttl`, `.rdf`, or `.owl` file

## Compare with GCS Import
To verify both methods work:

### GCS Import Flow:
1. Go to Home page
2. Browse GCS files
3. Select a file
4. Import tab auto-populated
5. Click "Import from GCS"

### Local Import Flow:
1. Stay on Visualization page
2. Switch to Import tab
3. Click "Local" button
4. Choose local file
5. Click "Import from Local"

Both should result in the same graph visualization behavior!

## Success Criteria
✅ File input appears when "Local" is selected
✅ Selected file name and size display correctly
✅ Import button enables after file selection
✅ Loading indicators show during upload
✅ Graph loads after successful import
✅ Node statistics update correctly
✅ No console errors in browser DevTools
✅ No backend errors in terminal

## Clean Up After Testing
To clear the test data:
1. Click "Clear Database" button (red button in top bar)
2. Confirm the warning dialogs
3. Database should be empty
4. Ready for next test!
