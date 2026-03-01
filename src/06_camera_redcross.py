import cv2

def draw_cross(img, center, size=40, color=(0, 0, 255), thickness=3):
    # center — (cx, cy) координаты центра
    cx, cy = center

    # Рисуем горизонтальную линию креста: от (cx-size, cy) до (cx+size, cy)
    cv2.line(img, (cx - size, cy), (cx + size, cy), color, thickness)

    # Рисуем вертикальную линию креста: от (cx, cy-size) до (cx, cy+size)
    cv2.line(img, (cx, cy - size), (cx, cy + size), color, thickness)

def main():
    cap = cv2.VideoCapture(0)  # 0 — первая веб-камера в системе

    if not cap.isOpened():     # проверяем, что камера открылась
        raise RuntimeError("Не удалось открыть веб-камеру (0).")

    while True:
        ret, frame = cap.read()   # читаем кадр с камеры
        if not ret:              # если кадр не прочитан
            break                # выходим

        h, w = frame.shape[:2]   # размеры кадра: высота и ширина
        cx, cy = w // 2, h // 2  # координаты центра кадра

        # Рисуем красный крест (BGR: красный = (0,0,255))
        draw_cross(frame, (cx, cy), size=50, color=(0, 0, 255), thickness=4)

        cv2.imshow("camera + cross", frame)  # показываем кадр

        if cv2.waitKey(1) & 0xFF == 27:      # выход по ESC
            break

    cap.release()                # освобождаем камеру
    cv2.destroyAllWindows()      # закрываем окна

if __name__ == "__main__":
    main()
