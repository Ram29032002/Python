class MultipleFunctions():
     def subfields():
            Subfields=["Machine Learning","Neural Networks","Vision","Robotics","Speech Processing","Natural Language Processing"]
            print("Sub-fields in AI are:")
            for i in Subfields:
                print(i)
     def OddEven():
            n=int(input("Enter a number"))
            if n%2==0:
                print(n, "is Even number")
            else:
                 print(n, "is Odd number")
     def Eligible():
            Gender = input("Your Gender")
            Age = int(input("Your Age"))
            if(Gender=="Male"):
                if(Age>=21):
                    print("Eligible")
                else:
                    print("Not Eligible")
            if(Gender=="Female"):
                if(Age>=18):
                    print("Eligible")
                else:
                    print("Not Eligible") 
     def percentage():
            s1=int(input("Subject1="))
            s2=int(input("Subject2="))
            s3=int(input("Subject3="))
            s4=int(input("Subject4="))
            s5=int(input("Subject5="))
            Total =s1+s2+s3+s4+s5
            print("Total :", Total)
            print("Percentage:" , (Total/5))
     def triangle():
            H=int(input("Height : "))
            B=int(input("Breadth : "))
            H1=int(input("Height1 :"))
            H2=int(input("Height2 :"))
            B1=int(input("Breadth1 :"))
            
            print("Area formule: (Height*Breadth)/2 ")
            AreaOfTriangle = (H*B)/2
            print("Area of Triangle :", AreaOfTriangle)
            
            print("Perimeter formula: Height1+Height2+Breadth")
            print("Perimeter of Triangle:",H1+H2+B1)            