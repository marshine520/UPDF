# coding=utf-8
import requests
import hmac
import hashlib
import time
import allure
import json
import unittest

class Testeffectpackagedownload(unittest.TestCase):
    """
    获取移动端特效资源下载地址测试
    1819 effect_Fashion_Vol_two
    1818 effect_Film
    1664 effect_7_Particular_Overlay_Pack_a
    1574 effect_Particular_Overlay_Pack_a
    1481 effect_Flashing_a
    1495 effect_ChatBubble_a
    1535 effect_Fashion_a
    1482 effect_ScanLine_a
    1500 Heat_Map_a
    1531 effect_VHS_a
    1530 effect_Retro_Frames_Pack_a
    1494 effect_Stars_a
    1317 effect_ar_a
    1318 effect_basic_a
    1320 effect_classic_a
    1321 effect_shake_a
    1776 effect_Sunset_a
    1772 effect_VCR_a
    1736 effect_split_a
    1414 effect_Stylize_a
    1413 effect_Frame_a
    1331 effect_Sparks_a
    1330 effect_Smoke_wisps_a
    1329 effect_Smoke_Vol1_a
    1326 effect_Shockwave_a
    1325 effect_Fun_a
    1324 effect_Fireworks_a
    1323 effect_Fire_a
    1322 effect_blockBuster_large_scale_a
    29
    """
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Film资源下载地址测试")
    def test_effect_Filmpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1818,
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
            with allure.step('Post请求获取移动端effect_Film资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端effect_Film资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
     
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Fashion_Vol_two资源下载地址测试")      
    def test_Fashion_Vol_twopackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1819,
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
            with allure.step('Post请求获取移动端effect_Fashion_Vol_two资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Fashion_Vol_two资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_7_Particular_Overlay_Pack_a资源下载地址测试")      
    def test_effect_7_Particular_Overlay_Pack_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1664,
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
            with allure.step('Post请求获取移动端effect_7_Particular_Overlay_Pack_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_7_Particular_Overlay_Pack_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Particular_Overlay_Pack_a资源下载地址测试")      
    def test_effect_Particular_Overlay_Pack_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1574,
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
            with allure.step('Post请求获取移动端effect_Particular_Overlay_Pack_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Particular_Overlay_Pack_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Flashing_a资源下载地址测试")      
    def test_effect_Flashing_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1481,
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
            with allure.step('Post请求获取移动端effect_Flashing_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Flashing_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_ChatBubble_a资源下载地址测试")      
    def test_effect_ChatBubble_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1495,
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
            with allure.step('Post请求获取移动端effect_ChatBubble_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_ChatBubble_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Fashion_a资源下载地址测试")      
    def test_effect_Fashion_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1535,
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
            with allure.step('Post请求获取移动端effect_Fashion_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Fashion_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_ScanLine_a资源下载地址测试")      
    def test_effect_ScanLine_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1482,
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
            with allure.step('Post请求获取移动端effect_ScanLine_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_ScanLine_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Heat_Map_a资源下载地址测试")      
    def test_Heat_Map_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1500,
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
            with allure.step('Post请求获取移动端Heat_Map_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端Heat_Map_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_VHS_a资源下载地址测试")      
    def test_effect_VHS_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1531,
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
            with allure.step('Post请求获取移动端effect_VHS_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_VHS_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Retro_Frames_Pack_a资源下载地址测试")      
    def test_effect_Retro_Frames_Pack_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1530,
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
            with allure.step('Post请求获取移动端effect_Retro_Frames_Pack_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Retro_Frames_Pack_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Stars_a资源下载地址测试")      
    def test_effect_Stars_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1494,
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
            with allure.step('Post请求获取移动端effect_Stars_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Stars_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_ar_a资源下载地址测试")      
    def test_effect_ar_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1317,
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
            with allure.step('Post请求获取移动端effect_ar_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_ar_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
    
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_basic_a资源下载地址测试")      
    def test_effect_basic_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1318,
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
            with allure.step('Post请求获取移动端effect_basic_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_basic_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_classic_a资源下载地址测试")      
    def test_effect_classic_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1320,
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
            with allure.step('Post请求获取移动端effect_classic_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_classic_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_shake_a资源下载地址测试")      
    def test_effect_shake_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1321,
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
            with allure.step('Post请求获取移动端effect_shake_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_shake_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Sunset_a资源下载地址测试")      
    def test_effect_Sunset_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1776,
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
            with allure.step('Post请求获取移动端effect_Sunset_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Sunset_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_VCR_a资源下载地址测试")      
    def test_effect_VCR_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1772,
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
            with allure.step('Post请求获取移动端effect_VCR_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_VCR_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_split_a资源下载地址测试")      
    def test_effect_split_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1736,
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
            with allure.step('Post请求获取移动端effect_split_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_split_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Stylize_a资源下载地址测试")      
    def test_effect_Stylize_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1414,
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
            with allure.step('Post请求获取移动端effect_Stylize_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Stylize_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Frame_a资源下载地址测试")      
    def test_effect_Frame_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1413,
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
            with allure.step('Post请求获取移动端effect_Frame_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Frame_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Sparks_a资源下载地址测试")      
    def test_effect_Sparks_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1331,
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
            with allure.step('Post请求获取移动端effect_Sparks_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Sparks_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Smoke_wisps_a资源下载地址测试")      
    def test_effect_Smoke_wisps_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1330,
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
            with allure.step('Post请求获取移动端effect_Smoke_wisps_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Smoke_wisps_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Smoke_Vol1_a资源下载地址测试")      
    def test_effect_Smoke_Vol1_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1329,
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
            with allure.step('Post请求获取移动端effect_Smoke_Vol1_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Smoke_Vol1_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Shockwave_a资源下载地址测试")      
    def test_effect_Shockwave_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1326,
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
            with allure.step('Post请求获取移动端effect_Shockwave_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Shockwave_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False    
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Fun_a资源下载地址测试")      
    def test_effect_Fun_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1325,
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
            with allure.step('Post请求获取移动端effect_Fun_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Fun_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Fireworks_a资源下载地址测试")      
    def test_effect_Fireworks_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1324,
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
            with allure.step('Post请求获取移动端effect_Fireworks_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Fireworks_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_Fire_a资源下载地址测试")      
    def test_effect_Fire_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1323,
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
            with allure.step('Post请求获取移动端effect_Fire_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_Fire_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False
            
            
    @allure.feature('获取移动端特效资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端effect_blockBuster_large_scale_a资源下载地址测试")      
    def test_effect_blockBuster_large_scale_apackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1322,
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
            with allure.step('Post请求获取移动端effect_blockBuster_large_scale_a资源下载地址测试'):
                    allure.attach(resulttext, "Post请求获取移动端effect_blockBuster_large_scale_a资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False