from PIL import Image
import pathlib

def image_coverter(input_file_path, output_file_path):
    image = Image.open(input_file_path)
    image.save(output_file_path)
    original_suffix = pathlib.Path(input_file_path).suffix
    new_suffix = pathlib.Path(output_file_path).suffix
    print(f"Convertendo{input_file_path} de {original_suffix} para {new_suffix}")
    image.show()

if __name__ == "__main__":
    image_coverter("image.jpeg", "image.png")


