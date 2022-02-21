import logging
import os
import time
global curTime

curTime = time.strftime("%Y-%m-%d_%H-%M")
app_name = 'com.wondershare.filmorago'
import subprocess

class Logbuilder():
    def __init__(self, loggername='log', loglevel=None):
        self.loggername = loggername

    def get_consolehandler(self, formatter):
        # 创建一个handler，添加handler,用于输出到控制台
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)

        return console_handler

    def getlog(self):
        # 创建一个logger
        self.logger = logging.getLogger(self.loggername)
        self.logger.setLevel(logging.INFO)

        # 定义handler的输出格式
        formatter = logging.Formatter(' \n %(message)s',"%H:%M:%S")

        console_handler = self.get_consolehandler(formatter)

        self.logger.addHandler(console_handler)

        return self.logger


Log = Logbuilder("log:").getlog()

#运行adb logcat命令
def Run_Adblogcat(onlinedevice):
    if not os.path.exists('logcat' + '/' + onlinedevice):
        os.mkdir('logcat' + '/' + onlinedevice)
    os.popen('adb -s %s shell logcat -v time> logcat/%s/%s.log'%(onlinedevice,onlinedevice,curTime))


# 分析日志，并生成report
def crash_log(onlinedevices):
    for onlinedevice in onlinedevices:
        logreport_path = "report" + '\\' + "logreport"
        if not os.path.exists(logreport_path):
            os.mkdir(logreport_path)
        report_log = "report" + '\\' + "logreport" + '\\' + str(curTime) + '.log'
        reportlog = open(report_log, "a", encoding='utf-8')
        #logcatfile = "logcat" + '\\' + onlinedevice + '\\' + curTime + ".log"
        logcatpath = "logcat" + '\\' + onlinedevice + '\\'
        lists = os.listdir(logcatpath)
        lists.sort(key=lambda fn: os.path.getmtime(str(logcatpath) + "\\" + fn))
        logcatfile = os.path.join(str(logcatpath), lists[-1])
        print(logcatfile)
        with open(logcatfile, 'r', encoding='ISO-8859-1') as  file1:
            file = file1.readlines()
            for linenumb, line in enumerate(file):
                if 'FATAL EXCEPTION' in line and 'Process: %s' % app_name in file[linenumb + 1]:
                    print(line)
                    history = file[linenumb:linenumb + 130]
                    for i in history:
                        reportlog.write(i)
                if 'Fatal signal 11 (SIGSEGV)' in line:
                    print(line)
                    history = file[linenumb:linenumb + 130]
                    for i in history:
                        reportlog.write(i)
                if 'CRASH: %s' % app_name in line:
                    print(line)
                    history = file[linenumb:linenumb + 130]
                    for i in history:
                        reportlog.write(i)
    reportlog.close()
    r = os.path.getsize(report_log)
    if r==0:
        os.remove(report_log)
        print("Crash文件为空，删除该文件~~~")
        return None
    else:
        return report_log


# logcat持续输出日志
def logcat(keyword):
    command = "adb logcat -v time |grep " +str(keyword)
    sub = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return sub

# logcat运行完毕之后kill掉logcat进程
def Kill_logcatprocess():
    findpid = subprocess.getoutput("adb shell ps|grep logcat")
    if findpid != '':
        print(findpid)
        pid = findpid.split('shell')[1].strip().split(' ')[0]
        print(pid)
        os.popen('adb shell kill -9 %s' % pid)
    else:
        pass

def logcatdata(string):
    with open("./data/logcatdata/" + str(curTime) + ".txt", "a+") as f:
        f.write(string + '\n')