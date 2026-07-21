from PIL import Image, ImageDraw, ImageFont
import os

# Create images directory
os.makedirs('images', exist_ok=True)

# Image 1: Portfolio Site
img1 = Image.new('RGB', (800, 400), color='#000000')
draw1 = ImageDraw.Draw(img1)

# Background gradient simulation with rectangles
for i in range(400):
    r = int(79 + (48 - 79) * (i / 400))
    g = int(70 + (46 - 70) * (i / 400))
    b = int(229 + (129 - 229) * (i / 400))
    draw1.rectangle([(0, i), (800, i+1)], fill=(r, g, b))

# Browser window
draw1.rectangle([(50, 30), (750, 370)], outline='#4B5563', width=2)
draw1.rectangle([(50, 30), (750, 80)], fill='#111827')

# Browser controls
draw1.ellipse([(70, 49), (90, 61)], fill='#EF4444')
draw1.ellipse([(100, 49), (120, 61)], fill='#FBBF24')
draw1.ellipse([(130, 49), (150, 61)], fill='#34D399')

# URL bar
draw1.rectangle([(180, 45), (780, 65)], outline='#4B5563', fill='#374151', width=1)

# Text
try:
    font_large = ImageFont.truetype("arial.ttf", 48)
    font_medium = ImageFont.truetype("arial.ttf", 24)
    font_small = ImageFont.truetype("arial.ttf", 16)
except:
    font_large = ImageFont.load_default()
    font_medium = ImageFont.load_default()
    font_small = ImageFont.load_default()

draw1.text((100, 130), "Kim Min-Jae", fill='#E0E7FF', font=font_large)
draw1.text((100, 165), "Developer & Designer", fill='#818CF8', font=font_medium)

# Button
draw1.rectangle([(100, 200), (250, 245)], fill='#818CF8')
draw1.text((175, 215), "View Projects", fill='white', font=font_small, anchor='mm')

img1.save('images/portfolio.png')
print("✓ portfolio.png created")

# Image 2: Todo App
img2 = Image.new('RGB', (800, 400), color='#000000')
draw2 = ImageDraw.Draw(img2)

# Background gradient (green)
for i in range(400):
    r = int(16 + (6 - 16) * (i / 400))
    g = int(185 + (95 - 185) * (i / 400))
    b = int(129 + (70 - 129) * (i / 400))
    draw2.rectangle([(0, i), (800, i+1)], fill=(r, g, b))

# App window
draw2.rectangle([(80, 40), (720, 360)], outline='#10B981', fill='#1F2937', width=2)
draw2.rectangle([(80, 40), (720, 100)], fill='#0F172A')

draw2.text((400, 70), "My Tasks", fill='#10B981', font=font_large, anchor='mm')

# Input box
draw2.rectangle([(120, 120), (680, 165)], outline='#10B981', fill='#374151', width=2)
draw2.text((140, 142), "Add a new task...", fill='#9CA3AF', font=font_small)

# Task items
task_colors = ['#10B981', '#10B981', '#6B7280']
tasks = ["Complete project documentation", "Review code changes", "Deploy to production"]
completed = [True, True, False]

for idx, (task, is_completed) in enumerate(zip(tasks, completed)):
    y = 185 + idx * 60
    draw2.rectangle([(120, y), (680, y+45)], fill='#1E293B')

    # Checkbox
    draw2.rectangle([(135, y+20), (153, y+38)], outline=task_colors[idx], fill=task_colors[idx] if is_completed else '#1E293B', width=2)

    if is_completed:
        draw2.line([(140, y+29), (146, y+35)], fill='#1E293B', width=2)
        draw2.line([(146, y+29), (154, y+21)], fill='#1E293B', width=2)

    color = '#6B7280' if is_completed else '#E5E7EB'
    draw2.text((170, y+22), task, fill=color, font=font_small)

img2.save('images/todo.png')
print("✓ todo.png created")

# Image 3: Weather App
img3 = Image.new('RGB', (800, 400), color='#000000')
draw3 = ImageDraw.Draw(img3)

# Background gradient (purple)
for i in range(400):
    r = int(168 + (88 - 168) * (i / 400))
    g = int(85 + (28 - 85) * (i / 400))
    b = int(247 + (135 - 247) * (i / 400))
    draw3.rectangle([(0, i), (800, i+1)], fill=(r, g, b))

# App window
draw3.rectangle([(80, 30), (720, 370)], outline='#A855F7', fill='#1F2937', width=2)

draw3.text((400, 75), "Weather App", fill='#A855F7', font=font_large, anchor='mm')

# Current weather box
draw3.rectangle([(120, 100), (680, 220)], outline='#A855F7', fill='#0F172A', width=2)

draw3.text((400, 160), "24°C", fill='#FCD34D', font=font_large, anchor='mm')
draw3.text((400, 200), "Partly Cloudy", fill='#E5E7EB', font=font_medium, anchor='mm')

# Forecast cards
forecast_data = [
    ("Monday", "22°C", "Sunny", "#FCD34D"),
    ("Tuesday", "18°C", "Rainy", "#60A5FA"),
    ("Wednesday", "25°C", "Cloudy", "#FCD34D")
]

for idx, (day, temp, condition, temp_color) in enumerate(forecast_data):
    x = 120 + idx * 200
    draw3.rectangle([(x, 240), (x+160, 340)], outline='#A855F7', fill='#0F172A', width=1)
    draw3.text((x+80, 270), day, fill='#A855F7', font=font_small, anchor='mm')
    draw3.text((x+80, 295), temp, fill=temp_color, font=font_large, anchor='mm')
    draw3.text((x+80, 320), condition, fill='#9CA3AF', font=font_small, anchor='mm')

img3.save('images/weather.png')
print("✓ weather.png created")

print("\n✅ All images generated successfully!")
