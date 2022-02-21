import os, sys
sys.path.append(os.getcwd())
import yaml
from subprocess import getoutput
from base.base_checkdevices import Check_Devices


def set_device_yaml(onlinedevices,apkfile):
    device_list = {}
    for device in onlinedevices:
        #print(type(device))
        device_list[device] = {
            'platformName':'Android',
            'platformVersion':getoutput("adb -s %s shell getprop ro.build.version.release" % device),
            'deviceName':device,
            'appPackage':'com.wondershare.filmorago',
            'appActivity':'com.filmorago.phone.ui.homepage.HomePageActivity',
            'apkfile':apkfile
        }
    print(device_list)
    with open("./data/" + "device_info" + ".yaml", "w") as f:
        yaml.dump(device_list, f, encoding='utf-8', allow_unicode=True)

def read_yaml():
    with open("./data/" + "device_info" + ".yaml", "r") as f:
        data = yaml.load(f)
        return data

if __name__ == '__main__':
    devices = Check_Devices()
    set_device_yaml(devices)