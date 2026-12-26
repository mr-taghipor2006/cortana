
class CortanaBrain:
    """
    CortanaBrain : .هسته پردازش و مدیریت وضعیت فعال‌بودن
    """

    def __init__(self, memory_limit=5):  #ساخت هویت، وضعیت و حافظه
        self.name = "Cortana"
        self.is_active = True
        self.memory = []
        self.memory_limit = memory_limit

    def get_identity(self): #اعلام هویت
        return f"I am {self.name}."

    def think(self, message): #دریافت و ذخیره پیام
        if not self.is_active:
            return "Cortana is currently inactive."

        self.memory.append(message)
        if len(self.memory) > self.memory_limit:
            self.memory.pop(0)

        return f"You said: {message}"
    
    def get_memory(self): #خواندن حافظه
        return self.memory

    def clear_memory(self): #پاک کردن حافظه
        self.memory.clear()
        return "Cortana memory has been cleared."

    def deactivate(self): #غیرفعال کردن
        self.is_active = False
        return "Cortana has been deactivated."
    
    def activate(self): #فعال کردن مجدد
        self.is_active = True
        return "Cortana has been activated."