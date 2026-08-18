"""Lab 1 學員練習區：完成下面兩個 TODO 測試（步驟見 labs/lab1-testing/README.md）。

提示：參考 tests/test_service.py 的寫法。可以請 AI 引導你，
但先自己想清楚 Arrange（準備資料）→ Act（呼叫）→ Assert（驗證）三段。
"""
import pytest

from app.service import OrderRuleError, validate_business_rules


def make_order(**overrides):
    item = {
        "name": "珍珠奶茶",
        "size": "M",
        "sweetness": 50,
        "ice": "少冰",
        "toppings": [],
        "quantity": 1,
    }
    item.update(overrides)
    return {"status": "ok", "items": [item]}


def test_quantity_over_limit_rejected():
    # Arrange
    order = make_order(quantity=11)
    # Act / Assert
    with pytest.raises(OrderRuleError, match="10"):
        validate_business_rules(order)


def test_pure_tea_with_pudding_rejected():
    # Arrange
    order = make_order(name="四季春茶", toppings=["布丁"])
    # Act / Assert
    with pytest.raises(OrderRuleError, match="布丁"):
        validate_business_rules(order)
