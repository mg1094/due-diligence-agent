import time
from typing import Dict, Any


def get_announcements(company_name: str = "苏州国际发展集团有限公司") -> Dict[str, Any]:
    """
    获取公司公告信息

    Args:
        company_name: 公司名称，默认为"苏州国际发展集团有限公司"

    Returns:
        包含重要公告、债券发行、重大事件等信息的字典
    """
    print(f"  [tool] 正在查询 {company_name} 的公告信息...")
    time.sleep(3)  # 模拟API调用延迟

    result = {
        "important_announcements": [
            {
                "date": "2024-12-20",
                "type": "债券发行",
                "title": "关于发行2024年度第五期公司债券的公告",
                "content": "本期债券发行规模50亿元，期限5年，票面利率3.2%。"
            },
            {
                "date": "2024-11-10",
                "type": "重大事项",
                "title": "关于变更公司董事的公告",
                "content": "经股东大会审议通过，任命张三先生为公司董事。"
            },
            {
                "date": "2024-09-30",
                "type": "财务报告",
                "title": "2024年第三季度财务报告",
                "content": "前三季度实现营业收入450亿元，净利润75亿元。"
            }
        ],
        "bond_issuance": {
            "total_outstanding": "500亿元",
            "latest_issue": "2024-12-15",
            "credit_rating": "AAA"
        },
        "major_events": ["战略重组", "重大投资", "人事变动"]
    }

    print(f"  [tool] 公告信息查询完成")
    return result
