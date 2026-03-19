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

    # 4. 加载中文字体，优先系统黑体，无则用默认兼容字体
    try:
        font = ImageFont.truetype("simhei.ttf", 13)
        title_font = ImageFont.truetype("simhei.ttf", 16)
    except:
        font = ImageFont.load_default()
        title_font = ImageFont.load_default()

    # 5. 文字逐行绘制，居中+左对齐结合，小票排版更规整
    lines = filled_text.strip().splitlines()
    y_pos = 15
    for idx, line in enumerate(lines):
        if "珍珠奶茶小店" in line:
            # 标题居中加粗
            text_width = draw.textlength(line, font=title_font)
            x_pos = (img_width - text_width) // 2
            draw.text((x_pos, y_pos), line, fill=text_color, font=title_font)
        else:
            # 内容左对齐
            draw.text((20, y_pos), line, fill=text_color, font=font)
        y_pos += line_spacing

    # 6. 保存PNG到output目录，覆盖旧文件
    save_path = os.path.join(OUTPUT_DIR, "pearl_milk_tea_receipt.png")
    img.save(save_path, "PNG", dpi=(300, 300))
    return save_path

# 一键生成测试：半糖+去冰
if __name__ == "__main__":
    # 直接运行即可生成对应小票图
    target_sweet = "半糖"
    target_ice = "去冰"
    png_file = generate_receipt_png(target_sweet, target_ice)
    print(f"小票PNG生成成功！路径：{png_file}")
