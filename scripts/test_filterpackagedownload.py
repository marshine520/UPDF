# coding=utf-8
import requests
import hmac
import hashlib
import time
import allure
import json
import unittest

class Testfilterpackagedownload(unittest.TestCase):
    """
    获取移动端滤镜资源下载地址测试
    1475 Filter_Anime
    1476 Filter_Cinema
    1477 Filter_Game
    1478 Filter_Night_Life
    61 filters_cyberpunk_a
    1327 filter_cinematic1_a
    1332 filter_Vintage1_a
    62 Filter_Landscape
    1412 filter_Film_LUT_a
    63 filters_bw_a
    1340 filter_Contemporary2_a
    1339 filter_INSLIKE3_a
    1338 filter_Vintage2_a
    1337 filter_Monotone2_a
    1336 filter_Contemporary1_a
    1335 filter_Monotone1_a
    1334 filter_INSLIKE1_a
    1333 filter_cinematic2_a
    1328 filter_INSLIKE2_a
    1315 filters_Faux_Film
    1411 filter_3D_LUT_a
    21

    """
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Anime资源下载地址测试")
    def test_Animepackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1476,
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
            with allure.step('Post请求获取移动端Anime资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Anime资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cinema资源下载地址测试")
    def test_Cinemapackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1476,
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
            with allure.step('Post请求获取移动端Cinema资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cinema资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Game资源下载地址测试")
    def test_Gamepackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1477,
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
            with allure.step('Post请求获取移动端Game资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Game资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Night_Life资源下载地址测试")
    def test_Night_Lifepackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 61,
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
            with allure.step('Post请求获取移动端Night_Life资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Night_Life资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端cyberpunk资源下载地址测试")
    def test_cyberpunkpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 61,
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
            with allure.step('Post请求获取移动端cyberpunk资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端cyberpunk资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端cinematic1资源下载地址测试")
    def test_cinematic1packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1327,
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
            with allure.step('Post请求获取移动端cinematic1资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端cinematic1资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Vintage1资源下载地址测试")
    def test_Vintage1packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1332,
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
            with allure.step('Post请求获取移动端Vintage1资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Vintage1资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Landscape资源下载地址测试")
    def test_Landscapepackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 62,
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
            with allure.step('Post请求获取移动端Landscape资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Landscape资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Film_LUT资源下载地址测试")
    def test_Film_LUTpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1412,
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
            with allure.step('Post请求获取移动端Film_LUT资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Film_LUT资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端filters_bw_a资源下载地址测试")
    def test_filters_bw_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 63,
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
            with allure.step('Post请求获取移动端filters_bw_a资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端filters_bw_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Contemporary2资源下载地址测试")
    def test_Contemporary2packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1340,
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
            with allure.step('Post请求获取移动端Contemporary2资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Contemporary2资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端INSLIKE3资源下载地址测试")
    def test_INSLIKE3packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1339,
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
            with allure.step('Post请求获取移动端INSLIKE3资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端INSLIKE3资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Vintage2资源下载地址测试")
    def test_Vintage2packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1338,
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
            with allure.step('Post请求获取移动端Vintage2资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Vintage2资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Monotone2资源下载地址测试")
    def test_Monotone2packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1337,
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
            with allure.step('Post请求获取移动端Monotone2资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Monotone2资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Contemporary1资源下载地址测试")
    def test_Contemporary1packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1336,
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
            with allure.step('Post请求获取移动端Contemporary1资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Contemporary1资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Monotone1资源下载地址测试")
    def test_Monotone1packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1335,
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
            with allure.step('Post请求获取移动端Monotone1资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Monotone1资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端INSLIKE1资源下载地址测试")
    def test_INSLIKE1packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1334,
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
            with allure.step('Post请求获取移动端INSLIKE1资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端INSLIKE1资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端cinematic2资源下载地址测试")
    def test_cinematic2packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1333,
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
            with allure.step('Post请求获取移动端cinematic2资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端cinematic2资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端INSLIKE2资源下载地址测试")
    def test_INSLIKE2packagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1328,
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
            with allure.step('Post请求获取移动端INSLIKE2资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端INSLIKE2资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Faux_Film资源下载地址测试")
    def test_Faux_Filmpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1315,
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
            with allure.step('Post请求获取移动端Faux_Film资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Faux_Film资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False 
            
            
    @allure.feature('获取移动端滤镜资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端3D_LUT资源下载地址测试")
    def test_3D_LUTpackagedownload(self):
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
            with allure.step('Post请求获取移动端3D_LUT资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端3D_LUT资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False 