import os
import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import PATH
from tools import GetLog

class BasePage(object):


    def __init__(self,driver,timeout=10):
        self.driver=driver
        self.default_timeout=timeout


    def find_element(self,locator):

        try:
            element = WebDriverWait(self.driver,self.default_timeout).until(EC.visibility_of_element_located(locator))
            return element
        except Exception as e:
            GetLog.get_log().error("元素未找到：%s"%locator)
            raise





    def base_input(self,locator,text):
        element=self.find_element(locator)
        element.clear()
        element.send_keys(text)


    def base_click(self,locator):
        self.find_element(locator).click()


    def get_shot(self,file_name):
        file_path=os.path.join(PATH,'img',file_name)
        self.driver.get_screenshot_as_file(file_path)


    def base_switch_handle(self,locator):
        WebDriverWait(self.driver,self.default_timeout).until(lambda x:len(x.window_handles)>1)
        handles=self.driver.window_handles
        self.driver.switch_to.window(handles[-1])
        element=self.find_element(locator)
        return  element

    def base_switch_frame(self,locator):
        frame_element=self.find_element(locator)
        self.driver.switch_to.frame(frame_element)

    def base_default_frame(self):
        self.driver.switch_to.default_content()


