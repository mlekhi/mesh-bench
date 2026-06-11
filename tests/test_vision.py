from unittest.mock import patch, MagicMock
from bench.vision import score_renders


def test_score_renders_returns_vision_result():
    mock_response = MagicMock()
    mock_response.content = [MagicMock(text='{"semantic_score": 4, "detail_score": 3, "reasoning": "looks like a barrel"}')]

    with patch("bench.vision.anthropic.Anthropic") as MockClient:
        instance = MockClient.return_value
        instance.messages.create.return_value = mock_response

        result = score_renders(
            prompt="a worn wooden barrel with metal bands",
            image_paths=[],
            client=instance,
        )

    assert result.semantic_score == 4
    assert result.detail_score == 3
    assert "barrel" in result.raw_response
