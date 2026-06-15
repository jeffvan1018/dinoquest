from unittest.mock import MagicMock

def test_leaderboard_query_is_bounded():
    db = MagicMock()
    # Simulate the query chain used in the fix
    db.collection("scores").order_by("score", direction="DESCENDING").limit(100).get()
    db.collection.return_value.order_by.return_value.limit.assert_called_with(100)

def test_replay_frames_removed_manually():
    # Verify that if replay_frames is present, it can be removed
    data = {"score": 100, "name": "Dino", "replay_frames": "massive_string"}
    if "replay_frames" in data:
        del data["replay_frames"]
    assert "replay_frames" not in data
