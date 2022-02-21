from subprocess import Popen


def start_appiumserver(device_list):
    """
    传入devicesname和port参数启动appium服务
    """
    devicename, port = device_list
    cmd_appium = "appium  -p %s -bp %s -U %s  --session-override "
    Popen(cmd_appium % (port, port + 1, devicename), shell=True)
