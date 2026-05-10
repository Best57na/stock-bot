from config import STOCK_SYMBOLS
from analyzer.technical import get_stock_data
from analyzer.sentiment import analyze_sentiment
from notifier.line import send_message
from database.storage import save_report


def _build_message(tech: dict, sentiment: dict) -> str:
    vibe_map = {
        "positive": "🌟 เชิงบวก",
        "negative": "⚠️ เชิงลบ",
        "neutral": "😐 ปกติ",
    }
    signal_emoji = {"BUY": "📈", "SELL": "📉", "WAIT": "⏳"}

    news_lines = "\n".join(
        f"{'✅' if h['sentiment'] == 'positive' else '❌' if h['sentiment'] == 'negative' else '⚪'} {h['title'][:50]}"
        for h in sentiment.get("headlines", [])
    )

    return (
        f"🤖 AI Report: {tech['symbol']}\n"
        f"💰 ราคา: ${tech['price']:.2f}\n"
        f"{signal_emoji.get(tech['signal'], '❓')} สัญญาณ: {tech['signal']} ({tech['signal_detail']})\n"
        f"📰 ข่าว: {vibe_map.get(sentiment['overall'], '😐 ปกติ')}\n"
        f"💬 {sentiment['summary']}\n"
        f"------------------\n"
        f"{news_lines}"
    )


def run():
    for symbol in STOCK_SYMBOLS:
        symbol = symbol.strip().upper()
        print(f"[{symbol}] กำลังดึงข้อมูล...")

        tech = get_stock_data(symbol)
        print(f"[{symbol}] ราคา ${tech['price']:.2f} | สัญญาณ: {tech['signal']}")

        print(f"[{symbol}] กำลังวิเคราะห์ข่าวด้วย Claude...")
        sentiment = analyze_sentiment(tech["news_titles"])

        msg = _build_message(tech, sentiment)

        if send_message(msg):
            print(f"[{symbol}] ส่ง LINE สำเร็จ ✅")
        else:
            print(f"[{symbol}] ส่ง LINE ไม่สำเร็จ ❌")

        save_report(symbol, tech["price"], tech["signal"], sentiment, msg)
        print(f"[{symbol}] บันทึกลง database แล้ว 💾")


if __name__ == "__main__":
    run()
