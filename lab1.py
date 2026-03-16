# a=int(input()) #input returneaza string si trebuie convertit la int pentru a putea face operatii matematice
# print(a+5)

# / este operatorul de impartire cu tot cu rest, iar // este operatorul de impartire intreaga
# Ex: 5/2=2.5, 5//2=2

# * este operatorul de inmultire, iar ** este operatorul de ridicare la putere
# Ex: 2*3=6, 2**3=8

# STRING - imutabila, ordonata, indexata, permite duplicate
s1="python"

print(s1[0]) #accesam primul caracter al stringului, care este 'p'

#[start:stop:step] este sintaxa pentru slicing, unde start este indexul de inceput, 
#stop este indexul de sfarsit (exclusiv adica nu este inclus in rezultat) 
#si step este pasul

print(s1[0:4:2]) #accesam caracterele de la indexul 0 la 4 cu un pas de 2, adica 'p' si 'h'
print(s1[::2]) #accesam toate caracterele cu un pas de 2, adica 'p', 't' si 'o'
print(s1[::-1]) #accesam toate caracterele in ordine inversa, adica 'nohtyp'
print(s1[-1]) #accesam ultimul caracter al stringului, care este 'n'
print(s1[::1]) #accesam toate caracterele cu un pas de 1, adica 'python'

user=input("Introdu numele de utilizator: ")
password=input("Introdu parola: ")

print("Salut,", user, "parola ta este", len(password)* "*", "si are", len(password), "caractere") 

# LIST - mutabila, ordonata, indexata, permite duplicate
l1=[1,'a',2.5,True] #o lista poate contine elemente de tipuri diferite
print(l1[::-1]) #accesam toate elementele listei in ordine inversa, adica [True, 'a', 2.5, 1]
#packing si unpacking
a=l1[0]
b=l1[1]

a,b,*rest = l1 #unpacking - atribuim fiecare element al listei unei variabile
print("Restul elementelor:", rest) #rest va contine toate elementele care nu au fost atribuite variabilelor a si b, adica ['a', True]

added_list = l1 + [3,4,5] #adaugam o alta lista la lista existenta
print("Lista rezultata dupa add:", added_list) #afisam lista rezultata, care este [1, 2.5, 'a', True, 3, 4, 5]

appended_list = l1.copy() #creem o copie a listei originale pentru a nu o modifica
appended_list.append(6) #adaugam un element la sfarsitul listei
print("Lista rezultata dupa append:", appended_list) #afisam lista rezultata, care este [1, 2.5, 'a', True, 6]

l2=[3,1,4,2]
l2.sort() 
print("Lista sortata:", l2)
l2.reverse() #inversam ordinea elementelor din lista
print("Lista inversata:", l2)

sorted_l2 = sorted(l2) 
print("Lista sortata cu sorted:", sorted_l2) #afisam lista sortata, care este [1, 2, 3, 4]


l1.sort(key=str) #sortam lista l1 dupa tipul elementelor, astfel incat numerele sa fie sortate inaintea stringurilor si booleanilor
print("Lista l1 sortata dupa tip:", l1)

sorted_l1 = sorted(l1, key=str) #sortam lista l1 dupa tipul elementelor, dar nu modificam lista originala
print("Lista l1 sortata dupa tip cu sorted:", sorted_l1) #afisam

l3=[1,2,3,4,5]
print(l3.sort()) #sortarea unei liste returneaza None, deoarece modifica lista originala si nu returneaza o noua lista

# MATRIX - lista de liste
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix) #accesam elementul de pe prima linie si a doua coloana, care este 2

# TUPLE - imutabila, ordonata, indexata, permite duplicate 
# folosita pentru a stoca date care nu trebuie modificate, cum ar fi coordonatele unui punct sau datele unei persoane
# accesarea e mai rapida decat la lista, dar nu putem modifica elementele dupa ce au fost create
t1=(1,2.5,'a',True) #o tupla poate contine elemente de tipuri diferite
added_tuple = t1 + (3,4,5) #adaugam o alta tupla la tupla existenta
print("Tupla rezultata dupa add:", added_tuple) #afisam tupla rezultata, care este (1, 2.5, 'a', True, 3, 4, 5)

t2=list(t1) #convertim tupla in lista pentru a putea modifica elementele
print("Tupla convertita in lista:", t2) #afisam lista rezultata, care este [1, 2.5, 'a', True]
print("-------------------------------------------------------------------------------")

# SET - mutabila, neordonata, neindexata, nu permite duplicate
s1={1,'a',3,False,5,5} #un set poate contine elemente de tipuri diferite, dar nu poate contine duplicate(5 apare de doua ori, dar va fi stocat o singura data)
print("Setul", s1) #afisam setul rezultat, care este {1, 'a', 3, False, 5}

s1=set(l1) #convertim lista l1 in set pentru a elimina duplicatele
print("Setul rezultat dupa convertirea listei l1:", s1) #afisam setul rezultat, dar se pierde ordinea
l1=list(s1) #convertim setul inapoi in lista pentru a putea accesa elementele dupa index
print("Lista rezultata dupa convertirea setului s1:", l1) #afisam lista rezultata, dar se pierde ordinea


s2={3,4,5,6}
s3={5,6,7,8}
intersection = s2.intersection(s3) #calculam intersectia dintre cele doua seturi
print("Intersectia dintre s2 si s3:", intersection) #afisam intersectia
union = s2.union(s3) #calculam reuniunea dintre cele doua seturi
print("Reuniunea dintre s2 si s3:", union) #afisam reuniunea
difference = s2.difference(s3) #calculam diferenta dintre cele doua seturi
print("Diferenta dintre s2 si s3:", difference) #afisam diferenta
symmetric_difference = s2.symmetric_difference(s3) #calculam diferenta simetrica dintre cele doua seturi
print("Diferenta simetrica dintre s2 si s3:", symmetric_difference) #afisam diferenta simetrica
subset = s2.issubset(s3) #verificam daca s2 este submultime a lui s3
print("s2 este submultime a lui s3?", subset) #afisam rezultatul verificarii
superset = s2.issuperset(s3) #verificam daca s2 este supramultime a lui s3
print("s2 este supramultime a lui s3?", superset) #afisam rezultatul verificarii
isdisjoint = s2.isdisjoint(s3) #verificam daca s2 si s3 nu au elemente comune
print("s2 si s3 sunt disjuncte?", isdisjoint) #afisam rezultatul verificarii


# DICTIONARY - mutabila, neordonata, indexata dupa chei, nu permite duplicate la chei
d1={'nume':'Alice', 'varsta':30, 'oras':'Sibiu'} #un dictionar poate contine elemente de tipuri diferite, dar nu poate contine duplicate la chei
print(d1) #afisam dictionarul rezultat, care este {'nume': 'Alice', 'varsta': 30, 'oras': 'Sibiu'}

d2={1:'Bob', (1,3,4):25, 'oras':'Cluj'}
print(d2) #afisam dictionarul rezultat, care este {'1': 'Bob', '(1,3,4)': 25, 'oras': 'Cluj'}
#pot sa folosesc un tuplu ca si cheie, dar nu pot folosi o lista sau un set, deoarece acestea sunt mutabile