from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from locators.base_locators import BaseLocators 


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)  
    
    def open_url(self, url):
        self.driver.get(url)
    
    def get_current_url(self):
        return self.driver.current_url
    
    def get_page_title(self):
        return self.driver.title
    
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)
    
    def wait_for_page_loaded(self, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    def wait_for_url(self, url, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        wait.until(EC.url_to_be(url))
    
    def wait_for_url_contains(self, url_part, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        wait.until(EC.url_contains(url_part))
    
    def find_element(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def find_element_in_element(self, parent_element, child_locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(
            lambda driver: parent_element.find_element(*child_locator)
        )
    
    def find_elements_in_element(self, parent_element, child_locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(
            lambda driver: parent_element.find_elements(*child_locator)
        )
    
    def click(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        element = wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def send_keys(self, locator, text, timeout=None):
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator, timeout=None):
        element = self.find_element(locator, timeout)
        return element.text
    
    def is_visible(self, locator, timeout=None):
        try:
            wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
            return wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False
    
    def is_present(self, locator, timeout=None):
        try:
            self.find_element(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    def wait_for_element_clickable(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_element_visible(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_invisible(self, locator, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))
    
    def is_current_url(self, expected_url):
        return self.get_current_url() == expected_url
    
    def is_current_url_contains(self, url_part):
        return url_part in self.get_current_url()

    def close_modal_if_present(self):        
        
        modal_locators = [
            BaseLocators.MODAL_OVERLAY,
            BaseLocators.MODAL_OVERLAY_ALT1, 
            BaseLocators.MODAL_OVERLAY_ALT2
        ]
        
        close_locators = [
            BaseLocators.MODAL_CLOSE_BUTTON,
            BaseLocators.MODAL_CLOSE_BUTTON_ALT1,
            BaseLocators.MODAL_CLOSE_BUTTON_ALT2
        ]
        
        for modal_locator in modal_locators:
            try:
                if self.is_visible(modal_locator):
                    for close_locator in close_locators:
                        try:
                            self.click(close_locator)
                            self.wait_for_element_invisible(modal_locator, timeout=3)
                            return True
                        except:
                            continue
            except:
                continue
        return False

    def click_with_modal_handling(self, locator, timeout=None):
        try:
            self.click(locator, timeout)
        except ElementClickInterceptedException:
            self.close_modal_if_present()
            try:
                self.click(locator, timeout)
            except ElementClickInterceptedException:
                element = self.find_element(locator, timeout)
                self.execute_script("arguments[0].click();", element)
    def wait_for_condition(self, condition_function, timeout=None):
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(lambda driver: condition_function())