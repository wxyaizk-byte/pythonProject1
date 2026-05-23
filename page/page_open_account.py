from selenium.webdriver.common.by import By

from base.page_base import BasePage
from config import BASE_URL
from tools import Tools


class PageOpenAccount(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        self.im_open=(By.LINK_TEXT,"立即开通")
        self.name=(By.NAME,"realname")
        self.card=(By.NAME,"card_id")
        self.submmit_btn=By.CSS_SELECTOR,'[value="确认提交"]'
        self.im_btn=By.CSS_SELECTOR,'[value="立即开通"]'
        self.success=By.CSS_SELECTOR,"body"





    def open_account(self,name,card):
        self.base_click(self.im_open)
        self.base_input(self.name,name)
        self.base_input(self.card,card)
        self.base_click(self.submmit_btn)
        self.base_click(self.im_btn)

    def get_success(self):

        res=self.base_switch_handle(self.success)
        return res.text
