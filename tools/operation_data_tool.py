import time
from typing import Dict, Any


def get_operation_data(company_name: str = "苏州国际发展集团有限公司") -> Dict[str, Any]:
    """
    获取公司经营数据

    Args:
        company_name: 公司名称，默认为"苏州国际发展集团有限公司"

    Returns:
        包含营收、利润、资产规模、盈利能力等经营数据的字典
    """
    print(f"  [tool] 正在查询 {company_name} 的经营数据...")
    time.sleep(4)  # 模拟API调用延迟

    result = {
        "revenue": "600亿元",
        "net_profit": "100亿元",
        "asset_scale": "6000亿元",
        "liability_status": {
            "total_liabilities": "3400亿元",
            "liability_ratio": "56.67%"
        },
        "profitability": {
            "roe": "15.38%",
            "roa": "1.67%",
            "operating_margin": "16.67%"
        }
    }

    print(f"  [tool] 经营数据查询完成")
    return result
