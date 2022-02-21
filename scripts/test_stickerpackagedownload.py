# coding=utf-8
import requests
import hmac
import hashlib
import time
import allure
import json

class Teststickerpackagedownload:
    """
    获取移动端贴纸资源下载地址测试
    1860 Sticker_Cyber_Monday_Pack_Element
    1859 Thanksgiving_2021_Pack
    1855 Sticker_Black_Friday_Sales
    1853 Sticker_Thanksgiving_Paper_Cut_Pack_Element
    1846 Sticker_Happy_Thanksgiving_Moment_Pack
    1799 sticker_Magic_Spells_Pack
    1798 sticker_Cinematic_Horror_Pack
    1794 sticker_Horror_Story_Pack
    1793 sticker_Happy_Halloween_Pack
    1792 sticker_Halloween_Party
    1790 sticker_Polaroid_Style_Photos_Vol_two
    1789 sticker_Mobile_Gestures
    1788 sticker_Cartoon_Style_Eyes_Vol_two
    1787 sticker_Bloody_Events
    1748 sticker_Twinkle_Stars_Vol_two
    1747 sticker_Love_And_Hearts_Vol_two
    1746 sticker_Bokeh_Effect_Elements_Vol_two
    1745 sticker_APP_Icons
    1665 sticker_Cartoon_Reaction_Pack
    1608 sticker_Mid_Autumn_Love_Pack
    1606 sticker_Mid_Autumn_Food_Of_Chinese
    1605 sticker_Funny_Mid_Autumn_Pack
    1602 sticker_Trendy_Mid_Autumn_Pack
    1590 sticker_Mooncake_Fun_Pack
    1586 sticker_Zodiac_Signs_Pack
    1585 sticker_InTagram_Sticker_Vol_two
    1584 sticker_InTagram_Sticker
    1583 sticker_Dance_pack_Vol_one
    1558 sticker_Wedding_Party_Pack
    1557 sticker_Tiktok_Sticker_Pack
    1556 sticker_Phone_Icons_Pack
    1555 sticker_Music_Player_Icons_Pack
    1554 sticker_Loading_Animation_Pack
    1553 sticker_Like_and_Subscribe_Pack_a
    1547 sticker_Wondershare_Back_To_School_Vol
    1546 sticker_Dash_To_School_Pack
    1545 sticker_Back_To_School_Vol_T
    1544 sticker_Back_To_School_Vol_S
    1543 sticker_Back_to_School_Vol_FIVE
    1542 sticker_Back_To_School_Vol_F
    1541 sticker_Back_to_School_Spanish
    1540 sticker_Back_To_School_Promo
    1539 sticker_Back_To_School_Day
    1537 sticker_Tomato_Festival_Pack
    1533 sticker_Ref_Back_To_School_Pack_a
    1532 sticker_Back_to_School_Sticers_Pack_a
    143 stickers_zombie_a
    1538 sticker_Apple_style_a
    1528 sticker_Laser_Eye_Pack_a
    1496 sticker_Superheroes_Cinematic_Pack_a
    1486 sticker_Social_Media_Elements_a
    1421 stickers_birthday_hand_drawn_pack_a
    1344 stickers_fun_stickers_a
    223 stickers_cosmic_a
    1371 Stickers_neon_stickers
    370 stickers_shake_it_up_pack_vol2_a
    197 stickers_elemental_fire_a
    1487 sticker_Kpop_Dance_a
    563 stickers_speech_bubbles_a
    562 stickers_scribbles_hand_drawn_a
    1514 sticker_Instagram_Sticker_Pack
    1347 stickers_quirky_sticker_a
    1346 stickers_mood_stickers_a
    196 stickers_elemental_explosion_a
    97 stickers_hand_sticker_a
    1549 sticker_bling_blingpack
    1435 stickers_text_sticker_pack_a
    1430 stickers_lovely_social_media_pack_a
    1424 stickers_dance_pack_vol2_a
    369 stickers_rustic_a
    213 stickers_blood_splatter_a
    25 stickers_crayons_a
    1483 sticker_Magical_Hearts_a
    1366 Stickers_comic_book_stickers
    561 stickers_reactions_stickers_a
    7 stickers_graffiti_a
    1493 sticker_LGBTQ_Pack_a
    1488 sticker_Tutorial_Element_White_a
    1484 sticker_Back_to_School_a
    1345 stickers_kawaii_90s_a
    558 stickers_confetti_a
    363 stickers_3d_daily_icons_a
    24 stickers_blackboard_a
    1485 sticker_Handdrawn_a
    220 stickers_channel_subscribe_a
    183 stickers_fire_a
    1480 sticker_Olympic_Vol2__a
    1349 stickers_various_stickers_a
    1306 stickers_doodle_art_a
    549 stickers_effect_a
    216 stickers_busy_busy_a
    96 stickers_pool_party_a
    1491 sticker_India_Independence_Day_a
    1479 sticker_Olympic_Vol_a
    1374 Stickers_Brush_Art_Design
    555 stickers_shake_it_up_a
    187 stickers_galaxy_a
    40 stickers_doodle_a
    1822 sticker_Music_Stickers_Pack
    1821 sticker_Halloween_Text_Pack
    1820 sticker_Halloween_Flat_Sticker
    1817 sticker_Halloween_Spooky_Moments
    1816 sticker_Halloween_Night_Sticker
    1815 sticker_Halloween_Cute_Sticker
    1438 stickers_weather_forecast_pack_a
    102 stickers_motion_vfx_02_a
    5 stickers_business_doodle_a
    1489 sticker_Circle_a
    191 stickers_animated_emoji_a
    87 stickers_nebula_space_a
    86 stickers_medical_doodles_a
    1342 stickers_cartoon_effects_a
    553 stickers_love_stickers_a
    193 stickers_painter_a
    101 stickers_motion_vfx_a
    1393 Stickers_Chat_Intro
    99 stickers_candy_dream_a
    1428 stickers_kawaii_stickers_pack_a
    1375 Stickers_Cartoon_Valentine_Sticker
    566 stickers_vacation_vibes_a
    368 stickers_message_bubbles_a
    1436 stickers_the_big_circus_pack_a
    1387 Stickers_Black_Friday_Neon
    1389 Stickers_Light_Letters
    344 stickers_mechanical_gear_a
    94 stickers_3d_abstract_sphere_a
    84 stickers_3d_social_media_icons_a
    1369 Stickers_sns_vlog
    557 stickers_carnival_vol2_a
    1368 Stickers_end_screen
    559 stickers_emoji_stickers_a
    95 stickers_retro_cinema_a
    1429 stickers_like_and_subscribe_pack_a
    364 stickers_digital_countdown_a
    1423 stickers_cute_stickers_pack_a
    1828 sticker_Horror_Halloween_Sticker
    1827 sticker_Halloween_Spooky_Sticker
    1826 sticker_Halloween_Animated_Pack
    1824 sticker_Halloween_Hand_Drawing_Sticker_Vol_two
    1823 sticker_Halloween_Hand_Drawing_Sticker_Vol_one
    91 stickers_wedding_gold_a
    27 stickers_modern_corporate_a
    1415 sticker_BFF_Pack_a
    1361 Stickers_Fun_Game
    1386 Stickers_Manga_Vol2
    12 stickers_school_a
    1395 Stickers_Easter
    1394 Stickers_Circus
    1392 Stickers_Abstract_Cubes
    1391 Stickers_Wedding_Floral
    1390 Stickers_Pseudonym
    1388 Stickers_Japanese_Shrine_Visit
    1385 Stickers_Motorcycle
    1384 Stickers_Gift_Ideas
    1383 Stickers_Fancy_Game
    1377 Stickers_Dj_Music_Party
    1381 Stickers_Japanese_Traditional
    1378 Stickers_Online_Education
    1379 Stickers_Pixel_World
    1380 Stickers_Spring_Vol2
    1376 Stickers_Cute_Space
    1373 Stickers_battle_royale
    1372 Stickers_wedding_flower
    1370 Stickers_arcade_games
    1359 Stickers_Sailor
    1358 Stickers_Camping
    556 stickers_brazil_carnival_a
    1437 stickers_travel_elements_pack_a
    1434 stickers_tv_channel_pack_a
    1433 stickers_soccer_pack_a
    1432 stickers_retro_pixel_game_a
    1431 stickers_oval_veggie_pack_a
    1427 stickers_healthy_kitchen_pack_a
    1426 stickers_football_pack_a
    1425 stickers_fast_food_pack_vol2_a
    1422 stickers_cute_frog_pack_a
    1420 stickers_bangkok_pack_a
    1419 stickers_april_fools_day_pack_a
    1348 stickers_social_media_icons_a
    1343 stickers_colorful_cat_a
    1341 stickers_black_friday_a
    564 stickers_summer_sunshine_a
    560 stickers_paper_art_a
    554 stickers_makeup_a
    366 stickers_hit_the_road_a
    371 stickers_valentine_a
    565 stickers_travel_india_a
    365 stickers_flat_design_a
    46 Sticker_Romantic
    349 stickers_simple_media_a
    1456 sticker_4Th_Of_July_a
    1382 Stickers_8_Bit_Pixel_Cat_Sticker
    567 stickers_saint_patricks_day_a
    53 stickers_birthday_celebration_a
    257 stickers_music_artist_a
    89 stickers_zoo_animals_a
    350 stickers_social_foodie_a
    345 stickers_pop_art_poster_a
    351 stickers_spaghetti_western_a
    13 stickers_video_game_a
    20 stickers_vlogger_a
    93 stickers_outer_space_a
    346 stickers_racing_a
    276 stickers_music_festival_a
    352 stickers_travel_journal_a
    348 stickers_simple_broadcast_a
    347 stickers_retro_vintage_a
    315 stickers_advent_christmas_a
    316 stickers_christmas_snowball_a
    317 stickers_christmas_sticker_a
    318 stickers_gifting_a
    319 stickers_happy_new_year_a
    320 stickers_new_year_countdown_a
    277 stickers_winners_a
    275 stickers_mexico_travel_a
    274 stickers_meow_a
    271 stickers_lush_a
    270 stickers_lily_of_the_valley_a
    267 stickers_flora_collage_a
    266 stickers_fashion_portfolio_a
    264 stickers_diy_a
    262 stickers_ciao_rome_travel_a
    261 stickers_backcountry_a
    254 stickers_modern_material_a
    253 stickers_modern_camper_a
    252 stickers_mindbender_a
    250 stickers_marketing_a
    249 stickers_kaleidoscope_a
    248 stickers_jogger_a
    247 stickers_iridescent_a
    246 stickers_holographic_a
    245 stickers_hive_mind_a
    241 stickers_green_a
    240 stickers_glamour_couture_a
    239 stickers_garden_a
    238 stickers_gaming_a
    237 stickers_fuchsia_light_a
    236 stickers_fruits_a
    231 stickers_esports_a
    229 stickers_diversity_a
    228 stickers_dinosaur_kids_a
    225 stickers_curls_a
    222 stickers_conversation_a
    221 stickers_colored_shapes_a
    218 stickers_casino_a
    1365 Stickers_Jp_New_Year_Sticker
    217 stickers_cafe_life_a
    1364 Stickers_Jp_New_Year
    1363 Stickers_brush_typography
    215 stickers_brazil_travel_a
    1362 Stickers_Japanese_Speedline
    212 stickers_birthday_a
    211 stickers_beer_festival_a
    1360 Stickers_Dogs
    209 stickers_animal_party_a
    1357 Stickers_Building_Blocks
    51 stickers_hygienic_a
    1356 Stickers_Picnic
    50 stickers_healthcare_a
    194 stickers_craft_a
    1353 Sticker_Autumn_Wagara
    192 stickers_sewing_a
    1355 Stickers_Thanksgiving
    1354 Stickers_Happy_Thanksgiving
    140 stickers_mexico_a
    188 stickers_paint_the_stars_a
    186 stickers_unicon_magic_a
    185 stickers_music_a
    184 stickers_travel_delight_a
    168 stickers_creepy_hallow_a
    169 stickers_halloween_night_a
    170 stickers_horror_a
    92 stickers_fast_food_a
    98 stickers_summer_day_a
    103 stickers_cyber_security_a
    100 stickers_tech_review_a
    90 stickers_3d_scifi_game_a
    85 stickers_jp_summer_a
    58 stickers_father_day_a
    57 stickers_xtreme_sports_a
    56 stickers_tarot_a
    55 stickers_shop_sales_a
    54 stickers_rocks_and_crystals_a
    52 stickers_pathogen_a
    49 stickers_health_science_a
    48 stickers_contagion_a
    45 stickers_manga_a
    44 stickers_japanese_travel_a
    285 stickers_thanksgiving_sticker_a
    284 stickers_thanksgiving_food_a
    283 stickers_thanksgiving_celebration_a
    282 stickers_give_thanks_a
    88 stickers_sp_social_media_a
    41 stickers_floral_a
    47 Sticker_Spring
    31 stickers_retro_pop_new_a
    32 stickers_day_of_the_dead_a
    28 stickers_profile_movie_a
    34 stickers_merry_christmas_a
    35 stickers_merry_vlogmas_a
    37 stickers_new_year_a
    33 stickers_home_chef_a
    36 stickers_motivation_and_inspiration_a
    21 stickers_steampunk_a
    30 stickers_doodle_weather_a
    29 stickers_colorful_floral_a
    26 stickers_aloha_a
    23 stickers_agent_filmora_a
    22 stickers_simple_shapes_a
    19 stickers_monsters_a
    4 stickers_baby_kids_a
    6 stickers_famous_landmark_a
    8 stickers_hipster_pet_a
    9 Sticker_Liquid_Bodies
    10 stickers_paris_sketchbook_a
    11 stickers_tour_paris_a
    1572 sticker_Themerelated_a01
    1534 sticker_FIBA_Asia_Cup_Pack
    1490 sticker_Bon_Festival_a
    1440 Sticker_Fathers_Day_Sticker_a
    552 stickers_play_a
    551 stickers_love_a
    550 stickers_font_a
    373 stickers_wedding_pop_up_a
    372 stickers_wedding_ivy_pack_a
    325
    """
    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Baby Kids贴纸资源下载地址测试")
    def test_BabyKidsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 4,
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
            with allure.step('Post请求获取移动端Baby Kids贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Baby Kids贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Business Doodle贴纸资源下载地址测试")
    def test_BusinessDoodlestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 5,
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
            with allure.step('Post请求获取移动端Business Doodle贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Business Doodle贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Famous Landmark贴纸资源下载地址测试")
    def test_FamousLandmarkstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 6,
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
            with allure.step('Post请求获取移动端Famous Landmark贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Famous Landmark贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Graffiti贴纸资源下载地址测试")
    def test_Graffitistickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 7,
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
            with allure.step('Post请求获取移动端Graffiti贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Graffiti贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Hipster Pet贴纸资源下载地址测试")
    def test_HipsterPetstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 8,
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
            with allure.step('Post请求获取移动端Hipster Pet贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Hipster Pet贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Liquid Bodies贴纸资源下载地址测试")
    def test_LiquidBodiesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 9,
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
            with allure.step('Post请求获取移动端Liquid Bodies贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Liquid Bodies贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Paris Sketchbook贴纸资源下载地址测试")
    def test_ParisSketchbookstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 10,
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
            with allure.step('Post请求获取移动端Paris Sketchbook贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Paris Sketchbook贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Petit Tour Der Paris贴纸资源下载地址测试")
    def test_PetitTourDerParisstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 11,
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
            with allure.step('Post请求获取移动端Petit Tour Der Paris贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Petit Tour Der Paris贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端School贴纸资源下载地址测试")
    def test_Schoolstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 12,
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
            with allure.step('Post请求获取移动端School贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端School贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Video Game贴纸资源下载地址测试")
    def test_VideoGamestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 13,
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
            with allure.step('Post请求获取移动端Video Game贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Video Game贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cute Monsters贴纸资源下载地址测试")
    def test_CuteMonstersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 19,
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
            with allure.step('Post请求获取移动端Cute Monsters贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cute Monsters贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Vlogger贴纸资源下载地址测试")
    def test_Vloggerstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 20,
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
            with allure.step('Post请求获取移动端Vlogger贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Vlogger贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Steampunk贴纸资源下载地址测试")
    def test_Steampunkstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 21,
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
            with allure.step('Post请求获取移动端Steampunk贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Steampunk贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Simple Shapes贴纸资源下载地址测试")
    def test_SimpleShapesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 22,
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
            with allure.step('Post请求获取移动端Simple Shapes贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Simple Shapes贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Agent Filmora贴纸资源下载地址测试")
    def test_AgentFilmorastickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 23,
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
            with allure.step('Post请求获取移动端Agent Filmora贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Agent Filmora贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Blackboard贴纸资源下载地址测试")
    def test_Blackboardstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 24,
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
            with allure.step('Post请求获取移动端Blackboard贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Blackboard贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Crayons贴纸资源下载地址测试")
    def test_Crayonsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 25,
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
            with allure.step('Post请求获取移动端Crayons贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Crayons贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Aloha贴纸资源下载地址测试")
    def test_Alohastickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 26,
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
            with allure.step('Post请求获取移动端Aloha贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Aloha贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Modern Corporate贴纸资源下载地址测试")
    def test_ModernCorporatestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 27,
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
            with allure.step('Post请求获取移动端Modern Corporate贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Modern Corporate贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Profile Movie贴纸资源下载地址测试")
    def test_ProfileMoviestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 28,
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
            with allure.step('Post请求获取移动端Profile Movie贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Profile Movie贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Colorful Floral贴纸资源下载地址测试")
    def test_ColorfulFloralstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 29,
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
            with allure.step('Post请求获取移动端Colorful Floral贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Colorful Floral贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Doodle Weather Icons贴纸资源下载地址测试")
    def test_DoodleWeatherIconsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 30,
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
            with allure.step('Post请求获取移动端Doodle Weather Icons贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Doodle Weather Icons贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Retro Pop贴纸资源下载地址测试")
    def test_RetroPopstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 31,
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
            with allure.step('Post请求获取移动端Retro Pop贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Retro Pop贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Day Of The Dead贴纸资源下载地址测试")
    def test_DayOfTheDeadstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 32,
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
            with allure.step('Post请求获取移动端Day Of The Dead贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Day Of The Dead贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Home Chef贴纸资源下载地址测试")
    def test_HomeChefstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 33,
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
            with allure.step('Post请求获取移动端Home Chef贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Home Chef贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Merry Christmas贴纸资源下载地址测试")
    def test_MerryChristmasstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 34,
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
            with allure.step('Post请求获取移动端Merry Christmas贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Merry Christmas贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Merry Vlogmas贴纸资源下载地址测试")
    def test_MerryVlogmasstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 35,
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
            with allure.step('Post请求获取移动端Merry Vlogmas贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Merry Vlogmas贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Motivation And Inspiration贴纸资源下载地址测试")
    def test_MotivationAndInspirationstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 36,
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
            with allure.step('Post请求获取移动端Motivation And Inspiration贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Motivation And Inspiration贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端New Year贴纸资源下载地址测试")
    def test_NewYearstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 37,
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
            with allure.step('Post请求获取移动端New Year贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端New Year贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Doodle贴纸资源下载地址测试")
    def test_Doodlestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 40,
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
            with allure.step('Post请求获取移动端Doodle贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Doodle贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Floral贴纸资源下载地址测试")
    def test_Floralstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 41,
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
            with allure.step('Post请求获取移动端Floral贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Floral贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Japanese Graduation Vol1贴纸资源下载地址测试")
    def test_JapaneseGraduationVol1stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 42,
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
            with allure.step('Post请求获取移动端Japanese Graduation Vol1贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Japanese Graduation Vol1贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Japanese Graduation Vol2贴纸资源下载地址测试")
    def test_JapaneseGraduationVol2stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 43,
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
            with allure.step('Post请求获取移动端Japanese Graduation Vol2贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Japanese Graduation Vol2贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Japanese Travel贴纸资源下载地址测试")
    def test_JapaneseTravelstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 44,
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
            with allure.step('Post请求获取移动端Japanese Travel贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Japanese Travel贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Manga贴纸资源下载地址测试")
    def test_Mangastickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 45,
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
            with allure.step('Post请求获取移动端Manga贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Manga贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Romantic贴纸资源下载地址测试")
    def test_Romanticstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 46,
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
            with allure.step('Post请求获取移动端Romantic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Romantic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Spring贴纸资源下载地址测试")
    def test_Springstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 47,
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
            with allure.step('Post请求获取移动端Spring贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Spring贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Contagion贴纸资源下载地址测试")
    def test_Contagionstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 48,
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
            with allure.step('Post请求获取移动端Contagion贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Contagion贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Health Science贴纸资源下载地址测试")
    def test_HealthSciencestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 49,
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
            with allure.step('Post请求获取移动端Health Science贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Health Science贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Healthcare贴纸资源下载地址测试")
    def test_Healthcarestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 50,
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
            with allure.step('Post请求获取移动端Healthcare贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Healthcare贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Hygienic贴纸资源下载地址测试")
    def test_Hygienicstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 51,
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
            with allure.step('Post请求获取移动端Hygienic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Hygienic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Pathogen贴纸资源下载地址测试")
    def test_Pathogenstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 52,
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
            with allure.step('Post请求获取移动端Pathogen贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Pathogen贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Birthday Celebration贴纸资源下载地址测试")
    def test_BirthdayCelebrationstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 53,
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
            with allure.step('Post请求获取移动端Birthday Celebration贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Birthday Celebration贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Rocks And Crystals贴纸资源下载地址测试")
    def test_RocksAndCrystalsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 54,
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
            with allure.step('Post请求获取移动端Rocks And Crystals贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Rocks And Crystals贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Shop Sales贴纸资源下载地址测试")
    def test_ShopSalesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 55,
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
            with allure.step('Post请求获取移动端Shop Sales贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Shop Sales贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Tarot贴纸资源下载地址测试")
    def test_Tarotstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 56,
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
            with allure.step('Post请求获取移动端Tarot贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Tarot贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Xtreme Sports贴纸资源下载地址测试")
    def test_XtremeSportsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 57,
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
            with allure.step('Post请求获取移动端Xtreme Sports贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Xtreme Sports贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Father Day贴纸资源下载地址测试")
    def test_FatherDaystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 58,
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
            with allure.step('Post请求获取移动端Father Day贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Father Day贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端3d Social Media Icons贴纸资源下载地址测试")
    def test_3dSocialMediaIconsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 84,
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
            with allure.step('Post请求获取移动端3d Social Media Icons贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端3d Social Media Icons贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Jp Summer贴纸资源下载地址测试")
    def test_JpSummerstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 85,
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
            with allure.step('Post请求获取移动端Jp Summer贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Jp Summer贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Medical Doodle贴纸资源下载地址测试")
    def test_MedicalDoodlestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 86,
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
            with allure.step('Post请求获取移动端Medical Doodle贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Medical Doodle贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Nebula Space贴纸资源下载地址测试")
    def test_NebulaSpacestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 87,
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
            with allure.step('Post请求获取移动端Nebula Space贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Nebula Space贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Sp Social Media贴纸资源下载地址测试")
    def test_SpSocialMediastickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 88,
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
            with allure.step('Post请求获取移动端Sp Social Media贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Sp Social Media贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Zoo Animals贴纸资源下载地址测试")
    def test_ZooAnimalsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 89,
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
            with allure.step('Post请求获取移动端Zoo Animals贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Zoo Animals贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端3d Scifi Game贴纸资源下载地址测试")
    def test_3dScifiGamestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 90,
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
            with allure.step('Post请求获取移动端3d Scifi Game贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端3d Scifi Game贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Wedding Gold贴纸资源下载地址测试")
    def test_WeddingGoldstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 91,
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
            with allure.step('Post请求获取移动端Wedding Gold贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Wedding Gold贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fast Food贴纸资源下载地址测试")
    def test_FastFoodstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 92,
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
            with allure.step('Post请求获取移动端Fast Food贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fast Food贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Outer Space贴纸资源下载地址测试")
    def test_OuterSpacestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 93,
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
            with allure.step('Post请求获取移动端Outer Space贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Outer Space贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端3d Abstract Sphere Pack 1贴纸资源下载地址测试")
    def test_3dAbstractSpherePack1stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 94,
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
            with allure.step('Post请求获取移动端3d Abstract Sphere Pack 1贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端3d Abstract Sphere Pack 1贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Retro Cinema贴纸资源下载地址测试")
    def test_RetroCinemaPack1stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 95,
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
            with allure.step('Post请求获取移动端Retro Cinema贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Retro Cinema贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Pool Party贴纸资源下载地址测试")
    def test_PoolPartyPack1stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 96,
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
            with allure.step('Post请求获取移动端Pool Party贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Pool Party贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Hand Sticker贴纸资源下载地址测试")
    def test_HandStickerPack1stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 97,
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
            with allure.step('Post请求获取移动端Hand Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Hand Sticker贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Summer Day贴纸资源下载地址测试")
    def test_SummerDaystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 98,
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
            with allure.step('Post请求获取移动端Summer Day贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Summer Day贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Candy Dream贴纸资源下载地址测试")
    def test_CandyDreamstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 99,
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
            with allure.step('Post请求获取移动端Candy Dream贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Candy Dream贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Tech Review贴纸资源下载地址测试")
    def test_TechReviewstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 100,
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
            with allure.step('Post请求获取移动端Tech Review贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Tech Review贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Motion Vfx贴纸资源下载地址测试")
    def test_MotionVfxstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 101,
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
            with allure.step('Post请求获取移动端Motion Vfx贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Motion Vfx贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Motion Vfx 02贴纸资源下载地址测试")
    def test_MotionVfx02stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 102,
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
            with allure.step('Post请求获取移动端Motion Vfx 02贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Motion Vfx 02贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cyber Security贴纸资源下载地址测试")
    def test_CyberSecuritystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 103,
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
            with allure.step('Post请求获取移动端Cyber Security贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cyber Security贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Mexico贴纸资源下载地址测试")
    def test_Mexicostickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 140,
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
            with allure.step('Post请求获取移动端Mexico贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Mexico贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Zombie贴纸资源下载地址测试")
    def test_Zombiestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 143,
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
            with allure.step('Post请求获取移动端Zombie贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Zombie贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Creepy Hallow贴纸资源下载地址测试")
    def test_CreepyHallowstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 168,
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
            with allure.step('Post请求获取移动端Creepy Hallow贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Creepy Hallow贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Halloween Night贴纸资源下载地址测试")
    def test_HalloweenNightstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 169,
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
            with allure.step('Post请求获取移动端Halloween Night贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Halloween Night贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Horror贴纸资源下载地址测试")
    def test_Horrorstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 170,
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
            with allure.step('Post请求获取移动端Horror贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Horror贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fire贴纸资源下载地址测试")
    def test_Firestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 183,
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
            with allure.step('Post请求获取移动端Fire贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fire贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Travel Delight贴纸资源下载地址测试")
    def test_TravelDelightstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 184,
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
            with allure.step('Post请求获取移动端Travel Delight贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Travel Delight贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Music贴纸资源下载地址测试")
    def test_Musicstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 185,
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
            with allure.step('Post请求获取移动端Music贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Music贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Unicon Magic贴纸资源下载地址测试")
    def test_UniconMagicstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 186,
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
            with allure.step('Post请求获取移动端Unicon Magic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Unicon Magic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Galaxy贴纸资源下载地址测试")
    def test_Galaxystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 187,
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
            with allure.step('Post请求获取移动端Galaxy贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Galaxy贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Paint The Stars贴纸资源下载地址测试")
    def test_PaintTheStarsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 188,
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
            with allure.step('Post请求获取移动端Paint The Stars贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Paint The Stars贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    # @allure.feature('获取移动端贴纸资源下载地址测试')
    # @allure.severity("critical")
    # @allure.story("Post请求获取移动端City贴纸资源下载地址测试")
    # def test_Citystickerpackagedownload(self):
    #     try:
    #         with allure.step("请求属性值配置"):
    #             url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
    #             headers = {'Content-Type': 'application/json'}
    #             PUBLIC_KEY = "w3FxMoZ2nG"
    #             SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
    #         with allure.step("请求参数配置"):
    #             sortedMap = {
    #                 "id": 189,
    #                 "ts": int(time.time()),
    #                 "app_key": PUBLIC_KEY,
    #             }
    #             builder = ''
    #             for i in sorted(sortedMap):
    #                 builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
    #             newbuilder = builder[0:-1].encode('utf-8')
    #             j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
    #             app_sign = j.hexdigest()
    #             sortedMap['app_sign'] = app_sign
    #         with allure.step("发送请求并返回数据"):
    #             result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
    #             resulttext = result.text
    #             print(resulttext)
    #         with allure.step("对返回数据进行断言"):
    #             if resulttext.find('"code":0') != -1:
    #                 print("请求接口成功，测试通过")
    #                 assert True
    #             else:
    #                 print("请求接口失败，测试不通过")
    #                 assert False
    #     except:
    #         with allure.step('Post请求获取移动端City贴纸资源下载地址测试'):
    #             allure.attach(resulttext, "Post请求获取移动端City贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
    #         assert False


    # @allure.feature('获取移动端贴纸资源下载地址测试')
    # @allure.severity("critical")
    # @allure.story("Post请求获取移动端Comicbook贴纸资源下载地址测试")
    # def test_Comicbookstickerpackagedownload(self):
    #     try:
    #         with allure.step("请求属性值配置"):
    #             url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
    #             headers = {'Content-Type': 'application/json'}
    #             PUBLIC_KEY = "w3FxMoZ2nG"
    #             SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
    #         with allure.step("请求参数配置"):
    #             sortedMap = {
    #                 "id": 190,
    #                 "ts": int(time.time()),
    #                 "app_key": PUBLIC_KEY,
    #             }
    #             builder = ''
    #             for i in sorted(sortedMap):
    #                 builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
    #             newbuilder = builder[0:-1].encode('utf-8')
    #             j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
    #             app_sign = j.hexdigest()
    #             sortedMap['app_sign'] = app_sign
    #         with allure.step("发送请求并返回数据"):
    #             result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
    #             resulttext = result.text
    #             print(resulttext)
    #         with allure.step("对返回数据进行断言"):
    #             if resulttext.find('"code":0') != -1:
    #                 print("请求接口成功，测试通过")
    #                 assert True
    #             else:
    #                 print("请求接口失败，测试不通过")
    #                 assert False
    #     except:
    #         with allure.step('Post请求获取移动端Comicbook贴纸资源下载地址测试'):
    #             allure.attach(resulttext, "Post请求获取移动端Comicbook贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
    #         assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Animated Emoji贴纸资源下载地址测试")
    def test_AnimatedEmojistickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 191,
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
            with allure.step('Post请求获取移动端Animated Emoji贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Animated Emoji贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Sewing贴纸资源下载地址测试")
    def test_Sewingstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 192,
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
            with allure.step('Post请求获取移动端Sewing贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Sewing贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Painter贴纸资源下载地址测试")
    def test_Painterstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 193,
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
            with allure.step('Post请求获取移动端Painter贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Painter贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Craft贴纸资源下载地址测试")
    def test_Craftstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 194,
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
            with allure.step('Post请求获取移动端Craft贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Craft贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    # @allure.feature('获取移动端贴纸资源下载地址测试')
    # @allure.severity("critical")
    # @allure.story("Post请求获取移动端Chinese Calligraphy贴纸资源下载地址测试")
    # def test_ChineseCalligraphystickerpackagedownload(self):
    #     try:
    #         with allure.step("请求属性值配置"):
    #             url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
    #             headers = {'Content-Type': 'application/json'}
    #             PUBLIC_KEY = "w3FxMoZ2nG"
    #             SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
    #         with allure.step("请求参数配置"):
    #             sortedMap = {
    #                 "id": 195,
    #                 "ts": int(time.time()),
    #                 "app_key": PUBLIC_KEY,
    #             }
    #             builder = ''
    #             for i in sorted(sortedMap):
    #                 builder = builder + str(i) + "=" + str(sortedMap[i]) + "&"
    #             newbuilder = builder[0:-1].encode('utf-8')
    #             j = hmac.new(SECRET_KEY, newbuilder, digestmod=hashlib.sha256)
    #             app_sign = j.hexdigest()
    #             sortedMap['app_sign'] = app_sign
    #         with allure.step("发送请求并返回数据"):
    #             result = requests.post(url, headers=headers, data=json.dumps(sortedMap))
    #             resulttext = result.text
    #             print(resulttext)
    #         with allure.step("对返回数据进行断言"):
    #             if resulttext.find('"code":0') != -1:
    #                 print("请求接口成功，测试通过")
    #                 assert True
    #             else:
    #                 print("请求接口失败，测试不通过")
    #                 assert False
    #     except:
    #         with allure.step('Post请求获取移动端Chinese Calligraphy贴纸资源下载地址测试'):
    #             allure.attach(resulttext, "Post请求获取移动端Chinese Calligraphy贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
    #         assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Elemental Explosion贴纸资源下载地址测试")
    def test_ElementalExplosionstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 196,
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
            with allure.step('Post请求获取移动端Elemental Explosion贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Elemental Explosion贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Elemental Fire贴纸资源下载地址测试")
    def test_ElementalFirestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 197,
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
            with allure.step('Post请求获取移动端Elemental Fire贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Elemental Fire贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Animal Party贴纸资源下载地址测试")
    def test_AnimalPartystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 209,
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
            with allure.step('Post请求获取移动端Animal Party贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Animal Party贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Beer Festival贴纸资源下载地址测试")
    def test_BeerFestivalstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 211,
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
            with allure.step('Post请求获取移动端Beer Festival贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Beer Festival贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Birthday贴纸资源下载地址测试")
    def test_Birthdaystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 212,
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
            with allure.step('Post请求获取移动端Birthday贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Birthday贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Blood Splatter贴纸资源下载地址测试")
    def test_BloodSplatterstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 213,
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
            with allure.step('Post请求获取移动端Blood Splatter贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Blood Splatter贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Brazil Travel贴纸资源下载地址测试")
    def test_BrazilTravelstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 215,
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
            with allure.step('Post请求获取移动端Brazil Travel贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Brazil Travel贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Busy Busy贴纸资源下载地址测试")
    def test_BusyBusystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 216,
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
            with allure.step('Post请求获取移动端Busy Busy贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Busy Busy贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cafe Life贴纸资源下载地址测试")
    def test_CafeLifestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 217,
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
            with allure.step('Post请求获取移动端Cafe Life贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cafe Life贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Casino贴纸资源下载地址测试")
    def test_Casinostickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 218,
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
            with allure.step('Post请求获取移动端Casino贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Casino贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端ChannelSubscribe贴纸资源下载地址测试")
    def test_ChannelSubscribestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 220,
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
            with allure.step('Post请求获取移动端Channel Subscribe贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Channel Subscribe贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Colored Shapes贴纸资源下载地址测试")
    def test_ColoredShapesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 221,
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
            with allure.step('Post请求获取移动端Colored Shapes贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Colored Shapes贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Conversation贴纸资源下载地址测试")
    def test_Conversationstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 222,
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
            with allure.step('Post请求获取移动端Conversation贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Conversation贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cosmic贴纸资源下载地址测试")
    def test_Cosmicstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 223,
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
            with allure.step('Post请求获取移动端Cosmic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cosmic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Curls贴纸资源下载地址测试")
    def test_Curlsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 225,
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
            with allure.step('Post请求获取移动端Curls贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Curls贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Dinosaur Kids贴纸资源下载地址测试")
    def test_DinosaurKidsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 228,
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
            with allure.step('Post请求获取移动端Dinosaur Kids贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Dinosaur Kids贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Diversity贴纸资源下载地址测试")
    def test_Diversitystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 229,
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
            with allure.step('Post请求获取移动端Diversity贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Diversity贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Esports贴纸资源下载地址测试")
    def test_Esportsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 231,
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
            with allure.step('Post请求获取移动端Esports贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Esports贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fruits贴纸资源下载地址测试")
    def test_Fruitsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 236,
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
            with allure.step('Post请求获取移动端Fruits贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fruits贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fuchsia Light贴纸资源下载地址测试")
    def test_FuchsiaLightstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 237,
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
            with allure.step('Post请求获取移动端Fuchsia Light贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fuchsia Light贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Gaming贴纸资源下载地址测试")
    def test_Gamingstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 238,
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
            with allure.step('Post请求获取移动端Gaming贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Gaming贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Garden贴纸资源下载地址测试")
    def test_Gardenstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 239,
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
            with allure.step('Post请求获取移动端Garden贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Garden贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Glamour Couture贴纸资源下载地址测试")
    def test_GlamourCouturestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 240,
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
            with allure.step('Post请求获取移动端Glamour Couture贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Glamour Couture贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Green贴纸资源下载地址测试")
    def test_Greenstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 241,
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
            with allure.step('Post请求获取移动端Green贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Green贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Hive Mind贴纸资源下载地址测试")
    def test_HiveMindstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 245,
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
            with allure.step('Post请求获取移动端Hive Mind贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Hive Mind贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Holographic贴纸资源下载地址测试")
    def test_Holographicstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 246,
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
            with allure.step('Post请求获取移动端Holographic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Holographic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Iridescent贴纸资源下载地址测试")
    def test_Iridescentstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 247,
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
            with allure.step('Post请求获取移动端Iridescent贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Iridescent贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Jogger贴纸资源下载地址测试")
    def test_Joggerstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 248,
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
            with allure.step('Post请求获取移动端Jogger贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Jogger贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Kaleidoscope贴纸资源下载地址测试")
    def test_Kaleidoscopestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 249,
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
            with allure.step('Post请求获取移动端Kaleidoscope贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Kaleidoscope贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Marketing贴纸资源下载地址测试")
    def test_Marketingstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 250,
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
            with allure.step('Post请求获取移动端Marketing贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Marketing贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Mindbender贴纸资源下载地址测试")
    def test_Mindbenderstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 252,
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
            with allure.step('Post请求获取移动端Mindbender贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Mindbender贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Modern Camper贴纸资源下载地址测试")
    def test_ModernCamperstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 253,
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
            with allure.step('Post请求获取移动端Modern Camper贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Modern Camper贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Modern Material贴纸资源下载地址测试")
    def test_ModernMaterialstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 254,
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
            with allure.step('Post请求获取移动端Modern Material贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Modern Material贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Mothers Day贴纸资源下载地址测试")
    def test_MothersDaystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 256,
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
            with allure.step('Post请求获取移动端Mothers Day贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Mothers Day贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Music Artist贴纸资源下载地址测试")
    def test_MusicArtiststickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 257,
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
            with allure.step('Post请求获取移动端Music Artist贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Music Artist贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Backcountry贴纸资源下载地址测试")
    def test_Backcountrystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 261,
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
            with allure.step('Post请求获取移动端Backcountry贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Backcountry贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Ciao Rome Travel贴纸资源下载地址测试")
    def test_CiaoRomeTravelstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 262,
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
            with allure.step('Post请求获取移动端Ciao Rome Travel贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Ciao Rome Travel贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Diy贴纸资源下载地址测试")
    def test_Diystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 264,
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
            with allure.step('Post请求获取移动端Diy贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Diy贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fashion Portfolio贴纸资源下载地址测试")
    def test_FashionPortfoliostickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 266,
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
            with allure.step('Post请求获取移动端Fashion Portfolio贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fashion Portfolio贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Flora Collage贴纸资源下载地址测试")
    def test_FloraCollagestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 267,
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
            with allure.step('Post请求获取移动端Flora Collage贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Flora Collage贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Lily Of The Valley贴纸资源下载地址测试")
    def test_LilyOfTheValleystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 270,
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
            with allure.step('Post请求获取移动端Lily Of The Valley贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Lily Of The Valley贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Lush贴纸资源下载地址测试")
    def test_Lushstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 271,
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
            with allure.step('Post请求获取移动端Lush贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Lush贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Meow贴纸资源下载地址测试")
    def test_Meowstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 274,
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
            with allure.step('Post请求获取移动端Meow贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Meow贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Mexico Travel贴纸资源下载地址测试")
    def test_MexicoTravelstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 275,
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
            with allure.step('Post请求获取移动端Mexico Travel贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Mexico Travel贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Music Festival贴纸资源下载地址测试")
    def test_MusicFestivalstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 276,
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
            with allure.step('Post请求获取移动端Music Festival贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Music Festival贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Winners贴纸资源下载地址测试")
    def test_Winnersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 277,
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
            with allure.step('Post请求获取移动端Winners贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Winners贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Give Thanks贴纸资源下载地址测试")
    def test_GiveThanksstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 282,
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
            with allure.step('Post请求获取移动端Give Thanks贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Give Thanks贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Thanksgiving Celebration贴纸资源下载地址测试")
    def test_ThanksgivingCelebrationstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 283,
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
            with allure.step('Post请求获取移动端Thanksgiving Celebration贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Thanksgiving Celebration贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Thanksgiving Food贴纸资源下载地址测试")
    def test_ThanksgivingFoodstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 284,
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
            with allure.step('Post请求获取移动端Thanksgiving Food贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Thanksgiving Food贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Thanksgiving Sticker贴纸资源下载地址测试")
    def test_ThanksgivingStickerstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 285,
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
            with allure.step('Post请求获取移动端Thanksgiving Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Thanksgiving Sticker贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Advent Christmas贴纸资源下载地址测试")
    def test_AdventChristmasstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 315,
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
            with allure.step('Post请求获取移动端Advent Christmas贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Advent Christmas贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Christmas Snowball贴纸资源下载地址测试")
    def test_ChristmasSnowballstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 316,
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
            with allure.step('Post请求获取移动端Christmas Snowball贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Christmas Snowball贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Christmas Sticker贴纸资源下载地址测试")
    def test_ChristmasStickerstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 317,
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
            with allure.step('Post请求获取移动端Christmas Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Christmas Sticker贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Gifting贴纸资源下载地址测试")
    def test_Giftingstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 318,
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
            with allure.step('Post请求获取移动端Gifting贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Gifting贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Happy New Year贴纸资源下载地址测试")
    def test_HappyNewYearstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 319,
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
            with allure.step('Post请求获取移动端Happy New Year贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Happy New Year贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端New Year Countdown贴纸资源下载地址测试")
    def test_NewYearCountdownstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 320,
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
            with allure.step('Post请求获取移动端New Year Countdown贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端New Year Countdown贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Mechanical Gear贴纸资源下载地址测试")
    def test_MechanicalGearstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 344,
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
            with allure.step('Post请求获取移动端Mechanical Gear贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Mechanical Gear贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Racing贴纸资源下载地址测试")
    def test_Racingstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 346,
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
            with allure.step('Post请求获取移动端Racing贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Racing贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Retro Vintage贴纸资源下载地址测试")
    def test_RetroVintagestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 347,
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
            with allure.step('Post请求获取移动端Retro Vintage贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Retro Vintage贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Simple Broadcast贴纸资源下载地址测试")
    def test_SimpleBroadcaststickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 348,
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
            with allure.step('Post请求获取移动端Simple Broadcast贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Simple Broadcast贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Social Foodie贴纸资源下载地址测试")
    def test_SocialFoodieststickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 350,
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
            with allure.step('Post请求获取移动端Simple Broadcast贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Social Foodie贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Social Foodie贴纸资源下载地址测试")
    def test_SocialFoodieststickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 350,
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
            with allure.step('Post请求获取移动端Simple Broadcast贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Social Foodie贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Spaghetti Western贴纸资源下载地址测试")
    def test_SpaghettiWesternststickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 351,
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
            with allure.step('Post请求获取移动端Spaghetti Western贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Spaghetti Western贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Travel Journal贴纸资源下载地址测试")
    def test_TravelJournalstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 352,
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
            with allure.step('Post请求获取移动端Travel Journal贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Travel Journal贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Pop Art Poster贴纸资源下载地址测试")
    def test_PopArtPosterstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 345,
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
            with allure.step('Post请求获取移动端Pop Art Poster贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Pop Art Poster贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Simple Media贴纸资源下载地址测试")
    def test_SimpleMediastickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 349,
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
            with allure.step('Post请求获取移动端Simple Media贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Simple Media贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端3d Daily Icons贴纸资源下载地址测试")
    def test_3dDailyIconsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 363,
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
            with allure.step('Post请求获取移动端3d Daily Icons贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端3d Daily Icons贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Hit The Road贴纸资源下载地址测试")
    def test_HitTheRoadstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 366,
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
            with allure.step('Post请求获取移动端Hit The Road贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Hit The Road贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Message Bubbles贴纸资源下载地址测试")
    def test_MessageBubblesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 368,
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
            with allure.step('Post请求获取移动端Message Bubbles贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Message Bubbles贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Shake It Up Pack Vol2贴纸资源下载地址测试")
    def test_ShakeItUpPackVol2stickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 370,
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
            with allure.step('Post请求获取移动端Shake It Up Pack Vol2贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Shake It Up Pack Vol2贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Valentine贴纸资源下载地址测试")
    def test_Valentinestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 371,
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
            with allure.step('Post请求获取移动端Valentine贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Valentine贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Digital Countdown贴纸资源下载地址测试")
    def test_DigitalCountdownstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 364,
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
            with allure.step('Post请求获取移动端Digital Countdown贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Digital Countdown贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Flat Design贴纸资源下载地址测试")
    def test_FlatDesignstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 365,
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
            with allure.step('Post请求获取移动端Flat Design贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Flat Design贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Rustic贴纸资源下载地址测试")
    def test_Rusticstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 369,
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
            with allure.step('Post请求获取移动端Rustic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Rustic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Wedding Ivy Pack贴纸资源下载地址测试")
    def test_WeddingIvyPackstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 372,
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
            with allure.step('Post请求获取移动端Wedding Ivy Pack贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Wedding Ivy Pack贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Wedding Pop Up贴纸资源下载地址测试")
    def test_WeddingPopUpstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 373,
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
            with allure.step('Post请求获取移动端Wedding Pop Up贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Wedding Pop Up贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Effect贴纸资源下载地址测试")
    def test_Effectstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 549,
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
            with allure.step('Post请求获取移动端Effect贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Effect贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Font贴纸资源下载地址测试")
    def test_Fontstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 550,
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
            with allure.step('Post请求获取移动端Font贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Font贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Love贴纸资源下载地址测试")
    def test_Lovestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 551,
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
            with allure.step('Post请求获取移动端Love贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Love贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Play贴纸资源下载地址测试")
    def test_Playstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 552,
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
            with allure.step('Post请求获取移动端Play贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Play贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Love Stickers贴纸资源下载地址测试")
    def test_LoveStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 553,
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
            with allure.step('Post请求获取移动端Love Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Love Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Makeup贴纸资源下载地址测试")
    def test_MakeupStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 554,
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
            with allure.step('Post请求获取移动端Makeup贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Makeup贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Shake It Up贴纸资源下载地址测试")
    def test_ShakeItUpStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 555,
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
            with allure.step('Post请求获取移动端Shake It Up贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Shake It Up贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Brazil Carnival贴纸资源下载地址测试")
    def test_BrazilCarnivalStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 556,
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
            with allure.step('Post请求获取移动端Brazil Carnival贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Brazil Carnival贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Carnival Vol2贴纸资源下载地址测试")
    def test_CarnivalVol2Stickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 557,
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
            with allure.step('Post请求获取移动端Carnival Vol2贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Carnival Vol2贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Confetti贴纸资源下载地址测试")
    def test_ConfettiStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 558,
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
            with allure.step('Post请求获取移动端Confetti贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Confetti贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Emoji Stickers贴纸资源下载地址测试")
    def test_EmojiStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 559,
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
            with allure.step('Post请求获取移动端Emoji Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Emoji Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Paper Art贴纸资源下载地址测试")
    def test_PaperArtstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 560,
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
            with allure.step('Post请求获取移动端Paper Art贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Paper Art贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Reactions Stickers贴纸资源下载地址测试")
    def test_ReactionsStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 561,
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
            with allure.step('Post请求获取移动端Reactions Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Reactions Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Scribbles Hand Drawn贴纸资源下载地址测试")
    def test_ScribblesHandDrawnstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 562,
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
            with allure.step('Post请求获取移动端Scribbles Hand Drawn贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Scribbles Hand Drawn贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Speech Bubbles贴纸资源下载地址测试")
    def test_SpeechBubblesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 563,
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
            with allure.step('Post请求获取移动端Speech Bubbles贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Speech Bubbles贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Summer Sunshine贴纸资源下载地址测试")
    def test_SummerSunshinestickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 564,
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
            with allure.step('Post请求获取移动端Summer Sunshine贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Summer Sunshine贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Travel India贴纸资源下载地址测试")
    def test_TravelIndiastickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 565,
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
            with allure.step('Post请求获取移动端Travel India贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Travel India贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Vacation Vibes贴纸资源下载地址测试")
    def test_VacationVibesstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 566,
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
            with allure.step('Post请求获取移动端Vacation Vibes贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Vacation Vibes贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Saint Patricks Day贴纸资源下载地址测试")
    def test_SaintPatricksDaystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 567,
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
            with allure.step('Post请求获取移动端Saint Patricks Day贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Saint Patricks Day贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Doodle Art贴纸资源下载地址测试")
    def test_DoodleArtstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1306,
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
            with allure.step('Post请求获取移动端Doodle Art贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Doodle Art贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Black Friday贴纸资源下载地址测试")
    def test_BlackFridaystickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1341,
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
            with allure.step('Post请求获取移动端Black Friday贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Black Friday贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cartoon Effects贴纸资源下载地址测试")
    def test_CartoonEffectsstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1342,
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
            with allure.step('Post请求获取移动端Cartoon Effects贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cartoon Effects贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Colorful Cat贴纸资源下载地址测试")
    def test_ColorfulCatstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1343,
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
            with allure.step('Post请求获取移动端Colorful Cat贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Colorful Cat贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fun Stickers贴纸资源下载地址测试")
    def test_FunStickersstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1344,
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
            with allure.step('Post请求获取移动端Fun Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fun Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Kawaii 90s贴纸资源下载地址测试")
    def test_Kawaii90sstickerpackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1345,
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
            with allure.step('Post请求获取移动端Kawaii 90s贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Kawaii 90s贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Mood Stickers贴纸资源下载地址测试")
    def test_MoodStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1346,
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
            with allure.step('Post请求获取移动端Mood Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Mood Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Quirky Sticker贴纸资源下载地址测试")
    def test_QuirkyStickerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1347,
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
            with allure.step('Post请求获取移动端Quirky Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Quirky Sticker贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Social Media Icons贴纸资源下载地址测试")
    def test_SocialMediaIconsStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1348,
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
            with allure.step('Post请求获取移动端Social Media Icons贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Social Media Icons贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Various Stickers贴纸资源下载地址测试")
    def test_VariousStickersStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1349,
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
            with allure.step('Post请求获取移动端Various Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Various Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Autumn Wagara贴纸资源下载地址测试")
    def test_AutumnWagaraStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1353,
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
            with allure.step('Post请求获取移动端Autumn Wagara贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Autumn Wagara贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Happy Thanksgiving贴纸资源下载地址测试")
    def test_HappyThanksgivingStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1354,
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
            with allure.step('Post请求获取移动端Happy Thanksgiving贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Happy Thanksgiving贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Thanksgiving贴纸资源下载地址测试")
    def test_ThanksgivingStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1355,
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
            with allure.step('Post请求获取移动端Thanksgiving贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Thanksgiving贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Picnic贴纸资源下载地址测试")
    def test_PicnicStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1356,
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
            with allure.step('Post请求获取移动端Picnic贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Picnic贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Building Blocks贴纸资源下载地址测试")
    def test_BuildingBlocksStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1357,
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
            with allure.step('Post请求获取移动端Building Blocks贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Building Blocks贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Camping贴纸资源下载地址测试")
    def test_CampingStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1358,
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
            with allure.step('Post请求获取移动端Camping贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Camping贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Sailor贴纸资源下载地址测试")
    def test_SailorStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1359,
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
            with allure.step('Post请求获取移动端Sailor贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Sailor贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Dogs贴纸资源下载地址测试")
    def test_DogsStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1360,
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
            with allure.step('Post请求获取移动端Dogs贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Dogs贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fun Game贴纸资源下载地址测试")
    def test_FunGameStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1361,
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
            with allure.step('Post请求获取移动端Fun Game贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fun Game贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Japanese Speedline贴纸资源下载地址测试")
    def test_JapaneseSpeedlineStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1362,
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
            with allure.step('Post请求获取移动端Japanese Speedline贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Japanese Speedline贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Brush Typography贴纸资源下载地址测试")
    def test_BrushTypographyStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1363,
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
            with allure.step('Post请求获取移动端Brush Typography贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Brush Typography贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Jp New Year贴纸资源下载地址测试")
    def test_JpNewYearStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1364,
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
            with allure.step('Post请求获取移动端Jp New Year贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Jp New Year贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Jp New Year Sticker贴纸资源下载地址测试")
    def test_JpNewYearStickerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1365,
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
            with allure.step('Post请求获取移动端Jp New Year Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Jp New Year Sticker贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Comic Book Stickers贴纸资源下载地址测试")
    def test_ComicBookStickersStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1366,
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
            with allure.step('Post请求获取移动端Comic Book Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Comic Book Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Bling Bling贴纸资源下载地址测试")
    def test_BlingBlingStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1549,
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
            with allure.step('Post请求获取移动端Bling Bling贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Bling Bling贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端End Screen贴纸资源下载地址测试")
    def test_EndScreenStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1368,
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
            with allure.step('Post请求获取移动端End Screen贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端End Screen贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Sns Vlog贴纸资源下载地址测试")
    def test_SnsVlogStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1369,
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
            with allure.step('Post请求获取移动端Sns Vlog贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Sns Vlog贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Arcade Games贴纸资源下载地址测试")
    def test_ArcadeGamesStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1370,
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
            with allure.step('Post请求获取移动端Arcade Games贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Arcade Games贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Neon Stickers贴纸资源下载地址测试")
    def test_NeonStickersStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1371,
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
            with allure.step('Post请求获取移动端Neon Stickers贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Neon Stickers贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Wedding Flower贴纸资源下载地址测试")
    def test_WeddingFlowerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1372,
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
            with allure.step('Post请求获取移动端Wedding Flower贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Wedding Flower贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Battle Royale贴纸资源下载地址测试")
    def test_BattleRoyaleStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1373,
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
            with allure.step('Post请求获取移动端Battle Royale贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Battle Royale贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False




    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Brush Art Design贴纸资源下载地址测试")
    def test_BrushArtDesignStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1374,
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
            with allure.step('Post请求获取移动端Brush Art Design贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Brush Art Design贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cartoon Valentine Sticker贴纸资源下载地址测试")
    def test_CartoonValentineStickerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1375,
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
            with allure.step('Post请求获取移动端Cartoon Valentine Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cartoon Valentine Sticker贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Cute Space贴纸资源下载地址测试")
    def test_CuteSpaceStickerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1376,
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
            with allure.step('Post请求获取移动端Cute Space贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Cute Space贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Dj Music Party贴纸资源下载地址测试")
    def test_DjMusicPartyStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1377,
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
            with allure.step('Post请求获取移动端Dj Music Party贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Dj Music Party贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Online Education贴纸资源下载地址测试")
    def test_OnlineEducationStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1378,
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
            with allure.step('Post请求获取移动端Online Education贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Online Education贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Pixel World贴纸资源下载地址测试")
    def test_PixelWorldStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1379,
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
            with allure.step('Post请求获取移动端Pixel World贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Pixel World贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Spring Vol2贴纸资源下载地址测试")
    def test_SpringVol2Stickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1380,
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
            with allure.step('Post请求获取移动端Spring Vol2贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Spring Vol2贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False





    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Japanese Traditional贴纸资源下载地址测试")
    def test_JapaneseTraditionalStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1381,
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
            with allure.step('Post请求获取移动端Japanese Traditional贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Japanese Traditional贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端8 Bit Pixel Cat Sticker贴纸资源下载地址测试")
    def test_8BitPixelCatStickerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1382,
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
            with allure.step('Post请求获取移动端8 Bit Pixel Cat Sticker贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端8 Bit Pixel Cat Sticker贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Fancy Game贴纸资源下载地址测试")
    def test_FancyGameStickerStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1383,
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
            with allure.step('Post请求获取移动端Fancy Game贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Fancy Game贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Gift Ideas贴纸资源下载地址测试")
    def test_GiftIdeasStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1384,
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
            with allure.step('Post请求获取移动端Gift Ideas贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Gift Ideas贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Motorcycle贴纸资源下载地址测试")
    def test_MotorcycleStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1385,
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
            with allure.step('Post请求获取移动端Motorcycle贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Motorcycle贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Manga Vol2贴纸资源下载地址测试")
    def test_MangaVol2Stickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1386,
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
            with allure.step('Post请求获取移动端Manga Vol2贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Manga Vol2贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Black Friday Neon贴纸资源下载地址测试")
    def test_BlackFridayNeonStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1387,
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
            with allure.step('Post请求获取移动端Black Friday Neon贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Black Friday Neon贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Japanese Shrine Visit贴纸资源下载地址测试")
    def test_JapaneseShrineVisitStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1388,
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
            with allure.step('Post请求获取移动端Japanese Shrine Visit贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Japanese Shrine Visit贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Light Letters贴纸资源下载地址测试")
    def test_LightLettersStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1389,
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
            with allure.step('Post请求获取移动端Light Letters贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Light Letters贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Pseudonym贴纸资源下载地址测试")
    def test_PseudonymStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1390,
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
            with allure.step('Post请求获取移动端Pseudonym贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Pseudonym贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Wedding Floral贴纸资源下载地址测试")
    def test_WeddingFloralStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1391,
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
            with allure.step('Post请求获取移动端Wedding Floral贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Wedding Floral贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Abstract Cubes贴纸资源下载地址测试")
    def test_AbstractCubesStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1392,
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
            with allure.step('Post请求获取移动端Abstract Cubes贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Abstract Cubes贴纸资源下载地址测试数据返回结果",allure.attachment_type.JSON)
            assert False


    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Chat Intro贴纸资源下载地址测试")
    def test_ChatIntroStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1393,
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
            with allure.step('Post请求获取移动端Chat Intro贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Chat Intro贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Circus贴纸资源下载地址测试")
    def test_CircusStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1394,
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
            with allure.step('Post请求获取移动端Circus贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Circus贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False

    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端Easter贴纸资源下载地址测试")
    def test_EasterStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1395,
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
            with allure.step('Post请求获取移动端Easter贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端Easter贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



    @allure.feature('获取移动端贴纸资源下载地址测试')
    @allure.severity("critical")
    @allure.story("Post请求获取移动端ICON贴纸资源下载地址测试")
    def test_ICONStickerspackagedownload(self):
        try:
            with allure.step("请求属性值配置"):
                url = r"https://filmstock-api.wondershare.cc/api/filmoragoV5_Android/package/download"
                headers = {'Content-Type': 'application/json'}
                PUBLIC_KEY = "w3FxMoZ2nG"
                SECRET_KEY = "MIO8wlYNXbEgSzEW1nY3UdMGcZvB6Rxx".encode('utf-8')
            with allure.step("请求参数配置"):
                sortedMap = {
                    "id": 1396,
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
            with allure.step('Post请求获取移动端ICON贴纸资源下载地址测试'):
                allure.attach(resulttext, "Post请求获取移动端ICON贴纸资源下载地址测试数据返回结果", allure.attachment_type.JSON)
            assert False



