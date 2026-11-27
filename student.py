import sys 
def information(n,u,c):
   print("Name :",n)
   print("USN:",u)
   print("City :",c)
   return n , u , c 



if __name__=="__main__":
        name = sys.argv[1]
        USN = int(sys.argv[2])
        city = sys.argv[3]
        information(name, USN,city)
      