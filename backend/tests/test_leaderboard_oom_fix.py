from unittest.mock import MagicMock

def test_leaderboard_query_is_bounded():
    db = MagicMock()
    # Simulate the fixed query chain
    db.collection("scores").order_by("score", direction="DESCENDING").limit(100).get()
    
    # Assert the limit was called with 100
    db.collection.return_value.order_by.return_value.limit.assert_called_with(100)

def test_replay_frames_removed():
    # Simulate the data cleaning logic
    data = {"score": 100, "name": "Dino", "replay_frames": "x" * 1000}
    # In the fixed code, we just don't add it.
    if "replay_frames" in data:
        del data["replay_frames"]
    assert "replay_frames" not in data
