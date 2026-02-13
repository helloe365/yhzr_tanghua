"""
游戏按钮自动点击器
使用图像识别技术在屏幕上定位并点击游戏按钮
"""

import os
import sys
import time
import logging
import argparse
from typing import Optional, Tuple

import pyautogui
import cv2
import numpy as np
from PIL import ImageGrab

import config


# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format=config.LOG_FORMAT,
    datefmt=config.LOG_DATE_FORMAT
)
logger = logging.getLogger(__name__)


def validate_button_images() -> bool:
    """
    验证按钮图片文件是否存在
    
    Returns:
        bool: 所有按钮图片都存在返回True，否则返回False
    """
    missing_files = []
    
    # Check spin buttons
    for img_path in config.SPIN_BUTTON_IMAGES:
        if not os.path.exists(img_path):
            missing_files.append(img_path)
    
    # Check confirm button
    if not os.path.exists(config.CONFIRM_BUTTON_IMAGE):
        missing_files.append(config.CONFIRM_BUTTON_IMAGE)
    
    if missing_files:
        logger.error("Missing button image files:")
        for file in missing_files:
            logger.error(f"  - {file}")
        logger.error(f"Please save button screenshots to {config.IMAGES_DIR} directory")
        return False
    
    return True


def find_button_on_screen(template_paths, confidence: float = 0.8) -> Optional[Tuple[int, int, int]]:
    """
    在屏幕上查找按钮位置
    
    Args:
        template_paths: 按钮模板图片路径（单个路径字符串或路径列表）
        confidence: 匹配置信度阈值
    
    Returns:
        Optional[Tuple[int, int, int]]: (x, y, button_index) 或 None
        - x, y: 按钮中心坐标
        - button_index: 匹配到的按钮索引（0表示第一个按钮，1表示第二个按钮）
    """
    # Convert single path to list
    if isinstance(template_paths, str):
        template_paths = [template_paths]
    # 截取当前屏幕
    screenshot = ImageGrab.grab()
    screenshot_np = np.array(screenshot)
    screenshot_gray = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2GRAY)
    
    # 按优先级尝试匹配每个按钮模板
    for idx, template_path in enumerate(template_paths):
        if not os.path.exists(template_path):
            continue
        
        # 读取模板图片
        template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
        if template is None:
            logger.warning(f"无法读取模板图片: {template_path}")
            continue
        
        # 模板匹配
        result = cv2.matchTemplate(screenshot_gray, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        # 检查匹配度
        if max_val >= confidence:
            # 计算按钮中心位置
            template_h, template_w = template.shape
            center_x = max_loc[0] + template_w // 2
            center_y = max_loc[1] + template_h // 2
            
            logger.debug(f"找到按钮{idx + 1} - 置信度: {max_val:.2f}, 位置: ({center_x}, {center_y})")
            return (center_x, center_y, idx)
    
    return None


def click_button(location: Tuple[int, int, int]) -> None:
    """
    点击指定位置的按钮
    
    Args:
        location: (x, y, button_index) 按钮位置和索引
    """
    x, y, button_idx = location
    
    # 移动鼠标并点击
    pyautogui.click(x, y)
    pyautogui.click(x, y)
    logger.info(f"✓ 点击按钮{button_idx + 1} - 位置: ({x}, {y})")


def main_loop(max_clicks: int) -> None:
    """
    主循环 - 两步点击流程
    Step 1: Click spin button (button_1 or button_2)
    Step 2: Wait 5 seconds
    Step 3: Click confirm button (button_3)
    
    Args:
        max_clicks: 最大循环次数（轮数）
    """
    round_count = 0
    consecutive_failures = 0
    
    logger.info("=" * 60)
    logger.info(f"Starting auto-clicker - Max rounds: {max_clicks}")
    logger.info(f"Workflow: Spin → Wait {config.STEP_WAIT_TIME}s → Confirm → Wait {config.CLICK_INTERVAL}s")
    logger.info(f"Will stop after {config.MAX_RETRIES} consecutive failures")
    logger.info("=" * 60)
    
    # Give user 3 seconds preparation time
    logger.info("Starting in 3 seconds...")
    time.sleep(3)
    
    while round_count < max_clicks:
        try:
            # ========== STEP 1: Click spin button ==========
            logger.info(f"\n[Round {round_count + 1}/{max_clicks}] Step 1: Looking for spin button...")
            spin_location = find_button_on_screen(config.SPIN_BUTTON_IMAGES, config.CONFIDENCE)
            
            if not spin_location:
                consecutive_failures += 1
                logger.warning(f"Spin button not found (failures: {consecutive_failures}/{config.MAX_RETRIES})")
                
                if consecutive_failures >= config.MAX_RETRIES:
                    logger.error(f"Failed {config.MAX_RETRIES} times in a row. Stopping.")
                    logger.error("Please check:")
                    logger.error("  1. Game window is open and visible")
                    logger.error("  2. Button images are correctly captured")
                    logger.error("  3. Screen resolution matches screenshot resolution")
                    raise RuntimeError(f"Failed to find button {config.MAX_RETRIES} times")
                
                time.sleep(config.CLICK_INTERVAL)
                continue
            
            # Click spin button
            click_button(spin_location)
            
            # ========== STEP 2: Wait ==========
            logger.info(f"Step 2: Waiting {config.STEP_WAIT_TIME} seconds...")
            time.sleep(config.STEP_WAIT_TIME)
            
            # ========== STEP 3: Click confirm button ==========
            logger.info("Step 3: Looking for confirm button...")
            confirm_location = find_button_on_screen(config.CONFIRM_BUTTON_IMAGE, config.CONFIDENCE)
            
            if not confirm_location:
                consecutive_failures += 1
                logger.warning(f"Confirm button not found (failures: {consecutive_failures}/{config.MAX_RETRIES})")
                
                if consecutive_failures >= config.MAX_RETRIES:
                    logger.error(f"Failed {config.MAX_RETRIES} times in a row. Stopping.")
                    raise RuntimeError(f"Failed to find confirm button {config.MAX_RETRIES} times")
                
                time.sleep(config.CLICK_INTERVAL)
                continue
            
            # Click confirm button
            click_button(confirm_location)
            
            # Round completed successfully
            round_count += 1
            consecutive_failures = 0  # Reset failure counter
            logger.info(f"✓ Round {round_count} completed successfully")
            
            # Wait before next round
            if round_count < max_clicks:
                logger.info(f"Waiting {config.CLICK_INTERVAL} seconds before next round...")
                time.sleep(config.CLICK_INTERVAL)
        
        except KeyboardInterrupt:
            logger.info("\nUser interrupted. Stopping.")
            break
        except Exception as e:
            logger.error(f"Error occurred: {e}")
            raise
    
    # Completed
    logger.info("\n" + "=" * 60)
    logger.info(f"Execution completed! Total rounds: {round_count}")
    logger.info("=" * 60)


def parse_arguments():
    """
    解析命令行参数
    
    Returns:
        argparse.Namespace: 解析后的参数
    """
    parser = argparse.ArgumentParser(
        description='Game Button Auto Clicker - Two-step workflow with image recognition',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python auto_clicker.py              # Use default settings (50 rounds)
  python auto_clicker.py --max-clicks 100   # Run 100 rounds
  python auto_clicker.py -n 10        # Run 10 rounds (for testing)
  python auto_clicker.py --debug      # Enable debug logging
        """
    )
    
    parser.add_argument(
        '--max-clicks', '-n',
        type=int,
        default=config.DEFAULT_MAX_CLICKS,
        help=f'Maximum number of rounds (default: {config.DEFAULT_MAX_CLICKS})'
    )
    
    parser.add_argument(
        '--debug',
        action='store_true',
        help='启用调试日志'
    )
    
    return parser.parse_args()


def main():
    """主入口函数"""
    # 解析参数
    args = parse_arguments()
    
    # 设置日志级别
    if args.debug:
        logger.setLevel(logging.DEBUG)
        logger.debug("调试模式已启用")
    
    # 验证按钮图片
    if not validate_button_images():
        sys.exit(1)
    
    # Display configuration
    logger.info("Configuration:")
    logger.info(f"  Round interval: {config.CLICK_INTERVAL}s")
    logger.info(f"  Step wait time: {config.STEP_WAIT_TIME}s")
    logger.info(f"  Max rounds: {args.max_clicks}")
    logger.info(f"  Confidence threshold: {config.CONFIDENCE}")
    logger.info(f"  Max retries: {config.MAX_RETRIES}")
    logger.info(f"  Spin button templates: {len(config.SPIN_BUTTON_IMAGES)}")
    logger.info(f"  Confirm button template: 1")
    
    # 启动主循环
    try:
        main_loop(args.max_clicks)
    except Exception as e:
        logger.error(f"程序异常退出: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
