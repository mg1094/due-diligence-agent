import time
from .base_module import BaseModule

class BasicInfoModule(BaseModule):
    def __init__(self):
        super().__init__("查询苏州国发集团基本信息")
    
    def _run(self):
        time.sleep(12)
        self.result = {
            "company_name": "苏州国际发展集团有限公司",
            "registered_capital": "1000000万元",
            "establishment_date": "1995年8月",
            "main_business": "金融投资、城市建设、产业投资",
            "shareholder_structure": {
                "控股股东": "苏州市人民政府国有资产监督管理委员会",
                "持股比例": "100%"
            }
        }
