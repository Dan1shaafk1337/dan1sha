class Duck:
    
    #anyone class have requied method -constructor
    #if his method not determined -used constructor by default
    #эти перемеенные (атриьуты)обьявляются через self .даже если обьявит их здесь ,обращение к ним осуществояется через self 
    name="None"
    age = 0 
    #явная реализация конструктора 
    #у этой функции специаллноое имя 
    #В качестве параметра всегда указывается self
    def __init__(self, i_name,i_age:int):
        #self-это обращение к атрибуту(переменной)обьекта
        #Он существует только внутри класса 
        self.spicies="Waterswim Bird"
        self.name=i_name
        self.age=i_age
    #метод-функция внутри класса
    def quack(self):
        print("Quack!")
#Конкретная 'утка" -обьект<к которому присвоена переменная    
ScrougeMc = Duck("Scrouge",12)
print (ScrougeMc.name,ScrougeMc.age,ScrougeMc.spicies)
ScrougeMc.quack()
ScrougeMc.quack()
ScrougeMc.quack()
ScrougeMc.quack()