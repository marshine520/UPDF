获取android版本号
adb shell getprop ro.build.version.release

获取包名和当前页面信息
adb shell dumpsys window | findstr mCurrentFocus

杀掉appium进程:
taskkill /F /IM node.exe /t

查看端口命令：
netstat -aon|findstr 4723

生成allure测试报告命令：
allure generate report/ -o report/html --clean

启动adb程序
adb start-server

停止adb程序
adb kill-server

杀死应用程序
am force-stop com.wondershare.filmorago

生成allure测试报告
allure generate xxx

selenium打开网页时权限设置：
File--Settings--Build,Execution--Debugger--Allow unsigned requests