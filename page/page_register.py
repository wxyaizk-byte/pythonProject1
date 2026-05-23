import time

from selenium.webdriver.common.by import By

from base.page_base import BasePage
from config import BASE_URL


class PageRegister(BasePage):

    def __init__(self,driver):
        super().__init__(driver)
        self.phone=(By.ID,"phone")
        self.pw=(By.ID,"password")
        self.code=(By.ID,"verifycode")
        self.click1=(By.ID,"get_phone_code")
        self.code2=(By.ID,"phone_code")
        self.rg=(By.CLASS_NAME,"lg-btn")
        self.success=(By.CSS_SELECTOR,"#step3 > div > div > h1 > span")

    def get(self):
        self.driver.get(BASE_URL+"/common/member/reg")



    def register(self,phone,pw,code,code2):
        self.base_input(self.phone,phone)
        self.base_input(self.pw,pw)
        self.base_input(self.code,code)
        self.base_click(self.click1)
        self.base_input(self.code2,code2)
        time.sleep(2)
        self.base_click(self.rg)

    def get_success(self):
        res=self.find_element(self.success).text
        return res