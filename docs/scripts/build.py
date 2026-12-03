#!/usr/bin/env python3
"""把 data/*.csv 转成 docs/data.json（Pages 只发 docs/，页面读 data.json）。
用法：python3 docs/scripts/build.py [--repo https://github.com/<用户>/<仓库>]
不改 data/，只读。"""
import csv, json, sys, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "docs" / "data.json"


def read(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def num(s):
    """'43' -> 43.0；'约15' -> 15.0；'<1'、空 -> None（不画图用，表里仍显示原文）。"""
    s = s.replace("约", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def cell(text, prev=None):
    """visibility 的一格：拆成 level(yes/no/part) + 简短词 + 说明。"""
    if text.startswith("同上") and prev:
        return dict(prev, same_as_above=True)
    if text.startswith("是"):
        level, word = "yes", "是"
    elif text.startswith("否"):
        level, word = "no", "否"
    elif text.startswith("部分"):
        level, word = "part", "部分"
    else:  # 例如「2026年起多数平台看不到……」：说法不一，按部分处理
        level, word = "part", "说法不一"
    detail = text
    for p in ("是", "否", "部分"):
        if text.startswith(p):
            detail = text[len(p):].strip("（）() ")
            break
    return {"level": level, "word": word, "detail": detail}


def main():
    repo = "REPO_URL"
    if "--repo" in sys.argv:
        repo = sys.argv[sys.argv.index("--repo") + 1].rstrip("/")

    vis = []
    for r in read("visibility.csv"):
        prev = vis[-1]["rider"] if vis else None
        vis.append({
            "number": r["number"],
            "customer": cell(r["customer_sees"]),
            "merchant": cell(r["merchant_sees"]),
            "rider": cell(r["rider_sees"], prev),
            "note": r["note"],
        })

    orders = []
    for r in read("orders.csv"):
        g = r["grade"]
        orders.append({
            **r,
            "grade_tag": "三边对上" if g.startswith(("三边", "可核")) else ("有截图" if "截图" in r["source_type"] else "口述"),
            "n_price": num(r["order_price"]),
            "n_user_delivery": num(r["user_paid_delivery"]),
            "n_merchant_charged": num(r["merchant_charged_total"]),
            "n_shown_rider": num(r["merchant_shown_rider_fee"]),
            "n_rider_income": num(r["rider_income"]),
        })

    # 成对图：只收两个数都有的行
    pairs = []
    for o in orders:
        if o["n_rider_income"] is None:
            continue
        if o["n_merchant_charged"] is not None:
            pairs.append({"id": o["id"], "kind": "商家被扣 vs 骑手到手",
                          "a_label": "商家被扣", "a": o["n_merchant_charged"],
                          "b": o["n_rider_income"], "note": o["note"]})
        if o["n_shown_rider"] is not None:
            pairs.append({"id": o["id"], "kind": "小票标给骑手 vs 骑手到手",
                          "a_label": "小票标给骑手", "a": o["n_shown_rider"],
                          "b": o["n_rider_income"], "note": o["note"]})

    sources = []
    for r in read("sources.csv"):
        missing = r["type"] == "没找到"
        status = "没找到" if missing else r["checked"].split("；")[0]
        detail = r["checked"] if missing else "；".join(r["checked"].split("；")[1:])
        url = r["url"] if r["url"].startswith(("http://", "https://")) else ""
        sources.append({**r, "status": status, "status_detail": detail,
                        "missing": missing, "url": url})

    out = {"built": datetime.date.today().isoformat(), "repo_url": repo,
           "visibility": vis, "orders": orders, "pairs": pairs, "sources": sources}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {OUT}: {len(vis)} visibility, {len(orders)} orders, "
          f"{len(pairs)} pairs, {len(sources)} sources")


if __name__ == "__main__":
    main()
