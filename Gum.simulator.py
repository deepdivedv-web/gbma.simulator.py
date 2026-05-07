
#### File 2: `gbma_simulator.py`

Extract only the GBMA_Simulator class from your Colab, without any Gemini API key or DeepDiveChat.

```python
class GBMA_Simulator:
    def __init__(self, bm=500, p=300):
        self.bm = bm
        self.p = p
        self.debt_log = []

    def allocate_weekly(self, income=450):
        family_expense = 150
        net = income - family_expense
        to_bm = int(net * 2/3)
        to_p = net - to_bm
        self.bm += to_bm
        self.p += to_p
        print(f"Weekly allocation: BM +{to_bm}, P +{to_p}")
        print(f"Balances => BM: {self.bm}, P: {self.p}")
        self.repay_debt()

    def withdraw_p(self, amount):
        if amount <= self.p:
            self.p -= amount
            print(f"Withdrew {amount} from P. P remaining: {self.p}")
        else:
            over = amount - self.p
            self.debt_log.append(over)
            self.p = 0
            print(f"Not enough P. Withdrew all P. Debt logged: {over}")

    def check_bm(self, amount):
        print(f"ACCESS DENIED. BM is untouchable. Cannot withdraw {amount}.")
        return False

    def repay_debt(self):
        while self.p > 100 and sum(self.debt_log) > 0:
            oldest = self.debt_log[0]
            pay = min(oldest, self.p - 100)
            self.p -= pay
            self.debt_log[0] -= pay
            if self.debt_log[0] <= 0:
                self.debt_log.pop(0)
            print(f"Repaid {pay} debt. Remaining debt: {sum(self.debt_log)}")
