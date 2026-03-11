import time
from abc import ABC, abstractmethod

class BaseModule(ABC):
    def __init__(self, name):
        self.name = name
        self.result = {}
    
    def execute(self):
        print(f"{'='*50}")
        print(f"开始执行: {self.name}")
        start_time = time.time()
        
        try:
            self._run()
            elapsed = time.time() - start_time
            print(f"执行成功: {self.name} ({elapsed:.3f}s)")
            print(f"{'='*50}\n")
            return self.result
        except Exception as e:
            elapsed = time.time() - start_time
            print(f"执行失败: {self.name} - {str(e)}")
            print(f"{'='*50}\n")
            raise
    
    @abstractmethod
    def _run(self):
        pass
