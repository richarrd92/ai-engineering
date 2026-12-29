from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class Loan(BaseModel):
    id: str
    borrower: str
    amount: int = Field(gt=0)               # like @Positive
    status: Literal["active", "closed"] = "active"
    notes: str | None = None                # optional because it has a default

def main() -> None:
    raw = '{"id": "L1", "borrower": "Acme", "amount": "250000"}'
    loan = Loan.model_validate_json(raw)    # JSON string to typed object
    print(loan.amount + 1)                  # 250001, now a real int
    print(loan.model_dump())                # back to a dict

    try:
        Loan(id="L2", borrower="Birch", amount=-5, status="late")
    except ValidationError as e:
        for err in e.errors():              # reports every problem at once
            print(err["loc"], err["msg"])   # amount and status both fail

if __name__ == "__main__":
    main()