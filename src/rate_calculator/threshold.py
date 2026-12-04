# -*- coding: utf-8 -*-
"""双阈值防错：±10%（实时）/ ±25%（兜底）"""
def get_threshold(api_mode):
    return 10 if api_mode == "实时中间价" else 25
def check_deviation(bank_rate, ref_rate, api_mode="实时中间价"):
    threshold = get_threshold(api_mode)
    deviation = abs(bank_rate - ref_rate) / ref_rate * 100
    if deviation <= threshold:
        return "green", deviation, threshold
    else:
        return "red", deviation, threshold
