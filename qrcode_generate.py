import qrcode
from PIL import Image, ImageDraw, ImageFont

message = "සුභ සිංහල හා தமிழ் අලුත් අවුරුද්දක් වේවා!"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr.add_data(message)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

width, height = qr_img.size
final_width = width
final_height = height + 100

final_img = Image.new("RGB", (final_width, final_height), "white")
final_img.paste(qr_img, (0, 0))

draw = ImageDraw.Draw(final_img)

text = "සුභ අලුත් අවුරුද්දක් වේවා!"

try:
    font = ImageFont.truetype("arial.ttf", 28)
except:
    font = ImageFont.load_default()

bbox = draw.textbbox((0, 0), text, font=font)
text_width = bbox[2] - bbox[0]
text_height = bbox[3] - bbox[1]

text_x = (final_width - text_width) // 2
text_y = height + 30

draw.text((text_x, text_y), text, fill="red", font=font)

final_img.save("sinhala_new_year_qr.png")

print("QR code generated successfully: sinhala_new_year_qr.png")