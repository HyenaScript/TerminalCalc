#Defining functions at the start of the program :)
#what should we codify next
#by the way xia yu gene you need to codify binary shifter and one function that has 2 variables

#-------------------------SOLVING LINEAR-----------------------------#

#defining a function for Solving Linear
def solveLinear():
  print(" ")
  print("Please select a value for: a, b")
  print("ax + b = 0")
  a = input("a = ?")
  b = input("b = ?")
  variables = [a, b]
  #checking for invalid responses
  while variables != int:
    try:
      a = int(a)
      b = int(b)
      break
    except:
      try:
        a = float(a)
        b = float(b)
        break
      except:
        print(" ")
        print("Invalid response, please re-enter values:")
        a = input("a = ?")
        b = input("b = ?")
  #finding value for x
  sol = (b*-1) / a
  #finding y-intercept
  Yintercept = b
  #finding the gradient
  Gradient = a
  #displaying data
  print(f"Given Question: {a}x + {b} = 0")
  print(" ")
  print("The solution of x: ", sol)
  print(" ")
  print("The value of y-intercept", Yintercept)
  print(" ")
  print("The value of gradient", Gradient)
  return


#-------------------------SOLVING QUADRATIC-----------------------------#



#defining a function for Solving Quadratic
def solveQuadratic():
  print(" ")
  print("Please select a value for: a, b, c")
  print("ax² + bx + c = 0")
  a = input("a = ?")
  b = input("b = ?")
  c = input("c = ?")
  variables = [a, b, c]
  #checking for invalid responses
  while variables != int:
    try:
      a = int(a)
      b = int(b)
      c = int(c)
      break
    except:
      try:
        a = float(a)
        b = float(b)
        c = float(c)
        break
      except:
        print(" ")
        print("Invalid response, please re-enter values:")
        a = input("a = ?")
        b = input("b = ?")
        c = input("c = ?")
  #finding 2 values of x
  sol1 = ((b*-1) + (((b*b) - (4*a*c))**0.5)) / (a*2)
  sol2 = ((b*-1) - (((b*b) - (4*a*c))**0.5)) / (a*2)
  #finding y-intercept
  Yintercept = c
  #finding turning point
  h = -1*(b/(a*2))
  k = c + ((a*b*b)/(a*a*4))
  #displaying data
  print(f"Given Question: {a}x² + {b}x + {c} = 0")
  print(" ")
  print("The solutions of x: ", sol1, ",", sol2)
  print(" ")
  print("The value of y-intercept: ", Yintercept)
  print(" ")
  print("The turning point of the function: ", (h,k))
  return



#-------------------------SOLVING CUBIC-----------------------------#













#-----------------------MAIN FUNCTION FOR FACTORISATION---------------------------#



#defining a function for factorising an expression
def Factorisation_MAIN():
  print(" ")
  print("Please select which format you wish to factorise:")
  print("A: ax + b")
  print("B: ax² + bx + c")
  print("C: ax³ + bx² + cx + d")
  print("D: ax + bx + cy + dy")
  print("E: Others-")
  type_of_format = input()
  available_formats = ["A", "B", "C", "D", "E"]

  #choosing the format // checking for invalid responses
  while type_of_format != available_formats:
    if type_of_format == "A":
      FactorisationA()
      break

    if type_of_format == "B":
      FactorisationB()
      break

    if type_of_format == "C":
      FactorisationC()
      break

    if type_of_format == "D":
      print("holdup")
      break

    if type_of_format == "E":
      print("Please type your equation to be factorised:")
      print("(using x and y for unknowns)")
      otherFormat = input()
      count = 0
      for c in otherFormat:
        if c == 'x':
          count += 1
      if count == 1:
        print("idk man-")
      break

    if type_of_format != available_formats:
      print("Invalid response. Please re-select: A, B, C, D, or E")
      type_of_format = input()

  return




#--------------------- A - FACTORISATION - A -----------------------#


#
#A
#factorisation for ax + b
def FactorisationA():
  print(" ")
  print("Please select a value for: a, b")
  print("ax + b")
  a = input("a = ?")
  b = input("b = ?")
  variables = [a, b]
  #checking for invalid responses
  while variables != int:
    try:
      a = int(a)
      b = int(b)
      break
    except:
      try:
        a = float(a)
        b = float(b)
        break
      except:
        print(" ")
        print("Invalid response, please re-enter values:")
        a = input("a = ?")
        b = input("b = ?")

  #finding hcf
  x = b if a > b else a
  while x > 1:
    if a % x == 0 and b % x == 0:
        break
    x -= 1
  hcf = x

  remainingA = a/hcf
  remainingB = b/hcf
  #outputing answer
  print("")
  if hcf == 1:
    print("Not possible to factorise, this is the best you get :/")
    print(f"{hcf}({remainingA}x + {remainingB})")
  else:
    print("Factored Equation is:")
    print(f"{hcf}({int(remainingA)}x + {int(remainingB)})")
  


#------------------------ B - FACTORISATION - B -------------------------#


#
#B
#factorisation for ax² + bx + c
def FactorisationB():
  print(" ")
  print("Please select a value for: a, b, c")
  print("ax² + bx + c")
  a = input("a = ?")
  b = input("b = ?")
  c = input("c = ?")
  variables = [a, b, c]
  #checking for invalid responses
  while variables != int:
    try:
      a = int(a)
      b = int(b)
      c = int(c)
      break
    except:
      try:
        a = float(a)
        b = float(b)
        c = float(c)
        break
      except:
        print(" ")
        print("Invalid response, please re-enter values:")
        a = input("a = ?")
        b = input("b = ?")
        c = input("c = ?")

  #finding factors

  if a != 1:
    B = b/a
    C = c/a
    A = 1

  #Calculate the roots using the quadratic formula, then FLIP the sign
  root1 = (-1*((B*-1) + (((B*B) - (4*A*C))**0.5)) / (A*2))
  root2 = (-1*((B*-1) - (((B*B) - (4*A*C))**0.5)) / (A*2))

  #Factorise the quadratic equation into two linear factors
  if (root1*a) * root2 == c:
    linEq1 = f"({a}x + {root1*a})"
    linEq2 = f"(x + {root2})"
  else:
    linEq2 = f"({a}x + {root2*a})"
    linEq1 = f"(x + {root2})"

  print("")
  if root1 and root2 != int:
    print("Not possible to factorise, but here you go:")
    print(f"{linEq1} * {linEq2}")
  else:
    print("Factored Quadratic Equation:")
    print(f"{linEq1} * {linEq2}")



#------------------------- C - FACTORISATION - C -------------------------

#I can't find the error
#factorisation for ax³ + bx² + cx + d
def FactorisationC():
  print(" ")
  print("Please select a value for: a, b, c, d")
  print("ax³ + bx² + cx + d")
  firstcoe = float(input("a = ?"))
  secondcoe = float(input("b = ?"))
  thirdcoe = float(input("c = ?"))
  fourthcoe = float(input("d = ?"))
  variables = [firstcoe, secondcoe, thirdcoe,fourthcoe]

  t1 = (-1*secondcoe**3)/(27*firstcoe**3)              

  t2 = (secondcoe*thirdcoe)/(6*firstcoe**2)

  t3 = (fourthcoe)/(2*firstcoe)

  t4 = (-1*secondcoe**2)/(9*firstcoe**2)

  t5 = (thirdcoe)/(3*firstcoe)

  t6 = (secondcoe)/(3*firstcoe)

  t7 = (((-1)+((-3)**(1/2)))/2)

  t8 = (((-1)-((-3)**(1/2)))/2)

  term1 = t1 + t2 - t3
  term2 = t4 + t5
  term3 = t6

  term1 = t1 + t2 - t3
  term2 = t4 + t5

  terma = (term1+((term1**(2))+(term2**(3)))**(1/2))**(1/3)
  termb = (term1-((term1**(2))+(term2**(3)))**(1/2))**(1/3)

  xfirst = (terma + termb - term3)
  secondx = (t7*terma)+(t8*termb)-(t6)
  thirdx = (t8*terma)+(t7*termb)-(t6)
  
  print("These are three values of x")
  print(xfirst, secondx, "and", thirdx)
 



  


#----------------------------DIFFERENTIATION----------------------------#



#defining a function for whatever calculus u doing :skull:
def Differentiation():
  print("I am the freaking diff robot boy(From Quadratic to linear)")
  print("Please select a value for, decimal or integer or whatever: a, b, c")
  print("It turns your function, format of ax+bx+c !x=n into format of mx+n")
  print("ax² + bx + c ! x=n")
  a = int(input("a: "))
  b = int(input("b: "))
  c = int(input("c: "))
  x = int(input("x: "))
  TERM1 = a*2
  TERM2 = b
  ans = x*TERM1 + b
  print("The answer of differentiation is", ans)

  



#------------------------------Integration---------------------------------------#

def integrationQUAD():
  print("∫ ! max=? ! min=? ! f(x)dx")
  m = float(input("Max value?: "))
  n = float(input("Min value?: "))
  print("Type the equation ax+b")
  a = float(input("FIRST coefficient?:"))
  b = float(input("Second coefficient?: "))
  newa = float(a/2)
  newb = float(b)
  firstterm = (newa*m*m)+(newb*m)
  secondterm = (newa*n*n)+(newb*n)
  ans = firstterm - secondterm
  print("Answer is", ans)




  
#---------------------------integration2-----------------------------------------------#
def integrationCUBE():
  print("∫ ! max=? ! min=? ! f(x)dx")
  m = float(input("Max value?: "))
  n = float(input("Min value?: "))
  print("Type the equation ax²+bx+c")
  a = float(input("FIRST coefficient?:"))
  b = float(input("Second coefficient?: "))
  c = float(input("Third coefficient?: "))
  newa = float(a/3)
  newb = float(b/2)
  newc = float(c)
  firstterm = (newa*m*m*m)+(newb*m*m)+(newc*m)
  secondterm = (newa*n*n*n)+(newb*n*n)+(newc*n)
  ans = firstterm - secondterm
  print("Answer is", ans)
  
  



  





#--------------------------------------------------------------------#
#--------------------------------------------------------------------#
#--------------------------------------------------------------------#



#basically the start of program


print("Select the type of equation you wish to solve:")
print("A: Linear Equation")
print("B: Quadratic Equation")
print("C: Factorisation??")
print("D: Differentiation??")
print("E: Integration for linear???")
print("F: Integration for quadratic?????")
print("dei..quick la faster choose-")
type_of_equation = input()
available_types = ["A", "B", "C", "D", "E", "F"]

#choosing the type of function to use // and checking for invalid responses
while type_of_equation != available_types:
  if type_of_equation == "A":
    solveLinear()
    break

  if type_of_equation == "B":
    solveQuadratic()
    break
   
  if type_of_equation == "C":
    Factorisation_MAIN()
    break

  if type_of_equation == "D":
    Differentiation()
    break

  if type_of_equation == "E":
    integrationQUAD()
    break

  if type_of_equation == "F":
    integrationCUBE()
    break
    
  if type_of_equation != available_types:
    print("Invalid response. Please re-select: A,B,C,D,E or F")
    type_of_equation = input()

  
#ENDDDD-
