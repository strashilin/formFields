import allure
from pages.form_fields_page import FormFieldsPage

@allure.feature("Form Fields")
@allure.story("Позитивный тест-кейс")
@allure.title("Успешное заполнение формы и получение алерта")
def test_positive(driver):
    alert_text = (FormFieldsPage(driver)
                  .fill_name("Иван")
                  .fill_password("1234")
                  .select_milk()
                  .select_coffee()
                  .select_yellow()
                  .select_automation_yes()
                  .fill_email("ivan@example.com")
                  .fill_message()
                  .submit_form())
    
    assert alert_text == "Message received!", f"Ожидалось 'Message received!', получено '{alert_text}'"
    print("Позитивный тест-кейс: Пройден")