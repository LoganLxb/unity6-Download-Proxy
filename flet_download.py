import os
import socket
import platform
import subprocess
import flet as ft


# ----------------------------- 端口检测 -----------------------------
def check_port(port):
    try:
        s = socket.socket()
        s.settimeout(0.3)
        s.connect(("127.0.0.1", int(port)))
        return True
    except:
        return False


# ----------------------------- 自动查找 Unity Hub 路径 -----------------------------
def find_unity_hub():
    system = platform.system()

    if system == "Darwin":  # macOS
        paths = [
            "/Applications/Unity Hub.app/Contents/MacOS/Unity Hub",
            os.path.expanduser("~/Applications/Unity Hub.app/Contents/MacOS/Unity Hub"),
        ]
    elif system == "Windows":
        paths = [
            r"C:\Program Files\Unity Hub\Unity Hub.exe",
            os.path.expanduser(r"~\AppData\Local\Unity Hub\Unity Hub.exe"),
        ]
    else:
        return None

    for p in paths:
        if os.path.exists(p):
            return p

    return None


# ----------------------------- 启动 Unity Hub -----------------------------
def launch_hub(e, page, http_port_field, socks_port_field):
    http_port = http_port_field.value
    socks_port = socks_port_field.value

    if not http_port and not socks_port:
        show_dialog(page, "提示", "请至少填写一个代理端口！")
        return

    if http_port and not check_port(http_port):
        show_dialog(page, "错误", f"HTTP 代理端口 {http_port} 无法连接")
        return

    if socks_port and not check_port(socks_port):
        show_dialog(page, "错误", f"SOCKS5 代理端口 {socks_port} 无法连接")
        return

    hub_path = find_unity_hub()
    if not hub_path:
        show_dialog(page, "错误", "未找到 Unity Hub，请手动选择")
        return

    launch_unity_with_proxy(page, hub_path, http_port, socks_port)


def launch_hub_with_path(e, page, http_port_field, socks_port_field, unity_hub_path_field):
    http_port = http_port_field.value
    socks_port = socks_port_field.value

    if not http_port and not socks_port:
        show_dialog(page, "提示", "请至少填写一个代理端口！")
        return

    if http_port and not check_port(http_port):
        show_dialog(page, "错误", f"HTTP 代理端口 {http_port} 无法连接")
        return

    if socks_port and not check_port(socks_port):
        show_dialog(page, "错误", f"SOCKS5 代理端口 {socks_port} 无法连接")
        return

    # 检查用户是否输入了自定义路径
    if unity_hub_path_field.value and unity_hub_path_field.value.strip():
        hub_path = unity_hub_path_field.value.strip()
        # 验证路径是否存在
        if not os.path.exists(hub_path):
            show_dialog(page, "错误", f"指定的 Unity Hub 路径不存在：{hub_path}")
            return
    else:
        # 使用自动查找的路径
        hub_path = find_unity_hub()
        if not hub_path:
            show_dialog(page, "错误", "未找到 Unity Hub，请在'Unity Hub 路径'输入框中手动输入路径")
            return

    launch_unity_with_proxy(page, hub_path, http_port, socks_port)


def launch_unity_with_proxy(page, hub_path, http_port, socks_port):
    system = platform.system()

    if system == "Darwin":
        if http_port:
            os.system(f"launchctl setenv HTTP_PROXY http://127.0.0.1:{http_port}")
            os.system(f"launchctl setenv HTTPS_PROXY http://127.0.0.1:{http_port}")

        if socks_port:
            os.system(f"launchctl setenv ALL_PROXY socks5://127.0.0.1:{socks_port}")

        subprocess.Popen(["open", "-a", "Unity Hub"])
        show_dialog(page, "成功", "已使用代理启动 Unity Hub")

    elif system == "Windows":
        env = os.environ.copy()
        if http_port:
            env["HTTP_PROXY"] = f"http://127.0.0.1:{http_port}"
            env["HTTPS_PROXY"] = f"http://127.0.0.1:{http_port}"

        if socks_port:
            env["ALL_PROXY"] = f"socks5://127.0.0.1:{socks_port}"

        subprocess.Popen([hub_path], env=env)
        show_dialog(page, "成功", "已使用代理启动 Unity Hub")

    else:
        show_dialog(page, "错误", "不支持的系统！")


def show_dialog(page, title, message):
    dialog = ft.AlertDialog(
        title=ft.Text(title),
        content=ft.Text(message),
        actions=[
            ft.TextButton("确定", on_click=lambda _: close_dialog(page, dialog))
        ],
        actions_alignment=ft.MainAxisAlignment.CENTER,
    )
    page.dialog = dialog
    dialog.open = True
    page.update()


def close_dialog(page, dialog):
    dialog.open = False
    page.update()


def main(page: ft.Page):
    page.title = "Unity Hub 代理启动器"
    page.theme_mode = ft.ThemeMode.DARK  # 使用暗色主题
    page.window.width = 420
    page.window.height = 550
    page.window.resizable = False
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20

    # 自动查找Unity Hub路径
    auto_found_path = find_unity_hub()
    
    # Unity Hub路径输入框
    unity_hub_path_field = ft.TextField(
        label="Unity Hub 路径",
        hint_text="留空则自动查找，或点击下方按钮选择",
        width=300,
        text_size=12,
        read_only=True,
        value=auto_found_path if auto_found_path else None
    )

    # 文件夹选择函数
    def pick_folder(e):
        # 根据系统使用不同的方法
        if platform.system() == "Darwin":  # macOS
            # 使用AppleScript打开文件夹选择对话框
            script = '''
            tell application "Finder"
                activate
                set theFolder to choose folder with prompt "选择Unity Hub文件夹" default location alias "Applications:"
                return POSIX path of theFolder
            end tell
            '''
            try:
                result = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
                if result.returncode == 0 and result.stdout.strip():
                    folder_path = result.stdout.strip()
                    # 检查是否选择了Unity Hub.app
                    if folder_path.endswith("Unity Hub.app"):
                        unity_hub_path = os.path.join(folder_path, "Contents", "MacOS", "Unity Hub")
                    elif os.path.exists(os.path.join(folder_path, "Unity Hub.app")):
                        unity_hub_path = os.path.join(folder_path, "Unity Hub.app", "Contents", "MacOS", "Unity Hub")
                    else:
                        unity_hub_path = folder_path
                    
                    # 更新输入框
                    unity_hub_path_field.value = unity_hub_path
                    unity_hub_path_field.update()
            except Exception as ex:
                show_dialog(page, "错误", f"选择文件夹时出错: {str(ex)}")
        
        elif platform.system() == "Windows":  # Windows
            # 使用PowerShell打开文件夹选择对话框
            script = '''
            Add-Type -AssemblyName System.Windows.Forms
            $folder = New-Object System.Windows.Forms.FolderBrowserDialog
            $folder.Description = "选择Unity Hub文件夹"
            $folder.SelectedPath = "C:\\Program Files"
            $result = $folder.ShowDialog()
            if ($result -eq "OK") {
                $folder.SelectedPath
            }
            '''
            try:
                result = subprocess.run(['powershell', '-Command', script], capture_output=True, text=True)
                if result.returncode == 0 and result.stdout.strip():
                    folder_path = result.stdout.strip()
                    # 检查是否选择了Unity Hub.exe
                    if os.path.exists(os.path.join(folder_path, "Unity Hub.exe")):
                        unity_hub_path = os.path.join(folder_path, "Unity Hub.exe")
                    else:
                        unity_hub_path = folder_path
                    
                    # 更新输入框
                    unity_hub_path_field.value = unity_hub_path
                    unity_hub_path_field.update()
            except Exception as ex:
                show_dialog(page, "错误", f"选择文件夹时出错: {str(ex)}")
        
        else:
            show_dialog(page, "错误", "不支持的操作系统")

    # 创建输入框
    http_port_field = ft.TextField(
        label="HTTP 代理端口",
        hint_text="例如: 7890 或 8080",
        width=300,
        text_size=14,
        autofocus=True
    )
    
    socks_port_field = ft.TextField(
        label="SOCKS5 代理端口",
        hint_text="例如: 1080",
        width=300,
        text_size=14
    )

    # 文件夹选择按钮
    select_folder_button = ft.ElevatedButton(
        text="选择 Unity Hub 文件夹",
        width=300,
        bgcolor="#2196F3",
        color="white",
        on_click=pick_folder
    )

    # 创建启动按钮
    start_button = ft.ElevatedButton(
        text="启动 Unity Hub",
        width=300,
        height=50,
        bgcolor="#4CAF50",
        color="white",
        on_click=lambda e: launch_hub_with_path(e, page, http_port_field, socks_port_field, unity_hub_path_field)
    )

    # 添加控件到页面
    page.add(
        ft.Column(
            [
                ft.Text(
                    "Unity Hub 代理启动器",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color="white"
                ),
                ft.Container(height=20),
                unity_hub_path_field,
                ft.Container(height=10),
                select_folder_button,
                ft.Container(height=20),
                http_port_field,
                ft.Container(height=10),
                socks_port_field,
                ft.Container(height=20),
                start_button
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
        )
    )


if __name__ == "__main__":
    ft.app(target=main)