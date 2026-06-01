from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
exp = []   #   this is list use to create the expense
current_id =1

class Expense(BaseModel):
    expense_name : str
    expense_type : str
    expense_description : str
    expense_price : float
    expense_payment_type : str

@app.post("/addexpense/")

def add_expense(expense : Expense):   #user enter expense data type = Expense
    global current_id

    new_expense = {
        "expense_id" : current_id,
        "expense_name ":expense.expense_name,
        "expense_type ":expense.expense_type,
        "expense_description ":expense.expense_description,
        "expense_price":expense.expense_price,
        "expense_payment_type" : expense.expense_payment_type
    }

    exp.append(new_expense)
    current_id+=1
    return{
        "msg" : "Expenses Added Successfully",
        "data" : expense
    }
    
@app.get("/getexpensebyid/{expense_id}")

def get_expense_byid(expense_id : int):
    for expense in exp:
        if expense["expense_id"] == expense_id:    # check id is ok or not 
            return {
                "msg": "Expense Retrive Successfully",
                "data": expense
            }
    return{
            "msg": "expense not found"
        }
@app.get("/getallexpense/")

def get_all_expense():
    return{
        "msg" : "All Expenses Retrive Successfully",
        "data" : exp
    }


@app.put("/updateexpense/{expense_id}")

def update_expense(expense_id: int, update_expense: Expense):
    for expense in exp:
        if expense["expense_id"] == expense_id:
            expense["expense_name"] = update_expense.expense_name
            expense["expense_type"] = update_expense.expense_type
            expense["expense_description"] = update_expense.expense_description
            expense["expense_price"] = update_expense.expense_price
            expense["expense_payment_type"] = update_expense.expense_payment_type

            return {
                "msg": "Expense Updated Successfully",
                "data": expense
            }
    return {
        "msg": "Expense Not Found"
    }

@app.delete("/deleteexpensebyid/{expense_id}")

def delete_expense_byid(expense_id: int):

    for expense in exp:

        if expense["expense_id"] == expense_id:

            exp.remove(expense)

            return {
                "msg": "Expense Deleted Successfully",
                "data": expense
            }

    return {
        "msg": "Expense Not Found"
    }

@app.delete("/deleteallexpense/")

def delete_all_expense():

    exp.clear()

    return {
        "msg": "All Expenses Deleted Successfully"
    }