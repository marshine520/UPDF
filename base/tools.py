import os
import time
from PIL import Image
from PIL import ImageChops

project_path = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
from base.base_checkdevices import Check_Devices
import requests
import cv2
import numpy as np

def screenshot_path(dirname):
    path = project_path + '/data' + '/' + 'screenshot'
    if not os.path.exists(path):
        os.mkdir(path)
    if not os.path.exists(path + '/' + dirname):
        os.mkdir(path + '/' + dirname)
    times = time.strftime("%Y-%m-%d-%H-%M-%S")
    picture_path = path + '/' + dirname + '/' + times + '.png'
    return picture_path


def compare_images(path1, path2):
    image_one = Image.open(path1)
    image_two = Image.open(path2)
    diff = ImageChops.difference(image_one, image_two)
    if diff.getbbox() is None:
        return True
    else:
        return False


def devices_version():
    onlinedevices = Check_Devices()
    devices_path = os.path.abspath(os.path.dirname(os.path.dirname(__file__))) + '/data/devices_name.txt'
    # devices_path = "F:\\appautotest1.61/data/devices_name.txt"
    with open(devices_path, "r") as f:
        for line in f.readlines():
            if line not in onlinedevices:
                return 1
            else:
                return 2


def template_num():
    """
    获取模板的个数
    :return: 返回模板的个数
    """

    devices = devices_version()
    if devices == 1:
        device_ver = 1
    else:
        device_ver = 2
    url = "https://powercam.wondershare.cc/public/filmorago/v4/templates"
    data = {"os": "2", "app_ver": 518, "lang": "zh-CN", "devices_ver": device_ver}
    result = requests.get(url=url,  params=data).json()
    return result['data']['res_count']

def imgMatch(src, dst, thresold=0.95):
        target = cv2.imdecode(np.fromfile(src, dtype=np.uint8), 1)
        tpl = cv2.imdecode(np.fromfile(dst, dtype=np.uint8), 1)
        result = cv2.matchTemplate(target, tpl, cv2.TM_CCOEFF_NORMED)
        similarity = cv2.minMaxLoc(result)[1]
        print(similarity)
        if similarity < thresold: #当大于0.95时表示两张图片相似度一样
            return False
        else:
            return True



