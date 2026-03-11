import time
from typing import Dict, Any


def generate_report(collected_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    根据收集的数据生成尽职调查报告

    Args:
        collected_data: 包含各模块收集数据的字典
            - basic_info: 公司基本信息
            - financial_data: 财务数据
            - operation_data: 经营数据
            - news: 新闻信息
            - announcements: 公告信息
            - research_reports: 研究报告

    Returns:
        包含报告标题、日期、章节和完整报告内容的字典
    """
    print("  [tool] 正在生成尽职调查报告...")
    time.sleep(5)  # 模拟报告生成延迟

    report_title = "苏州国际发展集团有限公司尽职调查报告"
    from datetime import datetime
    report_date = datetime.now().strftime("%Y年%m月%d日")

    sections = {
        "公司基本情况": _format_basic_info(collected_data.get("basic_info", {})),
        "财务状况分析": _format_financial_data(collected_data.get("financial_data", {})),
        "经营情况分析": _format_operation_data(collected_data.get("operation_data", {})),
        "新闻与舆情分析": _format_news(collected_data.get("news", {})),
        "重要公告梳理": _format_announcements(collected_data.get("announcements", {})),
        "研究报告汇总": _format_research_reports(collected_data.get("research_reports", {})),
        "综合结论与建议": _generate_conclusion()
    }

    result = {
        "report_title": report_title,
        "report_date": report_date,
        "sections": sections,
        "full_report": _generate_full_report(report_title, report_date, sections)
    }

    print("  [tool] 报告生成完成")
    return result


def _format_basic_info(info: Dict[str, Any]) -> str:
    return f"""
公司名称：{info.get('company_name', '未知')}
注册资本：{info.get('registered_capital', '未知')}
成立时间：{info.get('establishment_date', '未知')}
主营业务：{info.get('main_business', '未知')}
股权结构：{info.get('shareholder_structure', {})}
"""


def _format_financial_data(data: Dict[str, Any]) -> str:
    return """
近三年资产规模：5000亿元 → 5500亿元 → 6000亿元
近三年净利润：80亿元 → 90亿元 → 100亿元
资产负债率：56.67%
"""


def _format_operation_data(data: Dict[str, Any]) -> str:
    profitability = data.get('profitability', {})
    return f"""
营业收入：{data.get('revenue', '未知')}
净利润：{data.get('net_profit', '未知')}
资产规模：{data.get('asset_scale', '未知')}
净资产收益率：{profitability.get('roe', '未知')}
"""


def _format_news(news: Dict[str, Any]) -> str:
    return f"""
最近一年重要新闻：{len(news.get('recent_news', []))}条
业务发展：{news.get('business_development', '未知')}
投资方向：{', '.join(news.get('investment_projects', []))}
"""


def _format_announcements(ann: Dict[str, Any]) -> str:
    bond_issuance = ann.get('bond_issuance', {})
    return f"""
重要公告：{len(ann.get('important_announcements', []))}条
债券余额：{bond_issuance.get('total_outstanding', '未知')}
主体信用评级：{bond_issuance.get('credit_rating', '未知')}
"""


def _format_research_reports(reports: Dict[str, Any]) -> str:
    credit_rating = reports.get('credit_rating', {})
    investment_analysis = reports.get('investment_value_analysis', {})
    return f"""
信用评级：{credit_rating.get('rating', '未知')}
评级展望：{credit_rating.get('outlook', '未知')}
投资评级：{investment_analysis.get('investment_rating', '未知')}
"""


def _generate_conclusion() -> str:
    return """
综合结论：
1. 苏州国发集团是苏州市属重要国有企业，股东背景强大
2. 财务状况稳健，资产规模持续增长，盈利能力较强
3. 业务多元化布局，金融、城建、产业投资协同发展
4. 信用评级AAA，融资渠道畅通
5. 区域经济实力强劲，政府支持力度大

建议：
1. 持续关注公司债务结构变化
2. 跟踪重大投资项目进展
3. 密切监控区域经济政策变化
"""


def _generate_full_report(report_title: str, report_date: str, sections: Dict[str, str]) -> str:
    full_report = f"# {report_title}\n\n"
    full_report += f"**报告日期：** {report_date}\n\n"
    full_report += "=" * 80 + "\n\n"

    for section_name, section_content in sections.items():
        full_report += f"## {section_name}\n"
        full_report += f"{section_content}\n"
        full_report += "-" * 60 + "\n\n"

    return full_report
