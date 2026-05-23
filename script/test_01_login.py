import time

import pytest

from page.page_login import PageLogin
from script import log
from tools import Tools, GetLog


class TestLogin:
    def setup_method(self):
        self.driver=Tools.get_driver()
        self.lg=PageLogin(self.driver)
        self.lg.get()

    def teardown_method(self):
        Tools.quit_driver()
        time.sleep(2)

    @pytest.mark.parametrize("phone,password,expect", Tools.read_json("login_data.json"))
    def test_login(self, phone, password, expect):
        self.lg.login(phone, password)
        if expect == "密码错误" or expect == "不能为空":
            result = self.lg.get_errorresult()
        else:
            result = self.lg.get_successresult()
        log.info(f"登陆结果：{result}")
        assert expect in result



    def test_login_fail(self):
        self.lg.login("13800001001","Aa1234567")
        result=self.lg.get_errorresult()
        log.info(f"登陆结果：{result}")
        assert "密码错误" in result