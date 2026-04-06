from orchestrator.flow import process_input

def test_json():
    data = '{"name": "Darsh"}'
    result = process_input(data)
    assert result["type"] == "json"