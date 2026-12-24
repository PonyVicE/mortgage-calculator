import argparse

from mortgage import monthly_payment, overpayment, total_payment, years_to_months


def main():
    parser = argparse.ArgumentParser(description="Калькулятор ипотеки")
    parser.add_argument("--amount", type=float, required=True,
                        help="Сумма кредита")
    parser.add_argument("--rate", type=float, required=True,
                        help="Годовая ставка, %%")
    parser.add_argument("--years", type=float, required=True,
                        help="Срок, лет")
    args = parser.parse_args()

    months = years_to_months(args.years)
    monthly = monthly_payment(args.amount, args.rate, args.years)
    total = total_payment(args.amount, args.rate, args.years)
    over = overpayment(args.amount, args.rate, args.years)
    
    print(f"Months: {months}")
    print(f"Ежемесячный платёж: "
          f"{monthly_payment(args.amount, args.rate, args.years):.2f}")
    print(f"Общая сумма выплат: "
          f"{total_payment(args.amount, args.rate, args.years):.2f}")
    print(f"Переплата: "
          f"{overpayment(args.amount, args.rate, args.years):.2f}")


if __name__ == "__main__":
    main()
