from PIL import Image
import os

img = Image.open('../mockups/Главная страница (Desktop).png').convert('RGB')
os.makedirs('public/images', exist_ok=True)

# Hero image
hero = img.crop((0, 80, 1280, 680))
hero.save('public/images/hero.jpg')

# About image
about = img.crop((650, 760, 1240, 1160))
about.save('public/images/about.jpg')

# Events
event1 = img.crop((40, 1470, 420, 1720))
event1.save('public/images/event1.jpg')

event2 = img.crop((450, 1470, 830, 1720))
event2.save('public/images/event2.jpg')

event3 = img.crop((860, 1470, 1240, 1720))
event3.save('public/images/event3.jpg')

# Attractions
attr_main = img.crop((40, 1980, 500, 2580))
attr_main.save('public/images/attr_main.jpg')

attr_top = img.crop((530, 1980, 1240, 2260))
attr_top.save('public/images/attr_top.jpg')

attr_bl = img.crop((530, 2300, 875, 2580))
attr_bl.save('public/images/attr_bl.jpg')

attr_br = img.crop((895, 2300, 1240, 2580))
attr_br.save('public/images/attr_br.jpg')

# News
news1 = img.crop((40, 2750, 180, 2890))
news1.save('public/images/news1.jpg')

news2 = img.crop((40, 2920, 180, 3060))
news2.save('public/images/news2.jpg')

news3 = img.crop((40, 3090, 180, 3230))
news3.save('public/images/news3.jpg')

print("Cropped!")
