import cv2                            # OpenCV для чтения и отображения
from common import DATA, read_image   # DATA — путь к data/, read_image — безопасное чтение

def main():
    # Список трёх изображений разных расширений (файлы должны лежать в data/images/)
    images = [
        DATA / "images" / "image.jpg",
        DATA / "images" / "image.png",
        DATA / "images" / "image.bmp",
    ]

    # Три флага чтения изображения (cv2.imread)
    read_flags = [
        ("IMREAD_COLOR", cv2.IMREAD_COLOR),           # читаем как цветное BGR
        ("IMREAD_GRAYSCALE", cv2.IMREAD_GRAYSCALE),   # читаем сразу как серое (1 канал)
        ("IMREAD_UNCHANGED", cv2.IMREAD_UNCHANGED),   # читаем как есть (может быть с альфа-каналом)
    ]

    # Три флага создания окна (cv2.namedWindow)
    window_flags = [
        ("WINDOW_NORMAL", cv2.WINDOW_NORMAL),         # окно можно растягивать мышкой
        ("WINDOW_AUTOSIZE", cv2.WINDOW_AUTOSIZE),     # размер окна = размер изображения
        ("WINDOW_KEEPRATIO", cv2.WINDOW_KEEPRATIO),   # сохраняет соотношение сторон
    ]

    # Проходим по каждому изображению
    for img_path in images:
        # Проходим по каждому флагу чтения
        for rf_name, rf in read_flags:
            # Читаем изображение в матрицу (если не прочиталось — будет исключение)
            img = read_image(img_path, rf)

            # Проходим по каждому флагу окна
            for wf_name, wf in window_flags:
                # Формируем уникальное имя окна, чтобы видеть параметры эксперимента
                win = f"{img_path.name} | {rf_name} | {wf_name}"

                # Создаём окно с указанным флагом (если окно с таким именем уже есть — меняет параметры)
                cv2.namedWindow(win, wf)

                # Показываем изображение в окне win
                cv2.imshow(win, img)

                # Печатаем в консоль что сейчас показываем (удобно для отчёта)
                print("Показ:", win)

                # Ждём нажатия любой клавиши (0 = ждать бесконечно)
                cv2.waitKey(0)

                # Закрываем конкретное окно (чтобы не копились окна)
                cv2.destroyWindow(win)

# Запуск
if __name__ == "__main__":
    main()
