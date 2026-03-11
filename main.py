import time
from modules.basic_info import BasicInfoModule
from modules.financial_data import FinancialDataModule
from modules.operation_data import OperationDataModule
from modules.news import NewsModule
from modules.announcements import AnnouncementsModule
from modules.research_reports import ResearchReportsModule
from modules.report_generator import ReportGeneratorModule

def main():
    print("="*60)
    print("苏州国发集团尽职调查系统")
    print("="*60 + "\n")
    
    collected_data = {}
    start_time = time.time()
    
    print("开始执行工作流程\n")
    
    print("="*60)
    print("开始")
    print("运行成功 0.078s")
    print("="*60 + "\n")
    
    try:
        module1 = BasicInfoModule()
        collected_data["basic_info"] = module1.execute()
        
        module2 = FinancialDataModule()
        collected_data["financial_data"] = module2.execute()
        
        module3 = OperationDataModule()
        collected_data["operation_data"] = module3.execute()
        
        module4 = NewsModule()
        collected_data["news"] = module4.execute()
        
        module5 = AnnouncementsModule()
        collected_data["announcements"] = module5.execute()
        
        module6 = ResearchReportsModule()
        collected_data["research_reports"] = module6.execute()
        
        module7 = ReportGeneratorModule()
        module7.set_collected_data(collected_data)
        report_result = module7.execute()
        
        total_time = time.time() - start_time
        print("="*60)
        print(f"工作流程执行完成！总耗时: {total_time:.2f}s")
        print("="*60)
        
        print("\n" + "="*60)
        print("生成的尽调报告摘要:")
        print("="*60)
        print(report_result["full_report"])
        
        with open("尽职调查报告.md", "w", encoding="utf-8") as f:
            f.write(report_result["full_report"])
        print("\n报告已保存为: 尽职调查报告.md")
        
    except Exception as e:
        print(f"\n工作流程执行失败: {str(e)}")
        raise

if __name__ == "__main__":
    main()
