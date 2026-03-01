from pathlib import Path            # Path — удобная работа с путями (Windows/Linux)
import cv2                          # Подключаем OpenCV

# ROOT — корень проекта: берём текущий файл common.py, поднимаемся на 1 папку вверх (из src в проект)
ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data"                # Папка входных данных (картинки/видео)
OUT = ROOT / "outputs"              # Папка результатов (куда сохраняем файлы)

def ensure_dirs():
    # Создаём папки outputs/images и outputs/videos, если их ещё нет (чтобы запись в файл не падала)
    (OUT / "images").mkdir(parents=True, exist_ok=True)
    (OUT / "videos").mkdir(parents=True, exist_ok=True)

def read_image(path: Path, flags=cv2.IMREAD_COLOR):
    # cv2.imread читает изображение с диска в матрицу (numpy-массив)
    img = cv2.imread(str(path), flags)  # str(path) — чтобы OpenCV точно понял путь

    # Если файл не найден/не читается, imread возвращает None
    if img is None:
        raise FileNotFoundError(f"Не удалось прочитать изображение: {path}")

    return img  # Возвращаем матрицу изображения

def open_video(path_or_url):
    # cv2.VideoCapture открывает видеопоток: файл, веб-камеру или URL (rtsp/http)
    cap = cv2.VideoCapture(str(path_or_url))

    # isOpened() проверяет, что поток реально открылся (иначе read() будет бесполезен)
    if not cap.isOpened():
        raise RuntimeError(f"Не удалось открыть видеопоток: {path_or_url}")

    return cap  # Возвращаем объект VideoCapture
