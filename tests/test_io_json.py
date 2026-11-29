import pytest
from num_series.io_json import save_series_json, load_series_json

class TestSaveAndLoadJSON:
    def test_roundtrip_with_meta(self, tmp_path):
        file_path = tmp_path / "subdir" / "series.json"
        original = [1.0, 2.5, -3.75, 4.0]
        save_series_json(original, file_path, meta={"kind": "sine", "seed": 42})
        loaded, meta = load_series_json(file_path, with_meta=True)
        assert loaded == pytest.approx(original)
        assert meta["kind"] == "sine"

    def test_save_empty_raises(self, tmp_path):
        with pytest.raises(ValueError, match="пуст"):
            save_series_json([], tmp_path / "empty.json")

    def test_load_broken_json_raises(self, tmp_path):
        file_path = tmp_path / "broken.json"
        file_path.write_text("{not valid json", encoding="utf-8")
        with pytest.raises(ValueError, match="корректным JSON"):
            load_series_json(file_path)