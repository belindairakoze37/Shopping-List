from django.shortcuts import render
import datetime

# Create your views here.
def home(request):
    # now variable is storing the time now as it is on my computer
    now = datetime.datetime.now()
    greeting = ""
    if now.hour < 12:
       greeting = "Good Morning"
    if now.hour == 12 and now.hour < 18:
       greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"
        # This data is supposed to be pushed back to the template file(home.html)
    context = {
        "name": "Belinda",
         "budget": 1000000,
         "date" : datetime.datetime.now(),
         "greeting": greeting
    }
# We returning the response by displaying home.html with the context included
    return render(request,"home.html",context)




def add(request):
    if request.method == "POST":
        payload = request.POST
        item_name = payload.get("item_name")
        quantity = payload.get("quantity")
        price = int(payload.get("price"))
        context ={
            "item_name": item_name,
            "quantity" : quantity,
            "price": price
        }
        return render(request,'add.html',context)
    return render(request, "add.html")

def login(request):
    if request.method == "POST":
        form = request.POST
        print("form submitted")
        email = form.get("email")
        password = form.get("password")
        print(email,password)
    return render(request,"login.html")
def tax_page(request):
    if request.method == "POST":
    # Do the logic under here for when the user has submitted some sort of data
    # Get the body for the post
       payload = request.POST
    # get the income from that body
       income = payload.get("income")
    # convert the income to make sure that it is an integer
       income = int(income)
    #declare the percentages for the paye and nssf
       paye =38/100
       nssf = 10/100
    # check income against the tax brackets and calculate the paye and nssf
       if income < 210000:
          total_paye = 0
          total_nssf = 0
          total_deductions = 0
          net_pay = income
       else:
        # calcualte the paye and nssf
        # calculate the total deductions
        #clculate the net income
            total_paye = income * paye
            total_nssf = income  * nssf
            total_deductions = total_paye + total_nssf
            net_pay = income - total_deductions
       context = {
            "income": income,
            "total_paye":total_paye,
            "total_nssf": total_nssf,
            "total_deductions": total_deductions,
            "net_income": net_pay
           }
       return render(request, "tax.html",context)

    return render(request,"tax.html")
