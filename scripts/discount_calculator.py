def calculate_discount(
    price: float,
    discount_percent: float,
    promo_flat: float = 0.0
) -> float:
    """
    Калькулятор финальной цены со скидками

    Args:
        price: исходная цена товара
        discount_percent: процент скидки (например, 15 для 15%)
        promo_flat: фиксированная скидка от промокода

    Returns:
        финальная цена (не меньше 0)
    """
    discount_amount = price * (discount_percent / 100.0)
    final_price = price - discount_amount - promo_flat

    # Защита от отрицательной цены
    return max(round(final_price, 2), 0.0)


def main():
    """CLI интерфейс для калькулятора"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Калькулятор скидки с учётом промокода"
    )
    parser.add_argument(
        "--price",
        type=float,
        required=True,
        help="Исходная цена товара"
    )
    parser.add_argument(
        "--discount",
        type=float,
        required=True,
        help="Скидка в процентах"
    )
    parser.add_argument(
        "--promo",
        type=float,
        default=0.0,
        help="Промокод (фиксированная скидка)"
    )

    args = parser.parse_args()

    result = calculate_discount(args.price, args.discount, args.promo)

    print(f"Initial price: {args.price} RUB")
    print(f"Discount: {args.discount}%")
    if args.promo > 0:
        print(f"Promo code: -{args.promo} RUB")
    print("-" * 30)
    print(f"Final price: {result} RUB")


if __name__ == "__main__":
    main()

