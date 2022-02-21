from appium import webdriver
from subprocess import getoutput
from base.base_startappium import start_appiumserver
from page.camera_page import  CameraPage
from  base.base_yml import read_yaml
import time
import os



class BaseDriver:

    """
    启动appium服务，并返回driver对象
    """

    def __init__(self, device_list):
        self.device_list = device_list
        start_appiumserver(device_list)

    def init_driver(self):
        """
        传入devicename和port初始化driver
        :param deviceName:
        :param port:
        :return: driver
        """
        deviceName, port = self.device_list
        desired_caps = dict()
        desired_caps['platformName'] = 'Android'
        platformVersion = getoutput("adb -s %s shell getprop ro.build.version.release" % deviceName)
        desired_caps['platformVersion'] = platformVersion
        desired_caps['deviceName'] = deviceName
        # app信息
        desired_caps['appPackage'] = 'com.wondershare.filmorago'
        desired_caps['appActivity'] = 'com.filmorago.phone.ui.homepage.HomePageActivityNewSinceV570'
        # 中文
        # desired_caps['unicodeKeyboard'] = True
        # desired_caps['resetKeyboard'] = True
        # toast
        #desired_caps['automationName'] = 'Uiautomator2'
        # 不关闭应用
        desired_caps['dontStopAppOnReset'] = True
        # 自动获取权限
        #desired_caps['autoGrantPermissions'] = True
        # 不用每次重置
        desired_caps["noReset"] = True
        # 声明对象
        driver = webdriver.Remote('http://127.0.0.1:%s/wd/hub' %str(port),desired_caps)
        return driver

    def init_driver0(self):
        """
        传入devicename和port初始化driver
        :param deviceName:
        :param port:
        :return: driver
        """
        deviceName, port = self.device_list
        x = read_yaml()
        print(x[deviceName]['apkfile'])
        desired_caps = dict()
        desired_caps['platformName'] = 'Android'
        platformVersion = getoutput("adb -s %s shell getprop ro.build.version.release" % deviceName)
        desired_caps['platformVersion'] = platformVersion
        desired_caps['deviceName'] = deviceName
        # app信息
        desired_caps['appPackage'] = 'com.wondershare.filmorago'
        desired_caps['appActivity'] = 'com.filmorago.phone.ui.homepage.HomePageActivityNewSinceV570'
        apkfile = x[deviceName]['apkfile']
        desired_caps['app'] = apkfile
        # 中文
        #desired_caps['unicodeKeyboard'] = True
        #desired_caps['resetKeyboard'] = True
        # toast
        #desired_caps['automationName'] = 'Uiautomator1'
        # 不关闭应用
        #desired_caps['dontStopAppOnReset'] = True
        # 自动获取权限
        desired_caps['autoGrantPermissions'] = True
        # 声明对象
        driver = webdriver.Remote('http://127.0.0.1:%s/wd/hub' %str(port),desired_caps)
        return driver


def GrantPermissions(device_port):
    devicename, port = device_port
    os.system('adb -s %s shell am force-stop com.wondershare.filmorago' % devicename)
    basedriver = BaseDriver(device_port)
    driver = basedriver.init_driver0()
    # apkinstall = driver.is_app_installed('com.wondershare.filmorago')
    # print("---------------------------"+str(apkinstall))
    camera_page = CameraPage(driver)
    time.sleep(2)
    os.system('adb -s %s shell am force-stop com.wondershare.filmorago' % devicename)
    driver.start_activity('com.wondershare.filmorago','com.filmorago.phone.ui.homepage.HomePageActivityNewSinceV570')
    if camera_page.judgedialog_exist():
        camera_page.click_closedialog()
    elif camera_page.judgeim_exist():
        camera_page.click_closeim()
    else:
        pass