def calcfunc():
    global calclist
    global calcstring
    global equalocation
    global calcstrlen
    for x in range(calcstrlen):
        sillyvar=(calcstring[x])
        if sillyvar.isnumeric() == True:
            calclist.append(sillyvar)
        elif sillyvar.isnumeric() == False:
            calcstring=(calcstring[x:])
            break
            

    
calclist=[]
equalocation=int(0)
calclistlen=(len(calclist))
result=int(0)
currequation=("+")

while True:
    result=int(0)
    calcstring=input("\nHello, please input your problem here, or input Help for more information: ")
    if calcstring == "Help":
        print(" + = addition. \n - = substraction. \n * = multiplication. \n / = division. \n This calculator only operates with the operations mentioned before.  \n This calculator doesn't operate with decimals (floats), or PEMDAS in mind.") 
        continue
    if "L" in calcstring:
        print("Invalid Equation.")
        continue
    calcstring=(calcstring + "L")
    coolbool=(True)
    while coolbool == True:
        calclist=[]
        calclist.append(calcstring[:1])
        calcstring=(calcstring[1:])
        calcstrlen=(len(calcstring))
        calcfunc()
        calclistlen=(len(calclist))
        if calclist[-1] == "L":
            calclistlen=int(0)
    
        if calclistlen == int(0):
            resultring=str(result)
            print("Your result is: " + resultring)
            coolbool=(False)
            continue
        
        elif calclistlen > int(0):
            number=str("")
            firstnumbtest=(calclist[0])
            if firstnumbtest.isnumeric() == False:
                currequation=(calclist[0])
                calclist.pop(0)
            calclistlen=(len(calclist))
            if calclistlen == int(0):
                print("Invalid Equation.")
                coolbool=(False)
                continue
            walter=int(0)
            for x in calclist:
                number=(number+calclist[walter])
                walter=(walter+int(1))
            number=int(number)
            if firstnumbtest.isnumeric() == True:
                result=(number)
                continue
            
            if currequation == "+":
                result=(result+number)
            elif currequation == "-":
                result=(result-number)
            elif currequation == "*":
                result=(result*number)
            elif currequation == "/":
                result=(result//number)
            else:
                print("Invalid Equation.")
                coolbool=(False)
                continue
            continue
            
        elif calclistlen < int(0):
            print("huh what")
            coolbool=(False)
            continue
    
