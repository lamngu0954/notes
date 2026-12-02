import json
from PyQt5.QtWidgets import (QApplication, QWidget, QTextEdit, QListWidget, QLabel, QPushButton, QLineEdit, QHBoxLayout, QVBoxLayout, QInputDialog)


app = QApplication([])
window = QWidget()
window.setWindowTitle("Умные Заметки")
window.resize(800, 500)

# ===================
# --- ИНТЕРФЕЙС ---
# ===================

text_note = QTextEdit()
label_notes = QLabel("Список заметок")
list_notes = QListWidget()

btn_create = QPushButton("Создать заметку")
btn_delete = QPushButton("Удалить заметку")
btn_save = QPushButton("Сохранить заметку")

h_buttons = QHBoxLayout()
h_buttons.addWidget(btn_create)
h_buttons.addWidget(btn_delete)

label_tags = QLabel("Список тегов")
list_tags = QListWidget()

input_tag = QLineEdit()
btn_add_tag = QPushButton("Добавить к заметке")
btn_remove_tag = QPushButton("Открепить от заметки")

h_tags = QHBoxLayout()
h_tags.addWidget(btn_add_tag)
h_tags.addWidget(btn_remove_tag)

btn_search = QPushButton("Искать заметки по тегу")

right_layout = QVBoxLayout()
right_layout.addWidget(label_notes)
right_layout.addWidget(list_notes)
right_layout.addLayout(h_buttons)
right_layout.addWidget(btn_save)
right_layout.addWidget(label_tags)
right_layout.addWidget(list_tags)
right_layout.addWidget(input_tag)
right_layout.addLayout(h_tags)
right_layout.addWidget(btn_search)

main_layout = QHBoxLayout()
main_layout.addWidget(text_note)
main_layout.addLayout(right_layout)
window.setLayout(main_layout)


# ===================
# --- ФУНКЦИИ ---
# ===================

def show_results():
    name = list_notes.selectedItems()[0].text()
    text_note.setText(notes[name]["text"])
    list_tags.clear()
    list_tags.addItems(notes[name]["tags"])

def add_note():
    note_name, ok = QInputDialog.getText(window, "Добавить заметку", "Название заметки:")
    if ok and note_name != "":
        notes[note_name] = {"text": "", "tags": []} 
        list_notes.addItem(note_name)

        with open("notes_data.json", "w", encoding="utf-8") as file:
            json.dump(notes, file, indent=4)

def del_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        del notes[key]
        
        with open("notes_data.json", "w", encoding="utf-8") as file:
            json.dump(notes, file, indent=4)
            
        list_notes.clear()
        list_notes.addItems(notes)
        list_tags.clear()
        text_note.clear()

def save_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notes[key]["text"] = text_note.toPlainText()
        
        with open("notes_data.json", "w", encoding="utf-8") as file:
            json.dump(notes, file, indent=4)

def add_tag():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = input_tag.text()
        
        if tag not in notes[key]["tags"]:
            notes[key]["tags"].append(tag)
            list_tags.addItem(tag)
            input_tag.clear()
            
            with open("notes_data.json", "w", encoding="utf-8") as file:
                json.dump(notes, file, indent=4)
    else:
        print("Заметка для добавления тега не выбрана!")

def del_tag():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        
        if list_tags.selectedItems():
            tag = list_tags.selectedItems()[0].text()
            notes[key]["tags"].remove(tag)
            
            with open("notes_data.json", "w", encoding="utf-8") as file:
                json.dump(notes, file, indent=4)
                
            list_tags.clear()
            list_tags.addItems(notes[key]["tags"])

def search_tag():
    tag = input_tag.text()
    
    if btn_search.text() == "Искать заметки по тегу" and tag != "":
        notes_filtered = {}
        for note in notes:
            if tag in notes[note]["tags"]:
                notes_filtered[note] = notes[note]
                
        btn_search.setText("Сбросить поиск")
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes_filtered)
        
    elif btn_search.text() == "Сбросить поиск":
        input_tag.clear()
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes)
        btn_search.setText("Искать заметки по тегу")
        
    else:
        pass

def search_note():
    if btn_search.text() == "Искать заметки по тегу":

        tag = input_tag.text()
        filtered_notes = {}

        for name in notes:
            if tag in notes[name]["tags"]:
                filtered_notes[name] = notes[name]

        list_notes.clear()
        list_notes.addItems(filtered_notes)

        btn_search.setText("Сбросить поиск")

    else:
        input_tag.clear()
        list_notes.clear()
        list_notes.addItems(notes)
        btn_search.setText("Искать заметки по тегу")

# =========================
# РАБОТА С JSON И ЗАПУСК 
# =========================

try:
    with open("notes_data.json", "r", encoding="utf-8") as file:
        notes = json.load(file)
except:
    notes = {
        "Добро пожаловать!": {
            "text": "Это самое лучшее приложение для заметок в мире!",
            "tags": ["добро", "инструкция"]
        }
    }
    with open("notes_data.json", "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4)

list_notes.addItems(notes)

list_notes.itemClicked.connect(show_results)

btn_create.clicked.connect(add_note)
btn_delete.clicked.connect(del_note)
btn_save.clicked.connect(save_note)
btn_add_tag.clicked.connect(add_tag)
btn_remove_tag.clicked.connect(del_tag)
btn_search.clicked.connect(search_tag)

list_notes.setCurrentRow(0)
show_results()

window.show()
app.exec_()