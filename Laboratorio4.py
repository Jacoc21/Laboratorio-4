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
     print()
     empleados[i] = input(f"Digite el nombre del empleado {i+1}: ")
     for j in range(m):
          horas = float(input(f"Digite la cantidad de horas trabajadas en la semana {j+1}: "))
          datos[i][j] = horas
print()
#Se utiliza primero numpysum para sumar las horas trabajadas por cada empleado en horizontal(fila) y luego se multiplica por el valor del salario
horas_totales= numpy.sum(datos, axis=1)
#Se multiplica por el valor de la hora salarial
salario= horas_totales * 10000
#Se utiliza para sumar las horas de cada semana en horizontal(columna) y luego se multiplica por las horas salariales
semanas_totales = numpy.sum(datos, axis=0)
nomina = semanas_totales * 10000
Salario_empleado = int(input("Digite si quiere calcular el salario total que se le debe pagar a cada empleado digite(1), si desea calcular cuanto gasta la empresa cada semana por pago de nomina digite(2): "))
#Si el usuario digita un numero diferente a los validos (1 o 2) se le pedira que vuelva a digitar un numero valido
while(Salario_empleado != 1 and Salario_empleado != 2):
      print("Opcion no valida, vuelva a intentarlo")
      Salario_empleado = int(input("Digite si quiere calcular el salario total que se le debe pagar a cada empleado digite(1), si desea calcular cuanto gasta la empresa cada semana por pago de nomina digite(2): "))
if Salario_empleado == 1:
     print()
     print("Salario por empleado")
     for i in range(n):
          print(f"El salario del empleado {empleados[i]} es ${salario[i]}")
elif Salario_empleado == 2:
     print()
     print("Pagos por semana")
     for j in range(m):
           print(f"En la semana {j+1} se pago de nomina ${nomina[j]}")