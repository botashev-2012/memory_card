#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from random import shuffle
from PyQt5.QtWidgets import QApplication,QButtonGroup, QGroupBox, QWidget, QPushButton, QLabel, QVBoxLayout, QRadioButton,QHBoxLayout
app = QApplication([])
main_win = QWidget()
main_win.cur_question = -1




button1 = QRadioButton("Энцы")
button2 = QRadioButton("Смурфы")
button3 = QRadioButton("Чулымцы")
button4 = QRadioButton("Алеуты")
button5 = QPushButton("Ответить")
Layout = QHBoxLayout()
Layout2 = QVBoxLayout()
Layout3 = QVBoxLayout()
Layout4 = QHBoxLayout()
Layout5 = QVBoxLayout()
LayoutBox = QHBoxLayout() 

Layout_Boss = QVBoxLayout()
LayoutPB = QHBoxLayout() 
text = QLabel("ответ будет тут!")
text2 = QLabel("прав ты или нет?") 
box = QGroupBox("Варианты ответов")


button_group = QButtonGroup()
button_group.addButton(button1)
button_group.addButton(button2)
button_group.addButton(button3)
button_group.addButton(button4)

box2 = QGroupBox("Результат теста")
label = QLabel("Какой национальности не существует?")

Layout.addWidget(label)
LayoutPB.addWidget(button5)

Layout5.addWidget(text2,alignment = Qt.AlignLeft)
Layout5.addWidget(text,alignment = Qt.AlignCenter)
box2.setLayout(Layout5)


Layout2.addWidget(button1)
Layout3.addWidget(button2)
Layout3.addWidget(button3)
Layout2.addWidget(button4)
Layout4.addLayout(Layout2)
Layout4.addLayout(Layout3)


box.setLayout(Layout4)


LayoutBox.addWidget(box)
LayoutBox.addWidget(box2)


box.hide()

 

Layout_Boss.addLayout(Layout)
Layout_Boss.addLayout(LayoutBox)
Layout_Boss.addLayout(LayoutPB)


main_win.setLayout(Layout_Boss)

class Question():
    def __init__(self, question, righn_answer, wrong1,
    wrong2, wrong3):
        self.question = question
        self.righn_answer = righn_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

def next_quesshin():
    main_win.cur_question += 1
    if main_win.cur_question == len(spisock):
        main_win.cur_question == 0
    q = spisock[main_win.cur_question]
    ask(q)


    

def show_result():
    box.hide()
    box2.show()
    button5.setText('Следующий вопрос')
def show_qwastion():
    box2.hide()
    box.show()
    button5.setText('Ответить')
    button_group.setExclusive(False)
    button1.setChecked(False)
    button2.setChecked(False)
    button3.setChecked(False)
    button4.setChecked(False)
    button_group.setExclusive(True)
def start_test():
    if button5.text() ==  "Ответить":
        check_answer()
    else:
        next_quesshin()
answers = [button1, button2, button3, button4]

def ask(q :Question):
    shuffle(answers)
    answers[0].setText(q.righn_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    label.setText(q.question)
    text.setText(q.righn_answer)
    show_qwastion()

def check_answer():
    if answers[0].isChecked():
        show_correct("Ты прав")
    elif answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
        show_correct("Ты не прав") 
    


def show_correct(res):
    text2.setText(res)
    show_result()





spisock = list()

q1 = Question("Какой национальности не существует?", 
"Смурфы", "Энцы", "Карочаевцы", "чеченцы" )

q2 = Question("какая самоя высокая гора в мире", 
"Эверест", "Бурдж-Халифа", "Рим-гора", "Эльбрус")

q3 = Question("что такое мисвак",
 "зубная щетка", "духи", "нация", "виджет")
  
q4 = Question("какое сомое маленькое море",
 "мраморное", "чёрное", "каспийское", "мёртвое")

q5 = Question("сколько лет шла столетняя война",
"116","100","222","313")

spisock.append(q1)
spisock.append(q2)
spisock.append(q3)
spisock.append(q4)
spisock.append(q5)







    


button5.clicked.connect(start_test)
next_quesshin()
main_win.show()
app.exec_()


































