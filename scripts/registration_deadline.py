"""Replace the decorative barcode area of the shipping label with the deadline."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
output = root / 'assets/pass62/registration.png'
output.parent.mkdir(exist_ok=True)
with Image.open(root/'assets/pass6/registration.png') as source:
    label = source.convert('RGB')
draw = ImageDraw.Draw(label)
draw.rectangle((0,1181,960,1362),fill='#fff4d9')
font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',51)
draw.text((480,1263),'Registrations close 18 December',anchor='mm',font=font,fill='#9c3025')
label.save(output)
