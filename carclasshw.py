class Cars:
    def __init__(self,color,brand,shape,size,speed,horsepower):
        self.color=color
        self.brand=brand
        self.shape=shape
        self.size=size
        self.speed=speed
        self.horsepower=horsepower
    def uses(self):
        print("Black,BMW,Blocky,Large,120mph,375Hp")
    def changesize(self,newsize):
        self.size=newsize

Lamborghini=Cars("Blue","Lamborghini","Slim","Medium","350mph","500Hp")
print(Lamborghini.size)
Lamborghini.uses()
Lamborghini.changesize("Blocky")
print(Lamborghini.size)