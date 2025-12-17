from managing import RegionManager

# 1. 初始化
rm = RegionManager('region_code.xls') # 确保文件名正确

# 2. 检查基本情况
print("-" * 30)
print(f"内存中加载了 {len(rm._region_map)} 条地区数据")
print("-" * 30)

# 3. 打印前 5 个 Key 看看长什么样
print("【数据样本 (前5条)】:")
first_5_keys = list(rm._region_map.keys())[:5]
for k in first_5_keys:
    print(f"Key: '{k}' (长度: {len(k)}) -> Value: {rm._region_map[k]}")

# 4. 针对性测试四川
print("-" * 30)
target_12 = '510000000000'
target_6 = '510000'

print(f"测试查找 12位 '{target_12}': {'【存在】' if target_12 in rm._region_map else '不存在'}")
print(f"测试查找  6位 '{target_6}': {'【存在】' if target_6 in rm._region_map else '不存在'}")

# 5. 测试 get_name 函数
print("-" * 30)
print(f"get_name('{target_12}') 返回结果: {rm.get_name(target_12)}")