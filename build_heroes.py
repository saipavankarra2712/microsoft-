from PIL import Image, ImageDraw, ImageFont
import textwrap
import shutil

# 1. Copy windows11_banner to banner_windows.jpg
win11_src = r"C:\Users\GirishDirisam\.gemini\antigravity\brain\efe29e42-e871-4e81-8bc0-fe7ce6ce9ed6\windows11_banner_1796099542953.jpg"
shutil.copyfile(win11_src, r"c:\Users\GirishDirisam\Downloads\Clone\banner_windows.jpg")

TARGET_W, TARGET_H = 1880, 840

def fit_banner(img_path, target_w=TARGET_W, target_h=TARGET_H):
    im = Image.open(img_path).convert("RGB")
    w, h = im.size
    # Scale to match target width, then crop vertically centered
    scale = target_w / w
    new_h = int(round(h * scale))
    im_resized = im.resize((target_w, new_h), Image.Resampling.LANCZOS)
    top = max(0, (new_h - target_h) // 2)
    return im_resized.crop((0, top, target_w, top + target_h))

font_bold = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 62)
font_reg = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 28)
font_btn = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 24)
font_badge = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 21)

def draw_hero(
    src_path,
    out_path,
    badge_text,
    badge_bg,
    badge_fg,
    title_lines,
    title_color,
    body_text,
    body_color,
    btn_text,
    btn_bg,
    btn_fg,
):
    im = fit_banner(src_path)
    draw = ImageDraw.Draw(im)

    x = 135
    y = 200

    # Badge pill
    if badge_text:
        bbox = draw.textbbox((0, 0), badge_text, font=font_badge)
        bw = bbox[2] - bbox[0] + 36
        bh = bbox[3] - bbox[1] + 20
        draw.rounded_rectangle([x, y, x + bw, y + bh], radius=6, fill=badge_bg)
        draw.text((x + 18, y + 7), badge_text, font=font_badge, fill=badge_fg)
        y += bh + 22

    # Heading
    for line in title_lines:
        draw.text((x, y), line, font=font_bold, fill=title_color)
        y += 74

    y += 14

    # Body paragraph wrapped cleanly
    wrapped = textwrap.wrap(body_text, width=48)
    for line in wrapped:
        draw.text((x, y), line, font=font_reg, fill=body_color)
        y += 40

    y += 30

    # Button
    tbbox = draw.textbbox((0, 0), btn_text, font=font_btn)
    btn_w = (tbbox[2] - tbbox[0]) + 52
    btn_h = 60
    draw.rounded_rectangle([x, y, x + btn_w, y + btn_h], radius=6, fill=btn_bg)
    tx = x + (btn_w - (tbbox[2] - tbbox[0])) // 2
    ty = y + (btn_h - (tbbox[3] - tbbox[1])) // 2 - 4
    draw.text((tx, ty), btn_text, font=font_btn, fill=btn_fg)

    im.save(out_path, "PNG", optimize=True)
    print(f"Saved {out_path} ({im.size})")

hero1_src = r"C:\Users\GirishDirisam\.gemini\antigravity\brain\efe29e42-e871-4e81-8bc0-fe7ce6ce9ed6\hero1_base_1796099520447.jpg"
hero2_src = r"C:\Users\GirishDirisam\.gemini\antigravity\brain\efe29e42-e871-4e81-8bc0-fe7ce6ce9ed6\hero2_base_v2_1796099564234.jpg"

draw_hero(
    src_path=hero1_src,
    out_path=r"c:\Users\GirishDirisam\Downloads\Clone\hero1.png",
    badge_text="New Copilot+ PC",
    badge_bg="#ffb900",
    badge_fg="#000000",
    title_lines=["Meet Surface Pro,", "Copilot+ PC"],
    title_color="#111827",
    body_text="Unrivalled AI speed, ultra-flexible 2-in-1 design, and all-day battery life engineered to unlock your highest potential.",
    body_color="#1f2937",
    btn_text="Shop Surface Pro",
    btn_bg="#0067b8",
    btn_fg="#ffffff",
)

draw_hero(
    src_path=hero2_src,
    out_path=r"c:\Users\GirishDirisam\Downloads\Clone\hero2.png",
    badge_text="Next-Gen Gaming",
    badge_bg="#107c10",
    badge_fg="#ffffff",
    title_lines=["Power your dreams", "with Xbox"],
    title_color="#ffffff",
    body_text="Immerse yourself in true 4K gaming with lightning-fast load times and hundreds of titles with Xbox Game Pass.",
    body_color="#e5e7eb",
    btn_text="Explore Xbox",
    btn_bg="#0067b8",
    btn_fg="#ffffff",
)
