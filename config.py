"""
配置文件 - 游戏按钮自动点击器
"""

import os

# 基础路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, 'images')

# 点击设置
CLICK_INTERVAL = 5  # 每轮完整流程的间隔时间（秒）
STEP_WAIT_TIME = 10  # 第一步和第二步之间的等待时间（秒）
DEFAULT_MAX_CLICKS = 50  # 默认最大点击次数（轮数）

# 重试设置
MAX_RETRIES = 3  # 按钮未找到时的最大连续重试次数

# 图像识别设置
CONFIDENCE = 0.5  # 图像匹配置信度阈值（0.0-1.0）
GRAYSCALE = True  # 是否使用灰度匹配（提高速度）

# 按钮图片路径
# Step 1: Spin buttons (try in order of priority)
SPIN_BUTTON_IMAGES = [
    os.path.join(IMAGES_DIR, 'button_1.png'),  # 优先匹配的按钮
    os.path.join(IMAGES_DIR, 'button_2.png'),  # 备选按钮
]

# Step 2: Confirm button
CONFIRM_BUTTON_IMAGE = os.path.join(IMAGES_DIR, 'button_3.png')  # 确定按钮

# 日志设置
LOG_FORMAT = '[%(asctime)s] %(levelname)s: %(message)s'
LOG_DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
