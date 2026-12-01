import io
import chess.pgn

def parse_pgn_text(text: str) -> dict:
    """Parse first PGN game and return metadata. Raises ValueError for invalid/empty input."""
    if not text or not text.strip():
        raise ValueError("The PGN content is empty.")
    game = chess.pgn.read_game(io.StringIO(text))
    if game is None:
        raise ValueError("No valid PGN game was found.")
    if game.errors:
        raise ValueError("The PGN contains parsing errors: " + "; ".join(str(e) for e in game.errors[:3]))
    board = game.board()
    moves = 0
    for move in game.mainline_moves():
        board.push(move)
        moves += 1
    headers = game.headers
    return {
        "white": headers.get("White", "White"),
        "black": headers.get("Black", "Black"),
        "result": headers.get("Result", "*"),
        "date": headers.get("Date", "Unknown"),
        "event": headers.get("Event", "Unknown"),
        "site": headers.get("Site", "Unknown"),
        "opening": headers.get("Opening", "Not provided"),
        "plies": moves,
        "full_moves": (moves + 1) // 2,
        "final_fen": board.fen(),
    }
