import time

from page.page_login import PageLogin
from page.page_open_account import PageOpenAccount
from script import log
from tools import Tools


class TestOpenAccount:
    def setup_method(self):
        self.driver = Tools.get_driver()
        self.oa = PageOpenAccount(self.driver)
        self.lg = PageLogin(self.driver)
        self.lg.get()
        self.lg.login("1515313513133","AAa123456")

    def teardown_method(self):
        Tools.quit_driver()
        time.sleep(2)

    def test_open_account(self):
        self.oa.open_account("张三","123456789")
        result = self.oa.get_success()
        log.info(f"开户结果：{result}")
        assert "OK" in result