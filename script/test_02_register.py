from page.page_login import PageLogin
from page.page_register import PageRegister
from script import log
from tools import Tools


class TestRegister:
    def setup_method(self):
        self.driver = Tools.get_driver()
        self.rg1 = PageRegister(self.driver)
        self.rg1.get()

    def teardown_method(self):
        Tools.quit_driver()

    def test_register(self):
        self.rg1.register("138000010034346", "Aa1234567", "8888",666666)
        result = self.rg1.get_success()
        log.info(f"额度申请{result}")
        assert "恭喜您" in result
