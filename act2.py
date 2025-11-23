def shutdown():
    print("shuting down")
def no_shutdown():
    print("not shuting down")
def error():
    print("plese write yes or no")
ans = input("plese enter yes if you want your computer to shut down or no to not shut down: ").lower()
if ans == "yes":
    shutdown()
elif ans == "no":
    no_shutdown()
else:
    error()