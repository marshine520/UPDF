from selenium.webdriver.support.wait import WebDriverWait
from appium.webdriver.common.touch_action import TouchAction
import cv2
import numpy as np

class BaseAction:
    """
    目前只定义了点击和输入常用操作，等后续用到其他操作再添加
    """

    def __init__(self, driver):
        self.driver = driver

    def click(self, loc):
        self.find_element(loc).click()

    def clicks(self, loc ,index):
        self.find_elements(loc)[index].click()

    def getname(self, loc):
        self.find_element(loc).text

    def input_text(self, loc, text):
        self.find_element(loc).send_keys(text)

    def find_element(self, loc):
        by = loc[0]
        value = loc[1]
        return WebDriverWait(self.driver, 5, 1).until(lambda x: x.find_element(by, value))

    def find_elements(self, loc):
        by = loc[0]
        value = loc[1]
        return WebDriverWait(self.driver, 5, 1).until(lambda x: x.find_elements(by, value))

    def tap_xy(self,x1,y1,t):
        wd = self.driver
        x_1 = x1 / 1080  # 计算坐标在横坐标上的比例，其中华为P30的宽
        y_1 = y1 / 2312  # 计算坐标在纵坐标2312为华为P30的高
        x = wd.get_window_size()['width']  # 获取设备的屏幕宽度
        y = wd.get_window_size()['height']  # 获取设备屏幕的高度
        print(x_1 * x, y_1 * y)  # 打印出点击的坐标点
        wd.tap([(x_1 * x, y_1 * y)], t)  # 模拟单手点击操作

    #传入x,y的比例进行点击（通用）
    def tap1_xy(self,x1,y1,t):
        wd = self.driver
        x = wd.get_window_size()['width']  # 获取设备的屏幕宽度
        y = wd.get_window_size()['height']  # 获取设备屏幕的高度
        print(x * x1, y * y1)  # 打印出点击的坐标点
        wd.tap([(x * x1, y * y1)], t)  # 模拟单手点击操作

    def moveto(self,x,y):
        action = TouchAction(self.driver)

    def swipeto(self,xa,xb,ya,yb,t=500, n=1):
        '''向上滑动屏幕'''
        l = self.driver.get_window_size()
        print(l)
        x1 = l['width'] * xa  # x坐标
        x2 = l['width'] * xb  # x坐标
        y1 = l['height'] * ya  # 起始y坐标
        y2 = l['height'] * yb  # 终点y坐标
        for i in range(n):
            self.driver.swipe(x1, y1, x2, y2, t)

    def is_exist_element(self, loc):
        by = loc[0]
        value = loc[1]
        try:
            WebDriverWait(self.driver, 1).until(lambda x: x.find_elements(by, value))
            return True
        except Exception:
            return False

    def imgMatch(src, dst, thresold=0.9):
        target = cv2.imdecode(np.fromfile(src, dtype=np.uint8), 1)
        tpl = cv2.imdecode(np.fromfile(dst, dtype=np.uint8), 1)
        result = cv2.matchTemplate(target, tpl, cv2.TM_CCOEFF_NORMED)
        similarity = cv2.minMaxLoc(result)[1]
        print(similarity)
        if similarity < thresold:
            return False
        else:
            return True

    def screenshot_asfile(self, filepath):
        self.driver.get_screenshot_as_file(filepath)