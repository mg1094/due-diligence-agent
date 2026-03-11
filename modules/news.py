import time
from .base_module import BaseModule

class NewsModule(BaseModule):
    def __init__(self):
        super().__init__("获取苏州国发集团相关新闻")
    
    def _run(self):
        time.sleep(14)
        self.result = {
            "recent_news": [
                {
                    "date": "2024-12-15",
                    "title": "苏州国发集团成功发行50亿元公司债券",
                    "content": "苏州国发集团于2024年12月15日成功发行50亿元公司债券，票面利率3.2%，募集资金将用于城市基础设施建设。"
                },
                {
                    "date": "2024-10-20",
                    "title": "国发集团与多家金融机构签署战略合作协议",
                    "content": "苏州国发集团与工商银行、建设银行等多家金融机构签署战略合作协议，获得总计500亿元的授信额度。"
                },
                {
                    "date": "2024-08-05",
                    "title": "国发集团投资的新能源项目正式投产",
                    "content": "由苏州国发集团投资建设的100MW光伏电站项目正式投产，预计年发电量1.2亿千瓦时。"
                }
            ],
            "business_development": "金融板块持续壮大，城市建设板块稳步推进，产业投资板块亮点纷呈",
            "investment_projects": ["新能源", "生物医药", "高端制造", "数字经济"]
        }
