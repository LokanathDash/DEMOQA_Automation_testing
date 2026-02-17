import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
from Used_Locators.alrt_window_locators import AlrtWindowLocators, ElementLocators
from conftest import driver

class AlrtwindowHandel(BasePage):
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver,10)


    def alrt_fame_window_page(self):
        alrt=self.driver.find_element(*AlrtWindowLocators.alrt_page)
        self.driver.execute_script("arguments[0].scrollIntoView();", alrt)
        alrt.click()
        time.sleep(3)
        windowpage = self.driver.find_element(*AlrtWindowLocators.browser_window)
        self.driver.execute_script("arguments[0].scrollIntoView();", windowpage)
        windowpage.click()
        time.sleep(3)

    def alrt_frame_windowpage_newtab(self):
        AlrtwindowHandel.alrt_fame_window_page(self)
        browsernew_tab = self.driver.find_element(*AlrtWindowLocators.browser_new_tab)
        browsernew_tab.click()
        time.sleep(3)

    def alrt_frame_newwindow_page(self):
        AlrtwindowHandel.alrt_fame_window_page(self)
        alrt_browser_new_window = self.driver.find_element(*AlrtWindowLocators.browser_new_window)
        alrt_browser_new_window.click()
        time.sleep(3)

    def alrt_frame_newwindow_message_page(self):
        AlrtwindowHandel.alrt_fame_window_page(self)
        browser_new_windowmessages = self.driver.find_element(*AlrtWindowLocators.browser_new_window_message)
        browser_new_windowmessages.click()
        time.sleep(3)

    def alrt_browser_alrt_option(self):
        AlrtwindowHandel.alrt_fame_window_page(self)
        browser_alrt_option = self.driver.find_element(*AlrtWindowLocators.browser_alert_buttons)
        self.driver.execute_script("arguments[0].scrollIntoView();", browser_alrt_option)
        browser_alrt_option.click()
        time.sleep(3)

        alrt_button_1= self.driver.find_element(*AlrtWindowLocators.alrt_button1)
        alrt_button_1.click()
        time.sleep(3)
        alert = self.driver.switch_to.alert
        assert alert.text == "You clicked a button", "Alert failed"
        alert.accept()
        time.sleep(3)

        alrt_button_2 = self.driver.find_element(*AlrtWindowLocators.alrt_button2)
        alrt_button_2.click()
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        assert alert.text == "This alert appeared after 5 seconds", "Alert failed"
        alert.accept()
        time.sleep(3)

        alrt_button_3 = self.driver.find_element(*AlrtWindowLocators.alrt_button3)
        alrt_button_3.click()
        time.sleep(3)
        alert = self.driver.switch_to.alert
        assert alert.text == "Do you confirm action?", "Alert failed"
        alert.dismiss()
        time.sleep(3)

        alrt_button_4 = self.driver.find_element(*AlrtWindowLocators.alrt_button4)
        alrt_button_4.click()
        time.sleep(3)
        alert = self.driver.switch_to.alert
        assert alert.text == "Please enter your name", "Alert failed"
        alert.send_keys("John Doe")
        time.sleep(3)
        alert.accept()
        time.sleep(3)
    def alrt_browser_frame_option(self):
        self.alrt_fame_window_page()
        browser_frames_option = self.driver.find_element(*AlrtWindowLocators.browser_frames)
        self.driver.execute_script("arguments[0].scrollIntoView();", browser_frames_option)
        browser_frames_option.click()
        time.sleep(3)

    def alrt_browser_nested_frame_option(self):
        self.alrt_fame_window_page()
        browser_nested_frames_option = self.driver.find_element(*AlrtWindowLocators.browser_nested_frames)
        self.driver.execute_script("arguments[0].scrollIntoView();", browser_nested_frames_option)
        browser_nested_frames_option.click()
        time.sleep(3)

    def alrt_browser_modal_dialogs_option(self):
        AlrtwindowHandel.alrt_fame_window_page(self)
        browser_modal_dialogs_option = self.driver.find_element(*AlrtWindowLocators.browser_modal_dialogs)
        self.driver.execute_script("arguments[0].scrollIntoView();", browser_modal_dialogs_option)
        browser_modal_dialogs_option.click()
        time.sleep(3)

        small_model_button = self.driver.find_element(*AlrtWindowLocators.small_modal_loc)
        small_model_button.click()
        time.sleep(3)
        # modal_element = self.wait.until(EC.visibility_of_element_located(AlrtWindowLocators.small_modal_loc_alert))
        # assert "This is a small modal" in self.driver.page_source, "Modal text not found"
        alert_close_button = self.driver.find_element(*AlrtWindowLocators.small_modal_loc_alert)
        alert_close_button.click()
        time.sleep(5)

        large_model_button = self.driver.find_element(*AlrtWindowLocators.large_modal_loc)
        large_model_button.click()
        time.sleep(3)
        alert_close_button = self.driver.find_element(*AlrtWindowLocators.large_modal_loc_alert)
        alert_close_button.click()

class Demo_Elementoption_handel():
    def __init__(self,driver):
        self.driver = driver

    def demoqa_element_option(self):
        element_button = self.driver.find_element(*ElementLocators.elemtnt_loc)
        self.driver.execute_script("arguments[0].scrollIntoView();", element_button)
        element_button.click()
        time.sleep(3)
        






    
