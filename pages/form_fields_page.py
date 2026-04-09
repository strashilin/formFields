import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

@allure.story("Отправка формы")
class FormFieldsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 2)
        self.actions = ActionChains(driver)

    @allure.step("Заполнить Name")
    def fill_name(self, name):
        name_textbox = self.wait.until(EC.presence_of_element_located((By.ID, "name-input")))
        name_textbox.send_keys(name)
        return self

    @allure.step("Заполнить Password")
    def fill_password(self, password):
        password_textbox = self.driver.find_element(By.CSS_SELECTOR, 'input[type="password"]')
        password_textbox.send_keys(password)
        return self

    @allure.step("Выбрать Milk")
    def select_milk(self):
        milk_checkbox = self.driver.find_element(By.ID, "drink2")
        self.actions.scroll_to_element(milk_checkbox).perform()
        self.wait.until(EC.element_to_be_clickable(milk_checkbox))
        milk_checkbox.click()
        return self

    @allure.step("Выбрать Coffee")
    def select_coffee(self):
        coffee_checkbox = self.driver.find_element(By.ID, "drink3")
        coffee_checkbox.click()
        return self

    @allure.step("Выбрать Yellow")
    def select_yellow(self):
        yellow_radiobutton = self.driver.find_element(By.CSS_SELECTOR, 'input[value="Yellow"]')
        self.actions.scroll_to_element(yellow_radiobutton).perform()
        self.wait.until(EC.element_to_be_clickable(yellow_radiobutton))
        yellow_radiobutton.click()
        return self

    @allure.step("Выбрать Yes в выпадающем списке")
    def select_automation_yes(self):
        automation_combobox = self.driver.find_element(By.ID, "automation")
        self.actions.scroll_to_element(automation_combobox).perform()
        self.wait.until(EC.element_to_be_clickable(automation_combobox))
        automation_combobox.click()
        yes_item = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[contains(text(), "Yes")]')))
        yes_item.click()
        return self

    @allure.step("Заполнить Email")
    def fill_email(self, email):
        email_textbox = self.driver.find_element(By.ID, "email")
        email_textbox.send_keys(email)
        return self

    @allure.step("Заполнить Message")
    def fill_message(self):
        tools_list = self.driver.find_element(By.XPATH, '//label[text()="Automation tools"]/following-sibling::ul')
        tools_items = tools_list.find_elements(By.TAG_NAME, "li")
        tools_count = len(tools_items)

        tool_long = ""
        for tool_item in tools_items:
            if len(tool_item.text) > len(tool_long):
                tool_long = tool_item.text

        message_textbox = self.driver.find_element(By.ID, "message")
        message_textbox.send_keys(f"Всего: {tools_count}\nСамое длинное: {tool_long}")
        return self

    @allure.step("Нажать Submit")
    def submit_form(self):
        submit_button = self.driver.find_element(By.XPATH, "//button[text()='Submit']")
        self.actions.scroll_to_element(submit_button).perform()
        self.wait.until(EC.element_to_be_clickable(submit_button))
        submit_button.click()

        alert = self.wait.until(EC.alert_is_present())
        alert_text = alert.text
        alert.accept()
        return alert_text