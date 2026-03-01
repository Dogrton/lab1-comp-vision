import cv2                       # OpenCV
from common import DATA, open_video  # DATA — путь к data/, open_video — безопасное открытие

def main():
    # Открываем видеофайл как видеопоток
    cap = open_video(DATA / "videos" / "video.mp4")

    # get(...) получает свойства видеопотока
    print("Width:", cap.get(cv2.CAP_PROP_FRAME_WIDTH))   # ширина кадра
    print("Height:", cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) # высота кадра
    print("FPS:", cap.get(cv2.CAP_PROP_FPS))             # кадров в секунду (если есть в файле)

    mode = 0  # 0=BGR, 1=GRAY, 2=HSV — будем переключать по клавише m

    while True:  # бесконечный цикл показа кадров
        ret, frame = cap.read()  # read() читает следующий кадр: ret=True если кадр прочитан, frame=матрица кадра

        if not ret:              # если кадры закончились или ошибка чтения
            break                # выходим из цикла

        # Уменьшаем кадр в 2 раза (чтобы показать работу с размерами)
        frame_small = cv2.resize(frame, None, fx=0.5, fy=0.5)  # fx/fy — масштаб по ширине/высоте

        # Выбираем, что показывать в зависимости от режима
        if mode == 0:
            shown = frame_small                             # без преобразований (BGR)
        elif mode == 1:
            shown = cv2.cvtColor(frame_small, cv2.COLOR_BGR2GRAY)  # BGR -> Gray (1 канал)
        else:
            shown = cv2.cvtColor(frame_small, cv2.COLOR_BGR2HSV)   # BGR -> HSV (3 канала, но "цвета" странные)

        # Показываем текущий кадр
        cv2.imshow("video", shown)

        # waitKey(1) ждёт 1 мс и даёт время окну обновиться; &0xFF нормализует код клавиши
        key = cv2.waitKey(1) & 0xFF

        if key == 27:            # 27 — ESC
            break                # выходим по ESC
        elif key == ord('m'):    # ord('m') — код клавиши m
            mode = (mode + 1) % 3  # переключаем режим 0->1->2->0

    cap.release()                # освобождаем видеопоток (важно!)
    cv2.destroyAllWindows()      # закрываем все окна

if __name__ == "__main__":
    main()
