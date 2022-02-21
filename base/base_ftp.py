#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import ftplib
from pathlib import Path


def ftpdownload(curTime):
    host = r'ftp.wspublic.cn'
    port = 21
    user = 'public'
    passwd = 'wonder123'
    LocalDir = 'data/FTP/%s' %curTime
    RemoteDir = '/dbmac05/FilmoraGo-Android/develop_v530/2021-02-19_14-17-22_494/'
    ftp = ftplib.FTP()
    ftp.connect(host, port)
    ftp.login(user, passwd)
    DownLoadFileTree(LocalDir, RemoteDir, ftp)
    ftp.close()
    apkpath = Path(LocalDir).rglob('*.apk')
    apkfile = next(apkpath)
    return apkfile


def DownLoadFile(LocalFile, RemoteFile, ftp):  # 下载单个文件
    file_handler = open(LocalFile, 'wb')
    print(file_handler)
    # self.ftp.retrbinary("RETR %s" % (RemoteFile), file_handler.write)#接收服务器上文件并写入本地文件
    ftp.retrbinary('RETR ' + RemoteFile, file_handler.write)
    file_handler.close()
    return True


def DownLoadFileTree(LocalDir, RemoteDir, ftp):  # 下载整个目录下的文件
    print("remoteDir:", RemoteDir)
    if not os.path.exists(LocalDir):
        os.makedirs(LocalDir)
    ftp.cwd(RemoteDir)
    RemoteNames = ftp.nlst()
    print("RemoteNames", RemoteNames)
    for file in RemoteNames:
        Local = os.path.join(LocalDir, file)
        print(ftp.nlst(file))
        if file.find(".") == -1:
            if not os.path.exists(Local):
                os.makedirs(Local)
            DownLoadFileTree(Local, file, ftp)
        else:
            DownLoadFile(Local, file, ftp)
    ftp.cwd("..")
    return

