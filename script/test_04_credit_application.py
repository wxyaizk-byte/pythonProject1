import time

from page.page_credit_application import PageCreditApplication
from page.page_login import PageLogin
from script import log
from tools import Tools


class TestCreditApplication:
    def setup_method(self):
        self.driver = Tools.get_driver()
        self.lg = PageLogin(self.driver)
        self.credit = PageCreditApplication(self.driver)
        self.lg.get()
        self.lg.login("13800001001", "Aa123456")



    def teardown_method(self):
        Tools.quit_driver()



    def test_04_credit_application(self):
        self.credit.change_role()
        self.credit.click_application()

        self.credit.credit_application("10000","测试申请额度","8888")
        time.sleep(5)
        result=self.credit.get_success()
        log.info(f"额度申请{result}")
        assert "10,000.00"==result