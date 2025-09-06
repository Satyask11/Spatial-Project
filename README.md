# Django Spatial API (SpatiaLite) - Portable Version

This project provides a small Django REST API to store and query spatial data (Points and Polygons).
It supports two running modes:
1. **Spatial mode** (default) - uses GeoDjango + SpatiaLite (requires mod_spatialite DLL on Windows).
2. **Fallback mode** - uses regular SQLite + JSONField and a pure-Python point-in-polygon algorithm
   so the project can run without native spatial libraries (useful for reviewers).

## How to run (recommended workflow)

1. Extract the project in PyCharm or any folder.
2. Create a virtual environment and activate it:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Configure environment (two options):

   **Option A — Run with SpatiaLite (spatial features, recommended):**
   - Install a SpatiaLite build for Windows and place `mod_spatialite.dll` somewhere, e.g. `C:\spatialite\mod_spatialite.dll`.
   - Create a `.env` file in the project root (or set environment variables manually) with:
     ```
     USE_SPATIAL=true
     SPATIALITE_LIBRARY_PATH=C:\spatialite\mod_spatialite.dll
     ```

   **Option B — Fallback mode (no native DLLs required):**
   - Create a `.env` file with:
     ```
     USE_SPATIAL=false
     ```
   This will use JSON storage for geometries and a Python-based inside-polygon check.

5. Run migrations and start the server:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```

6. API endpoints (after server starts):
   - `POST /api/points/` — create/list points (use GeoJSON `location` field in spatial mode; same JSON in fallback mode)
   - `POST /api/polygons/` — create/list polygons (use GeoJSON `geom` field)
   - `POST /api/points/within_polygon/` — find points within polygon (send `polygon_id` or `polygon_geojson`)
   - `GET  /api/polygons/<id>/points/` — list points inside polygon

## Notes for reviewers / submission
- **Do not commit your local DLL path.** Use `.env` or environment variables as shown.
- The project will automatically load `.env` if present (python-dotenv).
- If you provide a GitHub link, include instructions in the README as above so the reviewer can run in fallback mode.
- If reviewers want the full spatial features, they can install SpatiaLite and set `USE_SPATIAL=true` and `SPATIALITE_LIBRARY_PATH` accordingly.

## Troubleshooting
- If you see `unable to load extension` errors in spatial mode, check:
  - The DLL bitness (x64 vs x86) matches your Python.
  - SPATIALITE_LIBRARY_PATH is the correct absolute path.
  - Try installing `pysqlite3-binary` (included in requirements) to help with extension loading.
- If migrations fail, delete `db.sqlite3` and re-run migrations after fixing settings.

## Contact
If you want me to push this version to a GitHub-ready structure (with `.gitignore`, license, and CI), tell me and I will prepare it.
