# coding=utf-8
import requests
import hmac
import hashlib
import time
import allure

class TestpopConfig:
    """
    获取运营 Banner配置测试
    """
    @allure.feature('获取运营 Banner 配置测试')
    @allure.severity("critical")
    @allure.story("Get请求获取运营 Banner 配置测试")
    def test_bannerConfig(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/promotion/bannerConfig"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "show_page": 0,
                    "country_code": "USA",
                    "lang": "en",
                    "app_ver": 613,
                    "vip_type": 3,
                    "user_type": 2,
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
                result = requests.get(url, headers=headers, params=sortedMap)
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
            with allure.step('Get请求获取运营 Banner 配置测试'):
                allure.attach(resulttext, "Get请求获取运营 Banner 配置测试数据返回结果", allure.attachment_type.JSON)
            assert False