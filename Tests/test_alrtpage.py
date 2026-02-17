import pytest
from Used_Locators.alrt_window_locators import AlrtWindowLocators
from Pages.alrt_window_handel import AlrtwindowHandel, Demo_Elementoption_handel
import time

from conftest import driver

# This test checks the functionality of the alert page link on the demoqa website. It scrolls to the alert page element, clicks on it, and verifies that the page title is "DEMOQA". Finally, it waits for 3 seconds before ending the test.

def test_alert_page(driver):
    AlrtwindowHandel(driver).alrt_fame_window_page()

def test_browser_newtab(driver):
   AlrtwindowHandel(driver).alrt_frame_windowpage_newtab()

def test_browser_newwindow(driver):
    AlrtwindowHandel(driver).alrt_frame_newwindow_page()

def test_browser_newwindow_message(driver):
    AlrtwindowHandel(driver).alrt_frame_newwindow_message_page()

# Browser Windows alert option tests

def test_browser_alert_button(driver):
    AlrtwindowHandel(driver).alrt_browser_alrt_option()

#  Browser window frame page test
def test_browser_frame_button(driver):
    AlrtwindowHandel(driver).alrt_browser_frame_option()

# Browser window nested frame page test
def test_browser_nested_frame_button(driver):
    AlrtwindowHandel(driver).alrt_browser_nested_frame_option()

# Browser window Modal Dialogs page test
def test_browser_modal_dialogs_button(driver):
    AlrtwindowHandel(driver).alrt_browser_modal_dialogs_option()

def test_demo_element_option(driver):
    Demo_Elementoption_handel(driver).demoqa_element_option()