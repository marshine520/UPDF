from subprocess import getoutput
import os



def Check_Devices():
    """
    通过命令adb devices获得连接设备
    :return: onlinedevices
    """
    devices = []
    #os.system("adb kill-server")
    os.system("adb start-server")
    adbdevices = getoutput("adb devices")
    connectdevices = adbdevices.split('\n')[1:-1]
    num = len(connectdevices)
    print("当前连接电脑的设备数量为：", num)
    for device in connectdevices:
        devices.append((device.split('\t')))
    if len(devices) == 0:
        print('当前没有连接的设备，请检查设备是否打开USB调试模式！')
    onlinedevices = []
    offlinedevices = []
    for d in devices:
        if d[1] == 'device':
            onlinedevices.append(d[0])
        elif d[1] != 'device':
            offlinedevices.append(d[0])
    print("当前连接设备可执行测试的有：%s" %onlinedevices)
    if len(offlinedevices) != 0:
        print("请检查这些设备%s状态！" % offlinedevices)

    else:
        device_port = []
        port = 4721
        for device in onlinedevices:
            port += 2
            device_port.append([device, port])
    return device_port, onlinedevices