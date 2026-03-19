# 自动生成奶茶订单的脚本
def generate_order(sweetness, ice_level):
    # 固定信息
    drink_name = "珍珠奶茶"
    price = 15
    status = "制作完成"
    
    # 返回订单数据
    order_data = {
        "drink_name": drink_name,
        "sweetness": sweetness,
        "ice_level": ice_level,
        "price": price,
        "status": status
    }
    return order_data

# 测试代码
if __name__ == "__main__":
    test_order = generate_order("半糖", "去冰")
    print(test_order)