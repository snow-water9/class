class water_dryer:
    def __init__(self,brand,function,capacity,time):
        self.brand=brand
        self.function=function
        self.capacity=capacity
        self.time=time
        

class first_person(water_dryer):
    def __init__(self):
        self.name="小花"
        self.sex="girl"
        self.brand="meidi"
        self.function="快洗"
    def movement(self):
        return"打开洗衣机门,放入衣服和洗衣液,关闭洗衣机门"
        return 0
    def display_info(self):
        print(f"{self.sex},{self.name},使用{self.brand}洗衣机,{self.movement()},按下{self.function}")  

class second_person(water_dryer):
    def __init__(self):
        self.name="小明"
        self.sex="boy"
        self.brand="haier"
        self.function="柔洗"
    
    def movement(self):                                    
        return"打开洗衣机门,放入衣服,消毒水和洗衣液,关闭洗衣机门"
        return 0
    def display_info(self):                                                                          
        print(f"{self.sex},{self.name},使用{self.brand}洗衣机,{self.movement()},按下{self.function}")  

if __name__ == "__main__":
    first_person1=first_person()
    second_person2=second_person()
    first_person1.display_info()
    second_person2.display_info()