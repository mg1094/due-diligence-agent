import time
from .base_module import BaseModule

class FinancialDataModule(BaseModule):
    def __init__(self):
        super().__init__("查询苏州国发集团财务数据")
    
    def _run(self):
        time.sleep(16)
        self.result = {
            "balance_sheet": {
                "2022": {"total_assets": "5000亿元", "total_liabilities": "3000亿元", "net_assets": "2000亿元"},
                "2023": {"total_assets": "5500亿元", "total_liabilities": "3200亿元", "net_assets": "2300亿元"},
                "2024": {"total_assets": "6000亿元", "total_liabilities": "3400亿元", "net_assets": "2600亿元"}
            },
            "income_statement": {
                "2022": {"revenue": "500亿元", "net_profit": "80亿元"},
                "2023": {"revenue": "550亿元", "net_profit": "90亿元"},
                "2024": {"revenue": "600亿元", "net_profit": "100亿元"}
            },
            "cash_flow": {
                "2022": {"operating_cash_flow": "100亿元", "investing_cash_flow": "-50亿元", "financing_cash_flow": "30亿元"},
                "2023": {"operating_cash_flow": "120亿元", "investing_cash_flow": "-60亿元", "financing_cash_flow": "40亿元"},
                "2024": {"operating_cash_flow": "140亿元", "investing_cash_flow": "-70亿元", "financing_cash_flow": "50亿元"}
            }
        }
