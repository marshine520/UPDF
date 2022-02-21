import pytest
from  base.base_log import *
#from base.base_sendmail import *


def run_pytest():
    pytest.main(["-s", "-v","--alluredir", "report/Interface_AutoTest_Reports_{0}".format(curTime)])
    os.system('allure generate report/Interface_AutoTest_Reports_{0} -o report/html/{1} --clean '.
              format(curTime,curTime))

if __name__ == '__main__':
    run_pytest()
    #SendEmail1(curTime)