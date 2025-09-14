from PIL import Image, ImageDraw, ImageFont

# Open the image
img = Image.open("image.jpg")   # replace with your actual filename
draw = ImageDraw.Draw(img)

# Load a bold font (Impact or Arial Bold is best for meme text)
try:
    font = ImageFont.truetype("arialbd.ttf", 20)  # Bold font, size 50
except:
    font = ImageFont.load_default()

# Text content
text = "pov: japp akong attendance:"

# Position (adjust these coordinates until it’s exactly on her raised hand)
x, y = 10, 70   # move numbers if needed

# Draw text with neon-style effect
# Step 1: Glow effect (draw multiple times with offset in purple)
for offset in range(1, 5):
    draw.text((x - offset, y), text, font=font, fill="purple")
    draw.text((x + offset, y), text, font=font, fill="purple")
    draw.text((x, y - offset), text, font=font, fill="purple")
    draw.text((x, y + offset), text, font=font, fill="purple")

# Step 2: Main bright text (pink)
draw.text((x, y), text, font=font, fill="pink")

# Save and show
img.save("intramurals_meme_hand.png")
img.show()