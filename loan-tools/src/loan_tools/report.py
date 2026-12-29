from loan_tools.storage import load_loans, save_loans

def main():
    save_loans("loans.json", [{"id": "L1", "amount": 250_000}])
    loans = load_loans("loans.json")
    print(sum(loan["amount"] for loan in loans))   # 250000

if __name__ == "__main__":   # true when run directly, false when imported
    main()