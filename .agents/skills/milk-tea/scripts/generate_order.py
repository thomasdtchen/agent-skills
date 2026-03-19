# AI Agent 珍珠奶茶订单生成+PNG小票制作脚本
# 功能：接收甜度、冰量参数，生成小票风格PNG图片，自动保存至output
import os
from PIL import Image, ImageDraw, ImageFont

# 基础路径配置
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
TEMPLATE_PATH = os.path.join(BASE_DIR, "assets/order_template.md")

# 自动创建output文件夹，不存在则新建
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_order_data(sweetness: str, ice_level: str) -> dict:
    """生成标准化订单数据，和模板变量一一对应"""
    return {
        "drink_name": "招牌珍珠奶茶",
        "sweetness": sweetness,
        "ice_level": ice_level,
        "price": 15,
        "status": "制作完成 ✅"
    }

def generate_receipt_png(sweetness: str, ice_level: str):
    """核心绘图函数：生成纸质小票风格PNG，优化排版和字体"""
    # 1. 读取并填充订单模板
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        template = f.read()
    order_data = generate_order_data(sweetness, ice_level)
    filled_text = template.replace("{{drink_name}}", order_data["drink_name"])
    filled_text = filled_text.replace("{{sweetness}}", order_data["sweetness"])
    filled_text = filled_text.replace("{{ice_level}}", order_data["ice_level"])
    filled_text = filled_text.replace("{{price}}", str(order_data["price"]))
    filled_text = filled_text.replace("{{status}}", order_data["status"])

    # 2. 小票图片参数（仿纸质小票尺寸，浅黄底色更逼真）
    img_width = 380
    img_height = 320
    bg_color = (255, 253, 245)  # 小票浅黄底
    text_color = (40, 40, 40)   # 深灰文字，不伤眼
    line_spacing = 24

    # 3. 创建图片对象
    img = Image.new("RGB", (img_width, img_height), bg_color)
    draw = ImageDraw.Draw(img)

    # 4. 加载中文字体，支持多种常见中文字体
    font_size = 13
    title_font_size = 16
    font_candidates = ["simhei.ttf", "msyh.ttc", "msyhbd.ttc", "simsun.ttc", "arial.ttf"]
    font = None
    title_font = None

    for font_name in font_candidates:
        try:
            if font is None:
                font = ImageFont.truetype(font_name, font_size)
            if title_font is None:
                title_font = ImageFont.truetype(font_name, title_font_size)
        except:
            continue

    # 如果所有候选字体都失败，使用默认字体
    if font is None:
        font = ImageFont.load_default()
    if title_font is None:
        title_font = ImageFont.load_default()

    # 5. 文字逐行绘制，优化布局解决右边空白过多问题
    lines = filled_text.strip().splitlines()
    y_pos = 15

    # 计算最大行宽度，用于确定整体布局
    max_line_width = 0
    for line in lines:
        line_stripped = line.strip()
        if "珍珠奶茶小店" in line_stripped:
            text_width = draw.textlength(line_stripped, font=title_font)
        else:
            text_width = draw.textlength(line_stripped, font=font)
        max_line_width = max(max_line_width, text_width)

    # 计算左边距，使内容整体居中
    left_margin = (img_width - max_line_width) // 2

    # 逐行绘制
    for idx, line in enumerate(lines):
        # 去除行首尾空格，确保计算准确
        line_stripped = line.strip()
        if "珍珠奶茶小店" in line_stripped:
            # 标题居中加粗
            text_width = draw.textlength(line_stripped, font=title_font)
            x_pos = (img_width - text_width) // 2
            draw.text((x_pos, y_pos), line_stripped, fill=text_color, font=title_font)
        else:
            # 其他内容左对齐，但使用计算的左边距
            x_pos = left_margin
            draw.text((x_pos, y_pos), line_stripped, fill=text_color, font=font)
        y_pos += line_spacing

    # 6. 保存PNG到output目录，覆盖旧文件
    save_path = os.path.join(OUTPUT_DIR, "pearl_milk_tea_receipt.png")
    img.save(save_path, "PNG", dpi=(300, 300))
    return save_path

# 一键生成测试：支持命令行参数
if __name__ == "__main__":
    import sys
    # 支持命令行参数传递甜度和冰量
    if len(sys.argv) == 3:
        target_sweet = sys.argv[1]
        target_ice = sys.argv[2]
    else:
        # 保持向后兼容，但打印警告
        print("警告：未提供甜度和冰量参数，使用默认值（半糖、去冰）")
        target_sweet = "半糖"
        target_ice = "去冰"

    png_file = generate_receipt_png(target_sweet, target_ice)
    print(f"小票PNG生成成功！路径：{png_file}")
