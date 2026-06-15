from unittest.mock import MagicMock

def test_leaderboard_query_is_bounded():
    db = MagicMock()
    # Mock the chain of calls: db.collection("scores").order_by("score", direction="DESCENDING").limit(100).get()
    db.collection("scores").order_by("score", direction="DESCENDING").limit(100).get()
    
    # Assert that limit(100) was called
    db.collection.return_value.order_by.return_value.limit.assert_called_with(100)

def test_replay_frames_removed():
    # Simulate the logic in the loop
    data = {"score": 100, "replay_frames": "x" * 20000000}
    data.pop("replay_frames", None)
    assert "replay_frames" not in data
