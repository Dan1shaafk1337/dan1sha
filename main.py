# ключевое слово- далее имя класса
class Duck:

    """
    у каждого класса есть обязательный метод - конструктор
    если метод не определен явно - используется конструктор
    по умолчанию
    """
    """
    Эти переменный (артибуты) объявляются через self.
    Даже если объявить их здесь, обращение к ним осуществляется
    через self.
    name='None'
    age=0
    """
    i=0
    # явная реализация конструктора.
    # У этой функции специальное имя.
    # В качесвте параметров всегда указываестя self
    def __init__(self,i_name:str, i_age:int):
        # self - обращение к атрибуту(переменной) объекта
        # Он существует только внутри класса
        self.species="Waterswim Bird"
        self.name=i_name
        self.age=i_age
    # обращение к глобальной переменной объекта класса(ГПОК) по имени класса
        Duck.i+=1

    # метод - функцтя внутри класса
    def quack(self):
        print('Niga')

# Конкретная "утка" - объект, к которому присвоена переменная
#ScrougeMC = Duck("Scrouge",50)
#print(ScrougeMC.name,ScrougeMC.age,ScrougeMC.spicies,ScrougeMC.i)
#ScrougeMC.quack()
#print(ScrougeMC.i)
#EnderVasyaMC=Duck("EnderVasya",16)
#print(ScrougeMC.i)

#в скобках можно указать имя другого класса - так мы унаследуем его атрибуты и методы
class RubberDuck(Duck):
   
    def __init__(self,i_name,i_age):
        # функция super() нужен для обращения к методу родителя
        super().__init__(i_name,0)
        self.species='Toy Rubber Duck'
        self.flate=100

    # Перераспрделение метода
    def quack(self):
        print("Bomboclat!")

    def deflate(self):
        strenghtDeflate=int(input())
        print(f"Вы сжали утку на {strenghtDeflate}%")
        self.flate-=strenghtDeflate

    def inflate(self):
        pass

scebobMC=RubberDuck('Skebob',1)
print(scebobMC.name, scebobMC.age)
scebobMC.quack()