#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QRadioButton, QGroupBox, QButtonGroup
from random import *

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("Memory Card")
main_win.resize(500, 300)
quastion = QLabel("Какой национальности не существеут?")
answer = QPushButton("Ответить")

class Quastion():
    def __init__ (self, quastion, right_answer, wrong1, wrong2, wrong3):
        self.quastion = quastion
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

def show_quastion():
    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)
    RadioGroupBox.show()
    AnsGroupBox.hide()
    answer.setText("Ответить")

RadioGroupBox = QGroupBox("Варианты ответов")
rbtn_1 = QRadioButton("Энцы")
rbtn_2 = QRadioButton("Смурфы")
rbtn_3 = QRadioButton("Чулмцы")
rbtn_4 = QRadioButton("Алуеты")
layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

def ask(q: Quastion):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    answer.setText("Ответить")
    quastion.setText(q.quastion)
    ans_2.setText(q.right_answer)
    show_quastion()
    

def check_answer():
    if answers[0].isChecked():
        show_correct("Правильно")
        main_win.score += 1
    else:
        show_correct("Неверно")
    
def show_correct(res):
    ans_1.setText(res)
    show_result()

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    answer.setText("Следующий вопрос")


def next_quastion():
    cur_question = randint(0, len(quastion_list) - 1)
    q = quastion_list[cur_question]
    socer = quastion_list[cur_question]
    ask(socer)
    main_win.total += 1
    print("Статистика")
    print("-Всего вопросов:", main_win.total)
    print("-Всего првильных ответов:", main_win.score)
    print("-Рейтинг:", round(main_win.score / main_win.total * 100, 1) , "%")
     


def click_OK():
    if answer.text() == "Ответить":
        check_answer()
    else:
        next_quastion()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

AnsGroupBox = QGroupBox("Резултат теста")
ans_1 = QLabel("Правильно\Неправильно")
ans_2 = QLabel("Смурфы")
layout_ansbox = QVBoxLayout()
layout_ansbox.addWidget(ans_1)
layout_ansbox.addWidget(ans_2)
AnsGroupBox.setLayout(layout_ansbox)
AnsGroupBox.hide()

main_line = QVBoxLayout()
q_line = QHBoxLayout()
r_line = QHBoxLayout()
a_line = QHBoxLayout()
r2_line = QHBoxLayout()
q_line.addWidget(quastion, alignment = Qt.AlignCenter)
r_line.addWidget(RadioGroupBox, alignment = Qt.AlignCenter)
r2_line.addWidget(AnsGroupBox)
r2_line.setSpacing(5)
a_line.addWidget(answer, alignment = Qt.AlignCenter)
main_line.addLayout(q_line)
main_line.addLayout(r_line)
main_line.addLayout(r2_line)
main_line.addLayout(a_line)

quastion_list = list()
quastion_list.append(Quastion("Какой национальности не существеут?", "Смурфы", "Энцы", "Чулумцы", "Алеуты"))
quastion_list.append(Quastion("На каком языке говорят в Бразилии?", "Португальский", "Бразильский", "Английский", "Хинди"))
quastion_list.append(Quastion("Что такое Океания?", "Группа островов в океане", "Остров в океане", "Такого понятия нет", "Какая либо страна окружённая водой с 3 сторон"))
quastion_list.append(Quastion("Какое национальное дерево Японии?", "Сакура", "Гинкго", "Дзёмон Суги", "Цикады"))
quastion_list.append(Quastion("Какая самая большая страна по площади?", "Россия", "Китай", "Канада", "Португалия"))
quastion_list.append(Quastion("Какой самый распространённый язык в мире?", "Английский", "Японский", "Хинди", "Русский"))
quastion_list.append(Quastion("Какая самая большая страна по численности населения?", "Индия", "Россия", "Китай", "Канада"))
quastion_list.append(Quastion("Какое национальное блюдо Испании?", "Паэлья", "Плов", "Блины", "Кассуле"))
quastion_list.append(Quastion("Национальное дерево Липецка?", "Липа", "Ясень", "Клён", "Кедр"))
quastion_list.append(Quastion("Какая река протекает в Красноярске?", "Енисей", "Лена", "Волга", "Дон"))








answer.clicked.connect(click_OK)
main_win.score = 0
main_win.total = 0
next_quastion()
main_win.setLayout(main_line)
main_win.show()
app.exec_()