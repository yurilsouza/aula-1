class pessoa: 
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        
    def apresentar(self):
        print(f"ola, meu nome é {self.nome} e tenho {self.idade} anos.")
p1 = pessoa ("uelinton", 41)
p2 = pessoa ("yuri", 18)
p3 = pessoa ("adriana", 40)
p4 = pessoa ("marcus", 19)
p5 = pessoa ("henry", 18)
print (vars(p5))
print (p4.nome)
print (p4.idade)  
#nome = input(" digite seu nome: ")
#idade = int(input(" digite sua idade: "))

