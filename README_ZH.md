# 游戏按钮自动点击器

基于 Python 和图像识别技术的自动游戏按钮点击工具。

## 功能特性

- ✅ 自动图像识别 - 使用 OpenCV 模板匹配定位按钮
- ✅ 智能重试机制 - 连续失败 3 次自动停止
- ✅ 两步工作流 - 点击“旋转”按钮 → 等待 5 秒 → 点击“确认”按钮
- ✅ 可配置点击轮数 - 默认 50 轮，可通过命令行自定义
- ✅ 独立 Conda 环境 - 避免依赖冲突
- ✅ 详细日志记录 - 记录每次点击的时间、位置和按钮类型

## 工作流程

每一轮完整流程包含 3 步：

1. **步骤 1：** 点击旋转按钮（button_1.png 或 button_2.png）
2. **步骤 2：** 等待 5 秒
3. **步骤 3：** 点击确认按钮（button_3.png）

每轮结束后，等待 5 秒（可配置），再开始下一轮。

## 安装说明

### 前置条件

- **Conda**（Anaconda 或 Miniconda）- 需已安装

### 安装步骤

**Windows：**
```bash
# 运行安装脚本创建 conda 环境
set_up.bat
```

**Linux/Mac：**
```bash
# 赋予脚本可执行权限
chmod +x set_up.sh run.sh

# 运行安装脚本
./set_up.sh
```

上述操作将：
- 创建名为 `game_clicker` 的独立 conda 环境（Python 3.11）
- 安装所有依赖（OpenCV、PyAutoGUI、Pillow、NumPy）
- 配置环境以运行自动点击器

### 按钮图片准备

1. 打开游戏界面，确保按钮可见
2. 使用截图工具（Win + Shift + S）截取按钮图片
3. 保存图片到 `images/` 目录：
   - `button_1.png` - 第一旋转按钮（优先匹配）
   - `button_2.png` - 第二旋转按钮（备选）
   - `button_3.png` - 确认按钮（旋转后出现）

**截图建议：**
- 只截取按钮本身，避免过多背景
- 保存为 PNG 格式，保证清晰
- 使用实际按钮大小

## 使用方法

### 快速启动

**Windows：**
```bash
# 默认设置（50 轮）
run.bat

# 自定义轮数
run.bat --max-clicks 100

# 测试模式（10 轮）
run.bat -n 10
```

**Linux/Mac：**
```bash
# 默认设置
./run.sh

# 自定义轮数
./run.sh --max-clicks 100

# 测试模式
./run.sh -n 10
```

### 命令行参数

```bash
python auto_clicker.py              # 默认 50 轮
python auto_clicker.py --max-clicks 100   # 100 轮
python auto_clicker.py -n 10        # 10 轮（测试）
python auto_clicker.py --debug      # 启用调试日志
```

> **注意：** 使用 run.bat 或 run.sh 时会自动激活 conda 环境 `game_clicker`

## 配置说明

主配置文件：[config.py](config.py)：

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| `CLICK_INTERVAL` | 5 | 每轮间隔（秒） |
| `STEP_WAIT_TIME` | 5 | 步骤间等待时间（秒） |
| `DEFAULT_MAX_CLICKS` | 50 | 默认最大轮数 |
| `MAX_RETRIES` | 3 | 连续失败最大次数 |
| `CONFIDENCE` | 0.8 | 图像匹配置信度阈值（0.0-1.0） |

## 输出示例

```
============================================================
启动自动点击器 - 最大轮数: 50
流程：旋转 → 等待 5s → 确认 → 等待 5s
连续失败 3 次将自动停止
============================================================
3 秒后开始...

[第 1/50 轮] 步骤 1：查找旋转按钮...
✓ 点击 button1 - 位置: (800, 450)
步骤 2：等待 5 秒...
步骤 3：查找确认按钮...
✓ 点击 button3 - 位置: (640, 360)
✓ 第 1 轮完成
等待 5 秒进入下一轮...

[第 2/50 轮] 步骤 1：查找旋转按钮...
...

============================================================
执行完毕！总轮数: 50
============================================================
```

## 常见问题

### 缺少按钮图片

如出现“缺少按钮图片文件”错误：

1. 检查 `images/` 目录下是否有 3 个 PNG 文件：
   - `button_1.png`
   - `button_2.png`
   - `button_3.png`
2. 确认图片为 PNG 格式
3. 详见 [images/README.txt](images/README.txt)

### 按钮未找到

如出现“未找到按钮”错误：

1. **检查游戏窗口** - 确保游戏已打开且按钮可见
2. **核对截图** - 重新截图，确保与当前界面一致
3. **屏幕分辨率** - 保持截图时的分辨率不变
4. **调整置信度** - 降低 [config.py](config.py) 中 `CONFIDENCE`（如 0.7）

### 调试模式

启用详细匹配信息：

```bash
python auto_clicker.py --debug
```

### Conda 环境问题

如 conda 环境激活失败：

```bash
# 手动激活环境
conda activate game_clicker

# 如有需要，重新安装
set_up.bat  # Windows
./set_up.sh # Linux/Mac
```

## 技术栈

- **Python 3.11**（Conda 环境）
- **OpenCV** - 图像处理与模板匹配
- **PyAutoGUI** - 鼠标控制与点击
- **Pillow** - 屏幕截图
- **NumPy** - 数值计算

## 项目结构

```
game/
├── auto_clicker.py      # 主程序
├── config.py            # 配置文件
├── requirements.txt     # 依赖列表
├── README.md            # 英文文档
├── set_up.bat           # Windows 安装脚本
├── set_up.sh            # Linux/Mac 安装脚本
├── run.bat              # Windows 运行脚本
├── run.sh               # Linux/Mac 运行脚本
└── images/              # 按钮图片目录
    ├── README.txt       # 图片说明
    ├── button_1.png     # 第一旋转按钮模板
    ├── button_2.png     # 第二旋转按钮模板
    └── button_3.png     # 确认按钮模板
```

## 重要说明

⚠️ **注意事项**

1. 游戏窗口需保持可见（勿最小化）
2. 执行过程中勿更改屏幕分辨率
3. 保持按钮位置不变
4. **必须已安装 Conda**（Anaconda 或 Miniconda）
5. 建议先用 `-n 10` 测试

## 环境管理

```bash
# 手动激活环境（如有需要）
conda activate game_clicker

# 退出环境
conda deactivate

# 删除环境（如有需要）
conda env remove -n game_clicker

# 重新创建环境
set_up.bat  # 或 ./set_up.sh
```

## 许可证

MIT License

## 更新日志

### v2.0.0 (2026-02-13)
- ✨ 两步工作流：旋转 → 等待 → 确认
- ✨ 支持 Conda 环境
- ✅ 新增 button_3.png 作为确认按钮
- ✅ 全文档英文化
- ✅ 简化安装脚本（假定已安装 conda）

### v1.0.0 (2026-02-13)
- ✨ 初始发布
- ✅ 双按钮模板匹配
- ✅ 智能重试机制
- ✅ 可配置点击轮数
