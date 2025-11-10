from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver


class WebDriverFactory:
    def get_driver(self, config) -> WebDriver:
        if config['browser'] == 'firefox':
            options = webdriver.FirefoxOptions()
        elif config['browser'] == 'chrome':
            options = webdriver.ChromeOptions()
        else:
            raise Exception(f'Browser "{config["browser"]}" is not supported')
        
        self.set_driver_options(config, options)

        if config.get('remote'):
            driver = webdriver.Remote(
                command_executor=config['selenium_hub_url'],
                options=options)
        else:
            if config['browser'] == 'firefox':
                driver = webdriver.Firefox(options=options)
            elif config['browser'] == 'chrome':
                driver = webdriver.Chrome(options=options)
        return driver

    @staticmethod
    def set_driver_options(config, options):
        options.add_argument('start-maximized')
        options.add_argument('window-size=1920x1080')
        options.add_argument('--incognito')
        options.add_argument('--ignore-certificate-errors')
        if config.get('remote'):
            options.set_capability("se:recordVideo", "true")
            options.set_capability("se:screenResolution", "1920x1080")
        if config.get('headless'):
            options.add_argument('headless')

        return options
