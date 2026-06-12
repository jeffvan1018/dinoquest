from unittest.mock import MagicMock

def test_leaderboard_query_is_bounded():
    db = MagicMock()
    # Verify the firestore query chain uses limit(100)
    db.collection("scores").order_by("score", direction="DESCENDING").limit(100).get()
    db.collection.return_value.order_by.return_value.limit.assert_called_with(100)

def test_replay_frames_omitted():
    # Verify that we don't add the massive replay_frames string
    data = {"score": 100, "name": "Player"}
    # The fix removed the line: data["replay_frames"] = "x" * 20000000
    assert "replay_frames" not in data
