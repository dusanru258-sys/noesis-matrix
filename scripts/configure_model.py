"""Local-only masked model setup. No web endpoint and no key in console output."""
import json
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

root = Path(__file__).resolve().parents[1]
window = tk.Tk()
window.title('Noesis Matrix — DeepSeek 配置')
window.geometry('570x330')
window.resizable(False, False)
panel = ttk.Frame(window, padding=24)
panel.pack(fill='both', expand=True)
ttk.Label(panel, text='为独立版配置 DeepSeek', font=('', 15)).pack(anchor='w', pady=(0, 12))
ttk.Label(panel, text='在这里粘贴你的 DeepSeek API Key。输入隐藏，密钥不会写入聊天或上传 GitHub。',
          wraplength=520).pack(anchor='w', pady=(0, 12))
value = tk.StringVar()
entry = ttk.Entry(panel, textvariable=value, show='•', width=66)
entry.pack(fill='x')
ttk.Label(panel, text='接口：https://api.deepseek.com\n模型：deepseek-chat\n配置仅保存到本项目 .local/model.json；配置后上传的课件文本会发送给 DeepSeek。',
          wraplength=520).pack(anchor='w', pady=16)

def save():
    key = value.get().strip()
    if len(key) < 12 or any(c.isspace() for c in key):
        messagebox.showerror('请检查密钥', '请输入完整的 API Key。')
        return
    path = root / '.local/model.json'
    path.parent.mkdir(exist_ok=True)
    temporary = path.with_suffix('.tmp')
    temporary.write_text(json.dumps(dict(provider='deepseek', api_key=key,
                                        base_url='https://api.deepseek.com', model='deepseek-chat')), encoding='utf-8')
    temporary.replace(path)
    value.set('')
    messagebox.showinfo('已保存', '配置已保存在本机。尚未验证密钥或余额；返回聊天告知已配置，即可继续实测。')
    window.destroy()

ttk.Button(panel, text='保存到本机', command=save).pack(anchor='e')
entry.focus_set()
window.mainloop()
