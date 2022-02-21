# -*- coding: utf-8 -*-
from base.base_log import Log




def _raise_exception(msg):
    raise AssertionError(msg)

def assert_true(condition, msg=None, logmsg=''):
    if not condition:
        _raise_exception(msg)
    else:
        Log.info("断言成功: {}".format(logmsg))

def assert_false(condition, msg=None, logmsg=''):
    if condition:
       _raise_exception(msg)
    else:
        Log.info("断言成功: {}".format(logmsg))

def assert_equals(expected,  actual,msg=None,  logmsg=''):
    assert_true(expected == actual,msg,logmsg)

def assert_not_equals( expected, actual, msg=None, logmsg=''):
    assert_true(expected != actual,msg,logmsg)



if __name__ == '__main__':
    assert_true("",logmsg="chengong ")