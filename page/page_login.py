import time

from selenium.webdriver.common.by import By

import tools
from base.page_base import BasePage
from config import BASE_URL
from tools import Tools


class PageLogin(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.username=(By.ID,"keywords")
        self.password=(By.ID,"password")
        self.login_button=(By.ID,"login-btn")
        self.success_result=(By.CLASS_NAME,"a-link1")
        self.error_result=(By.CSS_SELECTOR,"#err > span")


    def get(self):
        self.driver.get(BASE_URL+"/common/member/login")



    def login(self,username,password):
        ele1=self.base_input(self.username, username)
        ele2=self.base_input(self.password, password)
        self.base_click(self.login_button)
        time.sleep(2)

    def get_successresult(self):
        res=self.find_element(self.success_result).text
        return res
    def get_errorresult(self):
        res=self.find_element(self.error_result).text
        return res





if __name__ == '__main__':
    lg=PageLogin(Tools.get_driver())
    lg.get()
    lg.login("13800001001","Aa123456")
