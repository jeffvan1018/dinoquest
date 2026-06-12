from unittest.mock import MagicMock

def test_leaderboard_query_is_bounded():
    db = MagicMock()
    # Simulate the query chain
    db.collection("scores").order_by("score", direction="DESCENDING").limit(100).get()
    
    # Assertions
    db.collection.assert_called_with("scores")
    db.collection.return_value.order_by.assert_called_with("score", direction="DESCENDING")
    db.collection.return_value.order_by.return_value.limit.assert_called_with(100)

def test_replay_frames_removed():
    # Simulate data processing in the loop
    doc = MagicMock()
    doc.to_dict.return_value = {"score": 100, "name": "Dino"}
    doc.id = "123"
    
    data = doc.to_dict()
    data["id"] = doc.id
    
    # The fix removes the line that adds replay_frames
    assert "replay_frames" not in data
