import json
import os
import sys
from datetime import datetime

TRACKER_FILE = "/root/.hermes/data/ea_fc_investments.json"

def load_data():
    if not os.path.exists(TRACKER_FILE):
        return {"investments": [], "stats": {"total_signals": 0, "active": 0, "wins": 0, "losses": 0, "total_net_profit_coins": 0, "win_rate_percent": 0.0}}
    with open(TRACKER_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except Exception:
            return {"investments": [], "stats": {"total_signals": 0, "active": 0, "wins": 0, "losses": 0, "total_net_profit_coins": 0, "win_rate_percent": 0.0}}

def save_data(data):
    os.makedirs(os.path.dirname(TRACKER_FILE), exist_ok=True)
    with open(TRACKER_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_investment(player_name, rating, card_type, buy_price, target_1, target_2, horizon, risk="کم", image_url=None):
    data = load_data()
    inv_id = f"INV-{len(data['investments']) + 1:03d}"
    item = {
        "id": inv_id,
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        "player_name": player_name,
        "rating": rating,
        "card_type": card_type,
        "buy_price": int(buy_price),
        "target_1": int(target_1),
        "target_2": int(target_2) if target_2 else None,
        "horizon": horizon,
        "risk": risk,
        "image_url": image_url,
        "status": "ACTIVE",
        "exit_price": None,
        "net_profit_coins": None,
        "roi_percent": None,
        "closed_at": None
    }
    data["investments"].append(item)
    data["stats"]["total_signals"] = len(data["investments"])
    data["stats"]["active"] = sum(1 for x in data["investments"] if x["status"] == "ACTIVE")
    save_data(data)
    return item

def close_investment(inv_id, actual_sell_price):
    data = load_data()
    actual_sell_price = int(actual_sell_price)
    for item in data["investments"]:
        if item["id"] == inv_id and item["status"] == "ACTIVE":
            net_revenue = int(actual_sell_price * 0.95)
            net_profit = net_revenue - item["buy_price"]
            roi = round((net_profit / item["buy_price"]) * 100, 2)
            item["status"] = "WIN" if net_profit > 0 else "LOSS"
            item["exit_price"] = actual_sell_price
            item["net_profit_coins"] = net_profit
            item["roi_percent"] = roi
            item["closed_at"] = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
            
            # Recalculate stats
            wins = sum(1 for x in data["investments"] if x["status"] == "WIN")
            losses = sum(1 for x in data["investments"] if x["status"] == "LOSS")
            closed = wins + losses
            data["stats"]["active"] = sum(1 for x in data["investments"] if x["status"] == "ACTIVE")
            data["stats"]["wins"] = wins
            data["stats"]["losses"] = losses
            data["stats"]["win_rate_percent"] = round((wins / closed * 100), 1) if closed > 0 else 0.0
            data["stats"]["total_net_profit_coins"] = sum(x["net_profit_coins"] or 0 for x in data["investments"] if x["status"] in ("WIN", "LOSS"))
            save_data(data)
            return item
    return None

def get_weekly_report():
    data = load_data()
    stats = data["stats"]
    active_items = [x for x in data["investments"] if x["status"] == "ACTIVE"]
    closed_items = [x for x in data["investments"] if x["status"] in ("WIN", "LOSS")]
    
    report = []
    report.append("📊 **کارنامه و گزارش عملکرد سرمایه‌گذاری‌ها**\n")
    report.append(f"• کل سیگنال‌ها: {stats['total_signals']}")
    report.append(f"• سیگنال‌های فعال (در حال نگهداری): {stats['active']}")
    report.append(f"• معاملات موفق (سودده): {stats['wins']}")
    report.append(f"• معاملات ناموفق (ضرر): {stats['losses']}")
    rois = [x.get("roi_percent", 0.0) for x in closed_items if x.get("roi_percent") is not None]
    avg_roi = round(sum(rois) / len(rois), 1) if rois else 0.0
    win_rois = [x["roi_percent"] for x in closed_items if x["status"] == "WIN" and x.get("roi_percent") is not None]
    avg_win_roi = round(sum(win_rois) / len(win_rois), 1) if win_rois else 0.0

    report.append(f"• نرخ موفقیت (Win Rate): {stats['win_rate_percent']}%")
    report.append(f"• میانگین بازدهی معاملات (Avg ROI): +{avg_roi}%")
    report.append(f"• میانگین بازدهی سیگنال‌های موفق: +{avg_win_roi}%")
    report.append(f"• سود پایه تک‌کارتی (Unit Profit): {stats['total_net_profit_coins']:,} کوین (مبنای ۱ عدد - سود کل شما ضرب در تعداد خرید است)\n")
    
    if active_items:
        report.append("📌 **سیگنال‌های باز در حال حاضر:**")
        for item in active_items:
            report.append(f"- `{item['player_name']}` ({item['rating']}) | ورود: {item['buy_price']:,} | تارگت ۱: {item['target_1']:,} | افق: {item['horizon']}")
        report.append("")
        
    if closed_items:
        report.append("🏁 **آخرین معاملات بسته شده:**")
        for item in closed_items[-5:]:
            emoji = "✅" if item["status"] == "WIN" else "❌"
            report.append(f"{emoji} `{item['player_name']}` | خرید: {item['buy_price']:,} | خروج: {item['exit_price']:,} | سود: {item['net_profit_coins']:,} کوین ({item['roi_percent']}%)")
            
    return "\n".join(report)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "report":
            print(get_weekly_report())
        elif sys.argv[1] == "close" and len(sys.argv) >= 4:
            inv_id = sys.argv[2]
            price = int(sys.argv[3])
            res = close_investment(inv_id, price)
            print(f"Closed {inv_id}: {res}")
        elif sys.argv[1] == "add" and len(sys.argv) >= 9:
            p_name = sys.argv[2]
            rating = int(sys.argv[3])
            c_type = sys.argv[4]
            buy_price = int(sys.argv[5])
            t1 = int(sys.argv[6])
            t2 = int(sys.argv[7]) if sys.argv[7] != "None" else None
            horizon = sys.argv[8]
            risk = sys.argv[9] if len(sys.argv) > 9 else "کم"
            img = sys.argv[10] if len(sys.argv) > 10 else None
            res = add_investment(p_name, rating, c_type, buy_price, t1, t2, horizon, risk, img)
            print(f"Added {res['id']}: {res['player_name']}")
