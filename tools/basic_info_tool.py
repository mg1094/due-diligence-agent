import time
from typing import Dict, Any


def get_basic_info(company_name: str = "苏州国际发展集团有限公司") -> Dict[str, Any]:
    """
    获取公司基本信息

    Args:
        company_name: 公司名称，默认为"苏州国际发展集团有限公司"

    Returns:
        包含公司基本信息的字典
    """
    print(f"  [tool] 正在查询 {company_name} 的基本信息...")
    time.sleep(3)  # 模拟API调用延迟

    result = {
        "company_name": "苏州国际发展集团有限公司",
        "registered_capital": "1000000万元",
        "establishment_date": "1995年8月",
        "main_business": "金融投资、城市建设、产业投资",
        "shareholder_structure": {
            "控股股东": "苏州市人民政府国有资产监督管理委员会",
            "持股比例": "100%"
        }
    }

    print(f"  [tool] 基本信息查询完成")
    return result
