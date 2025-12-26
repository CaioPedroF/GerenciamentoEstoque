import base64

# Coloque o nome da sua imagem aqui (que está na mesma pasta)
with open("logo.jpg", "rb") as img_file:
    base64_string = base64.b64encode(img_file.read()).decode('utf-8')

print(base64_string)
