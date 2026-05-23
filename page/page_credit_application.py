from selenium.webdriver.common.by import By

from base.page_base import BasePage
from tools import Tools


class PageCreditApplication(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.change_role_locator=(By.XPATH,"//em[text()='借款账户']")
        self.application_locator=(By.LINK_TEXT,"申请额度")
        self.amount=(By.ID,"amount_account")
        self.detail=(By.NAME,"remark")
        self.code=(By.ID,"verifycode")
        self.submit=(By.CSS_SELECTOR,".btn-submit.btn-md")
        self.success=(By.CSS_SELECTOR,"#amount_list > tr:nth-child(3) > td:nth-child(3)")



    def change_role(self):
        self.base_click(self.change_role_locator)



    def click_application(self):
        self.base_click(self.application_locator)


    def credit_application(self,amount,detail,code):
        self.base_input(self.amount,amount)
        self.base_input(self.detail,detail)
        self.base_input(self.code,code)
        self.base_click(self.submit)


    def get_success(self):
        return self.find_element(self.success).text