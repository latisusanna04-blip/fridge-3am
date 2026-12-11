from PIL import Image, ImageDraw, ImageFont

W, H = 800, 600
img = Image.new("RGB", (W, H), (10, 10, 25))
d = ImageDraw.Draw(img)

# lantai
d.rectangle([0, 450, W, H], fill=(30, 25, 20))
# dinding
d.rectangle([0, 0, W, 450], fill=(15, 15, 35))

# kulkas
d.rectangle([300, 100, 500, 450], fill=(200, 200, 210))
d.rectangle([300, 100, 500, 200], fill=(220, 220, 230))
d.rectangle([300, 200, 500, 450], fill=(190, 190, 200))
# gagang
d.rectangle([480, 120, 490, 190], fill=(80, 80, 90))
d.rectangle([480, 220, 490, 320], fill=(80, 80, 90))

# cahaya kulkas terbuka
d.polygon([(500, 120), (700, 200), (700, 400), (500, 430)], fill=(255, 230, 130))
# orang kecil ngintip
d.ellipse([620, 250, 670, 300], fill=(255, 200, 150))
d.rectangle([620, 300, 670, 380], fill=(50, 50, 120))

# tulisan
d.text((20, 20), "The Fridge at 3 A.M.", fill=(255,255,255))
d.text((20, 520), "Lapar tengah malam, tapi besok diet.", fill=(255,255,255))

img.save("output.png")
print("done")
