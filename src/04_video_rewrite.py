import cv2
from common import DATA, OUT, ensure_dirs, open_video  # пути + функции

def main():
    ensure_dirs()  # гарантируем, что outputs/videos существует

    cap = open_video(DATA / "videos" / "video.mp4")  # открываем исходный видеофайл

    # Получаем ширину и высоту кадров (нужны VideoWriter'у)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))       # ширина кадра
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))      # высота кадра

    # Пытаемся взять FPS из видео; иногда бывает 0 — тогда задаём вручную
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps is None or fps <= 1:
        fps = 25.0

    out_path = OUT / "videos" / "rewritten.avi"      # куда сохраняем результат

    # fourcc — кодек (4 символа). XVID часто работает для AVI.
    fourcc = cv2.VideoWriter_fourcc(*"XVID")

    # VideoWriter создаёт объект записи видео: (путь, кодек, fps, (w,h))
    writer = cv2.VideoWriter(str(out_path), fourcc, fps, (w, h))

    while True:
        ret, frame = cap.read()       # читаем кадр из исходного видео
        if not ret:                   # если кадры закончились
            break                     # завершаем запись

        writer.write(frame)           # записываем кадр в выходной файл
        cv2.imshow("rewrite preview", frame)  # показываем для контроля

        if cv2.waitKey(1) & 0xFF == 27:       # выход по ESC
            break

    cap.release()                     # закрываем источник
    writer.release()                  # закрываем запись (иначе файл может быть битым)
    cv2.destroyAllWindows()           # закрываем окна

    print("Готово:", out_path)        # выводим путь к результату

if __name__ == "__main__":
    main()
