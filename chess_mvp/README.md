# Chess Learning MVP Prototype

A minimal Streamlit prototype for the chess learning concept. It accepts PGN uploads, extracts game metadata and move count, and displays a clearly labeled demonstration analysis report. Analysis scores and feedback are illustrative placeholder data until a real chess engine and validated metrics are integrated.

## Run locally
1. Install Python 3.10+
2. From this folder: `pip install -r requirements.txt`
3. Run: `streamlit run app.py`

## Prototype limitations
- No account system, cloud storage, payments, multiplayer, or external AI.
- PGN metadata is parsed with python-chess.
- The report's score profile, findings, and tips are sample data and are NOT computed from the uploaded game.
- Uploaded games are processed in-memory for the session; this app does not intentionally persist uploads.

## Structure
- `app.py`: page routing and UI
- `analysis/pgn_parser.py`: PGN metadata extraction
- `analysis/demo_report.py`: sample report data
- `components/ui.py`: reusable UI elements
- `assets/style.css`: visual styling
