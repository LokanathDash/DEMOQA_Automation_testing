from selenium.webdriver.common.by import By

class AlrtWindowLocators:
    alrt_page = (By.XPATH, "//h5[text()='Alerts, Frame & Windows']")
    browser_window = (By.XPATH, "//li[@id='item-0']//span[text()='Browser Windows']")
    browser_new_tab = (By.XPATH, "//div[@id='tabButtonWrapper']//button[@id='tabButton']")
    browser_new_window = (By.XPATH, "//div[@id='windowButtonWrapper']//button[@id='windowButton']")
    browser_new_window_message = (By.XPATH, "//div[@id='msgWindowButtonWrapper']//button[@id='messageWindowButton']")

    # Browser Windows alert option locators
    browser_alert_buttons = (By.XPATH, "//li[@id='item-1']//span[text()='Alerts']")
    alrt_button1 = (By.XPATH, "//div[@class='col']//button[@id='alertButton']")
    alrt_button2 =(By.XPATH, "//*[@id='timerAlertButton']")
    alrt_button3 = (By.XPATH, "//button[@id='confirmButton']")
    alrt_button4 = (By.XPATH, "//button[@id='promtButton']")

    # Browser window frame page locators
    browser_frames = (By.XPATH, "//li[@id='item-2']//span[text()='Frames']")

    # Browser window nested frame page locators
    browser_nested_frames = (By.XPATH, "//li[@id='item-3']//span[text()='Nested Frames']")

    # Browser window Modal Dialogs page locators
    browser_modal_dialogs = (By.XPATH, "//li[@id='item-4']//span[text()='Modal Dialogs']")
    small_modal_loc = (By.XPATH, "//div//button[@id='showSmallModal']")
    small_modal_loc_alert = (By.XPATH,"//div[@class='modal-footer']//button[@id='closeSmallModal']")
    large_modal_loc = (By.XPATH, "//div//button[@id='showLargeModal']")
    large_modal_loc_alert = (By.XPATH, "//div[@class='modal-footer']/button[@id='closeLargeModal']")

class ElementLocators:
    elemtnt_loc = (By.XPATH, "//div[@class='card-body']/h5[text()='Elements']")
