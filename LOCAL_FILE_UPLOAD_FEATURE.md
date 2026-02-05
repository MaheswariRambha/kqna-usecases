# Local File Upload Feature

## Overview
Added the ability for users to upload TTL/RDF/OWL ontology files directly from their local computer as an alternative to importing from Google Cloud Storage (GCS).

## Changes Made

### 1. Backend API Service (`react_frontend/src/services/graphApiService.ts`)
- **Added Function**: `importFromLocalFile(file: File)`
  - Accepts a File object from the user's file system
  - Creates FormData and sends POST request to `/api/graph/import/ttl`
  - Returns upload response with success/failure details

### 2. Frontend Component (`react_frontend/src/pages/Neo4jVisualizationPageV2.tsx`)

#### Imports
- Added `importFromLocalFile` to imports from graphApiService

#### State Variables
```typescript
const [importSource, setImportSource] = useState<'gcs' | 'local'>('gcs');
const [selectedLocalFile, setSelectedLocalFile] = useState<File | null>(null);
```

#### New Callback Function
- **`importLocalFileAndLoadData()`**: Handles local file import
  - Validates file selection
  - Sets loading and import status
  - Calls `importFromLocalFile()` API function
  - Loads data after successful import
  - Handles errors and resets state

#### UI Updates
The import tab now shows:

1. **Import Source Selection** (2 toggle buttons)
   - **GCS**: Import from Google Cloud Storage (existing functionality)
   - **Local**: Upload from local computer (NEW)

2. **Conditional Content Based on Source**

   **When "GCS" is selected:**
   - Shows GCS file path if a file was selected from home page
   - "Import from GCS" button to trigger download and import
   - OR "Select File" button to go back to file browser

   **When "Local" is selected:**
   - File input field accepting `.ttl`, `.rdf`, `.owl` files
   - Selected file name and size display
   - "Import from Local" button to upload and import
   - Button disabled until a file is selected

## User Flow

### Option 1: Import from GCS (Existing)
1. Navigate to home page
2. Browse GCS bucket files
3. Click on a file
4. Redirected to visualization page with file selected
5. Import tab shows GCS file path
6. Click "Import from GCS"

### Option 2: Import from Local (NEW)
1. Navigate to visualization page (or switch to Import tab)
2. Click "Local" button in Import Source selection
3. Click file input to browse local files
4. Select a `.ttl`, `.rdf`, or `.owl` file
5. See file name and size confirmation
6. Click "Import from Local" button
7. File uploads to backend and imports to Neo4j

## Technical Details

### File Input Styling
- Custom styled file input with blue theme
- Accepts ontology file formats: `.ttl`, `.rdf`, `.owl`
- Shows file metadata (name and size in KB)

### Loading States
During local file import:
- Button shows spinner with "Uploading..." status
- Then "Loading..." while graph data loads
- Import status tracked: `idle` → `uploading` → `complete`

### Error Handling
- Validates file selection before import
- Displays error alerts for failed imports
- Resets import status on error

## API Endpoint Used
**POST** `/api/graph/import/ttl`
- Accepts: `multipart/form-data` with file field
- Backend processes TTL/RDF/OWL files
- Returns success/failure response

## Benefits
1. **Flexibility**: Users can choose between cloud and local files
2. **No GCS Required**: Can test with local files without cloud setup
3. **Quick Testing**: Easier to test with local development files
4. **Same Backend**: Uses existing `/import/ttl` endpoint (no backend changes needed)

## Testing
To test the feature:
1. Start backend: `python main.py`
2. Start frontend: `cd react_frontend && npm run dev`
3. Navigate to Neo4j Visualization page
4. Switch to "Import" tab
5. Select "Local" import source
6. Choose a TTL file from your computer
7. Click "Import from Local"
8. Verify the graph loads correctly

## Files Modified
1. `react_frontend/src/services/graphApiService.ts` - Added importFromLocalFile()
2. `react_frontend/src/pages/Neo4jVisualizationPageV2.tsx` - Added UI and state management
