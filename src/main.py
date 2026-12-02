# 主程序：运行这个文件就能跑

import os

import requests

from config import HEADERS, TIMEOUT, URL
from utils import save_raw_json, save_result_csv

# 项目根目录（src 的上一层）
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")


def fetch():
    """发请求，拿原始数据"""
    resp = requests.get(URL, headers=HEADERS, timeout=TIMEOUT)
    resp.raise_for_status()
    return resp.json()


def parse(raw):
    """把原始数据抽成一行一行的字典，写你自己的提取逻辑"""
    rows = []
    # 示例：
    # rows.append({"name": raw.get("name"), "value": raw.get("value")})
    return rows


def main():
    raw = fetch()
    save_raw_json(raw, os.path.join(DATA_DIR, "raw.json"))

    rows = parse(raw)
    save_result_csv(rows, os.path.join(OUTPUT_DIR, "result.csv"))

    print(f"跑完了，原始数据在 data/raw.json，结果 {len(rows)} 行")


if __name__ == "__main__":
    main()
