# 工具函数：保存文件这类重复动作，统一放这里

import csv
import json
import os


def save_raw_json(data, path):
    """把接口返回的原始数据原样存到 data 目录"""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"原始数据已保存：{path}")


def save_result_csv(rows, path):
    """把整理好的结果存成 csv，放到 output 目录"""
    if not rows:
        print("没有结果数据，跳过 csv 保存")
        return
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"结果已保存：{path}")
