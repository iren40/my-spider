# my-spider

一个最简单的爬虫项目骨架：发请求 → 存原始数据 → 提取结果。

## 目录说明

```
my-spider/
├── src/          # 代码
│   ├── main.py    # 主入口，运行这个
│   ├── config.py  # 配置：网址、请求头、超时
│   └── utils.py   # 工具函数：存 json、存 csv
├── data/         # 原始数据（自动生成）
├── output/       # 结果表格（自动生成）
└── venv/         # 虚拟环境，不上传
```

## 怎么跑

1. 激活虚拟环境

```powershell
venv\Scripts\activate
```

2. 安装依赖

```powershell
pip install -r requirements.txt
```

3. 运行

```powershell
python src/main.py
```

## 改哪里

- 换目标网址 → 改 `src/config.py` 里的 `URL`
- 改写提取逻辑 → 改 `src/main.py` 里的 `parse()` 函数
