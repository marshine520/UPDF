# coding=utf-8
import requests
import hmac
import hashlib
import time
import allure
import json

class Testtransitionpackagedownload:
    """
    获取移动端转场资源下载地址测试
    1473 transition_Geometry_a
    1474 transition_Flowing_a
    1458 transition_Simple_Fashion_a
    1457 transition_Fruit_a
    1409 transition_to_Infinity_a
    1407 transitions_slideshow_a
    1406 transitions_angled_motion_a
    1410 transition_dissolve_a
    1408 transitions_morph_a
    1319 transition_simple_roll_a
    1316 transition_fisheye_roll_a
    1313 transition_zoom_a
    1312 transition_Orb_a
    1311 transition_motion_a
    1308 transition_basic_a
    15
    """
    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_Geometry_a资源下载地址测试")
    def test_transition_Geometry_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1473,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_Geometry_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_Geometry_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_Flowing_a资源下载地址测试")
    def test_transition_Flowing_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1474,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_Flowing_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_Flowing_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Simple_Fashion_a资源下载地址测试")
    def test_Simple_Fashion_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1458,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端Simple_Fashion_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Simple_Fashion_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_Fruit_a资源下载地址测试")
    def test_transition_Fruit_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1457,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_Fruit_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_Fruit_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_to_Infinity_a资源下载地址测试")
    def test_transition_to_Infinity_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1409,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_to_Infinity_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_to_Infinity_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transitions_slideshow_a资源下载地址测试")
    def test_transitions_slideshow_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1407,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transitions_slideshow_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transitions_slideshow_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transitions_angled_motion_a资源下载地址测试")
    def test_transitions_angled_motion_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1406,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transitions_angled_motion_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transitions_angled_motion_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_dissolve_a资源下载地址测试")
    def test_transition_dissolve_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1410,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_dissolve_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_dissolve_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transitions_morph_a资源下载地址测试")
    def test_transitions_morph_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1408,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transitions_morph_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transitions_morph_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_simple_roll_a资源下载地址测试")
    def test_transition_simple_roll_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1319,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_simple_roll_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_simple_roll_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_fisheye_roll_a资源下载地址测试")
    def test_transition_fisheye_roll_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1316,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_fisheye_roll_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_fisheye_roll_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_zoom_a资源下载地址测试")
    def test_transition_zoom_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1313,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_zoom_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_zoom_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_Orb_a资源下载地址测试")
    def test_transition_Orb_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1312,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_Orb_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_Orb_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_motion_a资源下载地址测试")
    def test_transition_motion_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1311,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_motion_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_motion_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端转场资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端transition_basic_a资源下载地址测试")
    def test_transition_basic_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1308,
                    "ts": int(time.time()),
                    "app_key": PUBLIC_KEY,
                }
                builder = ''
                for i in sorted(sortedMap):
                    builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
                newbuilder = builder[0:-1].encode('utf-8')
                j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
                app_sign = j.hexdigest()
                sortedMap['app_sign'] = app_sign
            with allure.step("发送请求并返回数据"):
                result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
                resulttext = result.text
                print(resulttext)
            with allure.step("对返回数据进行断言"):
                if resulttext.find('"code":0') != -1:
                    print("请求接口成功，测试通过")
                    assert True
                else:
                    print("请求接口失败，测试不通过")
                    assert False
        except:
            with allure.step('Post请求获取移动端transition_basic_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端transition_basic_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False