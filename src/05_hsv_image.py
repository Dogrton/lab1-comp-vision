import cv2
from common import DATA, read_image

def main():
    # Читаем исходное изображение в формате BGR (стандарт OpenCV)
    img = read_image(DATA / "images" / "image.png", cv2.IMREAD_COLOR)

    # Переводим BGR -> HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Показываем исходник
    cv2.imshow("BGR original", img)

    # Показываем hsv как "сырой" массив (выглядит необычно — это нормально)
    cv2.imshow("HSV (raw view)", hsv)

    cv2.waitKey(0)          # ждём клавишу
    cv2.destroyAllWindows() # закрываем окна

if __name__ == "__main__":
    main()
