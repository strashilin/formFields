# UI Automation Tests
UI-автотесты по тест-кейсам на сайте https://practice-automation.com/form-fields/

# Установка
1. Клонировать репозиторий
2. Создать и активировать виртуальное окружение
   Windows:
   python -m venv .venv
   .venv\Scripts\activate
3. Установить зависимости
   pip install -r requirements.txt

# Запуск тестов
pytest

# Allure отчет
Allure состоит из двух частей:
- allure-pytest — плагин для pytest (устанавливается через pip)
- Allure CLI — программа для генерации HTML отчета (устанавливается отдельно)

# Установка Allure CLI
Windows (через Powershell):
scoop install allure

# Генерация отчета
pytest
allure serve allure-results

**Примечание:** Если команда `allure` не найдена, используйте полный путь до исполняемого файла, например:
C:\Users\user\scoop\shims\allure.cmd serve allure-results

# Тест-кейсы
# Позитивный тест-кейc
Название: Успешное заполнение формы и получение алерта

Предусловие: Открыта страница https://practice-automation.com/form-fields/

Шаги:
1. В поле Name ввести "Иван"
2. В поле Password ввести "1234"
3. Выбрать checkbox Milk и Coffee
4. Выбрать radiobutton Yellow
5. В выпадающем списке выбрать Yes
6. В поле Email ввести "ivan@example.com"
7. В поле Message написать количество инструментов и самое длинное название из списка Automation tools
8. Нажать кнопку Submit

Ожидаемый результат: Появляется alert с текстом "Message received!"
Фактический результат: Появляется alert с текстом "Message received!"
Статус: Пройден

# Негативный тест-кейс
Название: Отправка формы с пустым обязательным полем Name

Предусловие: Открыта страница https://practice-automation.com/form-fields/

Шаги:
1. Оставить поле Name пустым
2. В поле Password ввести "1234"
3. Выбрать checkbox Milk и Coffee
4. Выбрать radiobutton Yellow
5. В выпадающем списке выбрать Yes
6. В поле Email ввести "ivan@example.com"
7. В поле Message написать количество инструментов и самое длинное название из списка Automation tools
8. Нажать кнопку Submit

Ожидаемый результат: Alert не появляется 
Фактический результат: Alert не появился, поле Name подсвечено как обязательное
Статус: Пройден