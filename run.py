"""
启动脚本 - 提供友好的启动界面和帮助信息
"""

import sys
import subprocess
import time

def print_banner():
    """打印欢迎横幅"""
    print("=" * 60)
    print("           游戏按钮自动点击器 v1.0.0")
    print("=" * 60)
    print()


def print_help():
    """打印使用帮助"""
    print("使用说明:")
    print("  1. 确保已安装依赖: pip install -r requirements.txt")
    print("  2. 将按钮截图保存到 images/ 目录")
    print("     - button_1.png (第一种按钮)")
    print("     - button_2.png (第二种按钮)")
    print("  3. 运行脚本:")
    print()
    print("基础命令:")
    print("  python auto_clicker.py              # 默认点击50次")
    print("  python auto_clicker.py -n 100       # 点击100次")
    print("  python auto_clicker.py --debug      # 启用调试模式")
    print()
    print("或直接双击 run.bat 文件启动")
    print()


def main():
    """主入口"""
    print_banner()
    time.sleep(5)
    # 检查命令行参数
    if len(sys.argv) > 1 and sys.argv[1] in ['--help', '-h', 'help']:
        print_help()
        return
    
    # 询问用户是否需要帮助
    print("首次使用？输入 'help' 查看使用说明，或按回车直接启动")
    choice = input(">>> ").strip().lower()
    
    if choice in ['help', 'h', '?']:
        print()
        print_help()
        input("按回车键退出...")
        return
    
    # 启动主程序
    print("\n启动自动点击器...\n")
    try:
        subprocess.run([sys.executable, 'auto_clicker.py'] + sys.argv[1:])
    except KeyboardInterrupt:
        print("\n\n用户中断")
    except Exception as e:
        print(f"\n错误: {e}")


if __name__ == '__main__':
    main()
