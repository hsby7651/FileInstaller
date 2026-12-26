import os
import subprocess
import tkinter as tk
from tkinter import *
from tkinter import filedialog
import shutil
from tkinter import messagebox
import time
import sys

#top = Tkinter.Tk()
si = subprocess.STARTUPINFO()

root = tk.Tk()
root.title("安装")
root.geometry("400x300")

d = filedialog.askdirectory(parent=root)
if d:
    if getattr(sys, 'frozen', False):
        res_base = sys._MEIPASS
        exe_base = os.path.dirname(sys.executable)
    else:
        res_base = exe_base = os.path.dirname(os.path.abspath(__file__))

    shutil.copy2(os.path.join(res_base, "start.bat"), os.path.join(d, "start.bat"))
    shutil.copy2(os.path.join(exe_base, "app.zip"), os.path.join(d, "app.zip"))
    os.chdir(d)
    
def helloCallBack():
   status = subprocess.Popen("start.bat",startupinfo=si, shell=True)
   time.sleep(4)
   if os.path.isdir(os.path.join(d, "app")):
     messagebox.showinfo("提示", "安装成功")
   else:
     messagebox.showinfo("提示", "复制失败")
     


B = Button(root, text ="点我", command = helloCallBack)
B.pack()

root.mainloop()
