import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.form_fields_page import FormFieldsPage

@allure.feature("Form Fields")
@allure.story("Негативный тест-кейс")
@allure.title("Отправка формы с пустым обязательным полем Name")
def test_negative(driver):
    form_page = (FormFieldsPage(driver)
                 .fill_name("")
                 .fill_password("1234")
                 .select_milk()
                 .select_yellow()
                 .select_automation_yes()
                 .fill_email("ivan@example.com")
                 .fill_message())

    with allure.step("Нажать Submit"):
        submit_button = driver.find_element(By.XPATH, "//button[text()='Submit']")
        form_page.actions.scroll_to_element(submit_button).perform()
        WebDriverWait(driver, 2).until(EC.element_to_be_clickable(submit_button))
        submit_button.click()
    
    alert_present = False
    try:
        alert = driver.switch_to.alert
        alert.accept()
        alert_present = True
    except:
        pass
    
    assert not alert_present, "Алерт не должен появиться при пустом Name"
    print("Негативный тест-кейс: Пройден")