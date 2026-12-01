#UNIVERSIDAD DEL VALLE
#LABORATORIO No. 4 -> Arreglos y Matrices 
#PROGRAMA ACADEMICO -> Tecnología en Desarrollo de Software
#
#Integrantes
# 1) Darlison Domínguez 
# 2) Nicolas Bernal 
# 3) Jacobo Hurtado
#
#Códigos
# 1)202637200
# 2)202637833
# 3)202639599
#
#Profesor -> Jesús Andrés Ramírez
import numpy
n = int(input("Digite n, la cantidad de empleados: "))
m = int(input("Digite m, la cantidad de semanas: "))
datos = numpy.zeros((n, m))
empleados = [None]*n
#Se utiliza 2 for para poder ingresar los datos de cada empleado y las horas trabajadas por semana
for i in range(n):
    empleados[i] = input(f"Digite el nombre del empleado {i+1}: ")
    for j in range(m):
          horas = float(input(f"Digite la cantidad de horas trabajadas en la semana {j+1}: "))
          datos[i][j] = horas
#Se utiliza primero numpysum para sumar las horas trabajadas por cada empleado y luego se multiplica por el valor del salario
horas_totales= numpy.sum(datos, axis=1)
salario= horas_totales * 10000
print(horas_totales)
print(salario)