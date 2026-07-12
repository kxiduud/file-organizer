from pathlib import Path
import shutil

def Organize_the_folder_Preview(Folder_path):

    Downloads_folder = Path(Folder_path)

    Classification_rules = {
    ".epub":"图书",".jpg": "图片", ".png": "图片", ".jpeg": "图片",
    ".pdf": "文档", ".docx": "文档", ".txt": "文档",
    ".mp3": "音乐", ".wav": "音乐",
    ".mp4": "视频", ".mov": "视频"
    }

    for file in Downloads_folder.iterdir():
        if file.is_file():
            Classification = Classification_rules.get(file.suffix,"其他")
            print(f"预览：{file.name}会被移动到--{Classification}")




def Organize_the_folder(Folder_path):

    Downloads_folder = Path(Folder_path)

    Classification_rules = {
    ".epub":"图书",".jpg": "图片", ".png": "图片", ".jpeg": "图片",
    ".pdf": "文档", ".docx": "文档", ".txt": "文档",
    ".mp3": "音乐", ".wav": "音乐",
    ".mp4": "视频", ".mov": "视频"
    }
    Number_of_moves = 0
    
    for file in Downloads_folder.iterdir():
        if file.is_file():
            Classification = Classification_rules.get(file.suffix,"其他")

            Target_folder = Downloads_folder/Classification
            Target_folder.mkdir(exist_ok=True)

            shutil.move(str(file),str(Target_folder/file.name))
            print(f"已移动:{file.name}--{Classification}")
            Number_of_moves += 1
    
    print(f"/n整理完成！一共移动了{Number_of_moves}个文件。")

Organize_the_folder("D:\桌面\python_practice")