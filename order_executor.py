# 📄 order_executor.py — 실전 주문 실행

def execute_order(exchange, symbol, side, amount, price=None, mode="test"):
    try:
        if mode == "test":
            return {
                "status": "TEST",
                "side": side,
                "amount": amount,
                "price": price,
                "message": "테스트 모드 - 주문 미실행"
            }

        if price:
            order = exchange.create_limit_order(symbol, side, amount, price)
        else:
            order = exchange.create_market_order(symbol, side, amount)

        return {
            "status": "LIVE",
            "order_id": order.get("id"),
            "side": side,
            "amount": amount,
            "price": order.get("price"),
            "message": "실전 주문 실행 완료"
        }

    except Exception as e:
        return {
            "status": "ERROR",
            "message": f"❌ 주문 실패: {e}"
        }