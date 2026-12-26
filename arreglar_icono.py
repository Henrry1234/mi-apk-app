import os
from PIL import Image, ImageDraw

base = "app/src/main/res"
sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

# 1. Crear un icono base de 512x512
img = Image.new("RGB", (512, 512), "#1f6feb")
draw = ImageDraw.Draw(img)
# Círculo y cuadrado interior elegante
draw.ellipse([90, 90, 422, 422], fill="#58a6ff")
draw.rectangle([180, 180, 332, 332], fill="white")

# 2. Guardar en todas las carpetas mipmap requeridas
for folder, size in sizes.items():
    dir_path = os.path.join(base, folder)
    os.makedirs(dir_path, exist_ok=True)
    icon_resized = img.resize((size, size), Image.Resampling.LANCZOS)
    icon_resized.save(os.path.join(dir_path, "ic_launcher.png"))

print("✅ Iconos ic_launcher creados correctamente en todas las resoluciones.")
