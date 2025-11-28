from selenium import webdriver
import  os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
import zipfile


def SaveScreenshot(devicename,curTime):
    browser = webdriver.Chrome()
    # 设置浏览器需要打开的url
    hostport = "http://localhost:63342"
    cwd = os.getcwd()
    projectname = str(os.path.basename(cwd))
    devtime = devicename + "_" + curTime
    #url = "http://localhost:63342/appautotest2.1/report/html/qoda6lpjinfebays_2021-02-05_17-00/index.html"
    url = hostport + "/" + projectname + "/report/html/" + devtime +"/index.html"
    print(url)
    browser.get(url)
    # 设置最大化浏览器窗口
    browser.maximize_window()
    try:
        pngpath = r'./data/screenshot/autotest.png'
        picture_url = browser.save_screenshot(pngpath)
        print("%s ：截图成功！！！" % picture_url)
    except BaseException as msg:
        print("%s ：截图失败！！！" % msg)
    browser.quit()
    return pngpath

def SaveScreenshot1(curTime):
    browser = webdriver.Chrome()
    # 设置浏览器需要打开的url
    hostport = "http://localhost:63342"
    cwd = os.getcwd()
    projectname = str(os.path.basename(cwd))
    #url = "http://localhost:63342/appautotest2.1/report/html/qoda6lpjinfebays_2021-02-05_17-00/index.html"
    url = hostport + "/" + projectname + "/report/html/" + curTime +"/index.html"
    print(url)
    browser.get(url)
    # 设置最大化浏览器窗口
    browser.maximize_window()
    try:
        pngpath = r'./data/screenshot/'
        if not os.path.exists(pngpath):
            os.mkdir(pngpath)
        picture_url = browser.save_screenshot(pngpath+'autotest.png')
        print("%s ：截图成功！！！" % picture_url)
    except BaseException as msg:
        print("%s ：截图失败！！！" % msg)
    browser.quit()
    return pngpath

def SendEmail(devicename,curTime,log):
    #保存测试报告图片
    pngpath = SaveScreenshot(devicename, curTime)
    devtime = devicename + "_" + curTime
    dirpath = r'./report/html/' + devtime
    outFullName = './data/reportzip/allure-report.zip'
    zipDir(dirpath, outFullName)
    # -----------1.跟发件相关的参数------
    smtpserver = "smtp.office365.com"
    port = 587
    sender = "mayongxin@300624.cn"
    psw = "Ma@123456789"
    #receiver = ["mayongxin@300624.cn","nanlan@300624.cn"]
    receiver = "mayongxin@300624.cn"
    # ----------2.编辑邮件的内容------
    subject = "Filmorago自动化测试"
    msg = MIMEMultipart('related')
    # content = MIMEText('<html><body><p>Hi all,<br><br>以下为脚本自动发送的自动化测试结果，请勿回复！<br>具体详情请参考附件，谢谢！<br></p><img src="cid:imageid" alt="imageid"></body></html>', 'html','utf-8')
    content = MIMEText(
        '<html><body><h1><center><font>以下是脚本自动发送的邮件，请勿回复！</font><center></h1><h3><center><font color="red">allure报告请下载allure-report.zip用Microsoft Edge离线查看，具体详情请参考附件,谢谢！</font><center></h3><br><hr><br>项目描述：Filmorago for Android Autotest<br><img src="cid:imageid" alt="imageid"></body></html>',
        'html', 'utf-8')
    msg.attach(content)

    file = open(pngpath, "rb")
    img_data = file.read()
    file.close()

    img = MIMEImage(img_data)
    img.add_header('Content-ID', 'imageid')
    msg.attach(img)


    msg['from'] = sender
    #msg['to'] = ';'.join(receiver)
    msg['to'] = receiver
    msg['subject'] = subject
    # msg["Accept-Language"] = "zh-CN"
    # msg["Accept-Charset"] = "ISO-8859-1,utf-8"
    # 构造附件
    att = MIMEText(open(outFullName, 'rb').read(), 'base64', 'utf-8')
    att["Content-Type"] = 'application/octet-stream'
    att["Content-Disposition"] = 'attachment; filename="allure-report.zip"'
    msg.attach(att)
    if log != None:
        att1 = MIMEText(open(log, 'rb').read(), 'base64', 'utf-8')
        att1["Content-Type"] = 'application/octet-stream'
        att1["Content-Disposition"] = 'attachment; filename="crash.log"'
        msg.attach(att1)
        print("此次自动化测试有Crash日志，请留意附件~~~")
    # ----------3.发送邮件------
    s = smtplib.SMTP(smtpserver, port)
    s.starttls()
    s.login(sender, psw)
    s.sendmail(sender, receiver, msg.as_string())  # 发送
    s.quit()
    print("邮件已发出！注意查收。")


def zipDir(dirpath,outFullName):
    """
    压缩指定文件夹
    :param dirpath: 目标文件夹路径
    :param outFullName: 压缩文件保存路径+xxxx.zip
    :return: 无
    """
    zip = zipfile.ZipFile(outFullName,"w",zipfile.ZIP_DEFLATED)
    for path,dirnames,filenames in os.walk(dirpath):
        # 去掉目标跟路径，只对目标文件夹下边的文件及文件夹进行压缩
        fpath = path.replace(dirpath,'')
        for filename in filenames:
            zip.write(os.path.join(path,filename),os.path.join(fpath,filename))
    zip.close()


def SendEmail1(curTime):
    #保存测试报告图片
    pngpath = SaveScreenshot1(curTime)
    dirpath = r'./report/html/' + curTime
    outFullName = './data/reportzip/allure-report.zip'
    zipDir(dirpath, outFullName)
    # -----------1.跟发件相关的参数------
    smtpserver = "smtp.office365.com"
    port = 587
    sender = "mayongxin@300624.cn"
    psw = "Ma@123456789"
    #receiver = ["mayongxin@300624.cn","nanlan@300624.cn"]
    receiver = "mayongxin@300624.cn"
    # ----------2.编辑邮件的内容------
    subject = "Filmorago接口自动化测试"
    msg = MIMEMultipart('related')
    # content = MIMEText('<html><body><p>Hi all,<br><br>以下为脚本自动发送的自动化测试结果，请勿回复！<br>具体详情请参考附件，谢谢！<br></p><img src="cid:imageid" alt="imageid"></body></html>', 'html','utf-8')
    content = MIMEText(
        '<html><body><h1><center><font>以下是脚本自动发送的邮件，请勿回复！</font><center></h1><h3><center><font color="red">allure报告请下载allure-report.zip用Microsoft Edge离线查看，具体详情请参考附件,谢谢！</font><center></h3><br><hr><br>项目描述：Filmorago 接口自动化测试<br><img src="cid:imageid" alt="imageid"></body></html>',
        'html', 'utf-8')
    msg.attach(content)

    file = open(pngpath+'autotest.png', "rb")
    img_data = file.read()
    file.close()

    img = MIMEImage(img_data)
    img.add_header('Content-ID', 'imageid')
    msg.attach(img)


    msg['from'] = sender
    #msg['to'] = ';'.join(receiver)
    msg['to'] = receiver
    msg['subject'] = subject
    # msg["Accept-Language"] = "zh-CN"
    # msg["Accept-Charset"] = "ISO-8859-1,utf-8"
    # 构造附件
    att = MIMEText(open(outFullName, 'rb').read(), 'base64', 'utf-8')
    att["Content-Type"] = 'application/octet-stream'
    att["Content-Disposition"] = 'attachment; filename="allure-report.zip"'
    msg.attach(att)
    # if log != None:
    #     att1 = MIMEText(open(log, 'rb').read(), 'base64', 'utf-8')
    #     att1["Content-Type"] = 'application/octet-stream'
    #     att1["Content-Disposition"] = 'attachment; filename="crash.log"'
    #     msg.attach(att1)
    #     print("此次自动化测试有Crash日志，请留意附件~~~")
    # ----------3.发送邮件------
    s = smtplib.SMTP(smtpserver, port)
    s.starttls()
    s.login(sender, psw)
    s.sendmail(sender, receiver, msg.as_string())  # 发送
    s.quit()
    print("邮件已发出，注意查收！")


if __name__ == '__main__':
    dirpath = r'../report/html/qoda6lpjinfebays_2021-02-05_17-00'
    outFullName = '../data/reportzip/allure-report.zip'
    zipDir(dirpath, outFullName)


