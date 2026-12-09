from abc import ABC, abstractmethod

class File(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass

class TextFile(File):
    def open(self):
        print("открываем текстовый файл...")
    def get_file_info(self):
        print("это текстовый файл")

class ImageFile(File):
    def open(self):
        print("открываем изображение...")
        print("/\\_/\\\\")
        print("( o.o )")
        print("(> ^ <)")
    def get_file_info(self):
        print("это файл изображения")

class VideoFile(File):
    def open(self):
        print("воспроизводим видео...")
    def get_file_info(self):
        print("это видеофайл")

class AudioFile(File):
    def open(self):
        print("воспроизводим аудиофайл...")
    def get_file_info(self):
        print("это аудиофайл")

files = [ TextFile(), ImageFile(), VideoFile(), AudioFile() ]

for file in files:
    file.open()
    file.get_file_info()
    print()

# file = File()
# TypeError, потому что это абстрактный класс (в нем не создаются обьекты)

# class ArchiveFile(File):
#     def open(self):
#         print("открываем архив...")
#
# archive = ArchiveFile()
# тоже TypeError, т.к метод get_file_info() не реализован, хотя он обязательный

