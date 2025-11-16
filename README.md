# Unity Hub 代理启动器

一个基于 Python 和 Flet 开发的图形界面工具，用于通过代理服务器启动 Unity Hub，解决在中国大陆地区访问 Unity 服务器慢或无法连接的问题。

## 功能特点

- 🌍 支持通过 HTTP 和 SOCKS5 代理启动 Unity Hub
- 🔍 自动检测 Unity Hub 安装路径（支持 macOS 和 Windows）
- 📁 支持手动选择 Unity Hub 安装路径
- ✅ 代理端口连通性检测
- 🎨 简洁美观的暗色主题界面

## 系统要求

- Python 3.7 或更高版本
- macOS 或 Windows 操作系统
- 已安装 Unity Hub

## 安装步骤

1. 克隆或下载此仓库
2. 创建并激活虚拟环境：
   ```bash
   python3 -m venv unity_env
   source unity_env/bin/activate  # macOS/Linux
   # 或
   unity_env\Scripts\activate  # Windows
   ```
3. 安装依赖：
   ```bash
   pip install flet
   ```

## 使用方法

1. 运行应用程序：
   ```bash
   python flet_download.py
   ```

2. 在界面中：
   - 查看 Unity Hub 路径（如果自动检测到会显示）
   - 如果未自动检测到，点击"选择 Unity Hub 文件夹"手动选择
   - 输入 HTTP 代理端口（例如：7890）
   - 或输入 SOCKS5 代理端口（例如：1080）
   - 点击"启动 Unity Hub"按钮

## 代理设置说明

### HTTP 代理
- 输入您的 HTTP 代理服务器端口
- 程序会自动设置 HTTP_PROXY 和 HTTPS_PROXY 环境变量

### SOCKS5 代理
- 输入您的 SOCKS5 代理服务器端口
- 程序会自动设置 ALL_PROXY 环境变量

## 支持的 Unity Hub 路径

### macOS
- `/Applications/Unity Hub.app/Contents/MacOS/Unity Hub`
- `~/Applications/Unity Hub.app/Contents/MacOS/Unity Hub`

### Windows
- `C:\Program Files\Unity Hub\Unity Hub.exe`
- `~\AppData\Local\Unity Hub\Unity Hub.exe`

## 技术实现

- 使用 Flet 框架构建跨平台 GUI
- 使用 socket 模块检测代理端口连通性
- 使用 subprocess 模块启动 Unity Hub
- 使用 platform 模块检测操作系统类型

## 注意事项

- 确保您的代理服务器在启动 Unity Hub 前已经运行
- 如果 Unity Hub 已经在运行，请先关闭它再使用此工具启动
- 此工具仅设置环境变量并启动 Unity Hub，不会修改 Unity Hub 的任何配置文件

## 故障排除

1. **无法找到 Unity Hub**
   - 点击"选择 Unity Hub 文件夹"按钮手动选择路径

2. **代理端口无法连接**
   - 确保代理服务器正在运行
   - 检查端口号是否正确
   - 检查防火墙设置

3. **应用程序无法启动**
   - 确保已安装所有依赖
   - 检查 Python 版本是否符合要求

## 许可证

本项目采用 MIT 许可证。

## 贡献

欢迎提交 Issue 和 Pull Request！