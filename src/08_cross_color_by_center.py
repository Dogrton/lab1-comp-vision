import cv2
import numpy as np  # numpy нужен для векторов и расстояний

def nearest_primary_color_rgb(r, g, b):
    # Определяем три "эталонных" чистых цвета в RGB
    red = np.array([255, 0, 0], dtype=np.int16)    # чистый красный
    green = np.array([0, 255, 0], dtype=np.int16)  # чистый зелёный
    blue = np.array([0, 0, 255], dtype=np.int16)   # чистый синий

    # Текущий цвет центрального пикселя в RGB
    p = np.array([r, g, b], dtype=np.int16)

    # Евклидовы расстояния до эталонов (чем меньше — тем ближе)
    d_red = np.linalg.norm(p - red)
    d_green = np.linalg.norm(p - green)
    d_blue = np.linalg.norm(p - blue)

    # Выбираем минимальную дистанцию и возвращаем (RGB-цвет, имя)
    if d_red <= d_green and d_red <= d_blue:
        return (255, 0, 0), "RED"
    if d_green <= d_red and d_green <= d_blue:
        return (0, 255, 0), "GREEN"
    return (0, 0, 255), "BLUE"

def draw_cross(img, center, size=50, color_bgr=(0, 0, 255), thickness=6):
    cx, cy = center
    cv2.line(img, (cx - size, cy), (cx + size, cy), color_bgr, thickness)  # горизонталь
    cv2.line(img, (cx, cy - size), (cx, cy + size), color_bgr, thickness)  # вертикаль

def main():
    cap = cv2.VideoCapture(0)            # открываем веб-камеру
    if not cap.isOpened():
        raise RuntimeError("Не удалось открыть веб-камеру.")

    while True:
        ret, frame = cap.read()          # читаем кадр
        if not ret:
            break

        h, w = frame.shape[:2]           # размеры кадра
        cx, cy = w // 2, h // 2          # центр кадра

        # В OpenCV пиксель хранится в BGR порядке!
        b, g, r = frame[cy, cx]          # берём центральный пиксель (BGR)

        # Определяем ближайший к (r,g,b) чистый цвет (в RGB логике)
        rgb_color, name = nearest_primary_color_rgb(int(r), int(g), int(b))

        # Перевод RGB -> BGR для рисования в OpenCV
        r2, g2, b2 = rgb_color
        color_bgr = (b2, g2, r2)

        # Рисуем крест выбранным цветом
        draw_cross(frame, (cx, cy), color_bgr=color_bgr)

        # Выводим текст на кадре: что выбрано
        cv2.putText(
            frame,                         # изображение, на котором пишем
            f"Center nearest: {name}",     # текст
            (10, 30),                      # позиция (x,y)
            cv2.FONT_HERSHEY_SIMPLEX,      # шрифт
            1.0,                           # масштаб шрифта
            (255, 255, 255),               # цвет текста (белый) в BGR
            2                              # толщина текста
        )

        cv2.imshow("color cross", frame)   # показываем результат

        if cv2.waitKey(1) & 0xFF == 27:    # выход по ESC
            break

    cap.release()           # освобождаем камеру
    cv2.destroyAllWindows() # закрываем окна

if __name__ == "__main__":
    main()
