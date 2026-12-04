# -*- coding: utf-8 -*-
"""生涯规划罗盘：年级适龄分割（8月16日分割）"""
def get_grade_range(grade):
    ranges = {
        "初一": [2013, 2014], "初二": [2012, 2013], "初三": [2011, 2012],
        "高一": [2010, 2011], "高二": [2009, 2010], "高三应届": [2008, 2009],
        "高三复读": [2005, 2008], "大一": [2004, 2008],
    }
    return ranges.get(grade)
def verify_grade(birth_year, grade):
    r = get_grade_range(grade)
    if not r: return True, ""
    if birth_year < r[0]: return False, "年龄偏小，可能存在跳级情况"
    elif birth_year > r[1]: return False, "年龄偏大，可能存在留级情况"
    return True, "年级与出生日期匹配"
