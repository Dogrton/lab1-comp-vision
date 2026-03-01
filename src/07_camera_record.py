import cv2
from common import OUT, ensure_dirs

def main():
    ensure_dirs()  # создаём outputs/videos если нет

    cap = cv2.VideoCapture(0)  # открываем камеру
    if not cap.isOpened():
        raise RuntimeError("Не удалось открыть веб-камеру (0).")

    cap.set(3, 640)  # свойство 3 — ширина кадра (не всегда строго применяется)
    cap.set(4, 480)  # свойство 4 — высота кадра

    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))   # фактическая ширина
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))  # фактическая высота
    fps = 25.0                                   # FPS для записи задаём вручную

    out_path = OUT / "videos" / "camera_record.avi"  # файл результата
    fourcc = cv2.VideoWriter_fourcc(*"XVID")          # кодек для AVI
    writer = cv2.VideoWriter(str(out_path), fourcc, fps, (w, h))  # объект записи

    while True:
        ret, frame = cap.read()      # читаем кадр с камеры
        if not ret:
            break

        writer.write(frame)          # записываем кадр в видеофайл
        cv2.imshow("recording... press q to stop", frame)  # показываем кадр

        if cv2.waitKey(1) & 0xFF == ord('q'):  # выход по q
            break

    cap.release()          # закрываем камеру
    writer.release()       # закрываем файл записи
    cv2.destroyAllWindows()
    print("Записано:", out_path)

if __name__ == "__main__":
    main()
