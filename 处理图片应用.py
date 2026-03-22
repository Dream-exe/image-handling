import os

from PIL import Image
from PySide2.QtUiTools import QUiLoader
from PySide2.QtWidgets import QApplication
from PySide2.QtGui import QIcon


def IsValidImage(img_path):
    bValid = True
    try:
        Image.open(img_path).verify()
    except:
        bValid = False
    return bValid

def makeDir(folder_path):
    if not os.path.exists(folder_path):  # 判断是否存在文件夹如果不存在则创建为文件夹
        os.makedirs(folder_path)

class Photo:
    def chose(self):
        global method
        method = self.ui.choose.currentText()
        if method == '删除PNG':
            self.delete_png()
            print(method)

        elif method == '修改位数':
            self.change()
            print(method)

        elif method == '重命名图片（默认编号是0）':
            self.ranked()
            print(method)

        else:
            pass

    def delete_png(self):
        for filename in os.listdir(path):
            img_path = path + '/' + filename
            if IsValidImage(img_path):
                try:
                    str = img_path.rsplit(".")
                    if str[-1] == 'PNG' :
                        os.remove(img_path)
                        self.ui.plainTextEdit.setPlainText("删除成功!")
                except:
                    print("error1:", img_path)
                    self.ui.plainTextEdit.setPlainText("删除失败!")

    def change(self):
        for filename in os.listdir(path):
            img_path = path + '/' + filename
            if IsValidImage(img_path):
                try:
                    str = img_path.rsplit(".")
                    output_img_path = str[0] + ".jpg"
                    print(output_img_path)
                    self.ui.plainTextEdit.setPlainText(output_img_path)
                    im = Image.open(img_path)
                    rgb_im = im.convert('RGB')
                    rgb_im.save(output_img_path)
                    self.ui.plainTextEdit.setPlainText("转换成功!")
                except:
                    print("error1:", img_path)
                    self.ui.plainTextEdit.setPlainText("转换失败!")
            else:
                print("error2:", img_path)
                self.ui.plainTextEdit.setPlainText("转换失败!")

    def ranked(self):
        read_dir = path + '/'
        for cnt in range(len(path)):
            files = os.listdir(read_dir)
            if 'number' in globals() or number != '':
                print("有数字")
                a = number
                if not a.isdigit():
                    print('输入错误！')
                    self.ui.plainTextEdit.setPlainText('错误:请输入整数')
                    return
                else:
                    b = int(a) - 1
                    for index, file in enumerate(files):
                        if int(a) > b:
                            img_path = read_dir + file
                            img = Image.open(img_path)  # 读取图片
                            w_dir = new +'/'
                            makeDir(w_dir)
                            if 'front' in globals():
                                save_path = w_dir + str(front) + str(a) + '.jpg'
                            else:
                                save_path = w_dir + str(a) + '.jpg'
                            img = img.convert('RGB')
                            img.save(save_path)
                            b = b + 1
                        a = int(a) + 1
                self.ui.plainTextEdit.setPlainText("重命名成功!")
            else:
                print('没数字')
                a = 0
                b = int(a) - 1
                for index, file in enumerate(files):
                    if int(a) > b:
                        img_path = read_dir + file
                        img = Image.open(img_path)  # 读取图片
                        w_dir = new + '/'
                        makeDir(w_dir)
                        if 'front' in globals():
                            save_path = w_dir + str(front) + str(a) + '.jpg'
                        else:
                            save_path = w_dir + str(a) + '.jpg'
                        img = img.convert('RGB')
                        img.save(save_path)
                        b = b + 1
                    a = int(a) + 1
                self.ui.plainTextEdit.setPlainText("重命名成功!")


    def get_path(self):
        global path
        path = self.ui.edit.text()

    def get_new(self):
        global new
        new = self.ui.lineEdit.text()

    def get_front(self):
        global front
        front = self.ui.lineEdit_2.text()
        print(front)

    def get_number(self):
        global number
        number = self.ui.lineEdit_3.text()

    def __init__(self):
        self.ui = QUiLoader().load('first.ui')

        self.ui.edit.textChanged.connect(self.get_path)
        self.ui.lineEdit.textChanged.connect(self.get_new)
        self.ui.lineEdit_2.textChanged.connect(self.get_front)
        self.ui.lineEdit_3.textChanged.connect(self.get_number)
        self.ui.pushButton.clicked.connect(self.chose)

if __name__ == '__main__':
    app = QApplication([])
    app.setWindowIcon(QIcon('logo.jpg'))
    photo = Photo()
    photo.ui.show()
    app.exec_()