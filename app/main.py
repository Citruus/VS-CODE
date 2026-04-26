import eel
import sys

@eel.expose
def process_data(user_input):
    print(f"Python получил данные: {user_input}")
    
    # Обработка данных
    result = f"Привет, {user_input}! Твои данные обработаны."
    
    return result  # Возвращаем ответ обратно в JS

try:
    eel.init('web')
    print("Инициализация прошла успешно")
    eel.start('index.html', mode='edge', block=True, cmdline_args=['--icon-name=/web/app_icon1.ico'])
except Exception as e:
    print(f"Произошла ошибка при запуске: {e}")
    input("Нажмите Enter, чтобы выйти...")
