# === Stage 36: Сохранение в файл ===
# Project: StampAlbum
import json
import os
import tempfile


def atomic_write_json(path, data):
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".stampalbum-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            json.dump(data, tmp_file, indent=2, ensure_ascii=False)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
    return path


def load_from_json(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as json_file:
        return json.load(json_file)


def save_to_json(path, data):
    atomic_write_json(path, data)
    return True
